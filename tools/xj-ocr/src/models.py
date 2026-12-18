"""Fetch pinned MLX data without executing repository code."""

import json, subprocess, hashlib, pathlib, sys

revisions = {
    "PaddleOCR-VL-1.5-4bit": "3404726b40ac30b6e4e3d37c504e3f96c9c6c984",
    "GLM-OCR-bf16": "24f15402e83baa0a80eeeaecf5480e172abc6f2e",
}


def curl(url, *a):
    return subprocess.check_output(["curl", "--retry", "2", "-fsSL", url, *a])


def install(name):
    rev = revisions[name]
    repo = "mlx-community/" + name
    d = json.loads(
        curl(
            "https://huggingface.co/api/models/"
            + repo
            + "/revision/"
            + rev
            + "?blobs=true"
        )
    )
    pathlib.Path(name).mkdir(exist_ok=True)
    for item in d["siblings"]:
        f = item["rfilename"]
        if not f.endswith((".json", ".jinja", ".safetensors")):
            continue
        if pathlib.Path(f).name != f:
            raise ValueError("model path")
        p = pathlib.Path(name, f)
        tmp = p.with_suffix(".part")
        if not p.exists():
            curl(
                "https://huggingface.co/" + repo + "/resolve/" + rev + "/" + f,
                "-C",
                "-",
                "-o",
                str(tmp),
            )
        path = p if p.exists() else tmp
        if "lfs" in item:
            with path.open("rb") as h:
                ok = (
                    hashlib.file_digest(h, "sha256").hexdigest()
                    == item["lfs"]["sha256"]
                )
        else:
            ok = (
                subprocess.check_output(["git", "hash-object", str(path)])
                .decode()
                .strip()
                == item["blobId"]
            )
        if not ok:
            raise ValueError("hash mismatch " + f)
        path.rename(p)


if __name__ == "__main__":
    for name in sys.argv[1:] or ["PaddleOCR-VL-1.5-4bit"]:
        install(name)
