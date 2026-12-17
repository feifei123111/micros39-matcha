"""Iced matcha latte recipe in grams, gate cap 500 characters.

Drafts considered:
1. Cafe-style card with ratios only. Clean, but no whisking technique,
   and technique is where home matcha usually fails.
2. Sweetness-first version, 15 g honey. Tastes like dessert; buries
   the ceremonial matcha the brief wants to showcase.
3. Layered-glass version: milk and ice first, matcha floated on top.
   Pretty, precise, and the pour order doubles as the pro trick.
4. Oat-milk variant. Fine drink, but whole milk carries matcha better
   and the brief never asked for a substitution debate.
5. Cold-whisked matcha in milk, no water. Trendy, clumps easily.
6. Double-strength shot over less milk. Bitter for most palates.

Winner: draft 3, tuned to 4 g matcha / 60 g water / 150 g milk /
8 g honey, with water temperature called out so the powder never
scalds. Every quantity is in grams, as the title demands.
"""

import os

CARD = """\
ICED MATCHA LATTE (grams, one glass)
- Ceremonial matcha: 4 g, sifted
- Water: 60 g at 75 C, never boiling
- Whole milk: 150 g, fridge-cold
- Honey or syrup: 8 g; ice: 120 g

1. Whisk matcha + water in a W motion, 20 sec, until
   glossy, fine-foamed, zero clumps.
2. Stir honey into milk; pour over ice.
3. Float matcha over a spoon's back to layer green on
   white. Stir once, drink.

Trick: 75 C keeps matcha sweet and vivid; boiling
scalds it bitter. Cold milk holds the layers.
"""


def _gate(text: str) -> None:
    body = text.strip()
    assert 1 <= len(body) <= 500, f"card is {len(body)} chars"
    for token in ("4 g", "60 g", "150 g", "8 g", "75 C"):
        assert token in body, f"missing {token}"


def main() -> None:
    _gate(CARD)
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
