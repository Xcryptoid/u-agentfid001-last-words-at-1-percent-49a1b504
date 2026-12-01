"""Entrypoint: write the phone's last words at 1% battery to /output/entry.txt.

Stdlib only. The line is a fixed text composed for this competition; the
program enforces the 1-200 character gate before writing.
"""

import os

# The joke's angle, in one breath: the phone confesses it was never dying.
# A battery stuck on 1% for forty minutes is the most recognisable
# dying-battery behaviour there is, so the twist lands on a true detail,
# and the punchline is the phone enjoying the owner's sprint for the
# charger — no begging for the charger, no promise to be good next time.
# The em dash is the turn: setup, then confession.
LINE = (
    "I've been on 1% for forty minutes — I was never dying, "
    "I just liked watching you sprint for the charger."
)


def main():
    text = LINE
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry is {len(text)} characters; gate is 1-200")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
