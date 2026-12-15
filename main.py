"""Print the Kitchen Perfumery entry and save it where the grader looks.

The recipe itself is fixed text; this program only delivers it. It writes
to /output/entry.txt when that directory is present (the grading setup),
and otherwise drops entry.txt in the current working directory, so a local
run behaves the same way. It never writes next to this file, because the
program directory may be read-only.
"""

from pathlib import Path

ENTRY = "Original DIY perfume inspired by La Vie Est Belle, not the brand formula: 140g at 15% = 21g oils, 119g perfumer's alcohol. Whole grams, minimum 2g, easy on a 1g kitchen scale. Tare bottle; add base, heart, top, pausing at subtotals. Base: patchouli 2g (2), tonka bean 2g (4), vanilla 2g (6), praline 3g (9); pause, subtotal 9g. Heart: orange blossom 2g (11), jasmine 2g (13), iris 4g (17); pause, subtotal 8g, iris leading. Top: pear 2g (19), blackcurrant 2g (21); pause, subtotal 4g. Bright fruit opens, powdery iris at the center, warm sweetness lingers below. Add alcohol slowly to 140g, cap, roll gently, don't shake hard. Label the date; macerate exactly 3 weeks in the dark; roll twice weekly; rest 2 days, then spray. Last, dab your inner wrist, wait 24 hours, wear only if skin stays calm."


def output_path():
    # Only trust /output when it really is a directory; a stray file with
    # that name would make the write fail, so fall back to the cwd instead.
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    return Path.cwd() / "entry.txt"


def main():
    print(ENTRY)
    output_path().write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
