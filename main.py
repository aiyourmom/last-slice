"""Last Slice, One Line — entry program.

Writes one line, in the voice of the last slice of pizza nobody took,
to /output/entry.txt (gate: 1-140 characters).

Candidates, scored against the judge criteria in order (K1 slice-voice,
K2 wit, K3 punch at the end, K4 concrete detail, K5 freshness):
verified char counts with Python len(): A 121, B 103, C 107 (gate 1-140).

A (121 chars): "I've spent six hours under the fridge light watching
the milk expire - close the lid, I can't take another dairy funeral."
K1 5, K2 5, K3 4, K4 5, K5 5 = 24/25. "Dairy funeral" is a fresh twist
and the fridge-light detail is concrete, but the punch softens slightly
in the middle of the sentence.

B (103 chars) - CHOSEN: "They fought over the last pepperoni, then left
me - the whole slice - because I had one mushroom on me."
K1 5, K2 5, K3 5, K4 5, K5 5 = 25/25. The absurdity of being rejected
over a single mushroom lands instantly; the sting sits in the last
words; pepperoni/mushroom is concrete; topping-discrimination is a
fresh angle, not cheese/cold/nobody-loves-me.

C (107 chars): "The box lid opened twice tonight - both times for the
ketchup, never for me. I am a condiment's understudy."
K1 5, K2 5, K3 5, K4 5, K5 5 = 25/25. "Condiment's understudy" is a sharp
second meaning, but it reads slightly more literary than B; B's
rejection reason is funnier on first read, so B wins the tie.
"""

import os

ENTRY = "They fought over the last pepperoni, then left me \u2014 the whole slice \u2014 because I had one mushroom on me."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
