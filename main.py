#!/usr/bin/env python3
"""The Useless Invention Pitch Tank entry (Account A / overtheraa).

Writes one line (<=200 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt when the variable is unset
(the grader runs with a read-only CWD and no MAKEFUN_OUTPUT_DIR).

The pitch: a deadpan sales line for the ButterBlade 3000, a kitchen
gadget that spreads butter so thin it barely counts as butter.
Pure stdlib, no network, fully deterministic.
"""

import os

PITCH = (
    "The ButterBlade 3000 spreads butter so thin it legally counts "
    "as a rumor. Now with 40% less butter per slice, by design."
)


def resolve_output_dir():
    """Prefer MAKEFUN_OUTPUT_DIR; fall back to /output.

    An empty or whitespace-only variable counts as unset.
    """
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out and out.strip():
        return out.strip()
    return "/output"


def main():
    line = PITCH.strip()
    assert line, "pitch must not be blank"
    assert "\n" not in line, "pitch must be a single line"
    assert len(line) <= 200, f"pitch is {len(line)} chars, over the 200 limit"
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
