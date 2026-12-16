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
    width, height = (640, 640) if mobile else (1200, 460)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Coff0xc — AI security research and engineering</title>',
        '<desc id="desc">Test the boundary. Build the defense. Three lanes run from model to agent, agent to tool, and tool to environment.</desc>',
        f'<rect width="{width}" height="{height}" fill="{background}"/>',
        f'<path d="M0 0H{width}" stroke="{accent}" stroke-width="3"/>',
    ]

    def text(x, y, value, size, color, weight=400, mono=False, spacing=0, anchor="start"):
        family = "Consolas, ui-monospace, monospace" if mono else "Segoe UI, Arial, sans-serif"
        extra = f' letter-spacing="{spacing}"' if spacing else ""
        anchor_attr = f' text-anchor="{anchor}"' if anchor != "start" else ""
        parts.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="{family}"{extra}{anchor_attr}>{escape(value)}</text>'
        )

    def lane(y, index, left, right, note, compact):
        parts.append(f'<rect x="{48 if compact else 668}" y="{y}" width="{544 if compact else 484}" height="78" rx="4" fill="{wash}"/>')
        origin = 72 if compact else 692
        text(origin, y + 32, index, 13, accent, 600, mono=True, spacing=1)
        text(origin + 42, y + 33, left, 18, foreground, 600, mono=True)
        arrow_x = origin + (118 if compact else 150)
        parts.append(f'<path d="M{arrow_x} {y + 27}H{arrow_x + (36 if compact else 48)}" stroke="{accent}" stroke-width="1.5"/>')
        parts.append(f'<path d="M{arrow_x + (30 if compact else 42)} {y + 22}l8 5-8 5" fill="{accent}"/>')
        text(arrow_x + (52 if compact else 64), y + 33, right, 18, foreground, 600, mono=True)
        text(origin, y + 58, note, 14, muted)

    if mobile:
        text(40, 56, "AI SECURITY", 14, accent, 600, mono=True, spacing=2)
        text(36, 148, "Coff0xc", 76, foreground, 600)
        text(40, 202, "Test the boundary.", 28, foreground)
        text(40, 240, "Build the defense.", 28, foreground)
        text(40, 292, "LLM   ·   AGENTS   ·   MCP", 14, muted, mono=True, spacing=1)
        for offset, item in enumerate(LANES):
            lane(328 + offset * 96, *item, compact=True)
    else:
        text(56, 64, "AI SECURITY", 14, accent, 600, mono=True, spacing=3)
        text(52, 176, "Coff0xc", 92, foreground, 600)
        text(56, 232, "Test the boundary.", 30, foreground)
        text(56, 274, "Build the defense.", 30, foreground)
        text(56, 400, "LLM    ·    AGENTS    ·    MCP", 15, muted, mono=True, spacing=1)
        parts.append(f'<path d="M620 48V412" stroke="{rule}" stroke-width="1"/>')
        text(668, 64, "TRUST BOUNDARY", 14, muted, 600, mono=True, spacing=2)
        for offset, item in enumerate(LANES):
            lane(96 + offset * 108, *item, compact=False)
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
