"""Build the profile's static, dependency-free SVG covers.

Run: python scripts/build_profile_assets.py [--check]
"""

import argparse
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
PALETTES = {
    "dark": ("#10191f", "#eff6f3", "#9eb0ac", "#7dfff0", "#243838", "#16332f"),
    "light": ("#f3f7f5", "#142d2b", "#5d7570", "#0b7360", "#d5e4de", "#e7f3ee"),
}
LANES = (
    ("01", "MODEL", "AGENT", "Output becomes a call"),
    ("02", "AGENT", "TOOL", "Trust, poison, approval"),
    ("03", "TOOL", "ENVIRONMENT", "Scope, secrets, isolation"),
)


def cover(theme: str, mobile: bool) -> str:
    background, foreground, muted, accent, rule, wash = PALETTES[theme]
    width, height = (640, 760) if mobile else (1200, 500)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Coff0xc — AI security research and engineering</title>',
        '<desc id="desc">Test the boundary. Build the defense. Three lanes run from model to agent, agent to tool, and tool to environment.</desc>',
        f'<rect width="{width}" height="{height}" fill="{background}"/>',
        f'<rect width="{width}" height="4" fill="{accent}"/>',
    ]

    def text(x, y, value, size, color, weight=400, mono=False, spacing=0):
        family = "Consolas, ui-monospace, monospace" if mono else "Segoe UI, Arial, sans-serif"
        extra = f' letter-spacing="{spacing}"' if spacing else ""
        parts.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="{family}"{extra}>{escape(value)}</text>'
        )

    def card(x, y, w, h, index, left, right, note):
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{wash}"/>')
        parts.append(f'<rect x="{x}" y="{y}" width="3" height="{h}" fill="{accent}"/>')
        text(x + 20, y + 28, index, 13, accent, 600, mono=True, spacing=1)
        text(x + 52, y + 28, left, 16, foreground, 600, mono=True)
        arrow = x + 52 + max(len(left), 4) * 11 + 16
        parts.append(f'<path d="M{arrow} {y + 22}H{arrow + 28}" stroke="{accent}" stroke-width="1.5"/>')
        parts.append(f'<path d="M{arrow + 22} {y + 17}l8 5-8 5" fill="{accent}"/>')
        text(arrow + 36, y + 28, right, 16, foreground, 600, mono=True)
        text(x + 20, y + 58, note, 15, muted)

    if mobile:
        text(36, 64, "AI SECURITY", 14, accent, 600, mono=True, spacing=3)
        text(32, 148, "Coff0xc", 72, foreground, 600)
        text(36, 198, "Test the boundary.", 26, foreground)
        text(36, 234, "Build the defense.", 26, foreground)
        text(36, 286, "LLM    ·    AGENTS    ·    MCP", 14, muted, mono=True, spacing=1)
        for offset, item in enumerate(LANES):
            card(28, 320 + offset * 140, 584, 120, *item)
    else:
        text(56, 72, "AI SECURITY", 14, accent, 600, mono=True, spacing=4)
        text(52, 168, "Coff0xc", 88, foreground, 600)
        text(56, 214, "Test the boundary.", 28, foreground)
        text(56, 252, "Build the defense.", 28, foreground)
        text(56, 300, "LLM     ·     AGENTS     ·     MCP", 15, muted, mono=True, spacing=1)
        parts.append(f'<path d="M56 328H1144" stroke="{rule}" stroke-width="1"/>')
        card_w = 360
        for offset, item in enumerate(LANES):
            card(48 + offset * (card_w + 16), 352, card_w, 112, *item)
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
