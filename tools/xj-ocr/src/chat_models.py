from pathlib import Path
import subprocess

for stem, oid in [
    ("rec", "beac87e059b6da46851977aad36fdd4ec88ca44d"),
    ("seg", "ca7850a6ad52bd7f9f18c96036511bcdd679aa64"),
]:
    p = Path(f"chat_{stem}.mlmodel")
    if not p.exists():
        subprocess.run(
            [
                "curl",
                "-fsSL",
                "https://raw.githubusercontent.com/colibrisson/CHAT_models/main/models/"
                + p.name,
                "-o",
                str(p),
            ],
            check=True,
        )
    if subprocess.check_output(["git", "hash-object", str(p)]).decode().strip() != oid:
        raise ValueError("CHAT digest mismatch")
