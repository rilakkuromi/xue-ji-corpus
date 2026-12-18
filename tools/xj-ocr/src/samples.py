import pathlib, json, glob, hashlib
from PIL import Image

root = pathlib.Path(glob.glob("../xj-vr*/vr")[0])
seen = set()
for line in (root / "research/scan_images/manifest.jsonl").read_text().splitlines():
    r = json.loads(line)
    p = root / (r.get("image_path") or "")
    q = root / (r.get("existing_review_ref") or "")
    if (
        not p.is_file()
        or not q.is_file()
        or p in seen
        or r.get("page_count_for_case") != 1
    ):
        continue
    d = json.loads(q.read_text())
    c = d.get("scan_columns")
    if (
        not c
        or not all(isinstance(x, str) for x in c)
        or len("".join(c)) < 40
        or d.get("pdf_page") != r["source_page"]
    ):
        continue
    assert hashlib.sha256(p.read_bytes()).hexdigest() == r["image_sha256"]
    seen.add(p)
    base = "bench/%02d" % (len(seen) + 9)
    im = Image.open(p)
    im.thumbnail((1700, 1700))
    im.save(base + ".png")
    pathlib.Path(base + ".ref").write_text(
        json.dumps([r["case_id"], r["image_sha256"], c], ensure_ascii=False)
    )
    if len(seen) == 30:
        break
print(len(seen))
