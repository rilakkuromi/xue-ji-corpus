import prod
from engine import *
import fcntl, jsonschema, sys, base64, urllib.parse as url, ipaddress, socket, logging, logging.handlers

os.umask(0o077)
root = P(__file__).resolve().parent
os.chdir(root.parent)
repo = "rilakkuromi/xue-ji-corpus-assets"
schema = json.loads((root / "job.schema.json").read_text())
log = logging.getLogger("ocr")
log.setLevel(logging.INFO)
handler = logging.handlers.RotatingFileHandler(
    "service.log", maxBytes=2000000, backupCount=5
)
handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
log.addHandler(handler)
states = "queued running ready blocked failed cancelled accepted".split()


class Pause(Exception):
    pass


class Retry(Exception):
    pass


def gh(path, data=None, method="POST", raw=False):
    cmd = ["gh", "api", "repos/" + repo + ("/" + path if path else "")]
    if data is not None:
        cmd += ["-X", method, "--input", "-"]
    if raw:
        cmd += ["-H", "Accept: application/octet-stream"]
    try:
        r = subprocess.run(
            cmd,
            input=dump(data).encode() if data != None else None,
            capture_output=True,
            timeout=240,
        )
    except subprocess.TimeoutExpired:
        raise Retry()
    if r.returncode:
        log.info(
            "gh error %s %s",
            method if data is not None else "GET",
            re.findall(rb"HTTP [0-9]+", r.stderr),
        )
        if b"HTTP 404" in r.stderr:
            raise FileNotFoundError()
        raise Retry()
    return r.stdout if raw else json.loads(r.stdout or b"null")


def labels(issue):
    return {v["name"] for v in issue["labels"]}


def change(i, state):
    old = labels(gh("issues/" + str(i)))
    if "ocr:cancelled" in old or "ocr:accepted" in old:
        raise Pause()
    gh(
        f"issues/{i}/labels",
        dict(
            labels=sorted(
                {l for l in old if not l.startswith("ocr:")} | {"ocr:" + state}
            )
        ),
        "PUT",
    )


def guard():
    if P("paused").exists() or shutil.disk_usage(".").free < 12 * 1024**3:
        raise Pause()
    free = subprocess.check_output(["memory_pressure", "-Q"]).decode()
    if int(re.findall(r"(\d+)%", free)[-1]) < 10:
        raise Pause()


def download(u, p):
    if p.exists():
        return
    parts = url.urlsplit(u)
    host = parts.hostname
    if (
        parts.scheme != "https"
        or parts.username
        or parts.port not in (None, 443)
        or not host
        or not re.fullmatch("[a-zA-Z0-9.-]+", host)
    ):
        raise ValueError("url")
    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        raise Retry()
    if not ipaddress.ip_address(ip).is_global:
        raise ValueError("address")
    tmp = str(p) + ".part"
    r = subprocess.run(
        [
            "curl",
            "-q",
            "--noproxy",
            "*",
            "--resolve",
            host + ":443:" + ip,
            "--max-time",
            "900",
            "--max-filesize",
            "2147483648",
            "-fs",
            "-o",
            tmp,
            "-w",
            "%{http_code}",
            u,
        ],
        capture_output=True,
    )
    if r.returncode:
        raise Retry()
    if r.stdout != b"200":
        raise ValueError("direct HTTPS required")
    os.replace(tmp, p)


def acquire(j):
    u = j["source_locator"]
    kind = j["source_type"]
    if kind == "local_file":
        if P(u).name != u or u in (".", ".."):
            raise ValueError("basename")
        p = P("inbox") / u
        if p.is_symlink() or not p.is_file():
            raise FileNotFoundError()
        return p
    folder = P("downloads") / hashlib.sha256(dump(j).encode()).hexdigest()
    folder.mkdir(parents=True, exist_ok=True)
    p = folder / (
        "source.txt" if url.urlsplit(u).path.lower().endswith(".txt") else "source.bin"
    )
    if p.exists():
        return p
    if j["expected_sha256"]:
        for existing in P("downloads").glob("*/source.*"):
            if (
                existing.suffix in (".bin", ".txt")
                and sha(existing) == j["expected_sha256"]
            ):
                return existing
    if kind == "github_release":
        if not u.isdigit():
            raise ValueError("asset id")
        meta = gh("releases/assets/" + u)
        if meta["size"] > 2 * 1024**3:
            raise ValueError("asset too large")
        if meta["name"].lower().endswith(".txt"):
            p = folder / "source.txt"
        if p.exists():
            return p
        t = folder / "tmp"
        t.write_bytes(gh("releases/assets/" + u, raw=True))
        t.rename(p)
    elif kind == "direct_url":
        download(u, p)
    else:
        m = folder / "iiif.json"
        download(u, m)
        d = json.loads(m.read_bytes())
        images = (
            [c["images"][0]["resource"]["@id"] for c in d["sequences"][0]["canvases"]]
            if "sequences" in d
            else [c["items"][0]["items"][0]["body"]["id"] for c in d["items"]]
        )
        pdf = fitz.open()
        for n, src in enumerate(images):
            guard()
            q = folder / str(n)
            download(src, q)
            with Image.open(q) as im:
                w, h = im.size
            page = pdf.new_page(width=w, height=h)
            page.insert_image(page.rect, stream=q.read_bytes())
        pdf.save(folder / "tmp", no_new_id=True)
        (folder / "tmp").rename(p)
    return p


def upload(out):
    base = "ocr/" + out.relative_to("out").as_posix()
    manifest = json.loads((out / "manifest.json").read_text())
    if (
        manifest["missing"]
        or manifest["completed"] != manifest["scope"][1] - manifest["scope"][0] + 1
    ):
        raise ValueError("partial")
    names = manifest["files"] + ["manifest.json"]
    checks = "".join(sha(out / key) + "  " + key + "\n" for key in names)
    if checks != (out / "checksums.sha256").read_text():
        raise ValueError("local digest mismatch")
    files = {base + "/" + key: out / key for key in names + ["checksums.sha256"]}
    head = gh("git/ref/heads/main")["object"]["sha"]
    tree = gh("git/commits/" + head)["tree"]["sha"]
    entries = [
        dict(path=k, type="blob", mode="100644", content=f.read_text())
        for k, f in files.items()
    ]
    tree2 = gh("git/trees", dict(base_tree=tree, tree=entries))["sha"]
    if tree2 != tree:
        try:
            gh("contents/" + base + "?ref=" + head)
        except FileNotFoundError:
            pass
        else:
            raise ValueError("immutable result already exists")
        commit = gh(
            "git/commits", dict(message="OCR " + base, tree=tree2, parents=[head])
        )["sha"]
        gh("git/refs/heads/main", dict(sha=commit, force=False), "PATCH")
        head = commit
    for k, f in files.items():
        try:
            rec = gh("contents/" + k + "?ref=" + head)
        except FileNotFoundError:
            raise Retry()
        data = (
            base64.b64decode(rec["content"])
            if rec.get("encoding") == "base64"
            else gh("contents/" + k + "?ref=" + head, raw=True)
        )
        if data != f.read_bytes():
            raise ValueError("readback mismatch")
    log.info("commit=%s verified=%s files=%d", head, base, len(files))
    return base


def process(j, i=None):
    jsonschema.validate(j, schema)
    guard()
    if j["page_scope"] == "all" or j["page_scope"][1] - j["page_scope"][0] >= 20:
        power = subprocess.check_output(["pmset", "-g", "batt"])
        if b"Battery Power" in power:
            charge = int(re.search(rb"(\d+)%", power)[1])
            allowed = P("battery-allow")
            if (
                charge < 30
                or not allowed.exists()
                or j["job_id"] not in allowed.read_text().splitlines()
            ):
                raise Pause()
    p = acquire(j)
    if i:
        log.info("issue=%s sha256=%s", i, sha(p))
    last = 0

    def check():
        nonlocal last
        guard()
        if i and time.time() - last > 60:
            current = gh("issues/" + str(i))
            if (
                current["state"] != "open"
                or "ocr:running" not in labels(current)
                or json.loads(current["body"]) != j
            ):
                raise Pause()
            last = time.time()

    out = prod.process(j, p, check)
    if i:
        last = 0
        check()
        base = upload(out)
        last = 0
        check()
        gh(
            f"issues/{i}/comments",
            dict(
                body=f"机器层已回读 [manifest](https://github.com/{repo}/blob/main/{base}/manifest.json) SHA256 {sha(p)}，未经校订。"
            ),
        )
        change(i, "ready")
    return out


def once():
    guard()
    items = []
    for state in ["running", "queued"]:
        for page_no in range(1, 101):
            batch = gh(
                f"issues?state=open&per_page=100&labels=ocr:{state}&page={page_no}"
            )
            for x in batch:
                if (
                    "pull_request" in x
                    or x["user"]["login"].lower() != "rilakkuromi"
                    or labels(x) & {"ocr:cancelled", "ocr:accepted"}
                ):
                    continue
                try:
                    j = json.loads(x["body"])
                    jsonschema.validate(j, schema)
                except Exception:
                    change(x["number"], "blocked")
                    continue
                items.append((-j["priority"], x["number"], j))
            if len(batch) < 100:
                break
        if items:
            break
    if not items:
        log.info("idle")
        return
    _, i, j = min(items)
    change(i, "running")
    try:
        process(j, i)
        log.info("ready %d", i)
    except (Retry, Pause):
        raise
    except Exception as e:
        log.error("%s %s", i, type(e).__name__)
        change(
            i, "blocked" if isinstance(e, (ValueError, FileNotFoundError)) else "failed"
        )


def main(cmd, *args):
    if cmd == "pause":
        P("paused").touch()
        return
    if cmd == "resume":
        P("paused").unlink(missing_ok=True)
        return
    if cmd == "status":
        print(
            "paused" if P("paused").exists() else "enabled",
            P("service.log").read_text()[-500:],
        )
        return
    lock = open("lock", "w")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    if cmd in ("init", "retry", "once"):
        meta = gh("")
        if not meta["private"] or not meta["permissions"]["push"]:
            raise PermissionError()
    if cmd == "init":
        for state in states:
            try:
                gh("labels/ocr:" + state)
            except FileNotFoundError:
                gh("labels", dict(name="ocr:" + state, color="167c78"))
    elif cmd == "retry":
        i = int(args[0])
        if not labels(gh(f"issues/{i}")) & {"ocr:failed", "ocr:blocked"}:
            raise ValueError()
        change(i, "queued")
    elif cmd == "local":
        print(process(json.load(open(args[0]))))
    elif cmd == "once":
        once()
    else:
        raise ValueError()


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    except Exception as e:
        log.warning(type(e).__name__)
        print(type(e).__name__)
        sys.exit(1)
