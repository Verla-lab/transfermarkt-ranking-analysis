import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as temp:
    out = Path(temp) / "demo"
    cmd = [sys.executable, "-B", str(root / "src/export.py"), "--out", str(out)]
    subprocess.run(cmd, check=True)
    for name in ("report.csv", "report.json"):
        assert (out / name).read_bytes() == (root / "examples" / name).read_bytes()
    assert subprocess.run(cmd, capture_output=True).returncode != 0
    stop = Path(temp) / "stop"
    assert (
        subprocess.run(
            [*cmd[:-1], str(stop), "--input", str(root / "examples/stopped.json")],
            capture_output=True,
        ).returncode
        != 0
    )
    assert not stop.exists()
    print("PASS: exports, no overwrite, blocked input")
