"""Run the finite checks and match their output to the archived record."""
from pathlib import Path
import subprocess
import sys


def main():
    if sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10 or later")
    here = Path(__file__).resolve().parent
    blocks = []
    for name in ("arithmetic.py", "patterns.py", "controls.py"):
        result = subprocess.run([sys.executable, "-EB", str(here / name)],
                                cwd=here, text=True, capture_output=True)
        if result.returncode or result.stderr:
            raise SystemExit(result.stderr or f"{name} exited with {result.returncode}")
        blocks.append(result.stdout)
    record = "".join(blocks)
    print(record, end="")
    if record != (here / "counts.txt").read_text(encoding="utf-8"):
        raise SystemExit("The record differs from counts.txt")
    print("PASS. Matched the archived results.")


if __name__ == "__main__":
    main()
