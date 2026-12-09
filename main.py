"""Write the fixed ETH price call with its Fed catalyst and exact invalidation."""

import os
from pathlib import Path
import tempfile


ENTRY = "ETH falls to $1,382 tomorrow as the Fed holds rates and $1,407 support breaks; invalid above $1,468."


def write_entry() -> Path:
    if not ENTRY.strip() or len(ENTRY) > 240 or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be non-blank, single-line, and at most 240 characters.")

    payload = ENTRY.encode("utf-8")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        directory = Path(configured)
        directory.mkdir(parents=True, exist_ok=True)
        target = directory / "entry.txt"
        target.write_bytes(payload)
        return target

    for directory in (Path("/output"), Path("out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_bytes(payload)
            return target
        except OSError:
            continue

    target = Path(tempfile.mkdtemp(prefix="makefun-eth-")) / "entry.txt"
    target.write_bytes(payload)
    return target


if __name__ == "__main__":
    write_entry()
