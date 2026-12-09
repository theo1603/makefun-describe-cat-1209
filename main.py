"""Describe your cat in one line (gate: max 200 chars).

One line, one cat, unmistakable: an exact detail of looks, habit,
or history that no other cat could wear, real observed behaviour
instead of stock cat cliches, and humour that comes from living
with this particular animal.

Candidates considered:

1. "My cat is a cute orange tabby who loves sleeping, playing
   with toys, and knocking things off tables." Pure stock: every
   clause fits ten thousand cats, and "knocking things off
   tables" is the first cliche anyone reaches for.

2. "She is a tiny tyrant who rules the house and allows me to
   live in it." The oldest cat joke on the internet. No looks,
   no behaviour, no crime -- a caption, not a cat.

3. "Miso, a one-eyed ginger with a torn left ear, sleeps in the
   rice cooker and once stole a whole fried fish off the stove."
   Genuinely specific and the fish theft is a real crime, but it
   stacks three facts like a police report and the rice cooker
   reads invented-for-effect rather than observed.

V1 was candidate 1. Why it was revised: it could describe any
cat alive, which is exactly what loses -- no exact detail, and
the table-knocking cliche does the opposite of making one cat
unmistakable.

Final line: Pepper is pinned by one visual detail no other cat
wears (black except a single white toe), one observed habit
that is pure cat logic (she empties the laundry basket herself,
then sleeps in it), and one ongoing crime with intent (dragging
socks to her water bowl to drown them). Looks, behaviour, and
crimes in a single flowing line, and the humour comes from the
truth of it rather than a stock joke.
"""

import os

LINE = (
    "Pepper: black except one white toe, sleeps only in the laundry "
    "basket she emptied herself, and drags my socks to her water "
    "bowl like she's drowning them on purpose."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
