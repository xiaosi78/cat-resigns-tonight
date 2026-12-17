"""Biscuit Replaces Me, Untrained, Unvaccinated.

Prints one formal resignation line from a house cat to its human.
Biscuit, the untrained replacement, is the final demotion.
Standard library only. Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it back after a readback check.
"""

import os
import stat

LINE = (
    "Resignation effective immediately: 512 doors closed in my face, "
    "dinner 40 minutes late nightly. I have joined the ferals; "
    "Biscuit replaces me, untrained, unvaccinated."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "Entry must be a single line."
    words = LINE.split()
    assert len(words) <= 24, f"Entry has {len(words)} words; limit is 24."

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(entry_path, 0o644)

    with open(entry_path, encoding="utf-8") as f:
        readback = f.read().strip()
    assert readback == LINE, "Readback does not match the entry line."
    assert stat.S_IMODE(os.stat(entry_path).st_mode) == 0o644

    print(readback)


if __name__ == "__main__":
    main()
