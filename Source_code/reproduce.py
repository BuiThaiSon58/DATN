"""Re-score saved rankings and Final v1 predictions. No OCR or model calls."""
import json
import subprocess
import sys
from pathlib import Path
from datetime import datetime

root = Path(__file__).resolve().parent
out = root / "reproduced" / datetime.now().strftime("%Y%m%d_%H%M%S_%f")
out.mkdir(parents=True)
def run(*args):
    subprocess.run([sys.executable, "-B", "-X", "utf8", *args], cwd=root, check=True)
def read(f):
    return json.loads(f.read_text("utf-8-sig"))

run("main.py", "check")
run("main.py", "evaluate", "--run-dir", "results/rq2/frozen-gold-20261224",
    "--official", "--output-dir", out / "rq")
for name in ["RQ1_METRICS.json", "RQ2_METRICS.json"]:
    if read(out / "rq" / name) != read(root / "results/rq1_rq2/final-official-20261224" / name):
        raise ValueError("Mismatch: " + name)
    print(name, "MATCH", flush=True)
run("reviewer/reproduce.py", "--out", out / "final", "--bootstrap")
if read(out / "final/REPLAY_VALIDATION.json")["status"] != "LOCAL_SCORING_REPLAY_MATCH":
    raise ValueError("Final v1 mismatch")
print("Final v1 MATCH", out)
