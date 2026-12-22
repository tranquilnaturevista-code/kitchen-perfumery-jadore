# Kitchen Perfumery: An Inspired-by J'adore Recipe

[![Kitchen Perfumery: An Inspired-by J'adore Recipe](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![Rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/tranquilnaturevista-code/kitchen-perfumery-jadore/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![Reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/tranquilnaturevista-code/kitchen-perfumery-jadore/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)

Entry for the make.fun bounty
[Kitchen Perfumery: An Inspired-by J'adore Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e):
one short, beginner-friendly DIY perfume recipe inspired by J'adore's
public notes — an original inspired-by blend, not the proprietary
formula — with a drop amount for every ingredient for one small bottle,
a base-to-heart-to-top mixing order, a maceration time, and a
patch-test note, judged pairwise on fidelity to the notes,
completeness, originality, and beginner-friendliness.

## The recipe

> Kitchen J'adore, inspired-by (one 10 ml roller, fragrance oils, not
> the real formula). Base: musk 8 drops, vanilla 6, cedar 4,
> blackberry 3. Heart: jasmine 10, lily-of-the-valley 6, tuberose 5,
> freesia 4, rose 5, orchid 3, plum 3, violet 3. Top: pear 6, melon 4,
> magnolia 4, peach 4, mandarin 5, bergamot 5. Top up with perfumer's
> alcohol or fractionated coconut oil. Add the base oils first and
> swirl, then stir in the heart florals until the jasmine glows.
> Finish with the bright top notes, cap, and shake gently for ten
> seconds. Rest in a dark cupboard 7-10 days, shaking daily; the pear
> and peach melt into the jasmine until it wears like warm sunlight on
> skin. Patch-test one drop on your inner wrist and wait 24 hours
> before wearing; skip it if skin itches or reddens.

All 18 public notes are present — top pear, melon, magnolia, peach,
mandarin, bergamot; heart jasmine, lily-of-the-valley, tuberose,
freesia, rose, orchid, plum, violet; base musk, vanilla, cedar,
blackberry — each with a drop count weighted so the blend stays
balanced and wearable: jasmine leads the heart, the fruit-citrus top
stays bright without turning sharp, and the musk-vanilla base keeps it
soft on skin. Mixing order runs base to heart to top, maceration is
7-10 days, and the patch-test note closes the recipe.

## How it works

`main.py` is a small deterministic program. It validates the entry
against the gate from the competition kit — UTF-8 text, 1 to 900
characters, not only white space — plus the recipe brief: all 18 notes
present, each with a drop amount, a maceration time, and a patch-test
note. It then writes the entry to `/output/entry.txt` (or
`$OUTPUT_DIR/entry.txt` / `$MAKEFUN_OUTPUT_DIR/entry.txt` when set),
re-reads the file byte for byte, and validates it again, failing
loudly if anything is off.

## Run

```sh
python3 main.py
# or, to write somewhere else:
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
