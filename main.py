import os

TEXT = """Kitchen Libre (inspired-by, original blend) — one 30g bottle
You need a 0.1g kitchen scale and a clean 30ml glass spray bottle.
Perfumer's alcohol: 25.4g
Top: lavender 0.6g, mandarin 0.5g, blackcurrant 0.2g, petitgrain 0.3g
Heart: lavender 0.5g, orange blossom 0.7g, jasmine 0.5g
Base: musk 0.6g, vanilla 0.4g, cedar 0.2g, ambroxan (ambergris accord) 0.1g
Mix: weigh the base, heart, then top fragrance oils into the bottle, add the alcohol, cap and shake 30 seconds.
Macerate: rest in a dark cupboard 14 days, shaking once a day; it smells sharp at first and softens as it rests.
Patch test: dab a little inside your elbow, wait 24 hours, and do not wear it if it itches or reddens."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
