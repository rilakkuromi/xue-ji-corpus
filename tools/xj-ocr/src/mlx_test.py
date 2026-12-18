import os, sys, json, glob, time, pathlib

os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
from mlx_vlm import load, generate
from mlx_vlm.prompt_utils import apply_chat_template
import mlx.core as mx

name = sys.argv[1]
model, proc = load("./" + name, trust_remote_code=False)
for path in sorted(glob.glob("bench/*.png")):
    dest = pathlib.Path(path + "." + name + ".json")
    if dest.exists():
        continue
    prompt = apply_chat_template(
        proc,
        model.config,
        "OCR:" if "Paddle" in name else "Text Recognition:",
        num_images=1,
    )
    t = time.monotonic()
    r = generate(
        model,
        proc,
        prompt=prompt,
        image=[path],
        max_tokens=1200,
        temperature=0,
        verbose=False,
    )
    rec = dict(
        seconds=time.monotonic() - t,
        peak=mx.get_peak_memory(),
        tokens=r.generation_tokens,
        text=r.text,
    )
    dest.write_text(json.dumps(rec, ensure_ascii=False))
    print(path, len(r.text), round(rec["seconds"], 2), rec["peak"], flush=True)
