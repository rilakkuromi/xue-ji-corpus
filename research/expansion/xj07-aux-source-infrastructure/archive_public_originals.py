"""Preserve selected public XJ-07 sources after exact-byte verification."""
import hashlib
import json
import shutil
import time
import urllib.request
from pathlib import Path

manifest = Path(__file__).with_name("PUBLIC_ORIGINALS.json")
originals = json.loads(manifest.read_text(encoding="utf-8"))
out = Path("xj07-release-assets")
out.mkdir(exist_ok=True)
for record in originals["assets"]:
    filename = record["filename"]
    target = out / filename
    request = urllib.request.Request(
        record["source"],
        headers={"User-Agent": "XJ07-Research-Archive/1.0 (github.com/rilakkuromi/xue-ji-corpus)"},
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=120) as remote, target.open("wb") as output:
                shutil.copyfileobj(remote, output)
            break
        except OSError:
            if attempt == 2:
                raise
            time.sleep(4 * (attempt + 1))
    with target.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if target.stat().st_size != record["bytes"] or digest != record["sha256"]:
        raise SystemExit(f"Original differs from the registered copy: {filename}")
    print(f"{digest}  {filename}", flush=True)
shutil.copyfile(manifest, out / manifest.name)
(out / "SHA256SUMS").write_text(
    "".join(f"{row['sha256']}  {row['filename']}\n" for row in originals["assets"]),
    encoding="utf-8",
)
