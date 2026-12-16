"""Build the profile's static, dependency-free SVG covers.

Run: python scripts/build_profile_assets.py [--check]
"""

import argparse
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
PALETTES = {
    "dark": ("#10191f", "#eff6f3", "#b5c8c4", "#79e5c0", "#314b4b"),
    "light": ("#f2f7f4", "#142d2b", "#46635f", "#0b7360", "#bbd1c9"),
}


def cover(theme: str, mobile: bool) -> str:
    background, foreground, muted, accent, rule = PALETTES[theme]
    width, height = (640, 370) if mobile else (1200, 380)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Coff0xc — AI security research and engineering</title>',
        '<desc id="desc">Test the boundary. Build the defense. A diagram connects inputs, an agent, and tools across a trust boundary.</desc>',
        f'<rect width="{width}" height="{height}" rx="4" fill="{background}"/>',
        f'<path d="M0 1H{width}" stroke="{accent}" stroke-width="2"/>',
    ]

    def text(x: int, y: int, value: str, size: int, color: str, weight: int = 400, mono: bool = False) -> None:
        family = "Consolas, monospace" if mono else "Segoe UI, Arial, sans-serif"
        parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="{family}">{escape(value)}</text>')

    if mobile:
        text(36, 54, "RESEARCH / ENGINEERING", 24, accent, mono=True)
        text(32, 164, "Coff0xc", 104, foreground, 650)
        text(36, 218, "Test the boundary.", 34, foreground)
        text(36, 260, "Build the defense.", 34, foreground)
        parts.append(f'<path d="M36 294H604" stroke="{rule}"/>')
        text(36, 338, "LLM / AGENTS / MCP", 25, muted, mono=True)
    else:
        text(48, 57, "AI SECURITY / RESEARCH & ENGINEERING", 18, accent, mono=True)
        text(42, 184, "Coff0xc", 116, foreground, 650)
        text(48, 246, "Test the boundary. Build the defense.", 31, foreground)
        text(48, 328, "LLM / AGENTS / MCP", 19, muted, mono=True)
        parts.extend([
            f'<path d="M700 48V332" stroke="{rule}"/>',
            f'<rect x="744" y="105" width="406" height="165" rx="4" fill="none" stroke="{rule}" stroke-dasharray="5 7"/>',
            f'<path d="M784 187H1110" stroke="{accent}" stroke-width="2"/>',
        ])
        text(757, 86, "TRUST BOUNDARY", 17, muted, mono=True)
        for x, label in ((790, "INPUT"), (946, "AGENT"), (1102, "TOOLS")):
            parts.append(f'<circle cx="{x}" cy="187" r="24" fill="{background}" stroke="{accent}" stroke-width="2"/>')
            parts.append(f'<circle cx="{x}" cy="187" r="5" fill="{accent}"/>')
            text(x - 26, 239, label, 17, foreground, mono=True)
        text(757, 328, "SCOPE  /  EVIDENCE  /  DEFENSE", 17, muted, mono=True)
    parts.append('</svg>')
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
