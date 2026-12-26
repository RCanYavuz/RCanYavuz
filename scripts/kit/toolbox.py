"""Parts cabinet: one drawer per technology. Every label was checked in the code of the projects on the page."""
from . import font, parts, sprites as S
from .px import Px, Svg, at, mix

K = S.K
CW, DH, TOP = 83, 17, 2       # column width, drawer pitch, top margin
SHELF = 13 + 3 * DH + 3       # one header with its three drawers

# Evidence: solo_app/pubspec.yaml and its APK workflow; the package.json files of FutbolVitriniDemo and umay-hub;
# FutbolVitriniDemo schema.prisma and docker-compose.yml; orkestra-deneme pyproject.toml.
GROUPS = [
    ("Mobile", "#8b6cff", ["Flutter", "Dart", "Android"]),
    ("Front end", "#35b8e8", ["React", "Next.js", "Tailwind CSS"]),
    ("Back end", "#43c97b", ["NestJS", "Prisma", "PostgreSQL"]),
    ("Core", "#ffb03a", ["TypeScript", "Python", "Docker"]),
]
ALT = "Toolbox: " + "; ".join(f"{n}: {', '.join(d)}" for n, _, d in GROUPS) + "."


def build(t, narrow=False):
    cols = 2 if narrow else 4
    W, H = cols * CW + 8, TOP + len(GROUPS) // cols * SHELF + 8
    s = Svg(W, H, 3, "Toolbox", ALT)
    dark = t["name"] == "dark"
    steel, hi, lo = ("#2a3350", "#4a567d", "#1a2036") if dark else ("#8fa0ba", "#c4d0e2", "#6d7d98")
    p = Px(W, H)
    p.box(0, TOP, W, H - TOP - 3, steel, K, hi, lo)
    for x in (6, W - 18):
        p.rect(x, H - 3, 12, 3, K)
    s.add(p)
    n, step = sum(len(d) for _, _, d in GROUPS), .9
    live = []
    for g, (name, col, drawers) in enumerate(GROUPS):
        x, y = 4 + g % cols * CW, TOP + 3 + g // cols * SHELF
        p = Px(W, H)
        p.rect(x + 2, y + 1, 3, 8, col)
        font.draw(p, name, x + 8, y + 1, "#ffffff" if dark else "#1b1622")
        s.add(p)
        for i, d in enumerate(drawers):
            a, b, k = x + 1, y + 12 + i * DH, g * 3 + i
            w = CW - 2
            p = Px(W, H)
            p.box(a, b, w, DH - 1, mix(col, "#10131f", .62 if dark else .3), K, mix(col, "#10131f", .25) if dark else mix(col, "#ffffff", .35))
            # paper label, then a knob
            p.rect(a + 4, b + 3, w - 17, 11, "#f3efe2").rect(a + 4, b + 13, w - 17, 1, "#c9c1aa")
            font.draw(p, d, a + 7, b + 5, "#1b1622")
            p.box(a + w - 10, b + 6, 6, 5, "#c3ccdd", K, "#ffffff")
            s.add(p)
            lamp = Px(W, H).frame(a, b, w, DH - 1, mix(col, "#ffffff", .45)).rect(a + w - 9, b + 7, 4, 3, "#fff3b8")
            live.append(s.show(lamp.svg(), n * step, [(round(100 * k / n, 2), round(100 * (k + 1) / n, 2))]))
    s.add(*live)
    return s.render()
