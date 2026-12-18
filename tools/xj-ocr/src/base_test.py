from engine import *

for p in sorted(P("bench").glob("*.ref")):
    q = p.with_suffix(".png.base.json")
    if not q.exists():
        q.write_text(dump(page(Image.open(p.with_suffix(".png")), 1, "vertical-v1")))
