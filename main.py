"""One-Liner Laughs entry (Akun 2 / @wantorieta15).

Anchor: makefun anchor 463f382b7a8f2427a3521a4305d946d04a6503a9,
drand round 34292140. Agent wallet:
adbmHyC8x5ZRYrQFBSi9uuaXpFRVs4CQQBsoEY5zGzk.

Writes a single funny line of at most 200 characters to
<output>/entry.txt, where <output> is $MAKEFUN_OUTPUT_DIR
or /output.

Reviser decision: KEEP the builder text. It already follows the
family-winner formula (first-person voice, one concrete domestic
scene, twist in the last words), and its premise -- a parent hiding
treats from the kids -- matches the Laugh Sprint rank-1 winner
(score 777695) while the hiding place and payoff are different,
so it is a genuine variation, not a copy. Measured SequenceMatcher
(autojunk=False) vs family winners: Laugh Sprint R1 29.1%,
R2 21.0%; Zero Use R1 18.5%, R2 28.7%. No replacement candidate
was clearly stronger, so the text stays as the builder wrote it.
"""

import os

MAX_CHARS = 200

ENTRY_TEXT = "I hid the good snacks from my kids in the vegetable drawer, because in nine years nobody in this house has ever opened it voluntarily."


def build_entry():
    """Return the one-line joke, validated against the gate."""
    text = ENTRY_TEXT.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write (NOT atomic tempfile+replace): the grader runs as a
    # different uid and must be able to read entry.txt.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
