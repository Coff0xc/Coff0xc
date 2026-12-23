"""Build gray SVG covers for the GitHub profile.

Run: python scripts/build_profile_assets.py [--check]
"""

from __future__ import annotations

import argparse
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
SANS = "Segoe UI, Helvetica Neue, Arial, sans-serif"
MONO = "ui-monospace, 'Cascadia Mono', 'SF Mono', Menlo, Consolas, monospace"
DESC = (
    "coff0xc. Security researcher. Security engineer, AI security, "
    "and AI-enabled security."
)
WORK = (
    {
        "slug": "autoredteam",
        "title": "AutoRedTeam",
        "meta": "v4.1.0",
        "lines": (
            "Two loops: a local read-only look at MCP, skills,",
            "and AI tools; an authorized run that leaves a trail.",
        ),
    },
    {
        "slug": "catchclaw",
        "title": "catchclaw",
        "meta": "Go · v6.0.1",
        "lines": (
            "Self-hosted AI stacks: Dify, LobeChat, Ollama.",
            "25 profiles, 412 modules. A hit is not a finding.",
        ),
    },
    {
        "slug": "github-api-scan",
        "title": "Github-API-scan",
        "meta": "API keys",
        "lines": (
            "Leaked AI keys as (key, base_url) pairs.",
            "Live checks need --authorized.",
        ),
    },
    {
        "slug": "forgedan",
        "title": "FORGEDAN",
        "meta": "arXiv:2511.13548",
        "lines": (
            "YAML suites, evidence matrices, QA receipts,",
            "archives you can hash after they leave the machine.",
        ),
    },
    {
        "slug": "agentharbor",
        "title": "agentharbor",
        "meta": "honeypot",
        "lines": (
            "HTTP, SSH, MCP, a fake OpenAI API,",
            "planted credentials, encrypted evidence.",
        ),
    },
    {
        "slug": "cofflab",
        "title": "cofflab",
        "meta": "public PoCs",
        "lines": (
            "Indexed at coff0xc.github.io/cofflab. Outside KEV,",
            "an entry needs a public PoC and CVSS 8.5.",
        ),
    },
    {
        "slug": "coffee-skill",
        "title": "coffee-skill",
        "meta": "source-available",
        "lines": (
            "Eighteen AgentSkills workflows. Not open source.",
            "Commercial use needs written permission.",
        ),
    },
    {
        "slug": "ctf-mcp",
        "title": "CTF-MCP",
        "meta": "126 tools",
        "lines": (
            "CTF tooling over MCP: crypto, web, pwn.",
            "Fourteen of the critical ones are gated.",
        ),
    },
)
CARD_W = 400
CARD_H = 126
CARD_BAR = 32
PALETTES = {
    "light": {
        "bg": "#e6e6e6",
        "dot": "#cfcfcf",
        "window": "#f4f4f4",
        "bar": "#ececec",
        "line": "#c4c4c4",
        "ink": "#141414",
        "muted": "#4a4a4a",
        "dot1": "#8a8a8a",
        "dot2": "#6e6e6e",
        "dot3": "#535353",
    },
    "dark": {
        "bg": "#0c0c0c",
        "dot": "#1c1c1c",
        "window": "#161616",
        "bar": "#1c1c1c",
        "line": "#3a3a3a",
        "ink": "#f2f2f2",
        "muted": "#b0b0b0",
        "dot1": "#6a6a6a",
        "dot2": "#8a8a8a",
        "dot3": "#a8a8a8",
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
    name_ratio = contrast(palette["ink"], palette["window"])
    role_ratio = contrast(palette["muted"], palette["window"])
    if name_ratio < 4.5:
        raise SystemExit(f"{theme} name contrast {name_ratio:.2f} < 4.5")
    if role_ratio < 4.5:
        raise SystemExit(f"{theme} role contrast {role_ratio:.2f} < 4.5")


def cover(theme: str, mobile: bool) -> str:
    assert_palette(theme)
    palette = PALETTES[theme]
    width, height = (720, 300) if mobile else (1280, 340)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">coff0xc</title>',
        f'<desc id="desc">{escape(DESC)}</desc>',
        "<defs>",
        '<pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse">',
        f'<circle cx="1.2" cy="1.2" r="1" fill="{palette["dot"]}"/>',
        "</pattern>",
        "</defs>",
        f'<rect width="{width}" height="{height}" fill="{palette["bg"]}"/>',
        f'<rect width="{width}" height="{height}" fill="url(#dots)"/>',
    ]

    def text(
        x: int,
        y: int,
        value: str,
        size: int,
        color: str,
        family: str,
        weight: int = 400,
        spacing: float = 0,
        anchor: str = "start",
    ) -> None:
        extra = f' letter-spacing="{spacing}"' if spacing else ""
        if anchor != "start":
            extra += f' text-anchor="{anchor}"'
        parts.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" font-family="{family}"{extra}>'
            f"{escape(value)}</text>"
        )

    def ticks(x: int, y: int, w: int, h: int) -> None:
        mark = palette["line"]
        for px, py, dx, dy in (
            (x, y, 12, 0),
            (x, y, 0, 12),
            (x + w, y, -12, 0),
            (x + w, y, 0, 12),
            (x, y + h, 12, 0),
            (x, y + h, 0, -12),
            (x + w, y + h, -12, 0),
            (x + w, y + h, 0, -12),
        ):
            parts.append(
                f'<line x1="{px}" y1="{py}" x2="{px + dx}" y2="{py + dy}" '
                f'stroke="{mark}" stroke-width="1"/>'
            )

    if mobile:
        x, y, w, h = 28, 28, 664, 244
        ticks(16, 16, 688, 268)
        parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" '
            f'fill="{palette["window"]}" stroke="{palette["line"]}" stroke-width="1"/>'
        )
        parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="10" fill="{palette["bar"]}"/>'
        )
        parts.append(
            f'<rect x="{x}" y="{y + 26}" width="{w}" height="10" fill="{palette["bar"]}"/>'
        )
        parts.append(
            f'<line x1="{x}" y1="{y + 36}" x2="{x + w}" y2="{y + 36}" '
            f'stroke="{palette["line"]}" stroke-width="1"/>'
        )
        for index, fill in enumerate((palette["dot1"], palette["dot2"], palette["dot3"])):
            parts.append(
                f'<circle cx="{x + 22 + index * 16}" cy="{y + 18}" r="4.5" fill="{fill}"/>'
            )
        text(
            x + w - 18,
            y + 23,
            "coff0xc",
            12,
            palette["muted"],
            MONO,
            spacing=0.8,
            anchor="end",
        )
        text(x + 84, y + 23, "profile", 12, palette["muted"], MONO, spacing=0.8)
        text(x + 24, y + 96, "coff0xc", 40, palette["ink"], SANS, weight=600)
        parts.append(
            f'<rect x="{x + 24}" y="{y + 110}" width="88" height="1" fill="{palette["line"]}"/>'
        )
        text(x + 24, y + 148, "role", 12, palette["muted"], MONO)
        text(x + 88, y + 148, "Security Researcher", 14, palette["ink"], SANS)
        text(x + 24, y + 178, "also", 12, palette["muted"], MONO)
        text(x + 88, y + 178, "Security Engineer", 14, palette["ink"], SANS)
        text(x + 88, y + 204, "AI Security  ·  AI-enabled Security", 14, palette["ink"], SANS)
    else:
        x, y, w, h = 48, 32, 1184, 276
        ticks(24, 16, 1232, 308)
        parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" '
            f'fill="{palette["window"]}" stroke="{palette["line"]}" stroke-width="1"/>'
        )
        parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="12" fill="{palette["bar"]}"/>'
        )
        parts.append(
            f'<rect x="{x}" y="{y + 28}" width="{w}" height="12" fill="{palette["bar"]}"/>'
        )
        parts.append(
            f'<line x1="{x}" y1="{y + 40}" x2="{x + w}" y2="{y + 40}" '
            f'stroke="{palette["line"]}" stroke-width="1"/>'
        )
        for index, fill in enumerate((palette["dot1"], palette["dot2"], palette["dot3"])):
            parts.append(
                f'<circle cx="{x + 28 + index * 18}" cy="{y + 20}" r="5" fill="{fill}"/>'
            )
        text(
            x + w - 24,
            y + 26,
            "coff0xc",
            13,
            palette["muted"],
            MONO,
            spacing=1.2,
            anchor="end",
        )
        text(x + 96, y + 26, "profile", 13, palette["muted"], MONO, spacing=1.2)
        text(x + 40, y + 124, "coff0xc", 56, palette["ink"], SANS, weight=600)
        parts.append(
            f'<rect x="{x + 40}" y="{y + 142}" width="120" height="1" fill="{palette["line"]}"/>'
        )
        text(x + 40, y + 186, "role", 13, palette["muted"], MONO, spacing=0.6)
        text(x + 120, y + 186, "Security Researcher", 18, palette["ink"], SANS)
        text(x + 40, y + 222, "also", 13, palette["muted"], MONO, spacing=0.6)
        text(
            x + 120,
            y + 222,
            "Security Engineer  ·  AI Security  ·  AI-enabled Security",
            16,
            palette["ink"],
            SANS,
        )
        parts.append(
            f'<line x1="{x + 700}" y1="{y + 96}" x2="{x + 700}" y2="{y + 248}" '
            f'stroke="{palette["line"]}" stroke-width="1"/>'
        )
        text(x + 732, y + 124, "cve", 13, palette["muted"], MONO, spacing=0.6)
        text(x + 812, y + 124, "8", 18, palette["ink"], SANS)
        text(x + 732, y + 186, "lab", 13, palette["muted"], MONO, spacing=0.6)
        text(x + 812, y + 186, "coff0xc.github.io", 16, palette["ink"], SANS)
        text(x + 732, y + 222, "stack", 13, palette["muted"], MONO, spacing=0.6)
        text(x + 812, y + 222, "Python · Go · TypeScript", 16, palette["ink"], SANS)

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def card(theme: str, item: dict[str, object]) -> str:
    assert_palette(theme)
    palette = PALETTES[theme]
    title = str(item["title"])
    meta = str(item["meta"])
    raw_lines = item["lines"]
    if not isinstance(raw_lines, tuple):
        raise SystemExit(f"{item['slug']} lines must be a tuple")
    lines = tuple(str(line) for line in raw_lines)
    alt = f"{title}. {meta}. " + " ".join(lines)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CARD_W}" height="{CARD_H}" '
        f'viewBox="0 0 {CARD_W} {CARD_H}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="desc">{escape(alt)}</desc>',
        f'<rect width="{CARD_W}" height="{CARD_H}" rx="8" fill="{palette["window"]}" '
        f'stroke="{palette["line"]}" stroke-width="1"/>',
        f'<rect width="{CARD_W}" height="{CARD_BAR}" rx="8" fill="{palette["bar"]}"/>',
        f'<rect y="{CARD_BAR - 8}" width="{CARD_W}" height="8" fill="{palette["bar"]}"/>',
        f'<line x1="0" y1="{CARD_BAR}" x2="{CARD_W}" y2="{CARD_BAR}" '
        f'stroke="{palette["line"]}" stroke-width="1"/>',
        f'<text x="16" y="21" fill="{palette["ink"]}" font-size="14" font-weight="600" '
        f'font-family="{SANS}">{escape(title)}</text>',
        f'<text x="{CARD_W - 16}" y="21" fill="{palette["muted"]}" font-size="11" '
        f'font-family="{MONO}" text-anchor="end">{escape(meta)}</text>',
        f'<text x="16" y="64" fill="{palette["muted"]}" font-size="13" '
        f'font-family="{SANS}">{escape(lines[0])}</text>',
        f'<text x="16" y="86" fill="{palette["muted"]}" font-size="13" '
        f'font-family="{SANS}">{escape(lines[1])}</text>',
        "</svg>",
    ]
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
    planned: list[tuple[Path, str]] = []
    for theme in PALETTES:
        for mobile in (False, True):
            suffix = f"mobile-{theme}" if mobile else theme
            path = ROOT / "assets" / f"profile-{suffix}.svg"
            content = cover(theme, mobile)
            if "coff0xc" not in content:
                raise SystemExit(f"{path.name} lost the coff0xc handle")
            if "tspan" in content:
                raise SystemExit(f"{path.name} still uses a split zero")
            planned.append((path, content))
        for item in WORK:
            path = ROOT / "assets" / f"work-{item['slug']}-{theme}.svg"
            planned.append((path, card(theme, item)))
    for path, content in planned:
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                failures.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if failures:
        raise SystemExit("Out-of-date covers: " + ", ".join(failures))
    print("Profile assets: " + ("verified" if args.check else "generated"))


if __name__ == "__main__":
    main()
