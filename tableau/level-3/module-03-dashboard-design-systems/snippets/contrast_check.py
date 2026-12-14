"""WCAG 2.1 contrast ratios for the Meridian palette family against white (and black).

Formula (WCAG 2.1, Understanding Success Criterion 1.4.3):
  relative luminance L = 0.2126 R + 0.7152 G + 0.0722 B, where each sRGB channel c in 0..1 is
  linearised as c/12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
  contrast ratio = (L1 + 0.05) / (L2 + 0.05) with L1 the lighter colour.
Thresholds: 4.5:1 normal text, 3:1 large text (>= 18 pt or 14 pt bold) and non-text marks, 7:1 AAA.

Run from anywhere:  python3 contrast_check.py
"""

PALETTES = {
    "Meridian (categorical)": [
        ("forest", "#2C5F2D"), ("moss", "#97BC62"), ("slate", "#50808E"), ("amber", "#E8893E"),
        ("sand", "#D9C7A3"), ("berry", "#6D2E46"), ("teal", "#028090"), ("charcoal", "#36454F"),
    ],
    "Meridian Green (sequential)": [
        (f"step {i+1}", c) for i, c in enumerate(
            ["#EDF4E8", "#CDDBC9", "#ADC2AA", "#8CAA8A", "#6C916B", "#4C784C", "#1B3D1C"])
    ],
    "Meridian Amber-Slate (diverging)": [
        (f"step {i+1}", c) for i, c in enumerate(
            ["#B85C1C", "#E8893E", "#EEBD95", "#F4F1EC", "#A2B8BD", "#50808E", "#2F4F5A"])
    ],
    "Text tokens": [("body text", "#36454F"), ("caption grey", "#5F6B6E")],
}


def luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    channels = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def verdict(ratio: float) -> str:
    if ratio >= 7:
        return "AAA text"
    if ratio >= 4.5:
        return "AA text"
    if ratio >= 3:
        return "large text / marks only"
    return "FAILS (marks need 3:1)"


if __name__ == "__main__":
    for name, colors in PALETTES.items():
        print(f"\n{name}")
        print(f"{'colour':<10} {'hex':<8} {'vs white':>9} {'vs black':>9}  verdict on white")
        for label, hex_color in colors:
            cw, cb = contrast(hex_color, "#FFFFFF"), contrast(hex_color, "#000000")
            print(f"{label:<10} {hex_color:<8} {cw:>8.2f}:1 {cb:>8.2f}:1  {verdict(cw)}")
