"""The wide header: Rıza's workshop, by night or in the morning."""
import random

from . import font, parts, sprites as S
from .px import Px, Svg, at, mix

W, H = 340, 148
K = S.K


def _room(t):
    p = Px(W, H)
    dark = t["name"] == "dark"
    for x in range(0, W, 10):
        p.rect(x, 0, 10, 104, t["wall"] if x // 10 % 2 else t["wall2"])
        p.rect(x, 0, 1, 104, t["wall3"] if x // 10 % 2 == 0 else t["wall"])
    r = random.Random(4)
    for _ in range(90):
        p.dot(r.randrange(W), r.randrange(4, 78), t["wall3"])
    p.rect(0, 0, W, 4, t["rail"]).rect(0, 4, W, 1, mix(t["rail"], "#000000", .25))
    # wainscot
    p.rect(0, 76, W, 2, t["skirt2"]).rect(0, 78, W, 26, t["skirt"]).rect(0, 78, W, 1, mix(t["skirt"], "#000000", .3))
    for x in range(4, W, 28):
        p.frame(x, 82, 22, 17, mix(t["skirt"], "#000000", .22)).rect(x, 98, 22, 1, t["skirt2"]).rect(x + 21, 82, 1, 17, t["skirt2"])
    p.rect(0, 102, W, 3, t["skirt2"]).rect(0, 105, W, 1, "#1a1018" if dark else t["wood4"])
    parts.planks(p, 0, 106, W, H - 106, t)
    p.rect(0, 106, W, 2, mix(t["gap"], "#000000", .15))
    return p


def _rug(p, t):
    p.poly([(112, 125), (240, 125), (254, 146), (98, 146)], t["rug"])
    p.poly([(116, 127), (236, 127), (247, 144), (105, 144)], t["rug2"])
    p.poly([(119, 129), (233, 129), (242, 142), (110, 142)], t["rug"])
    for x in range(124, 234, 12):   # kilim diamonds
        for a, w in ((0, 1), (1, 3), (2, 5), (3, 3), (4, 1)):
            p.rect(x - w // 2, 133 + a, w, 1, t["rug3"] if w < 5 else t["rug2"])
    for i, y in enumerate(range(125, 146, 2)):
        p.rect(110 - round(i * 1.3), y, 2, 1, t["rug3"]).rect(240 + round(i * 1.3), y, 2, 1, t["rug3"])


def _table(p, x, y, w, t, legs=(4,), foot=138, depth=4):
    p.rect(x + 3, foot - 1, w - 6, 2, mix(t["gap"], "#000000", .25))
    for lx in legs:
        for a in (x + lx, x + w - lx - 5):
            p.box(a, y + depth + 2, 5, foot - y - depth - 2, t["wood3"], K).rect(a + 1, y + depth + 4, 1, foot - y - depth - 6, t["wood"])
    p.rect(x, y, w, depth + 5, K).rect(x + 1, y + 1, w - 2, depth, t["wood2"])
    p.rect(x + 1, y + depth, w - 2, 1, mix(t["wood2"], "#ffffff", .22)).rect(x + 1, y + depth + 1, w - 2, 3, t["wood"])
    r = random.Random(x)
    for _ in range(w // 7):
        a = x + r.randrange(3, w - 14)
        p.rect(a, y + 1 + r.randrange(depth - 1), r.randrange(4, 12), 1, mix(t["wood2"], t["wood"], .5))
        p.rect(a, y + depth + 2, 6, 1, t["wood3"])


def _screen(side):
    """Angled side monitor, 38x33. Returns (px, screen polygon rows)."""
    p = Px(38, 34)
    o = [(0, 0), (37, 4), (37, 26), (0, 30)]
    i = [(2, 3), (35, 6), (35, 23), (2, 27)]
    p.poly(o, "#2a3042").poly(i, "#0a1020").outline(K)
    p.line(1, 1, 36, 4, "#59627c")
    q = Px(38, 34)
    return q.blit(p, 0, 0, flip=(side == "r"))


def _bench(p, t):
    _table(p, 4, 95, 92, t, legs=(3,))
    # drawers under the bench
    p.box(64, 104, 22, 32, t["wood3"], K)
    for y in (105, 115, 125):
        p.box(65, y, 20, 10, t["wood"], K, t["wood2"]).rect(73, y + 5, 4, 1, "#e9c46a")
    # parts bins
    for i, c in enumerate(("#d8574f", "#3f8fd0", "#e2b13c", "#45a86b")):
        x = 14 + (i % 2) * 22
        y = 112 + (i // 2) * 12
        p.box(x, y, 20, 11, mix(c, "#000000", .25), K, c).rect(x + 5, y + 4, 10, 4, "#e8ecf5").rect(x + 6, y + 5, 6, 1, "#7a8299")
    # pegboard with tools
    p.box(8, 41, 84, 27, t["peg"], K, mix(t["peg"], "#ffffff", .15))
    for y in range(44, 66, 4):
        for x in range(11, 90, 4):
            p.dot(x, y, t["peg2"])
    steel, sh = "#c3ccdd", "#8791a8"
    for x, c in ((14, "#e4574f"), (20, "#f0b63c"), (26, "#3f8fd0")):     # screwdrivers
        p.rect(x - 1, 45, 4, 8, K).rect(x, 46, 2, 6, c).dot(x, 46, "#ffffff").rect(x, 53, 1, 8, steel)
    p.line(33, 46, 36, 53, steel, 2).line(39, 46, 36, 53, sh, 2).line(36, 54, 33, 63, "#d8444e", 2).line(36, 54, 39, 63, "#d8444e", 2)  # pliers
    p.oval(50, 53, 6.4, 6.4, K).oval(50, 53, 5.4, 5.4, "#d8574f").oval(50, 53, 3.4, 3.4, K).oval(50, 53, 2.4, 2.4, t["peg"])  # wire coil
    p.line(50, 59, 52, 64, "#d8574f")
    p.oval(64, 53, 6.4, 6.4, K).oval(64, 53, 5.4, 5.4, "#3f8fd0").oval(64, 53, 3.4, 3.4, K).oval(64, 53, 2.4, 2.4, t["peg"])
    p.box(74, 45, 14, 18, "#e6b93d", K, "#ffdd7a").rect(76, 47, 10, 5, "#1c2b22").rect(77, 48, 3, 3, "#7dffa8").rect(82, 48, 2, 3, "#7dffa8")  # multimeter
    p.oval(81, 57.5, 3, 3, K).rect(81, 55, 1, 3, "#ffffff")
    # oscilloscope
    p.box(8, 73, 34, 23, "#4a536e", K, "#7782a3", "#323a52").rect(10, 95, 4, 1, K).rect(36, 95, 4, 1, K)
    p.box(10, 76, 21, 16, "#07231c", K)
    for x in range(12, 30, 4):
        for y in range(78, 91, 3):
            p.dot(x, y, "#1a4a3c")
    for i, c in enumerate(("#ffd166", "#5fd3ff", "#ff7b9c")):
        p.rect(34, 77 + i * 5, 4, 3, K).rect(35, 77 + i * 5, 2, 2, c)
    # bench supply
    p.box(44, 82, 17, 14, "#39415a", K, "#5d6888").box(46, 84, 13, 5, "#1a0d12", K)
    p.rect(47, 91, 2, 2, "#ff5d5d").rect(51, 91, 2, 2, "#1a1a22").rect(55, 91, 2, 2, "#7dffa8")


def _window(s, t):
    dark = t["name"] == "dark"
    x, y, w, h = 200, 9, 88, 52
    p = Px(W, H)
    p.box(x - 5, y - 5, w + 10, h + 10, t["frame"], K, t["frame2"])
    p.rect(x - 1, y - 1, w + 2, h + 2, K)
    p.blit(parts.ankara(w, h, t), x, y)
    s.add(p)
    sky = []
    if dark:
        sky.append(at(x + 9, y + 5, parts.moon()))
        for i, (a, b) in enumerate(((30, 6), (44, 13), (58, 5), (80, 10), (88, 22), (36, 20), (7, 24), (52, 22))):
            st = Px(3, 3).dot(1, 1, "#ffffff")
            if i % 3 == 0:
                st.dot(0, 1, "#8fa3dd").dot(2, 1, "#8fa3dd").dot(1, 0, "#8fa3dd").dot(1, 2, "#8fa3dd")
            sky.append(s.anim([(0, "opacity:1"), (50, "opacity:.15"), (100, "opacity:1")], 2.2 + i * .7, at(x + a, y + b, st), "ease-in-out", i))
        m = Px(9, 5)
        for i in range(8):
            m.dot(8 - i, i // 2, mix("#ffffff", t["sky"][1], i / 8))
        sky.append(s.anim([(0, "transform:translate(0,0);opacity:0"), (91, "transform:translate(0,0);opacity:0"),
                           (92, "opacity:1"), (96, "transform:translate(-34px,17px);opacity:0"),
                           (100, "transform:translate(-34px,17px);opacity:0")], 11, at(x + 74, y + 3, m), "linear", base="opacity:0"))
    else:
        sky.append(at(x + 9, y + 5, parts.sun()))
        for i, (cx, cy, cw, d) in enumerate(((20, 14, 24, 70), (62, 8, 18, 55), (80, 20, 15, 85))):
            sky.append(s.anim([(0, "transform:translateX(-60px)"), (100, "transform:translateX(80px)")], d,
                              at(x + cx, y + cy, parts.cloud("#ffffff", "#dcebf3", cw)), "linear", d * .43))
    # airliner with strobes and a short contrail
    tr = Px(26, 1)
    for i in range(26):
        if i % 5 or i > 14:
            tr.dot(i, 0, mix(t["sky"][1], "#ffffff", .1 + i / 60))
    strobe = Px(2, 2, "#ff6a6a")
    body = tr.svg(-26, 5) + parts.plane(t).svg() + s.blink(at(8, 8, strobe), 1.1, 0, 0, 18) + s.blink(at(0, 0, Px(1, 1, "#fff")), 1.1, .5, 0, 14)
    sky.append(s.anim([(0, "transform:translate(-22px,9px)"), (70, "transform:translate(126px,-3px)"), (100, "transform:translate(126px,-3px)")],
                      26, at(x, y + 12, body), "linear", 9, base="transform:translate(44px,4px)"))
    r = random.Random(8)
    s.add(s.clip(x, y, w, h, "".join(sky)))
    if dark:
        src = parts.ankara(w, h, t)
        spots = [(i, j) for j in range(int(h * .72), h) for i in range(w) if src.get(i, j) in t["lit"]]
        for k in range(4):
            q = Px(w, h)
            for i, j in r.sample(spots, 7):
                q.dot(i, j, t["bld"][1])
            s.add(s.show(q.svg(x, y), 9 + k * 3.7, [(20 + k * 9, 55 + k * 9)], k * 2))
    p = Px(W, H)
    p.rect(x + w // 2 - 1, y, 3, h, t["frame"]).rect(x + w // 2 - 1, y, 1, h, t["frame2"])
    p.box(x - 7, y + h + 3, w + 13, 6, t["wood2"], K, mix(t["wood2"], "#ffffff", .25), t["wood"])
    return p


def _sign(s, t, x=10, y=9):
    w, h = 152, 28
    p = Px(W, H)
    for a in (x + 20, x + 130):
        p.rect(a, 4, 1, y - 4, "#6b738b")
    p.rect(x + 1, y, w - 2, h, K).rect(x, y + 1, w, h - 2, K).rect(x + 1, y + 1, w - 2, h - 2, t["sign"])
    s.add(p)
    dim = Px(W, H)
    dim.frame(x + 3, y + 3, w - 6, h - 6, "#2a3b5c")
    parts.neon(dim, "Rıza Can Yavuz", x + (w - font.width("Rıza Can Yavuz", 2)) // 2, y + 7, "#56617f", "#1a2136")
    lit = Px(W, H)
    lit.frame(x + 2, y + 2, w - 4, h - 4, t["neon2"]).frame(x + 3, y + 3, w - 6, h - 6, t["neon"]).frame(x + 4, y + 4, w - 8, h - 8, t["neon2"])
    for a, b in ((x + 3, y + 3), (x + w - 4, y + 3), (x + 3, y + h - 4), (x + w - 4, y + h - 4)):
        lit.dot(a, b, "#d8fbff")
    parts.neon(lit, "Rıza Can Yavuz", x + (w - font.width("Rıza Can Yavuz", 2)) // 2, y + 7, t["text"], mix(t["neon2"], t["sign"], .25))
    g = s.glow(x + w / 2, y + h / 2, w * .62, h * 1.25, t["neon"], .045, 4) if t["name"] == "dark" else ""
    s.add(dim, s.anim([(0, "opacity:1"), (62, "opacity:.25"), (62.8, "opacity:1"), (64, "opacity:.1"), (65, "opacity:1"), (100, "opacity:1")],
                      13, g + lit.svg()))


def _flag(s, x, y):
    """A small Turkish flag pinned to the wall."""
    p, red, w = Px(32, 22), "#e30a17", "#ffffff"
    p.rect(0, 0, 32, 22, K).rect(1, 1, 30, 20, red)
    p.oval(11, 11, 6, 6, w).oval(13, 11, 4.6, 4.6, red)
    p.art(["..w..", "..w..", "wwwww", ".www.", ".w.w."], {"w": w}, 19, 9)
    s.add(at(x, y, p.svg()))


def _desk_back(s, t):
    """Chair, side monitors and everything behind Rıza."""
    p = Px(W, H)
    # chair
    p.poly([(153, 72), (157, 63), (189, 63), (193, 72), (195, 108), (151, 108)], "#26476a").poly([(158, 66), (188, 66), (190, 104), (156, 104)], "#1c3654")
    q = Px(W, H).blit(p).outline(K)
    q.line(156, 65, 153, 73, "#4b7fae").rect(158, 64, 30, 1, "#4b7fae")
    for a in (152, 191):
        q.rect(a, 76, 3, 22, "#e0394a")
    # monitor stands
    for a in (124, 218):
        q.box(a, 96, 5, 11, "#2a3042", K).box(a - 6, 105, 17, 3, "#3b445c", K)
    q.blit(_screen("l"), 107, 72).blit(_screen("r"), 201, 72)
    s.add(q)
    # left screen: an editor being typed into
    cols = ["#5fd3ff", "#ffb45e", "#7dffa8", "#d9a8ff", "#ff7b9c", "#8fa3c8"]
    r = random.Random(21)
    for n in range(7):
        y, x = 77 + n * 3, 111 + (r.randrange(3) * 3 if n else 0)
        ln = Px(W, H)
        while x < 138:
            k = r.randrange(3, 9)
            if x + k > 139:
                break
            for i in range(k):
                ln.dot(x + i, y + round((x + i - 111) * (.10 - n * .031)), cols[r.randrange(6)] if i == 0 else ln.get(x, y + round((x - 111) * (.10 - n * .031))))
            x += k + 2
            if r.random() < .3:
                break
        a = 6 + n * 9
        s.add(s.anim([(0, "opacity:0"), (a, "opacity:1"), (94, "opacity:1"), (97, "opacity:0"), (100, "opacity:0")], 12, ln.svg(), delay=9))
    s.add(s.blink(Px(2, 2, "#ffffff").svg(136, 94), 1, 0, 0))
    # right screen: a circuit board view, signals travelling along the traces
    pcb = Px(W, H)
    pcb.poly([(206, 80), (235, 77), (235, 97), (206, 94)], "#0c3b31")
    tr = "#2fae83"
    paths = [[(208, 83), (214, 83), (217, 86), (217, 90)], [(233, 80), (226, 81), (224, 84)], [(208, 92), (213, 91)], [(228, 88), (233, 91), (233, 95)]]
    for q in paths:
        for a, b in zip(q, q[1:]):
            pcb.line(*a, *b, tr)
        pcb.dot(*q[0], "#ffd166").dot(*q[-1], "#ffd166")
    pcb.rect(218, 84, 9, 7, "#0a0f18").rect(219, 85, 7, 5, "#232c3f").dot(220, 86, "#aeb9d6")
    for i in range(4):
        pcb.dot(219 + i * 2, 83, "#c3ccdd").dot(219 + i * 2, 91, "#c3ccdd")
    pcb.rect(210, 86, 3, 2, "#d8574f").rect(229, 83, 3, 2, "#e2b13c").rect(222, 94, 4, 2, "#3f8fd0")
    s.add(pcb)
    for i, q in enumerate(paths):
        pts = [q[0]] + [((a[0] + b[0]) // 2, (a[1] + b[1]) // 2) for a, b in zip(q, q[1:])] + [q[-1]]
        x0, y0 = pts[0]
        fr = [(round(60 * k / (len(pts) - 1)), f"transform:translate({a - x0}px,{b - y0}px);opacity:1") for k, (a, b) in enumerate(pts)]
        fr += [(61, "opacity:0"), (100, f"transform:translate({pts[-1][0] - x0}px,{pts[-1][1] - y0}px);opacity:0")]
        s.add(s.anim(fr, 2.4 + i * .5, Px(1, 1, "#eafff6").svg(x0, y0), "linear", i * .8))


def _riza(s):
    x, y = 146, 79
    body = S.torso().svg(x, y)
    hx, hy = x + 11, y - 33
    head = S.head().svg(hx, hy)
    shut = S.head(True).svg(hx, hy)
    faces = s.cycle([(head, 3.6), (shut, .14), (head, 2.1), (shut, .14)])
    nod = s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(1px)"), (100, "transform:translateY(1px)")], 3, faces)
    s.add(s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(1px)"), (100, "transform:translateY(1px)")], 3, body, delay=.12), nod)


def _desk_front(s, t):
    p = Px(W, H)
    _table(p, 99, 104, 149, t, legs=(5,), foot=139, depth=4)
    # split keyboard, one half on each side of the middle monitor
    for x in (147, 187):
        p.box(x, 104, 15, 4, "#2b3145", K, "#515b78")
    s.add(p)
    keys = [Px(2, 1, c) for c in ("#5fd3ff", "#ffb45e", "#ff7b9c")]
    for i, (kx, d) in enumerate(((149, .9), (155, .7), (189, .8), (196, 1.1))):
        s.add(s.blink(keys[i % 3].svg(kx, 105), d, i * .23, 0, 40))
    # arms
    up, dn = S.arm(1), S.arm(0)
    f = Px(18, 24).blit(up, flip=True), Px(18, 24).blit(dn, flip=True)
    s.add(s.cycle([(dn.svg(141, 86), .16), (up.svg(141, 86), .12), (dn.svg(141, 86), .1), (up.svg(141, 86), .2), (dn.svg(141, 86), .5)]))
    s.add(s.cycle([(f[1].svg(188, 86), .22), (f[0].svg(188, 86), .14), (f[1].svg(188, 86), .3), (f[0].svg(188, 86), .12)]))
    # middle monitor, seen from behind, with a small golden feather mark
    m = Px(W, H)
    m.box(170, 103, 7, 4, "#1d2231", K).box(163, 105, 21, 3, "#3b445c", K, "#59627c")
    m.box(159, 90, 29, 15, "#2a3042", K, "#59627c", "#1c2130").rect(161, 102, 25, 1, "#3b445c")
    for i in range(5):
        m.rect(163 + i * 2, 99, 1, 2, "#171b28")
    s.add(m)
    e = Px(9, 7).art(["......gg.", "....gGGg.", "..gGGggg.", ".gGGgGg..", ".gGgGg...", "gg.gg....", "g........"], {"g": "#e2a23a", "G": "#ffe08a"})
    s.add(s.anim([(0, "opacity:1"), (50, "opacity:.55"), (100, "opacity:1")], 3.4, e.svg(169, 93), "ease-in-out"))
    s.add(s.blink(Px(1, 1, "#7dffa8").svg(185, 101), 1.6))
    # tea and headphones
    q = Px(W, H).blit(parts.tea(), 104, 97)
    q.box(238, 91, 3, 14, "#8791a8", K).box(234, 103, 11, 3, "#59627c", K).blit(parts.headphones(), 232, 89)
    s.add(q)
    _steam(s, 108, 95, t)


def _steam(s, x, y, t, col=None):
    c = col or ("#c7d2ee" if t["name"] == "dark" else "#b9aeb2")
    for i in range(3):
        q = Px(3, 4).dot(1, 3, c).dot(1, 2, c).dot(2, 1, c).dot(i % 2 * 2, 0, c)
        s.add(s.anim([(0, "transform:translate(0,2px);opacity:0"), (25, "opacity:.8"), (100, f"transform:translate({(-1) ** i}px,-9px);opacity:0")],
                     2.7, q.svg(x - 1 + i - 1, y - 4), "steps(9)", i * .9))


def _bench_life(s, t):
    # scope trace: a sine that scrolls, clipped to the screen
    import math
    tr = Px(61, 14)
    last = None
    for x in range(61):
        y = round(6 + 4.4 * math.sin(x / 20 * 2 * math.pi) + 1.3 * math.sin(x / 5 * 2 * math.pi))
        for q in range(min(last if last is not None else y, y), max(last if last is not None else y, y) + 1):
            tr.dot(x, q, "#7dffb0")
        last = y
    s.add(s.clip(11, 77, 19, 14, s.anim([(0, "transform:translateX(0)"), (100, "transform:translateX(-20px)")], 1.6, tr.svg(11, 78), "steps(20)")))
    seg = Px(12, 4)
    for x in (0, 5, 9):
        seg.frame(x, 0, 3, 4, "#ff6a5a")
    seg.dot(4, 3, "#ff6a5a")
    s.add(s.anim([(0, "opacity:1"), (92, "opacity:.6"), (100, "opacity:.6")], .9, seg.svg(47, 85)))
    # board being soldered
    b = Px(W, H)
    b.box(48, 93, 21, 4, "#1c8a5b", K, "#3fc98a").rect(52, 92, 4, 2, K).rect(58, 92, 2, 2, "#e2b13c").rect(64, 92, 2, 2, "#c3ccdd")
    s.add(b)
    for i, (x, c) in enumerate(((50, "#ff6a5a"), (62, "#7dffa8"))):
        s.add(s.blink(Px(1, 1, c).svg(x, 93), 1.3 + i * .6, i * .4))
    # the hedgehog and its iron
    hg = Px(22, 14).blit(S.hog()[0], flip=True)
    iron = Px(16, 9)
    iron.line(1, 7, 6, 4, "#d9e0ee").line(6, 4, 12, 1, K, 4).line(7, 4, 12, 1, "#f08a3c", 2).dot(0, 8, "#ffe27a").dot(1, 7, "#ffb45e")
    cord = Px(W, H)
    for i in range(9):
        cord.dot(72 + i, 84 - round((i * (9 - i)) / 6), "#2b2f3e")
    s.add(cord)
    s.add(s.anim([(0, "transform:translate(0,0)"), (40, "transform:translate(0,1px)"), (70, "transform:translate(-1px,0)"), (100, "transform:translate(-1px,0)")],
                 2.2, hg.svg(71, 82) + iron.svg(60, 84)))
    sp = [Px(9, 7).dot(4, 5, "#fff6c8").dot(2, 3, "#ffd166").dot(6, 2, "#ffd166"), Px(9, 7).dot(4, 5, "#fff").dot(1, 1, "#ff9d5c").dot(7, 4, "#ffd166").dot(5, 0, "#ffd166")]
    s.add(s.cycle([("", 1.1), (sp[0].svg(56, 87), .09), (sp[1].svg(56, 87), .09), ("", .3), (sp[1].svg(56, 87), .08), (sp[0].svg(56, 87), .08), ("", .5)]))
    if t["name"] == "dark":
        s.add(s.anim([(0, "opacity:.5"), (55, "opacity:1"), (100, "opacity:.5")], 1.12, s.glow(60, 92, 15, 11, "#ffb45e", .08, 3)))
    _steam(s, 60, 90, t)


def _board(s, t):
    """Kanban board above the left monitor, looked after by the jellyfish."""
    p = Px(W, H)
    p.box(100, 42, 40, 27, t["board"], K).frame(101, 43, 38, 25, "#7c86a0")
    for x in (113, 126):
        p.rect(x, 45, 1, 21, t["board2"])
    for x in (103, 115, 128):
        p.rect(x, 46, 8, 1, "#59627c")
    for x, y, c in ((103, 49, "#ffd166"), (103, 56, "#ff8f8a"), (115, 49, "#7cc6ff"), (128, 49, "#8fe3a6"), (128, 56, "#8fe3a6")):
        p.rect(x, y, 8, 5, c).rect(x + 1, y + 1, 5, 1, mix(c, "#000000", .45)).rect(x + 1, y + 3, 3, 1, mix(c, "#000000", .35))
    s.add(p)
    note = Px(8, 5, "#d9a8ff").rect(1, 1, 5, 1, "#6d4b92").rect(1, 3, 3, 1, "#6d4b92")
    s.add(s.show(note.svg(115, 56), 14, [(36, 96)], still=True))
    a, b = S.jelly()
    j = s.cycle([(a.svg(), .45), (b.svg(), .45)])
    hold = s.show(note.svg(-6, 8), 14, [(0, 36)], still=True)
    j = s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(-2px)"), (100, "transform:translateY(0)")], 2.6, j + hold, "steps(4)")
    glow = s.glow(8, 7, 15, 13, "#d9a8ff", .06, 3) if t["name"] == "dark" else ""
    s.add(s.anim([(0, "transform:translate(20px,2px)"), (12, "transform:translate(20px,2px)"), (32, "transform:translate(0,0)"), (40, "transform:translate(0,0)"),
                  (60, "transform:translate(18px,-6px)"), (80, "transform:translate(24px,4px)"), (100, "transform:translate(20px,2px)")],
                 14, at(121, 47, glow + j), "ease-in-out", 5))


def _eagle(s, t):
    p = Px(W, H)
    # perch
    p.rect(256, 137, 20, 2, mix(t["gap"], "#000000", .25))
    p.box(264, 104, 5, 32, t["wood3"], K).rect(265, 105, 1, 30, t["wood2"]).box(256, 134, 21, 5, t["wood"], K, t["wood2"])
    p.box(249, 102, 35, 5, t["wood"], K, t["wood2"])
    for x in (252, 278):
        p.rect(x, 102, 3, 5, "#e2a23a")
    n = "BÜRKÜT"
    w = font.width(n) + 6
    p.box(267 - w // 2, 111, w, 15, "#3a2512", K, "#6b4520").frame(267 - w // 2 + 1, 112, w - 2, 13, "#c98a35")
    font.draw(p, n, 270 - w // 2, 116, "#ffd98a")
    s.add(p)
    x, y = 252, 71
    a, sh, lk = S.eagle(), S.eagle(True), S.eagle(look=True)
    w1, w2 = S.eagle_wing(1), S.eagle_wing(.55)
    lw = lambda q: Px(30, 34).blit(q, flip=True)
    A, B, C = a.svg(x, y), sh.svg(x, y), lk.svg(x, y)

    def spread(q, dy):
        return lw(q).svg(x - 18, y - 17 + dy) + q.svg(x + 13, y - 17 + dy) + a.svg(x, y - 1)
    U, D = spread(w1, 0), spread(w2, 3)
    s.add(s.cycle([(A, 2.4), (B, .15), (A, 1.8), (C, 1.9), (A, 1.2), (B, .15), (A, .6), (D, .14), (U, .3), (D, .16), (U, .3), (D, .16), (U, .28), (D, .14), (A, 1.4)]))


def _corner(s, t, narrow=False):
    """Boxing corner: the heavy bag and the raccoon at work. The phone cut drops the bag."""
    start = len(s.body)
    p = Px(W, H)
    p.box(302, 3, 26, 5, "#4d5569", K, "#7782a3").rect(313, 7, 4, 3, "#2b3042")
    b = parts.chain(12).svg(314, 9) + parts.heavy_bag(21, 62).svg(305, 21)
    s.add(p, s.anim([(0, "transform:rotate(1.6deg)"), (50, "transform:rotate(-1.6deg)"), (100, "transform:rotate(1.6deg)")], 4.2,
                 b, "ease-in-out", base="transform-origin:315px 9px"))
    if narrow:
        del s.body[start:]
    start = len(s.body)
    # raccoon with a laptop on a crate
    q = Px(W, H)
    q.rect(292, 141, 44, 2, mix(t["gap"], "#000000", .25))
    q.blit(S.coon_sit(), 305, 107)
    s.add(q)
    s.add(s.show(Px(18, 16).rect(4, 7, 3, 2, S.COON_PAL["d"]).rect(11, 7, 3, 2, S.COON_PAL["d"]).svg(305, 107), 4.3, [(50, 53)], still=False))
    q = Px(W, H)
    q.box(299, 127, 30, 16, t["wood"], K, t["wood2"]).rect(300, 134, 28, 1, t["wood3"]).rect(308, 128, 1, 14, t["wood3"]).rect(319, 128, 1, 14, t["wood3"])
    q.box(306, 120, 16, 8, "#9aa6bf", K, "#d3dbea", "#6f7a94").box(302, 126, 24, 3, "#6f7a94", K)
    s.add(q)
    s.add(s.anim([(0, "opacity:1"), (50, "opacity:.5"), (100, "opacity:1")], 2.3, Px(5, 4).art([".aaa.", "aaaaa", "aaaaa", ".a.a."], {"a": "#ffb84d"}).svg(312, 122)))
    paw = Px(4, 3, K).rect(1, 0, 2, 2, "#3a4150")
    for i, a in enumerate((302, 322)):
        s.add(s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(-1px)"), (100, "transform:translateY(-1px)")], .34, paw.svg(a, 123), delay=i * .17))
    if narrow:
        s.body[start:] = [at(-12, 0, "".join(x.svg() if isinstance(x, Px) else x for x in s.body[start:]))]


def _wolf(s, t, x=205, y=112):
    """A young grey wolf resting under the desk."""
    g, d, l = "#8b93a7", "#5d6478", "#dfe3ee"
    tail = Px(14, 9).poly([(0, 2), (7, 3), (13, 7), (12, 9), (4, 8), (0, 6)], g).rect(10, 7, 3, 1, l).outline(K)
    s.add(s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(-2px)"), (100, "transform:translateY(0)")], 1.4, tail.svg(x + 22, y + 15), "steps(3)"))
    p = Px(30, 28)
    p.oval(18, 20, 9, 6, g).oval(21, 19, 6, 4, d)                      # body
    p.poly([(6, 12), (16, 12), (17, 24), (7, 24)], g).poly([(9, 16), (13, 16), (12, 23), (10, 23)], l)
    p.rect(6, 23, 5, 3, l).rect(13, 23, 5, 3, l)                       # paws
    p.poly([(5, 1), (9, 6), (5, 8)], d).poly([(17, 1), (18, 8), (13, 6)], d)   # ears
    p.poly([(6, 5), (16, 5), (19, 10), (16, 15), (11, 17), (6, 15), (3, 10)], g)
    p.poly([(8, 11), (14, 11), (13, 16), (9, 16)], l).rect(10, 13, 3, 2, K)
    p.rect(7, 9, 2, 2, "#ffd166").rect(14, 9, 2, 2, "#ffd166")
    p.outline(K)
    shut = Px(30, 28).blit(p).rect(7, 9, 2, 2, g).rect(14, 9, 2, 2, g).rect(7, 10, 2, 1, K).rect(14, 10, 2, 1, K)
    s.add(s.cycle([(p.svg(x, y), 4.1), (shut.svg(x, y), .16)]))


def _tortoise(s, t):
    a, b = S.tort()
    w = s.cycle([(a.svg(), .4), (b.svg(), .4)])
    tray = Px(15, 11).blit(parts.tea(), 3, 0).rect(1, 8, 13, 2, K).rect(2, 8, 11, 1, "#e2a23a")
    body = w + tray.svg(2, -8)
    sh = Px(23, 2, mix(t["rug"], "#000000", .35)).svg(1, 12)
    going = s.show(sh + body, 60, [(0, 50)], still=True)
    flip = s.show(f'<g transform="translate(25 0) scale(-1 1)">{sh + body}</g>', 60, [(50, 100)])
    s.add(s.anim([(0, "transform:translateX(0)"), (46, "transform:translateX(138px)"), (50, "transform:translateX(138px)"), (96, "transform:translateX(0)"),
                  (100, "transform:translateX(0)")], 60, at(104, 131, going + flip), "steps(69)", 12, base="transform:translateX(50px)"))


def _light(s, t):
    """Window light on the floor, plus screen and lamp glow at night."""
    dark = t["name"] == "dark"
    beam = Px(W, H).poly([(204, 107), (290, 107), (262, 147), (164, 147)], "#9db4ff" if dark else "#fff3c4")
    s.add(f'<g opacity="{.05 if dark else .14}">{beam.svg()}</g>')
    if dark:
        s.add(s.anim([(0, "opacity:1"), (50, "opacity:.8"), (100, "opacity:1")], 5, s.glow(173, 92, 62, 34, "#6fc8ff", .035, 4), "ease-in-out"),
              s.glow(314, 118, 22, 16, "#ffd9a0", .06, 3))


def _narrow(t):
    """Phone cut: no electronics bench, the name sign moves above the desk so everything is drawn larger."""
    x0, up, w = 98, 30, 226
    s = Svg(w, H + up, 3, "Rıza Can Yavuz",
            "Pixel art workshop. Rıza types at a desk with three monitors while the golden eagle BÜRKÜT watches from its perch. "
            "A young wolf rests under the desk and a raccoon works on a laptop; the window shows Ankara.")
    s.add(_room(t))
    s.add(_window(s, t))
    p = Px(W, H)
    _rug(p, t)
    s.add(p)
    for f in (_desk_back, lambda s, _: _riza(s), _desk_front, _light, lambda s, t: _corner(s, t, True), _eagle, _wolf):
        f(s, t)
    scene, s.body = s.body, []
    # the taller wall and its ceiling rail
    p = Px(w, up + 8)
    for x in range(-(x0 % 10), w, 10):
        k = (x + x0) // 10 % 2
        p.rect(x, 0, 10, up + 8, t["wall"] if k else t["wall2"]).rect(x, 0, 1, up + 8, t["wall"] if k else t["wall3"])
    p.rect(0, 0, w, 4, t["rail"]).rect(0, 4, w, 1, mix(t["rail"], "#000000", .25))
    s.add(at(-x0, up, scene[0]), p, at(-x0, up, "".join(scene[1:])))
    _sign(s, t, 34, 9)
    _flag(s, 4, 46)
    s.add(parts.corner_mask(w, H + up))
    return s.render()


def build(t, narrow=False):
    if narrow:
        return _narrow(t)
    s = Svg(W, H, 3, "Rıza Can Yavuz",
            "Pixel art workshop. Rıza types at a desk with three monitors while the golden eagle BÜRKÜT watches from its perch. "
            "A hedgehog solders at an electronics bench, a jellyfish moves notes on a board, a raccoon works on a laptop and a "
            "tortoise carries tea past a young wolf under the desk. A heavy bag hangs on the right; the window shows Ankara.")
    s.add(_room(t))
    _sign(s, t)
    _flag(s, 163, 14)
    s.add(_window(s, t))
    p = Px(W, H)
    _rug(p, t)
    _bench(p, t)
    s.add(p)
    _board(s, t)
    _bench_life(s, t)
    _desk_back(s, t)
    _riza(s)
    _desk_front(s, t)
    _light(s, t)
    _corner(s, t)
    _eagle(s, t)
    _wolf(s, t)
    _tortoise(s, t)
    s.add(parts.corner_mask(W, H))
    return s.render()
