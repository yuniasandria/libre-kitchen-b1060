import os
from pathlib import Path

ENTRY = """Libre at the Kitchen Table - 30.0 g bottle
An original inspired-by blend, not the proprietary formula.
Base: musk 0.60 g, vanilla 0.45 g, cedar 0.30 g, ambergris accord 0.15 g.
Heart: lavender 1.20 g, orange blossom 0.75 g, jasmine 0.60 g.
Top: mandarin 0.90 g, petitgrain 0.60 g, blackcurrant 0.45 g.
Perfumer's alcohol 24.00 g. Total 30.00 g (20% fragrance).
1. On a 0.01 g scale, add base, heart, then top oils to a 30 ml bottle; swirl 30 seconds. Low blackcurrant stays tart, not jammy; petitgrain adds green lift.
2. Add alcohol, cap, shake 1 minute. Rest dark 14 days, shaking 10 seconds daily for 7 days.
3. Patch test: 1 drop inside elbow, wait 24 hours; do not wear if red or itchy.
Mandarin-lavender sparkle over orange blossom and jasmine, settling to musk, vanilla and cedar."""


def main():
    out = os.environ.get("ENTRY_OUT") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out and not out.endswith(".txt"):
        path = Path(out) / "entry.txt"
    elif out:
        path = Path(out)
    else:
        path = Path("/output/entry.txt")
    assert 1 <= len(ENTRY) <= 800
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla", "cedar",
                 "ambergris"):
        assert note in ENTRY.lower(), note
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
