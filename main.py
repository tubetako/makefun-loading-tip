"""A loading-screen tip for adult life: the laundry chair always wins.

Writes the entry text to /output/entry.txt for the make.fun grader.
Gate limit: 160 characters.
"""

import os

LINE = "Tip: if you put the clean laundry on the chair, it respawns as dirty in three days — that's not a bug, that's the chair's job."
MAX_CHARS = 160


def main():
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
