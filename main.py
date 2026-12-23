#!/usr/bin/env python3
"""Kitchen Perfumery: an original Santal 33-inspired home formula.

Writes the judged text to /output/entry.txt (falling back to ./output/
for local runs). The concentrate below totals exactly 10.00 g; the
finished eau de parfum is an 18% dilution of that concentrate.
"""
from pathlib import Path

# (section, [(ingredient, grams), ...]) -- weighed, never counted in drops.
FORMULA = [
    ("Top", [
        ("cardamom EO", 0.50),
        ("bergamot FCF EO", 0.40),
        ("violet leaf abs. 10%", 0.30),
    ]),
    ("Heart", [
        ("Iso E Super", 1.60),
        ("methyl ionone", 0.70),
        ("black tea abs. 10%", 0.30),
        ("orris butter", 0.20),
    ]),
    ("Base", [
        ("Australian sandalwood EO", 2.20),
        ("Virginia cedarwood EO", 1.00),
        ("ambroxan", 0.80),
        ("Javanol", 0.60),
        ("cashmeran", 0.50),
        ("Galaxolide", 0.30),
        ("tonka abs. 10%", 0.30),
        ("birch tar 1% (leather)", 0.30),
    ]),
]


def section_line(name, items):
    parts = ", ".join(f"{ing} {grams:.2f}" for ing, grams in items)
    subtotal = sum(grams for _, grams in items)
    return f"{name} ({subtotal:.2f} g): {parts}."


def build_text():
    total = sum(g for _, items in FORMULA for _, g in items)
    lines = [
        "Dry Sandalwood (Santal 33-inspired, original)",
        f"Concentrate {total:.2f} g, grams (abs. in ethanol):",
    ]
    lines += [section_line(name, items) for name, items in FORMULA]
    lines.append(
        "Balance: green cardamom/violet over dry sandalwood-cedar; "
        "powdery iris heart; ambroxan/musk warmth, leather whisper."
    )
    lines.append(
        "Dilution 18% EDP: 1.80 g concentrate + 8.20 g perfumer's alcohol "
        "= 10.00 g. Weigh base, heart, top into amber glass (0.01 g scale)."
    )
    lines.append(
        "Maceration: seal/label, rest 4-6 weeks cool/dark; shake daily "
        "week 1, then weekly. Chill/filter if cloudy; rest 48 h."
    )
    lines.append(
        "Safety: patch-test inner elbow 24-48 h; stop if red/itchy. Avoid "
        "broken skin/eyes/children; check SDS/IFRA. Flammable."
    )
    return "\n".join(lines), total


def main():
    text, total = build_text()
    assert abs(total - 10.00) < 1e-9, f"concentrate must total 10.00 g, got {total}"
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    for required in ("Top", "Heart", "Base", "18%", "Maceration", "patch-test"):
        assert required in text, f"missing {required} section"
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    print(f"wrote {out}: {len(text)} chars, concentrate {total:.2f} g")


if __name__ == "__main__":
    main()
