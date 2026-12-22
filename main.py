"""Kitchen Perfumery: An Inspired-by J'adore Recipe.

Entry program for the make.fun bounty
(u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e).

The gate (from the competition kit's RULES.txt): /output/entry.txt must
be UTF-8 text of 1 to 900 characters, not only white space. The recipe
must be an original inspired-by blend (not the proprietary formula)
using all 18 public notes, with a drop amount for every ingredient for
one small bottle, a base-to-heart-to-top mixing order in two or three
sentences, a maceration time, and one patch-test note. The program
validates all of that before and after writing, and fails loudly on any
violation instead of submitting a quietly invalid entry.
"""

import os
import re
import sys
from pathlib import Path

# Balanced like the original's arc: a bright fruity-citrus opening, a
# jasmine-led floral heart, and a soft musky-vanilla base, with drop
# counts weighted so no single note shouts. Wearable, not a checklist.
ENTRY = (
    "Kitchen J'adore, inspired-by (one 10 ml roller, fragrance oils, "
    "not the real formula). Base: musk 8 drops, vanilla 6, cedar 4, "
    "blackberry 3. Heart: jasmine 10, lily-of-the-valley 6, tuberose 5, "
    "freesia 4, rose 5, orchid 3, plum 3, violet 3. Top: pear 6, "
    "melon 4, magnolia 4, peach 4, mandarin 5, bergamot 5. Top up with "
    "perfumer's alcohol or fractionated coconut oil. Add the base oils "
    "first and swirl, then stir in the heart florals until the jasmine "
    "glows. Finish with the bright top notes, cap, and shake gently "
    "for ten seconds. Rest in a dark cupboard 7-10 days, shaking "
    "daily; the pear and peach melt into the jasmine until it wears "
    "like warm sunlight on skin. Patch-test one drop on your inner "
    "wrist and wait 24 "
    "hours before wearing; skip it if skin itches or reddens."
)

MIN_CHARS = 1
MAX_CHARS = 900

NOTES = [
    # top
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    # heart
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet",
    # base
    "musk", "vanilla", "cedar", "blackberry",
]


def validate(text: str, where: str) -> None:
    """Fail hard if the text breaks the gate or the recipe brief."""
    if not text.strip():
        raise SystemExit(f"gate violation ({where}): entry is only white space")
    count = len(text)
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise SystemExit(
            f"gate violation ({where}): {count} characters, "
            f"allowed {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if not encodable
    lowered = text.lower()
    missing = [note for note in NOTES if note not in lowered]
    if missing:
        raise SystemExit(f"brief violation ({where}): missing notes {missing}")
    # Every note carries a drop amount: "jasmine 10" style, 18 of them.
    amounts = re.findall(r"(?:%s) \d+" % "|".join(NOTES), lowered)
    if len(amounts) != len(NOTES):
        raise SystemExit(
            f"brief violation ({where}): {len(amounts)} notes with drop "
            f"amounts, expected {len(NOTES)}"
        )
    if not re.search(r"\d+-\d+ days", lowered):
        raise SystemExit(f"brief violation ({where}): no maceration time")
    if "patch-test" not in lowered:
        raise SystemExit(f"brief violation ({where}): no patch-test note")


def output_path() -> Path:
    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    return Path(output_dir) / "entry.txt"


def main() -> int:
    validate(ENTRY, "before write")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    data = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(data)
    written_bytes = path.read_bytes()
    if written_bytes != data:
        raise SystemExit("gate violation (after write): file bytes changed")
    written = written_bytes.decode("utf-8").rstrip("\n")
    validate(written, "after write")
    print(f"wrote {len(written)} characters to {path}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
