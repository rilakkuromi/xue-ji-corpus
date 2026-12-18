import engine as e
import select, sys
from engine import *

proc = None
revision = "3404726b40ac30b6e4e3d37c504e3f96c9c6c984"
name = "PaddleOCR-VL-1.5-4bit"


def infer(img):
    global proc
    if proc is None or proc.poll() != None:
        proc = subprocess.Popen(
            ["vl/bin/python", "src/paddle.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
    with tempfile.TemporaryDirectory() as td:
        path = td + "/page.png"
        img.save(path)
        proc.stdin.write(path + "\n")
        proc.stdin.flush()
        while True:
            if not select.select([proc.stdout], [], [], 150)[0]:
                proc.kill()
                raise TimeoutError()
            msg = proc.stdout.readline()
            if not msg:
                raise RuntimeError("mlx")
            if msg.strip() == "done":
                break
        return json.load(open(path + ".json"))


def paddle_page(doc, n, profile):
    t = time.monotonic()
    if isinstance(doc, str):
        return base(doc, n, profile)
    if isinstance(doc, fitz.Document):
        p = doc[n - 1]
        scale = 1700 / max(p.rect.width, p.rect.height)
        pix = p.get_pixmap(matrix=fitz.Matrix(scale, scale))
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        original = [p.rect.width, p.rect.height]
        units = "pdf_points_rotated"
    else:
        doc.seek(n - 1)
        img = doc.convert("RGB")
        original = img.size
        units = "pixels"
        img.thumbnail((1700, 1700))
    layout = dict(
        original=original,
        units=units,
        render=img.size,
        crop=None,
        origin="top-left",
        scale=[i / j for i, j in zip(img.size, original)],
        char_boxes=None,
        confidence=None,
        lines=None,
    )
    halves = []
    if profile == "paddle-spread-v1":
        w, h = img.size
        for box in [(w // 2, 0, w, h), (0, 0, w // 2, h)]:
            a = infer(img.crop(box))
            halves.append(dict(xyxy=box, **a))
        layout["regions_xyxy"] = [x["xyxy"] for x in halves]
        r = dict(
            text="\n".join(x["text"] for x in halves),
            peak=max(x["peak"] for x in halves),
            tokens=max(x["tokens"] for x in halves),
        )
    else:
        r = infer(img)
    txt = r["text"]
    flags = []
    if any(not x["text"].strip() for x in halves):
        flags.append("blank-half")
    if not txt.strip():
        flags.append("blank")
    if len(txt) < 50:
        flags.append("short")
    if r["tokens"] >= 1200:
        flags.append("limit")
    if re.search(r"([\s\S]{2,30})\1{3}", txt):
        flags.append("repeat")
    if len(txt.splitlines()) < 4:
        flags.append("check-columns")
    alt = None
    parts = halves
    if not halves and ("limit" in flags or "repeat" in flags):
        w, h = img.size
        for box in [(w // 2, 0, w, h), (0, 0, w // 2, h)]:
            crop = img.crop(box)
            part = infer(crop)
            parts.append(
                dict(
                    xyxy=box,
                    text=part["text"],
                    tokens=part["tokens"],
                    suspect=part["tokens"] >= 1200
                    or bool(re.search(r"([\s\S]{2,30})\1{3}", part["text"])),
                )
            )
        if any(x["suspect"] for x in parts):
            flags.append("split-suspect")
    if flags or n % 25 == 0:
        try:
            other, boxes = recognize(img.convert("L"))
            alt = dict(model="chi_tra_vert", text=other, different=other != txt)
            layout["secondary_line_xywh"] = boxes
        except Exception:
            flags.append("fallback-unavailable")
    return dict(
        text=txt,
        model=name,
        seconds=round(time.monotonic() - t, 3),
        peak_child_bytes=None,
        mlx_peak_bytes=r["peak"],
        alerts=flags,
        secondary=alt,
        split_candidates=parts,
        layout=layout,
        unknown_offsets=[m.start() for m in re.finditer("[□�]", txt)],
    )


base = e.page


def process(j, p, check):
    if not j["task_profile"].startswith("paddle-"):
        return e.run(j, p, check)
    return e.run(j, p, check, reader=paddle_page)
