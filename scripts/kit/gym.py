"""Boxing corner: Rıza works the heavy bag while the crew keeps time."""
from . import font, parts, sprites as S
from .px import Px, Svg, at, mix

W, H = 340, 124
K = S.K
FLOOR = 94


def _room(t):
    p = Px(W, H)
    dark = t["name"] == "dark"
    parts.bricks(p, 0, 0, W, FLOOR, t)
    p.rect(0, 0, W, 5, t["rail"]).rect(0, 5, W, 1, K)
    p.rect(0, FLOOR - 8, W, 8, t["skirt"]).rect(0, FLOOR - 9, W, 1, t["skirt2"]).rect(0, FLOOR - 1, W, 1, K)
    a, b, c = ("#26345c", "#2c3d6b", "#1b2546") if dark else ("#5f86b8", "#6a92c4", "#4d719f")
    p.rect(0, FLOOR, W, H - FLOOR, a)
    for i, y in enumerate((FLOOR, FLOOR + 6, FLOOR + 14, FLOOR + 24)):   # puzzle mats
        p.rect(0, y, W, 1, c)
        d = 34 + i * 6
        for x in range(170 % d - d, W, d):
            p.rect(x, y, 1, (6, 8, 10, 6)[i], c)
    for x in range(0, W, 2):
        if x % 26 < 9:
            p.dot(x, FLOOR + 3, b)
    return p


def _ring(p):
    """Ring corner on the left."""
    p.poly([(0, 96), (84, 96), (100, 114), (0, 114)], "#d8dde8").poly([(0, 112), (99, 112), (100, 124), (0, 124)], "#8d2531")
    p.rect(0, 112, 100, 1, K).line(84, 96, 100, 113, K).rect(0, 95, 85, 1, K).rect(100, 112, 1, 12, K)
    for x in range(6, 96, 12):
        p.rect(x, 115, 6, 6, "#a93040")
    for x in range(4, 80, 5):
        p.rect(x, 104, 2, 1, "#c2c9d8")
    for y, c in ((52, "#e23b45"), (65, "#f1f1f4"), (78, "#2f74e6")):
        p.rect(0, y - 1, 78, 5, K).rect(0, y, 78, 3, c).rect(0, y, 78, 1, mix(c, "#ffffff", .35))
        p.rect(76, y - 1, 7, 5, K).rect(76, y, 7, 3, "#aab3c6")
    p.box(82, 42, 9, 70, "#3b445c", K, "#59627c").rect(84, 44, 1, 66, "#59627c")
    p.box(73, 47, 11, 39, "#e23b45", K, "#ff8c86", "#9c2430").rect(75, 50, 2, 32, "#f2656a")


def _extras(p, t):
    # round clock
    p.rect(262, 6, 1, 6, "#6b738b").rect(312, 6, 1, 6, "#6b738b")
    p.box(246, 12, 82, 32, "#1a1d29", K, "#3b445c").box(249, 15, 76, 26, "#0b0d15", K)
    font.draw(p, "ROUND", 254, 18, "#7f8aa8")
    # dumbbell rack
    p.rect(256, 104, 70, 2, "#0e1428" if t["name"] == "dark" else "#3f5f88")
    for y in (70, 88):
        p.box(254, y, 72, 5, "#3b445c", K, "#59627c")
        for i, c in enumerate(("#e23b45", "#f0b63c", "#2f74e6")):
            x = 258 + i * 22
            h = 9
            p.rect(x + 4, y - 6, 10, 3, K).rect(x + 5, y - 5, 8, 1, "#c3ccdd")
            for a in (x, x + 12):
                p.box(a, y - h, 6, h, c, K, mix(c, "#ffffff", .4), mix(c, "#000000", .35))
    for x in (255, 321):
        p.box(x, 66, 4, 39, "#4d5569", K)
    # kettlebells
    for x, c in ((234, "#2f74e6"),):
        p.oval(x + 7, 106, 6.8, 6.4, K).oval(x + 7, 106, 5.8, 5.4, mix(c, "#000000", .35)).oval(x + 6, 105, 3, 3, c)
        p.frame(x + 3, 94, 9, 8, K).frame(x + 4, 95, 7, 7, "#59627c")
        p.rect(x, 112, 15, 1, "#0e1428" if t["name"] == "dark" else "#3f5f88")


def _clock(s):
    """Clock digits: ten seconds of round three, over and over."""
    c = "#ff6a5a"
    d = Px(W, H)
    font.draw(d, "3", 254 + font.width("ROUND ") + 1, 18, "#ffd166")
    font.draw(d, "2:5", 266, 26, c, 2)
    s.add(d)
    s.add(s.cycle([(font.draw(Px(9, 15), str(9 - i), 0, 0, c, 2).svg(266 + font.width("2:5", 2) + 2, 26), 1) for i in range(10)]))
    s.add(s.blink(Px(3, 3, "#7dffa8").svg(319, 18), 1))


def build(t, narrow=False):
    """narrow: the phone cut, only the fighter, the bag and the eagle, drawn larger."""
    s = Svg(W, H, 3, "Boxing corner",
            "Pixel art gym. Rıza trains on a heavy bag in a black hood and blue headphones. The golden eagle BÜRKÜT watches "
            "from the ring post" + ("." if narrow else ", a raccoon coaches and a hedgehog stands by with the towel."))
    dark = t["name"] == "dark"
    s.add(_room(t))
    # strip light over the bag
    p = Px(W, H).box(150, 4, 44, 4, "#fff3c4" if dark else "#ffffff", K)
    cone = Px(W, H).poly([(151, 8), (193, 8), (246, 114), (116, 114)], "#ffe2a8")
    s.add(p, f'<g opacity="{.09 if dark else .16}">{cone.svg()}</g>')
    # neon line
    p = Px(W, H)
    txt = "jab · cross · commit"
    q = Px(W, H)
    parts.neon(q, txt, 111, 17, "#ffe9ee", "#c22f55" if dark else "#a3203f", 1)
    tw = font.width(txt)
    p.box(104, 12, tw + 14, 18, t["sign"], K).frame(106, 14, tw + 10, 14, "#5b2036")
    s.add(p)
    lamp = Px(W, H).frame(106, 14, tw + 10, 14, "#ff5d86")
    g = s.glow(111 + tw / 2, 21, 72, 22, "#ff5d86", .05, 3) if dark else ""
    s.add(s.anim([(0, "opacity:1"), (80, "opacity:.35"), (81, "opacity:1"), (100, "opacity:1")], 9, g + q.svg() + lamp.svg()))
    p = Px(W, H)
    _ring(p)
    if not narrow:
        _extras(p, t)
    s.add(p)
    if not narrow:
        _clock(s)
    # crew
    lk, ea, sh = S.eagle(look=True), S.eagle(), S.eagle(True)
    fl = lambda q: Px(28, 34).blit(q, flip=True)
    E1, E2, E3 = (fl(q).svg(72, 11) for q in (ea, sh, lk))
    s.add(s.cycle([(E1, 2.2), (E2, .14), (E1, 1.3), (E3, 1.2), (E1, 1.6), (E2, .14)]))
    # timeline shared by fighter, bag and impact stars
    seq = [("guard", .32), ("bounce", .32), ("guard", .32), ("bounce", .28), ("jab", .17), ("guard", .2), ("jab", .15), ("cross", .24),
           ("guard", .3), ("bounce", .32), ("guard", .32), ("bounce", .32), ("jab", .14), ("cross", .24), ("bounce", .3), ("guard", .3)]
    total = sum(x for _, x in seq)
    hits, tt = [], 0
    for n, d_ in seq:
        if n in ("jab", "cross"):
            hits.append((100 * tt / total, 1 if n == "jab" else 2))
        tt += d_
    p = Px(W, H)
    p.box(200, 3, 24, 5, "#4d5569", K, "#7782a3")
    shc = "#131a36" if dark else "#456791"
    p.oval(212, 110, 13, 2.2, shc).oval(160, 113, 26, 2.4, shc)
    s.add(p)
    fr = [(0, "transform:rotate(1.5deg)")]
    for i, (a, k) in enumerate(hits):
        end = hits[i + 1][0] if i + 1 < len(hits) else 100
        fr += [(round(a, 2), f"transform:rotate({.5 if k == 1 else 1}deg)"), (round(a + 1.8, 2), f"transform:rotate({-3.2 * k:g}deg)")]
        for frac, ang in ((.38, 2.6 * k), (.62, -1.6 * k), (.84, .9 * k)):
            v = a + (end - a) * frac
            if v > a + 5 and end - a > 14:
                fr.append((round(v, 2), f"transform:rotate({ang:g}deg)"))
    fr.append((100, "transform:rotate(1.5deg)"))
    bag = parts.chain(17).svg(210, 8) + parts.heavy_bag(26, 74, "#b0363f").svg(199, 25)
    s.add(s.anim(fr, total, bag, "ease-out", base="transform-origin:211px 8px"))
    shots = {n: S.fighter(n).svg(128, 27) for n in S.POSES}
    s.add(s.cycle([(shots[n], d_) for n, d_ in seq]))
    star = [Px(17, 17), Px(17, 17)]
    star[0].line(8, 1, 8, 15, "#fff6c8").line(1, 8, 15, 8, "#fff6c8").line(4, 4, 12, 12, "#ffd166").line(12, 4, 4, 12, "#ffd166").oval(8.5, 8.5, 3, 3, "#ffffff")
    for a, b in ((8, 0), (0, 8), (16, 8), (8, 16), (2, 2), (14, 2), (2, 14), (14, 14)):
        star[1].rect(a, b, 1, 1, "#ffd166")
    on = [(round(a + .3, 2), round(a + 2.2, 2)) for a, _ in hits]
    on2 = [(round(a + 2.2, 2), round(a + 4, 2)) for a, _ in hits]
    s.add(s.show(star[0].svg(190, 51), total, on), s.show(star[1].svg(190, 51), total, on2))
    if narrow:
        x0, s.w = 63, 170
        s.body = [at(-x0, 0, "".join(s.body)), parts.corner_mask(s.w, H).svg()]
        return s.render()
    # raccoon coach
    cn = [Px(26, 16).blit(q, flip=True) for q in S.coon()]
    s.add(s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(-2px)"), (100, "transform:translateY(0)")], total / 4,
                 cn[0].svg(268, 104), "steps(2)"))
    sp = Px(27, 13)
    sp.rect(2, 0, 23, 11, K).rect(0, 2, 27, 7, K).rect(1, 2, 25, 7, "#ffffff").rect(2, 1, 23, 9, "#ffffff").dot(8, 11, K).dot(7, 11, "#ffffff").dot(7, 12, K).dot(6, 11, K)
    font.draw(sp, "1-2!", 6, 2, "#c22f3b")
    s.add(s.show(sp.svg(244, 92), total, [(round(hits[1][0] - 3, 2), round(hits[2][0] + 9, 2))]))
    # hedgehog with a towel and a bottle, on the ring apron
    p = Px(W, H)
    p.box(20, 91, 8, 15, "#4fb6e8", K, "#b4e8ff").box(22, 88, 4, 4, "#e23b45", K)
    s.add(p)
    hg = S.hog()
    tw_ = Px(12, 9).art(["kkkkkkkk....", "kwwwwwwkkk..", "kwbwwbwwwwk.", ".kwbwwbwwwk.", ".kwwwwwwkkk.", "..kkwbwbk...", "...kwwwwk...", "...kkkkkk..."],
                       {"k": K, "w": "#f6f7fb", "b": "#7cb8ff"})
    s.add(s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(-1px)"), (100, "transform:translateY(-1px)")], .9, hg[0].svg(34, 93) + tw_.svg(39, 91)))
    s.add(parts.corner_mask(W, H))
    return s.render()
