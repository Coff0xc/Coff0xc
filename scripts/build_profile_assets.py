"""Build the profile's static, dependency-free SVG covers.

Run: python scripts/build_profile_assets.py [--check]
"""

import argparse
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
PALETTES = {
    "dark": ("#10191f", "#f4f7f6", "#8aa29c", "#7dfff0", "#243838"),
    "light": ("#f4f7f5", "#142d2b", "#5d7570", "#0b7360", "#d5e4de"),
}


def cover(theme: str, mobile: bool) -> str:
    background, foreground, muted, accent, rule = PALETTES[theme]
    width, height = (640, 420) if mobile else (1200, 360)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        "<title id=\"title\">Coff0xc — security researcher</title>",
        "<desc id=\"desc\">Security researcher, threat hunter, security engineer, and AI security engineer. Test the boundary. Build the defense.</desc>",
        f'<rect width="{width}" height="{height}" fill="{background}"/>',
        f'<rect width="{width}" height="3" fill="{accent}"/>',
    ]

    def text(x, y, value, size, color, weight=400, spacing=0):
        extra = f' letter-spacing="{spacing}"' if spacing else ""
        parts.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="Segoe UI, Arial, sans-serif"{extra}>{escape(value)}</text>'
        )

    if mobile:
        text(36, 78, "SECURITY RESEARCH", 13, accent, 600, 2.4)
        text(32, 168, "Coff0xc", 72, foreground, 600)
        text(36, 214, "Test the boundary.", 26, foreground)
        text(36, 250, "Build the defense.", 26, foreground)
        parts.append(f'<path d="M36 286H220" stroke="{rule}" stroke-width="1"/>')
        text(36, 328, "Researcher  ·  Hunter", 16, muted)
        text(36, 356, "Security engineer", 16, muted)
        text(36, 384, "AI security engineer", 16, muted)
    else:
        text(64, 78, "SECURITY RESEARCH", 14, accent, 600, 3.2)
        text(60, 176, "Coff0xc", 92, foreground, 600)
        text(64, 226, "Test the boundary. Build the defense.", 28, foreground)
        parts.append(f'<path d="M64 268H280" stroke="{rule}" stroke-width="1"/>')
        text(64, 312, "Security researcher   ·   Threat hunter   ·   Security engineer   ·   AI security engineer", 18, muted)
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
