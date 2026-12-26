"""The AI crew: the four helpers, large, each with the job it does."""
from . import font, parts, sprites as S
from .px import Px, Svg, at


def build(t, narrow=False):
    w, h = (200, 128) if narrow else (340, 64)
    s = Svg(w, h, 3, "My AI crew",
            "Four pixel helpers with their jobs: a jellyfish plans, a hedgehog builds, a raccoon tests and a tortoise reviews.")
    hog, coon, jelly, tort = S.hog(), S.coon(), S.jelly(), S.tort()
    tea = parts.tea().svg(5, -7)
    crew = [("PLAN", [j.svg() for j in jelly], 16, "#d9a8ff", .5),
            ("BUILD", [p.svg() for p in hog], 22, "#ffb45e", .34),
            ("TEST", [p.svg() for p in coon], 26, "#5fd3ff", .38),
            ("REVIEW", [p.svg() + tea for p in tort], 25, "#7dffa8", .46)]
    cw = w // (2 if narrow else 4)
    for i, (name, (a, b), sw, colour, d) in enumerate(crew):
        x, y = (i % 2 * cw, i // 2 * 64) if narrow else (i * cw, 0)
        card = Px(cw, 64)
        card.rect(3, 1, cw - 6, 62, S.K).rect(4, 2, cw - 8, 60, t["sign"]).rect(4, 2, cw - 8, 2, colour)
        font.draw(card, name, cw // 2, 46, colour, 2, align="center")
        s.add(card.svg(x, y))
        sh = {"PLAN": 17, "BUILD": 14, "TEST": 16, "REVIEW": 13}[name]
        walk = s.cycle([(a, d), (b, d)], delay=i * .2)
        s.add(f'<g transform="translate({x + cw // 2 - sw} {y + 42 - sh * 2}) scale(2)">{walk}</g>')
    return s.render()
