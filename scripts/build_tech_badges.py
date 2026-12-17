#!/usr/bin/env python3
"""Build self-contained SVG tech badges with each logo beside its label."""

from __future__ import annotations

import base64
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

BADGES = {
    "java-badge.svg": (
        "Java", "#ED8B00", "https://cdn.jsdelivr.net/gh/devicons/devicon@master/icons/"
        "java/java-original.svg", "svg", 53,
    ),
    "aws-badge.svg": (
        "AWS", "#232F3E", "https://cdn.jsdelivr.net/gh/devicons/devicon@master/icons/"
        "amazonwebservices/amazonwebservices-original.svg", "svg", 48,
    ),
    "apify-badge.svg": (
        "Apify", "#97D700", "https://apify.com/img/brand/apify-symbol.svg", "svg", 54,
    ),
    "csharp-badge.svg": (
        "C#", "#239120", "https://cdn.jsdelivr.net/gh/devicons/devicon@master/icons/"
        "csharp/csharp-original.svg", "svg", 43,
    ),
    "css3-badge.svg": (
        "CSS3", "#1572B6", "https://cdn.jsdelivr.net/gh/devicons/devicon@master/icons/"
        "css3/css3-original.svg", "svg", 60,
    ),
    "pillow-badge.svg": (
        "Pillow", "#306998", "https://python-pillow.org/assets/images/pillow-logo-248x250.png",
        "png", 57,
    ),
    "seaborn-badge.svg": (
        "Seaborn", "#444876", "https://cdn.jsdelivr.net/gh/devicons/devicon@master/icons/"
        "seaborn/seaborn-original.svg", "svg", 64,
    ),
}


def main() -> None:
    for filename, (label, background, url, image_type, width) in BADGES.items():
        with urllib.request.urlopen(url, timeout=30) as response:
            logo = base64.b64encode(response.read()).decode("ascii")
        mime = "image/svg+xml" if image_type == "svg" else "image/png"
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20" '
            f'viewBox="0 0 {width} 20" role="img" aria-label="{label}">'
            f'<rect width="{width}" height="20" fill="{background}"/>'
            f'<image x="4" y="2" width="16" height="16" preserveAspectRatio="xMidYMid meet" '
            f'href="data:{mime};base64,{logo}"/>'
            f'<text x="23" y="14" fill="#fff" font-family="Arial,Helvetica,sans-serif" '
            f'font-size="11">{label}</text></svg>'
        )
        (ASSETS / filename).write_text(svg + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
