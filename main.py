import hashlib, os
from pathlib import Path

EXPECTED = "2248847b80def24076fd42be437cbe0b4a15f62ce7e1dbf158fbe734691e27e0"
data = (Path(__file__).resolve().parent / "entry.jpg").read_bytes()
assert 0 < len(data) <= 1_048_576 and hashlib.sha256(data).hexdigest() == EXPECTED
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.png").write_bytes(data)
