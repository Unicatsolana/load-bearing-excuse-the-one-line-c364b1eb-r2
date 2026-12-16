#!/usr/bin/env python3
"""Write the one-line load-bearing excuse entry to entry.txt.

Usage: python3 main.py [output_dir]
Writes entry.txt into output_dir (default: /output), creating it if needed.
The entry is validated as one non-blank UTF-8 line, 1 to 200 characters.
"""

import sys
from pathlib import Path

ENTRY = (
    "I shipped timestamps five hours off as a temporary timezone fix; "
    "every client now subtracts five hours, so correcting the clock "
    "would break them all."
)


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be empty")
    if len(ENTRY) > 200:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is 200")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    assert 1 <= len(ENTRY) <= 200, (
        f"entry must be 1-200 characters, got {len(ENTRY)}"
    )
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    if len(sys.argv) > 2:
        print(
            "FAIL: too many arguments; usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2

    if len(sys.argv) > 1 and not sys.argv[1].strip():
        print(
            "FAIL: output_dir must not be empty or blank; "
            "usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2

    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    if output_dir.exists() and not output_dir.is_dir():
        print(
            f"FAIL: output_dir exists but is not a directory: {output_dir} "
            "(pass a directory path, not a file)",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    text = ENTRY
    # Final gate check before writing: one trimmed line within the limit.
    assert text.strip() == text
    assert 1 <= len(text) <= 200, (
        f"entry must be 1-200 characters, got {len(text)}"
    )
    payload = (text + "\n").encode("utf-8")
    # Read back what landed on disk: a short write must fail loudly here,
    # not surface later as a truncated entry at grading time.
    output_path.write_bytes(payload)
    if output_path.read_bytes() != payload:
        print(f"FAIL: read-back mismatch at {output_path}", file=sys.stderr)
        return 1
    print(f"wrote {output_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
