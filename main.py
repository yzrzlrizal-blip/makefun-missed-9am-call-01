"""Send the missed-call excuse to the grader's output folder."""

import os
from pathlib import Path


def main() -> None:
    excuse_file = Path(__file__).resolve().parent / "entry.txt"
    payload = excuse_file.read_bytes()
    if not payload.strip():
        raise SystemExit("excuse file is empty")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # /output is a mount point: clear the files in it, keep the directory.
    for child in out_dir.iterdir():
        if child.is_file() and not child.name.startswith("."):
            child.unlink()
    (out_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
