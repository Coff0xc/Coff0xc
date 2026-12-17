"""Build the profile's static, dependency-free SVG covers.

Run: python scripts/build_profile_assets.py [--check]
"""

from __future__ import annotations

import argparse
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
ROLES = (
    "Security researcher",
    "Threat hunter",
    "Security engineer",
    "AI security engineer",
)
SERIF = "Georgia, 'Palatino Linotype', Palatino, 'Times New Roman', Times, serif"
SANS = "Segoe UI, Helvetica Neue, Arial, sans-serif"
MONO = "ui-monospace, 'Cascadia Mono', Consolas, 'Courier New', monospace"
PALETTES = {
    "light": {
        "bg": "#f6f1e8",
        "ink": "#1a1612",
        "muted": "#5a5248",
        "accent": "#8c3b24",
    },
    "dark": {
        "bg": "#14110e",
        "ink": "#efe7db",
        "muted": "#c4b8a8",
        "accent": "#d4a574",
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
    return 0.2126 * _channel(red) + 0.7152 * _channel(green) + 0.0722 * _channel(blue)


def contrast(first: str, second: str) -> float:
    lighter = max(luminance(first), luminance(second))
    darker = min(luminance(first), luminance(second))
    return (lighter + 0.05) / (darker + 0.05)


def assert_palette(theme: str) -> None:
    palette = PALETTES[theme]
    name_ratio = contrast(palette["ink"], palette["bg"])
    role_ratio = contrast(palette["muted"], palette["bg"])
    if name_ratio < 4.5:
        raise SystemExit(f"{theme} name contrast {name_ratio:.2f} < 4.5")
    if role_ratio < 4.5:
        raise SystemExit(f"{theme} role contrast {role_ratio:.2f} < 4.5")


def handle(x: int, y: int, size: int, color: str) -> str:
    zero = max(size - 4, 12)
    return (
        f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="400" '
        f'font-family="{SERIF}">Coff'
        f'<tspan font-family="{MONO}" font-size="{zero}">0</tspan>xc</text>'
    )


def cover(theme: str, mobile: bool) -> str:
    assert_palette(theme)
    palette = PALETTES[theme]
    background = palette["bg"]
    ink = palette["ink"]
    muted = palette["muted"]
    accent = palette["accent"]
    # Sized to GitHub's README column so type does not shrink below 13px.
    width, height = (360, 200) if mobile else (880, 156)
    title = "Coff0xc"
    desc = "Security researcher, threat hunter, security engineer, and AI security engineer."
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="desc">{escape(desc)}</desc>',
        f'<rect width="{width}" height="{height}" fill="{background}"/>',
    ]

    def line(x: int, y: int, value: str, size: int, color: str, anchor: str = "start", spacing: float = 0) -> None:
        extra = f' letter-spacing="{spacing}"' if spacing else ""
        anchor_attr = f' text-anchor="{anchor}"' if anchor != "start" else ""
        parts.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="400" '
            f'font-family="{SANS}"{anchor_attr}{extra}>{escape(value)}</text>'
        )

    if mobile:
        parts.append(f'<rect x="20" y="36" width="2" height="60" fill="{accent}"/>')
        parts.append(handle(36, 84, 36, ink))
        line(36, 132, f"{ROLES[0]}  ·  {ROLES[1]}", 13, muted, spacing=0.2)
        line(36, 160, f"{ROLES[2]}  ·  {ROLES[3]}", 13, muted, spacing=0.2)
    else:
        parts.append(f'<rect x="28" y="36" width="2" height="84" fill="{accent}"/>')
        parts.append(handle(48, 98, 46, ink))
        start_y = 52
        for index, role in enumerate(ROLES):
            line(852, start_y + index * 22, role, 16, muted, anchor="end", spacing=0.4)
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if committed covers differ from the generator")
    args = parser.parse_args()
    failures = []
    for theme in PALETTES:
        for mobile in (False, True):
            suffix = f"mobile-{theme}" if mobile else theme
            path = ROOT / "assets" / f"profile-{suffix}.svg"
            content = cover(theme, mobile)
            if "Coff" not in content or ">0</tspan>xc" not in content:
                raise SystemExit(f"{path.name} lost the Coff0xc handle")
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
