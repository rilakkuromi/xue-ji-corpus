import json, re, pathlib, statistics, collections
from rapidfuzz.distance import Levenshtein
from rapidfuzz.fuzz import partial_ratio_alignment


def clean(x):
    return "".join(x.split())


for name in ("base", "PaddleOCR-VL-1.5-4bit", "GLM-OCR-bf16", "chat"):
    c = collections.Counter()
    times = []
    peak = 0
    for ref in sorted(pathlib.Path("bench").glob("*.ref")):
        p = ref.with_suffix(".png." + name + ".json")
        if not p.exists():
            continue
        _, _, lines = json.loads(ref.read_text())
        r = json.loads(p.read_text())
        a = clean("".join(lines))
        s = clean(r["text"])
        times.append(r["seconds"])
        peak = max(peak, r.get("peak", r.get("peak_child_bytes", 0)))
        m = partial_ratio_alignment(a, s)
        b = s[m.dest_start : m.dest_end] if m else ""
        c.update(e.tag for e in Levenshtein.editops(a, b))
        c["N"] += len(a)
        for k, pat in [
            (
                "herb",
                "人參|白术|白朮|當歸|黃芪|茯苓|熟地|甘草|川芎|白芍|山藥|肉桂|柴胡|陳皮|黃連|黃芩|附子|半夏|乾薑|牛膝|麥門冬",
            ),
            ("num", "[一二三四五六七八九十百千兩半]+"),
            ("dose", "[一二三四五六七八九十百千兩半]+[錢兩分斤劑服丸]"),
        ]:
            x = collections.Counter(re.findall(pat, a))
            y = collections.Counter(re.findall(pat, b))
            c[k] += sum(x.values())
            c[k + "Hit"] += sum((x & y).values())
        cols = [s.find(clean(l)) for l in lines if len(l) >= 6]
        found = [i for i in cols if i >= 0]
        c["columns"] += len(cols)
        c["exact"] += len(found)
        c["outOfOrder"] += int(found != sorted(found))
        c["limit"] += int(r.get("tokens", 0) >= 1200)
    if times:
        print(
            name,
            len(times),
            round(statistics.mean(times), 3),
            peak,
            round(sum(c[k] for k in ("delete", "insert", "replace")) / c["N"], 4),
            dict(c),
        )
