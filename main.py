"""Lavender Freedom: an original Libre-inspired kitchen perfume recipe."""

import os

RECIPE = """LAVENDER FREEDOM — original Libre-inspired perfume, 30 g bottle
Weigh (0.1 g scale) into a clean glass jar:
Top: lavender oil 0.9 g, mandarin oil 0.7 g, blackcurrant bud absolute 0.2 g, petitgrain oil 0.4 g.
Heart: lavender absolute 0.6 g, orange blossom absolute 0.8 g, jasmine absolute 0.5 g.
Base: white musk oil 0.5 g, vanilla absolute 0.4 g, cedarwood oil 0.3 g, ambergris accord (ambroxan) 0.2 g.
Add perfumer's alcohol 24.5 g. Total 30.0 g.
Mix: base first, then heart, then top; swirl 1 minute, add alcohol, swirl again. Seal dark and cool 14 days, shaking gently daily; rest 2 days, coffee-filter into a spray bottle.
Patch test: dab inside your elbow, wait 24 hours; do not use if skin reddens or itches. Keep from flame and eyes."""


def main() -> None:
    print(RECIPE)
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(RECIPE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
