"""Build gray SVG covers for the GitHub profile.

Run: python scripts/build_profile_assets.py [--check]
"""

from __future__ import annotations

import argparse
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
SANS = "Segoe UI, Helvetica Neue, Arial, sans-serif"
PRIMARY = "Security Researcher"
SECONDARY = "Security Engineer  ·  AI Security  ·  AI-enabled Security"
DESC = (
    "Coff0xc. Security researcher. Security engineer, AI security, "
    "and AI-enabled security."
)
PALETTES = {
    "light": {
        "bg": "#ececec",
        "panel": "#dcdcdc",
        "ink": "#141414",
        "muted": "#4a4a4a",
        "rule": "#8a8a8a",
        "bar": "#5c5c5c",
        "mark": "#c8c8c8",
    },
    "dark": {
        "bg": "#101010",
        "panel": "#1c1c1c",
        "ink": "#f2f2f2",
        "muted": "#b0b0b0",
        "rule": "#6a6a6a",
        "bar": "#8a8a8a",
        "mark": "#2a2a2a",
    },
}


def _channel(value: int) -> float:
    srgb = value / 255
    if srgb <= 0.04045:
        return srgb / 12.92
    return ((srgb + 0.055) / 1.055) ** 2.4


def luminance(color: str) -> float:
    red = int(color[1:3], 16)
    green = int(color[3:5], 16)
    blue = int(color[5:7], 16)
    if not red == green == blue:
        raise SystemExit(f"{color} is not gray")
    return 0.2126 * _channel(red) + 0.7152 * _channel(green) + 0.0722 * _channel(blue)


def contrast(first: str, second: str) -> float:
    lighter = max(luminance(first), luminance(second))
    darker = min(luminance(first), luminance(second))
    return (lighter + 0.05) / (darker + 0.05)


def assert_palette(theme: str) -> None:
    palette = PALETTES[theme]
    for key in palette:
        luminance(palette[key])
    name_ratio = contrast(palette["ink"], palette["bg"])
    role_ratio = contrast(palette["muted"], palette["bg"])
    if name_ratio < 4.5:
        raise SystemExit(f"{theme} name contrast {name_ratio:.2f} < 4.5")
    if role_ratio < 4.5:
        raise SystemExit(f"{theme} role contrast {role_ratio:.2f} < 4.5")


def cover(theme: str, mobile: bool) -> str:
    assert_palette(theme)
    palette = PALETTES[theme]
    width, height = (720, 300) if mobile else (1280, 420)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Coff0xc</title>',
        f'<desc id="desc">{escape(DESC)}</desc>',
        f'<rect width="{width}" height="{height}" fill="{palette["bg"]}"/>',
    ]

    def text(
        x: int,
        y: int,
        value: str,
        size: int,
        color: str,
        weight: int = 400,
        spacing: float = 0,
    ) -> None:
        extra = f' letter-spacing="{spacing}"' if spacing else ""
        parts.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" font-family="{SANS}"{extra}>'
            f"{escape(value)}</text>"
        )

    if mobile:
        parts.append(f'<rect width="{width}" height="8" fill="{palette["bar"]}"/>')
        text(36, 108, "Coff0xc", 48, palette["ink"], weight=600)
        parts.append(
            f'<rect x="36" y="128" width="120" height="1" fill="{palette["rule"]}"/>'
        )
        text(36, 176, PRIMARY, 18, palette["ink"], spacing=0.4)
        text(36, 210, "Security Engineer", 15, palette["muted"])
        text(36, 238, "AI Security  ·  AI-enabled Security", 15, palette["muted"])
    else:
        parts.append(f'<rect width="8" height="{height}" fill="{palette["bar"]}"/>')
        parts.append(
            f'<rect x="900" y="0" width="380" height="{height}" fill="{palette["panel"]}"/>'
        )
        parts.append(f'<rect x="948" y="88" width="220" height="8" fill="{palette["mark"]}"/>')
        parts.append(f'<rect x="948" y="124" width="164" height="8" fill="{palette["mark"]}"/>')
        parts.append(f'<rect x="948" y="160" width="108" height="8" fill="{palette["mark"]}"/>')
        parts.append(f'<rect x="948" y="260" width="8" height="72" fill="{palette["mark"]}"/>')
        text(56, 168, "Coff0xc", 76, palette["ink"], weight=600)
        parts.append(
            f'<rect x="56" y="196" width="168" height="1" fill="{palette["rule"]}"/>'
        )
        text(56, 252, PRIMARY, 22, palette["ink"], spacing=0.6)
        text(56, 292, SECONDARY, 16, palette["muted"], spacing=0.2)

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if committed covers differ from the generator",
    )
    args = parser.parse_args()
    failures = []
    for theme in PALETTES:
        for mobile in (False, True):
            suffix = f"mobile-{theme}" if mobile else theme
            path = ROOT / "assets" / f"profile-{suffix}.svg"
            content = cover(theme, mobile)
            if "Coff0xc" not in content:
                raise SystemExit(f"{path.name} lost the Coff0xc handle")
            if "tspan" in content:
                raise SystemExit(f"{path.name} still uses a split zero")
            if args.check:
                if not path.exists() or path.read_text(encoding="utf-8") != content:
                    failures.append(str(path.relative_to(ROOT)))
            else:
                path.parent.mkdir(exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")
    if failures:
        raise SystemExit("Out-of-date covers: " + ", ".join(failures))
    print("Profile covers: " + ("verified" if args.check else "generated"))


if __name__ == "__main__":
    main()
