"""One-Liner Laughs entry (Akun 2 / @wantorieta15).

Writes a single funny line of at most 200 characters to
<output>/entry.txt, where <output> is $MAKEFUN_OUTPUT_DIR or /output.

The joke follows the formula of the family winners (Laugh Sprint /
Zero Use): first-person voice, one concrete domestic scene, and the
twist landing in the last words. The image is original: the good
snacks hidden where nobody in the house ever looks.
"""

import os

ENTRY_TEXT = (
    "I hid the good snacks from my kids in the vegetable drawer, "
    "because in nine years nobody in this house has ever opened it voluntarily."
)


def build_entry():
    """Return the one-line joke, validated against the gate."""
    text = ENTRY_TEXT.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > 200:
        raise ValueError("entry is %d characters, over the 200 limit" % len(text))
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = build_entry()
    # Direct write (NOT atomic tempfile+replace): the grader runs as a
    # different uid and must be able to read entry.txt.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
