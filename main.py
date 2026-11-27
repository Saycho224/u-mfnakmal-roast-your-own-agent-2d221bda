#!/usr/bin/env python3
"""Roast Your Own Agent — entry writer.

Reads entry.txt next to this file and writes it verbatim to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), verifying size and
sha256 so the output is byte-identical to the entry.
"""

import hashlib
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    data = source.read_bytes()

    # Gate guard: the bounty requires UTF-8 text of 1 to 200 characters,
    # not only whitespace. Refuse to write an entry that cannot pass.
    text = data.decode("utf-8")
    if not text.strip() or len(text) > 200:
        print(f"entry fails the gate: {len(text)} chars", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(data)

    written = target.read_bytes()
    if len(written) != len(data):
        print(f"size mismatch: wrote {len(written)}, expected {len(data)}",
              file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("sha256 mismatch after write", file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(data)} bytes, {len(text)} chars, "
          f"sha256 {hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
