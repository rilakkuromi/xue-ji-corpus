"""Rebuild the exact historical wrapper from the archived LOC 001 PDF."""
import sys
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo

source = Path(sys.argv[1])
data = source.read_bytes()
if sha256(data).hexdigest() != "e12f04b190b205ead34931e0c2ac27c173a6204c84e6b3ebce701feaea3d8e0f":
    raise SystemExit("LOC 001 PDF checksum mismatch")
target = source.with_name("LOC-WDL-18718-001-XJ07-original.zip")
member = ZipInfo("LOC-WDL-18718-001-XJ07.pdf", (2026, 12, 7, 10, 10, 2))
member.create_system = 3
member.external_attr = 0o600 << 16
with ZipFile(target, "x") as archive:
    archive.writestr(member, data)
if sha256(target.read_bytes()).hexdigest() != "d3d6c1e69a9f9cd62d6bb250f0822a2f67237a1f6151690387bb938e58829b5d":
    raise SystemExit("Reconstructed ZIP checksum mismatch")
print(target)
