import time, resource, json, pathlib, torch
from kraken import blla, rpred
from kraken.lib import models, vgsl
from PIL import Image

torch.set_num_threads(3)
seg = vgsl.TorchVGSLModel.load_model(pathlib.Path("chat_seg.mlmodel"))
rec = models.load_any(pathlib.Path("chat_rec.mlmodel"))
for p in sorted(pathlib.Path("bench").glob("*.png")):
    dest = p.with_suffix(".png.chat.json")
    if dest.exists():
        continue
    t = time.monotonic()
    im = Image.open(p).convert("RGB")
    page = blla.segment(im, text_direction="vertical-rl", model=seg)
    for line in page.lines:
        if line.baseline[0][1] > line.baseline[-1][1]:
            line.baseline.reverse()
    page.lines.sort(key=lambda l: -sum(pt[0] for pt in l.baseline) / len(l.baseline))
    text = "\n".join(r.prediction for r in rpred.rpred(rec, im, page))
    dest.write_text(
        json.dumps(
            dict(
                text=text,
                seconds=time.monotonic() - t,
                peak=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            ),
            ensure_ascii=False,
        )
    )
    print(p, len(page.lines), len(text), flush=True)
