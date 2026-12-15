import os

# Original inspired-by recipe from La Vie Est Belle's public notes only.
# Every amount is at least 0.6g, so a common 0.1g kitchen scale can weigh it.
ENTRY = """The 0.1g-Scale Belle: 50.0g spray inspired by La Vie Est Belle (public notes only, original blend).
Use cosmetic fragrance oils (FO), patchouli essential oil, 0.1g scale, glass beaker.
Top: pear FO 1.2g, blackcurrant FO 0.8g.
Heart: iris/orris FO 1.4g, jasmine FO 1.0g, orange-blossom FO 0.8g.
Base: praline FO 2.0g, vanilla FO 1.4g, tonka FO 0.8g, patchouli oil 0.6g.
Fragrance 10.0g + perfumer's alcohol 40.0g = 50.0g (20% fragrance); praline-vanilla leads, iris powders the florals.
"""

ENTRY += """Mix: tare beaker; weigh base, heart, top; stir 1 minute. Add alcohol slowly, stir, funnel into a 60ml spray bottle, shake 20 seconds. Macerate 14 days dark/cool, shaking daily in week one, then rest 2 days.
Safety: patch-test one spray inside your elbow for 24 hours; do not use if redness or itching appears."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
