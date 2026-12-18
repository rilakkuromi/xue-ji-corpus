import sys, os, json, time

os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
from mlx_vlm import load, generate
from mlx_vlm.prompt_utils import apply_chat_template
import mlx.core as mx

model, proc = load("./PaddleOCR-VL-1.5-4bit", trust_remote_code=False)
prompt = apply_chat_template(proc, model.config, "OCR:", num_images=1)
for line in sys.stdin:
    path = line.strip()
    r = generate(
        model,
        proc,
        prompt=prompt,
        image=[path],
        max_tokens=1200,
        temperature=0,
        verbose=False,
    )
    with open(path + ".json", "w") as f:
        json.dump(
            dict(text=r.text, tokens=r.generation_tokens, peak=mx.get_peak_memory()), f
        )
    print("done", flush=True)
