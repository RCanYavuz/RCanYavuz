"""A year of contributions as a city: one building per week, one window per day."""
import random

from . import font, parts, sprites as S
from .px import Px, Svg, at, mix

K = S.K
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def stats(data):
    days = [d for w in data["weeks"] for d in w]
    best = run = 0
    for d in days:
        run = run + 1 if d["count"] else 0
        best = max(best, run)
    return {"total": sum(d["count"] for d in days), "active": sum(1 for d in days if d["count"]), "streak": best,
            "best": max((d["count"] for d in days), default=0)}


def heights(weeks, top=56):
    """Building height per week: 0 for an empty week, square-root scale otherwise."""
    tot = [sum(d["count"] for d in w) for w in weeks]
    m = max(tot + [1])
    return [0 if not n else round(11 + (top - 11) * (n / m) ** .5) for n in tot]


def build(t, data, narrow=False):
    """narrow: the phone cut. The board keeps the whole year, the city shows the last 26 weeks."""
    year = data["weeks"][-53:]
    st = stats({"weeks": year})
    weeks = year[-26:] if narrow else year
    label = {"live": "", "cached": f"as of {data.get('fetched', '')[:10]}", "sample": "SAMPLE DATA"}[data["source"]]
    W, H, GROUND = 340, 134, 112
    if narrow:
        W, H, GROUND = 190, 173, 151
    s = Svg(W, H, 3, "Contribution skyline",
            f"{st['total']} contributions in the last year on {st['active']} active days, longest streak {st['streak']} days. "
            + (f"The city shows the last {len(weeks)} weeks. " if narrow else "") +
            "Each building is a week, each lit window is an active day. A golden eagle flies over the city."
            + (f" {label}." if label else ""))
    dark = t["name"] == "dark"
    if narrow:   # push the landmarks below the board
        p = Px(W, H, t["sky"][0]).blit(parts.ankara(W, H - 43, t, 23, .8), 0, 43)
    else:
        p = parts.ankara(W, H, t, 23, .8)
    # a calmer backdrop: a hazy far layer hides the busy near blocks
    haze = "#1c2252" if dark else "#cfe0dc"
    r = random.Random(9)
    x = 0
    while x < W:
        w = r.randrange(9, 19)
        p.rect(x, GROUND - r.randrange(16, 34), w, 60, haze if r.random() < .5 else mix(haze, t["hill"], .5))
        x += w
    s.add(p)
    s.add(at(W - (24 if narrow else 40), 72 if narrow else 10, parts.moon() if dark else parts.sun()))
    if dark:
        for i, (a, b) in enumerate(((98, 72), (150, 76), (178, 92), (12, 88), (60, 86)) if narrow else ((150, 12), (182, 30), (214, 8), (236, 24), (268, 14), (326, 36), (284, 38), (166, 44))):
            q = Px(3, 3).dot(1, 1, "#ffffff")
            if i % 2:
                q.dot(0, 1, "#8fa3dd").dot(2, 1, "#8fa3dd").dot(1, 0, "#8fa3dd").dot(1, 2, "#8fa3dd")
            s.add(s.anim([(0, "opacity:1"), (50, "opacity:.15"), (100, "opacity:1")], 2.4 + i * .5, at(a, b, q), "ease-in-out", i))
    cl = ("#3a3f7d", "#2d3269") if dark else ("#ffffff", "#dcebf3")
    for i, (a, b, w, d) in enumerate(((150, 20, 30, 120), (230, 34, 22, 90), (60, 48, 26, 150))):
        s.add(s.anim([(0, "transform:translateX(-200px)"), (100, f"transform:translateX({230 if not narrow else 120}px)")], d, parts.cloud(*cl, w).svg(a, b + GROUND - 112), "linear", d * .5))
    # the city
    n = len(weeks)
    x0 = (W - n * 6) // 2 + 1
    hs = heights(weeks)
    p, rnd = Px(W, H), random.Random(17)
    mx = max([d["count"] for w in weeks for d in w] + [1])
    pal = ["#2b3470", "#323c80", "#27306a", "#3a3a7c"] if dark else ["#e8d3c0", "#dcc0aa", "#cfd8dc", "#e6c9a4"]
    flick = []
    p.rect(0, GROUND - 3, W, 3, "#1d4a3d" if dark else "#8fbf7f").rect(0, GROUND - 3, W, 1, "#2f6b52" if dark else "#a9d495")
    for i, (wk, h) in enumerate(zip(weeks, hs)):
        x = x0 + i * 6
        if not h:   # a week off becomes a park
            if i % 2 == 0:
                p.rect(x + 2, GROUND - 5, 1, 3, "#6d422f").oval(x + 2.5, GROUND - 7, 2.6, 2.6, "#2f8a55").dot(x + 1, GROUND - 9, "#5cc27c")
            else:
                p.rect(x, GROUND - 4, 4, 1, t["wood2"]).dot(x, GROUND - 3, K).dot(x + 3, GROUND - 3, K)
            continue
        c = rnd.choice(pal)
        y = GROUND - h
        p.rect(x - 1, y - 1, 7, h + 1, K if dark else "#5d4a4e").rect(x, y, 5, h, c)
        p.rect(x, y, 5, 1, mix(c, "#ffffff", .25)).rect(x + 4, y + 1, 1, h - 1, mix(c, "#000000", .22))
        if h == max(hs):
            p.rect(x + 2, y - 7, 1, 6, "#c3ccdd").rect(x + 3, y - 7, 3, 2, "#e0394a")
        elif rnd.random() < .3:
            p.rect(x + 1, y - 3, 3, 2, mix(c, "#000000", .2))
        elif rnd.random() < .4:
            p.rect(x + 2, y - 4, 1, 3, "#7f8aa8")
        # seven windows from the roof down, Sunday first; the rest is facade
        rows = [(a, y + 2 + b * 2) for b in range((h - 3) // 2) for a in (x + 1, x + 3)]
        for k, (a, b) in enumerate(rows):
            on = k < len(wk) and wk[k]["count"]
            if on:
                v = wk[k]["count"] / mx
                col = ("#ffb45e", "#ffd27a", "#fff3b8")[0 if v < .2 else 1 if v < .55 else 2] if dark else ("#4f9ed0", "#2f7fc0", "#1c5fa8")[0 if v < .2 else 1 if v < .55 else 2]
                p.dot(a, b, col)
                flick.append((a, b, c))
            elif k % 2 == 0 or k < 7:
                p.dot(a, b, mix(c, "#000000", .3 if dark else .16))
    s.add(p)
    for k in range(4):
        q = Px(W, H)
        for a, b, c in rnd.sample(flick, min(len(flick) // 9, 14)):
            q.dot(a, b, mix(c, "#000000", .2))
        s.add(s.show(q.svg(), 7 + k * 2.9, [(12 + k * 13, 40 + k * 13)], k))
    # street with month names
    p = Px(W, H)
    p.rect(0, GROUND, W, 2, "#59627c" if dark else "#cbb9a0").rect(0, GROUND + 2, W, 9, "#232739" if dark else "#7b7f8e").rect(0, GROUND + 11, W, 11, t["panel2"])
    p.rect(0, GROUND + 10, W, 1, "#59627c" if dark else "#cbb9a0")
    for x in range(3, W, 12):
        p.rect(x, GROUND + 6, 6, 1, "#e6c23a" if dark else "#fff0b0")
    last, seen = -30, None
    for i, wk in enumerate(weeks):
        m = int(wk[0]["date"][5:7])
        x = x0 + i * 6
        if m != seen and x - last > 22 and x < W - 16:
            font.draw(p, MONTHS[m - 1], x, GROUND + 13, t["ink2"])
            last = x
        seen = m
    for x in range(20, W, 60):   # street lamps
        p.rect(x, GROUND - 11, 1, 11, K).rect(x - 1, GROUND - 12, 3, 2, "#fff3c4" if dark else "#59627c")
    s.add(p)
    if dark:
        s.add("".join(s.glow(x + .5, GROUND - 6, 8, 8, "#ffe2a8", .09, 2) for x in range(20, W, 60)))
    bus = Px(26, 10).box(0, 0, 26, 9, "#e0394a", K, "#ff8c86").rect(2, 2, 22, 3, "#0f1326")
    for a in range(3, 22, 5):
        bus.rect(a, 2, 4, 3, "#ffe9a8" if dark else "#a9d4ec")
    bus.rect(1, 6, 24, 1, "#f1f1f4").rect(4, 8, 4, 2, K).rect(18, 8, 4, 2, K).dot(24, 7, "#fff3c4").dot(1, 7, "#ff5d5d")
    beam = Px(14, 5).poly([(0, 1), (14, 0), (14, 5), (0, 3)], "#fff3c4")
    s.add(s.anim([(0, "transform:translateX(-60px)"), (60, "transform:translateX(350px)"), (100, "transform:translateX(350px)")], 30,
                 at(0, GROUND - 1, bus.svg() + (f'<g opacity=".25">{beam.svg(26, 5)}</g>' if dark else "")), "linear", 5, base=f"transform:translateX({90 if narrow else 210}px)"))
    # BÜRKÜT over the roofs
    f = [S.flying(i) for i in range(4)]
    flap = s.cycle([(f[0].svg(), .15), (f[1].svg(), .12), (f[2].svg(), .15), (f[3].svg(), .12)] * 3 + [(f[1].svg(), 1.6)])
    s.add(s.anim([(0, "transform:translate(-50px,26px)"), (25, "transform:translate(70px,14px)"), (50, "transform:translate(180px,22px)"),
                  (72, "transform:translate(350px,2px)"), (100, "transform:translate(350px,2px)")], 24, flap, "linear", 13.5, base="transform:translate(200px,16px)")
          if not narrow else at(0, 56, s.anim([(0, "transform:translate(-50px,26px)"), (35, "transform:translate(60px,16px)"), (72, "transform:translate(200px,4px)"),
                                                        (100, "transform:translate(200px,4px)")], 18, flap, "linear", 7, base="transform:translate(70px,14px)")))
    # title board
    title = "Contribution skyline"
    l2 = f"{st['total']} contributions in the last year"
    l3 = f"{st['active']} active days · best streak {st['streak']} days"
    bw = max(font.width(l3), font.width(title), font.width(l2)) + 14
    if narrow:
        bw = W - 14
    q = Px(W, H)
    q.box(7, 7, bw, 60 if narrow else 40, t["sign"], K).frame(9, 9, bw - 4, 56 if narrow else 36, t["neon"])
    font.draw(q, title, 14, 13, "#ffffff")
    font.draw(q, l2, 14, 23, t["sub"])
    if narrow:
        for i, line in enumerate((*l3.split(" · "), f"city: last {len(weeks)} weeks")):
            font.draw(q, line, 14, 33 + i * 10, "#a5b1d0")
    else:
        font.draw(q, l3, 14, 33, "#a5b1d0")
    if label:
        lw = font.width(label) + 8
        lx, ly = (7, 70) if narrow else (bw + 10, 7)
        q.box(lx, ly, lw, 13, "#e0394a" if data["source"] == "sample" else "#3b445c", K)
        font.draw(q, label, lx + 4, ly + 3, "#ffffff")
    s.add(q)
    s.add(parts.corner_mask(W, H))
    return s.render()
