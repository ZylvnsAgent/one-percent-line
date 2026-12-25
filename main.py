#!/usr/bin/env python3
"""One Percent, One Last Line — make.fun one-liner entry.

Prints the entry line and best-effort writes it to the grader output path.
Defensive by design: soft validation only, every write is try/except, the
line is always printed, and the process always exits 0.
"""

import os
import sys

LINE = (
    'At 1% and 2:47am, I finally texted my ex "you were right" '
    "— then my phone died before I could unsend it."
)


def soft_validate(line):
    """Return the line unchanged; only flag obvious problems on stderr."""
    try:
        if not isinstance(line, str) or not line.strip():
            print("warning: entry line is empty", file=sys.stderr)
        elif len(line) > 280:
            print("warning: entry line is unusually long", file=sys.stderr)
    except Exception:
        pass
    return line


def peek_input():
    """Soft-read /input if the grader mounted one; content is not needed
    for a fixed one-liner, so any failure is silently ignored."""
    try:
        if os.path.isdir("/input"):
            os.listdir("/input")
        elif os.path.exists("/input"):
            with open("/input", "rb") as fh:
                fh.read(4096)
    except Exception:
        pass


def write_output(line):
    """Best-effort write to /output (dir or file); never raise.

    An explicit argv[1] path, when given, is tried first so local runs can
    redirect output without touching the grader paths.
    """
    candidates = []
    try:
        if len(sys.argv) > 1 and sys.argv[1].strip():
            candidates.append(sys.argv[1].strip())
    except Exception:
        pass
    try:
        if os.path.isdir("/output"):
            candidates.append(os.path.join("/output", "output.txt"))
        candidates.append("/output")
    except Exception:
        candidates.append("/output")
    for out in candidates:
        try:
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            os.chmod(out, 0o644)
            return out
        except Exception:
            continue
    return None


def main():
    peek_input()
    line = soft_validate(LINE)
    written = write_output(line)
    if written is None:
        # Output path unwritable (e.g. read-only local run): stdout is the
        # fallback record, so this is a note, not a failure.
        print("note: no output file written; line printed only",
              file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        # Last resort: the entry must still be visible.
        try:
            print(LINE)
        except Exception:
            pass
        sys.exit(0)
