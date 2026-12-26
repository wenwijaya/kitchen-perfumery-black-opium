"""Kitchen Perfumery: an inspired-by Black Opium recipe (30 g batch).

Writes one recipe text (<=1000 chars, asserted) to entry.txt under
$MAKEFUN_OUTPUT_DIR (fallback ./output), exiting 0 even on OSError.
Original home formula built only from the publicly known note list:
black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli and cedar. No proprietary formula is reproduced.
"""
import os

TITLE = "Midnight Counter: Bitter Coffee, Dark Vanilla (30 g parfum)"

# grams per ingredient (30.00 g total). Coffee outweighs vanilla 3:2
# (1.80 g vs 1.20 g) so the blend stays bitter and dark; vanilla only
# rounds it, never sweetens it into a cafe.
INGREDIENTS = [
    ("perfumer's alcohol (190-proof)", 24.60),
    ("coffee absolute/dark coffee oil", 1.80),
    ("vanilla absolute/oil", 1.20),
    ("jasmine absolute/oil", 0.60),
    ("orange blossom oil", 0.45),
    ("pear accord oil", 0.45),
    ("pink pepper essential oil", 0.15),
    ("patchouli essential oil", 0.45),
    ("cedarwood essential oil", 0.30),
]

STEPS = [
    "Weigh base first (patchouli, cedar, vanilla), then coffee,",
    "jasmine, orange blossom; pear/pepper last.",
    "Stir 2 min, add alcohol, cap, shake 30 s.",
    "Macerate 14 days dark/cool, shaking daily week 1;",
    "rest 3 days, chill 1 h, coffee-filter if cloudy,",
    "bottle in dark glass. Best after 3-4 weeks curing.",
]

SAFETY = (
    "Patch test: 1 drop inside elbow, wait 24 h; stop if it itches. "
    "Flammable; keep from flame/eyes, never ingest, "
    "not on broken skin or for children."
)

BALANCE = (
    "Balance: coffee leads vanilla 3:2, bitterness front, while "
    "patchouli and cedar deepen the warm dry-down; pear, pepper "
    "and white flowers only sparkle above."
)


def build_recipe():
    total = sum(g for _, g in INGREDIENTS)
    lines = [TITLE, f"Total {total:.2f} g; 0.01 g scale:"]
    for name, grams in INGREDIENTS:
        lines.append(f"- {name}: {grams:.2f} g")
    lines.append("Mix: " + " ".join(STEPS))
    lines.append(BALANCE)
    lines.append(SAFETY)
    text = "\n".join(lines)
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main():
    text = build_recipe()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        print(text)


if __name__ == "__main__":
    main()
