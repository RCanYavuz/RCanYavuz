#!/usr/bin/env python3
"""Developer tool: PNG previews of dist/ at two moments. Needs Playwright."""
import pathlib
import re

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "preview"


def main():
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for theme, bg, ink in (("dark", "#0d1117", "#f0f6fc"), ("light", "#ffffff", "#1f2328")):
            page = b.new_page(viewport={"width": 1020, "height": 500}, color_scheme=theme)
            for n in ("office", "gym", "skyline", "toolbox", "crew"):
                page.set_viewport_size({"width": 1020, "height": {"office": 444, "gym": 372, "skyline": 402, "toolbox": 237, "crew": 192}[n]})
                page.goto((ROOT / "dist" / f"{n}-{theme}.svg").as_uri())
                for i, wait in enumerate((600, 5200)):
                    page.wait_for_timeout(wait)
                    page.screenshot(path=OUT / f"{n}-{theme}-{'ab'[i]}.png", omit_background=False)
            # the README roughly as GitHub lays it out
            md = (ROOT / "README.md").read_text(encoding="utf-8")
            md = md.replace("https://raw.githubusercontent.com/RCanYavuz/RCanYavuz/output/", "dist/")
            md = re.sub(r"\[([^]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', md)
            md = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", md)
            md = re.sub(r"^## (.+)$", r"<h2>\1</h2>", md, flags=re.M)
            md = "\n".join(f"<p>{x}</p>" if x and x[0] not in "<" else x for x in md.split("\n\n"))
            html = ROOT / "preview" / "_page.html"
            html.write_text(f'<base href="{ROOT.as_uri()}/"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><style>body{{margin:24px auto;width:846px;background:{bg};color:{ink};'
                            "font:16px/1.5 system-ui,sans-serif}h2{border-bottom:1px solid #8886;padding-bottom:.3em}a{color:#4493f8}img{max-width:100%;vertical-align:middle}@media(max-width:600px){body{width:auto!important;margin:16px!important}}</style>" + md,
                            encoding="utf-8")
            page.set_viewport_size({"width": 920, "height": 900})
            page.goto(html.as_uri())
            page.wait_for_timeout(1500)
            page.screenshot(path=OUT / f"readme-{theme}.png", full_page=True)
            page.close()
            page = b.new_page(viewport={"width": 380, "height": 800}, device_scale_factor=2, color_scheme=theme)
            page.goto(html.as_uri())
            page.wait_for_timeout(1500)
            page.screenshot(path=OUT / f"readme-phone-{theme}.png", full_page=True)
            page.close()
            html.unlink()
        b.close()


if __name__ == "__main__":
    main()
