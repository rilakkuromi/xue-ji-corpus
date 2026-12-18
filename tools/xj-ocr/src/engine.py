import os, time, json, hashlib, sqlite3, subprocess, resource, re, io, tempfile, shutil
from pathlib import Path as P
import pymupdf as fitz
from PIL import Image, ImageOps

os.environ["OMP_THREAD_LIMIT"] = "1"
weight = "bbe518f94b9e3852109113507357bfe7e257834d88d2d1ead44178046bcd2181"


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def dump(v):
    return json.dumps(v, ensure_ascii=False, separators=(",", ":"))


def recognize(img):
    if sha(P("chi_tra_vert.traineddata")) != weight:
        raise ValueError("weights")
    b = io.BytesIO()
    img.save(b, "PNG")
    r = subprocess.run(
        [
            "tesseract",
            "stdin",
            "stdout",
            "--tessdata-dir",
            ".",
            "-l",
            "chi_tra_vert",
            "--psm",
            "5",
            "--dpi",
            "300",
            "-c",
            "tessedit_create_tsv=1",
        ],
        input=b.getvalue(),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=180,
        check=True,
    )
    lines = []
    boxes = []
    for row in r.stdout.decode().splitlines()[1:]:
        a = row.split("\t", 11)
        if a[0] == "4":
            lines.append("")
            boxes.append(list(map(int, a[6:10])))
        if a[0] == "5":
            lines[-1] += a[-1]
    return "\n".join(lines), boxes


def page(doc, n, profile):
    t = time.monotonic()
    boxes = []
    size = None
    factor = None
    if isinstance(doc, str):
        txt = doc
        model = "electronic-unverified"
    else:
        if isinstance(doc, fitz.Document):
            p = doc[n - 1]
            layer = p.get_text()
            if (
                profile == "verified-layer"
                and len(layer.strip()) >= 40
                and "�" not in layer
            ):
                return dict(
                    text=layer,
                    model="pdf-layer-attested",
                    seconds=time.monotonic() - t,
                    layout=None,
                    alerts=["verify-layer"],
                )
            factor = 3000 / max(p.rect.width, p.rect.height)
            pix = p.get_pixmap(
                matrix=fitz.Matrix(factor, factor), colorspace=fitz.csGRAY
            )
            img = Image.frombytes("L", (pix.width, pix.height), pix.samples)
        else:
            doc.seek(n - 1)
            img = doc.convert("L")
        size = img.size
        img = ImageOps.autocontrast(img, cutoff=0.2)
        txt, boxes = recognize(img)
        model = "chi_tra_vert"
    flags = []
    lines = txt.splitlines()
    if not txt.strip():
        flags.append("blank")
    if len(txt) < 50:
        flags.append("short-or-missing")
    if len(set(lines)) < len(lines) or re.search(r"(.{4,})\1{2}", txt):
        flags.append("repeat")
    if size and any(y < 2 or y + h >= size[1] - 2 for x, y, w, h in boxes):
        flags.append("edge")
    if len(boxes) < 4 and size:
        flags.append("check-columns")
    return dict(
        text=txt,
        model=model,
        seconds=round(time.monotonic() - t, 3),
        peak_child_bytes=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
        layout=dict(
            pixel_size=size,
            pdf_points_to_pixels=factor,
            crop=None,
            origin="top-left",
            line_xywh=boxes,
            char_boxes=None,
            confidence=None,
        ),
        alerts=flags,
        unknown_offsets=[m.start() for m in re.finditer("[□�]", txt)],
    )


def run(j, path, checkpoint=lambda: None, reader=page):
    h = sha(path)
    if j["expected_sha256"] and h != j["expected_sha256"]:
        raise ValueError("hash mismatch")
    with path.open("rb") as f:
        header = f.read(8)
    if header.startswith(b"%PDF"):
        doc = fitz.open(path, filetype="pdf")
        count = len(doc)
    elif path.suffix.lower() == ".txt":
        doc = path.read_text()
        count = 1
    else:
        doc = Image.open(path)
        count = doc.n_frames
    scope = j["page_scope"]
    a, b = (1, count) if scope == "all" else scope
    if not 1 <= a <= b <= count:
        raise ValueError("scope")
    version = (
        subprocess.check_output(["tesseract", "--version"]).decode().splitlines()[0]
    )
    # Freeze original pipeline identifiers across formatting-only releases. Bump for changed inference.
    config = "7a016ec043d98e98420e4b1a1ed29cbd56d0782184139ef82c66589fc849927f"
    if j["task_profile"].startswith("paddle-"):
        version = (
            "mlx-vlm 0.8.5 PaddleOCR-VL-1.5-4bit 3404726b40ac30b6e4e3d37c504e3f96c9c6c984; fallback "
            + version
        )
        config = "c1a7252994ff73b4de7e81f3c75e24a8fb3d821110ff6c9ab706b3867cabd8e4c06500c1de5b629d37073d47ba5fc12abb75878ae5adee841231153a770d3b11"
    key = hashlib.sha256(
        dump([h, a, b, version, weight, j["task_profile"], config]).encode()
    ).hexdigest()
    db = sqlite3.connect("worker.db")
    db.execute("create table if not exists pages(k,n,data,primary key(k,n))")
    out = P("out") / j["job_id"] / key[:16]
    out.mkdir(parents=True, exist_ok=True)
    missing = []
    rows = []
    for n in range(a, b + 1):
        checkpoint()
        layer = doc[n - 1].get_text() if isinstance(doc, fitz.Document) else ""
        old = db.execute(
            "select data from pages where k=? and n=?", (key, n)
        ).fetchone()
        if old:
            r = json.loads(old[0])
        else:
            try:
                r = reader(doc, n, j["task_profile"])
            except Exception as e:
                missing.append([n, type(e).__name__])
                continue
            db.execute("insert into pages values(?,?,?)", (key, n, dump(r)))
            db.commit()
            print(n, len(r["text"]), r["seconds"], flush=True)
        if isinstance(doc, fitz.Document):
            r["pdf_layer_chars"] = len(layer.strip())
        rows.append(dict(r, page=n, original=j.get("original_start", 1) + n - 1))
    if not missing and sha(path) != h:
        raise ValueError("source changed")
    files = []

    def write(name, s):
        p = out / name
        p.parent.mkdir(exist_ok=True)
        tmp = p.with_suffix(".partial")
        tmp.write_text(s)
        tmp.replace(p)
        files.append(name)

    for i in range(0, len(rows), 50):
        part = rows[i : i + 50]
        prefix = "" if i == 0 else f"part-{i // 50 + 1:04}/"
        write(prefix + "raw.txt", "\n\f\n".join(r["text"] for r in part))
        for name, fields in [
            (
                "pages",
                "page original text seconds model pdf_layer_chars peak_child_bytes mlx_peak_bytes",
            ),
            ("layout", "page original layout"),
            ("review", "page alerts unknown_offsets secondary split_candidates"),
        ]:
            write(
                prefix + name + ".jsonl",
                "".join(
                    dump({k: r.get(k) for k in fields.split()}) + "\n" for r in part
                ),
            )
    write(
        "report.md",
        f"# 机器层 · 未校对\n完成 {len(rows)}/{b - a + 1}，缺失 {missing}，告警 {sum(bool(r['alerts']) for r in rows)} 页。仅标记显式缺字，可能有漏识和误识。\n",
    )
    write(
        "manifest.json",
        dump(
            dict(
                job=j,
                sha256=h,
                engine=version,
                tesseract_weight=weight,
                key=key,
                scope=[a, b],
                completed=len(rows),
                missing=missing,
                files=files,
            )
        ),
    )
    write("checksums.sha256", "".join(sha(out / f) + "  " + f + "\n" for f in files))
    if missing:
        raise RuntimeError("partial")
    return out
