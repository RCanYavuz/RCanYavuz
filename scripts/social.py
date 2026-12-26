#!/usr/bin/env python3
"""Developer tool: 1280x640 PNGs for Settings > Social preview of a repository. Needs Playwright.

  python3 scripts/social.py [output folder]
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
from kit import cards, social  # noqa: E402

REPOS = {"futbol-vitrini": ("FutbolVitriniDemo", ["React", "NestJS", "Prisma", "PostgreSQL"]),
         "umay-hub": ("umay-hub", ["Next.js", "React", "TypeScript"])}


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 1280, "height": 640}, reduced_motion="reduce")
        for c in cards.CARDS:
            if c["id"] in REPOS:
                page.set_content("<style>body{margin:0}svg{display:block}</style>" + social.build(c, *REPOS[c["id"]]))
                page.screenshot(path=out / f"{REPOS[c['id']][0]}.png")
        b.close()


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "preview" / "social")
