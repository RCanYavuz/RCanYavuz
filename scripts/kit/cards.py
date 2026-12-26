"""Project cards. Every text here was checked against the repository it describes."""
from . import font, parts, sprites as S
from .px import Px, Svg, at, mix

W, H = 212, 96
K = S.K
IX, IY, IW, IH = 8, 9, 60, 78   # picture window
GAP = 3                         # clear strip above and below, so stacked cards do not touch

CARDS = [
    {"id": "solo-app", "title": "Solo App", "accent": "#8b6cff", "private": True, "tags": ["Flutter", "Dart"],
     "text": "Fitness RPG: real workouts become quests, XP and levels. In development."},
    {"id": "otag", "title": "OTAĞ", "accent": "#ffb03a", "private": True, "tags": ["Python", "AI agents"],
     "text": "Where my AI crew gathers to plan, build and review. Built to make BÜRKÜT."},
    {"id": "burkut", "title": "BÜRKÜT", "accent": "#e8a63a", "private": True, "tags": ["Voice", "AI"],
     "text": "My personal voice and AI assistant. In development."},
    {"id": "circuits", "title": "Circuits", "accent": "#ff5d6c", "private": False, "repo": False, "tags": ["Electronics", "Hardware"],
     "text": "Electrical-electronics background: I build hardware as well as code."},
    {"id": "futbol-vitrini", "title": "Futbol Vitrini", "accent": "#43c97b", "private": False,
     "tags": ["React", "NestJS", "PostgreSQL"], "text": "Football player showcase: a web app and REST API with sign-up approval."},
    {"id": "umay-hub", "title": "Umay Hub", "accent": "#35b8e8", "private": False, "tags": ["Next.js", "TypeScript"],
     "text": "Student hub for internships, contests, grants and teams. UI on mock data."},
    {"id": "campus-facility", "title": "Campus Facility", "accent": "#ff7a59", "private": False, "tags": ["Python", "TDD", "CENG497"],
     "text": "Issue reporting: a clickable prototype and a test-driven escalation rule."},
    {"id": "exam-gate", "title": "Exam Gate", "accent": "#e6c23a", "private": False, "tags": ["Java", "CENG201"],
     "text": "Deadline-night upload simulation on hand-built queues and heaps."},
]


# Each picture draws into a 60x78 window and returns (static canvas, animated svg).
def _solo(s, t, p):
    a = "#8b6cff"
    p.rect(0, 0, IW, IH, "#1a1440")
    for r, c in ((30, "#221a55"), (23, "#2c2170"), (16, "#382a8c")):
        p.oval(30, 36, r, r, c)
    p.box(15, 5, 30, 62, "#4b5370", K, "#7f88a8", "#363c55").rect(17, 9, 26, 52, "#0c1024").rect(26, 7, 8, 1, "#59627c").rect(27, 63, 6, 1, "#59627c")
    font.draw(p, "LV", 19, 12, "#b9a8ff")
    # dumbbell
    p.rect(21, 31, 18, 3, K).rect(22, 32, 16, 1, "#d3dbea")
    for x, h in ((19, 13), (22, 9), (34, 9), (37, 13)):
        p.box(x, 33 - h // 2 - 1, 4, h, a, K, "#c9baff", "#5a3fc4")
    p.rect(19, 44, 22, 5, K).rect(20, 45, 20, 3, "#2a2f4a")
    for i, y in enumerate((52, 56)):
        p.rect(19, y, 3, 3, "#7dffa8" if i == 0 else "#3a4266").rect(24, y + 1, 14 - i * 4, 1, "#7f88b8")
    out = s.clip(20, 45, 20, 3, s.anim([(0, "transform:translateX(-18px)"), (80, "transform:translateX(0)"), (100, "transform:translateX(0)")], 5,
                                       Px(20, 3, "#ffd166").rect(0, 0, 20, 1, "#fff0b0").svg(20, 45), "steps(18)", base="transform:translateX(-7px)"))
    out += s.cycle([(font.label(d, "#ffffff").svg(31, 9), 5) for d in "789"])
    up = Px(11, 9).art([".....w.....", "....www....", "...wwwww...", "..www.www..", ".www...www.", "....www....", "....www...."], {"w": "#ffd166"})
    out += s.anim([(0, "transform:translateY(0);opacity:0"), (78, "transform:translateY(0);opacity:0"), (82, "opacity:1"),
                   (100, "transform:translateY(-12px);opacity:0")], 5, up.svg(25, 20), "steps(10)", base="opacity:0")
    for i, (x, y) in enumerate(((7, 16), (52, 22), (6, 54), (53, 60))):
        out += s.anim([(0, "opacity:1"), (50, "opacity:.1"), (100, "opacity:1")], 2 + i * .4, Px(3, 3).rect(1, 0, 1, 3, "#c9baff").rect(0, 1, 3, 1, "#c9baff").svg(x, y), "ease-in-out", i * .6)
    return out


def _otag(s, t, p):
    """OTAĞ: the khan's great tent at night on the steppe, with its tuğ standard."""
    for y in range(IH):
        p.rect(0, y, IW, 1, ("#141a3c", "#1d2654", "#2f3566", "#4a3f66")[min(3, y // 16)])
    for x, y in ((5, 6), (14, 14), (46, 5), (54, 18), (38, 9), (9, 27)):
        p.dot(x, y, "#fff3c4")
    p.oval(13, 10, 4, 4, "#fff0b8").oval(15, 9, 3, 3, "#141a3c")
    p.rect(0, 62, IW, 16, "#3c5a3a").rect(0, 62, IW, 1, "#5f8250").rect(0, 70, IW, 1, "#33492f")
    cx = 30
    # felt walls with a red band and gold motifs
    p.box(cx - 21, 45, 43, 21, "#eee3cc", K)
    p.rect(cx - 20, 46, 41, 4, "#b02a37").rect(cx - 20, 50, 41, 1, "#e6b93d")
    for x in range(cx - 19, cx + 20, 6):
        p.dot(x + 1, 47, "#e6b93d").rect(x, 48, 3, 1, "#e6b93d")
    for x in (cx - 14, cx + 14):
        p.rect(x, 51, 1, 14, "#cdbb98")
    # broad red roof, gold ribs and a scalloped eave
    p.poly([(cx - 26, 45), (cx - 16, 36), (cx - 6, 29), (cx, 22), (cx + 7, 29), (cx + 17, 36), (cx + 27, 45)], "#b02a37")
    for dx in (-17, -8, 8, 17):
        p.line(cx, 23, cx + dx, 44, "#e6b93d")
    p.rect(cx - 26, 44, 54, 2, "#e6b93d")
    for x in range(cx - 25, cx + 27, 4):
        p.rect(x, 46, 2, 1, "#e6b93d")
    p.rect(cx - 1, 17, 3, 6, "#e6b93d").oval(cx + .5, 15, 2.5, 2.5, "#ffd873")
    # open door with warm light
    p.poly([(cx - 7, 66), (cx - 7, 55), (cx - 3, 51), (cx + 4, 51), (cx + 8, 55), (cx + 8, 66)], "#7a2230")
    p.poly([(cx - 5, 66), (cx - 5, 56), (cx - 2, 53), (cx + 3, 53), (cx + 6, 56), (cx + 6, 66)], "#ffc86b")
    p.poly([(cx - 5, 56), (cx - 2, 53), (cx - 3, 66), (cx - 5, 66)], "#b02a37")
    p.poly([(cx + 6, 56), (cx + 3, 53), (cx + 4, 66), (cx + 6, 66)], "#b02a37")
    # tuğ: a pole with a gold knob and a horse tail
    p.rect(4, 26, 1, 40, "#a5744a").oval(4.5, 25, 2, 2, "#ffd873")
    tail = Px(9, 16).poly([(3, 0), (6, 0), (8, 9), (6, 15), (5, 10), (3, 14), (1, 8)], "#8a5a3c").rect(2, 0, 5, 2, "#e6b93d").outline(K)
    out = s.anim([(0, "transform:rotate(-7deg)"), (50, "transform:rotate(7deg)"), (100, "transform:rotate(-7deg)")],
                 2.8, tail.svg(0, 27), "ease-in-out", base="transform-origin:5px 28px")
    # Kökbörü sits by the door and BÜRKÜT circles above the tent
    g, d, l = "#8b93a7", "#5d6478", "#dfe3ee"
    tail = Px(14, 9).poly([(0, 2), (7, 3), (13, 7), (12, 9), (4, 8), (0, 6)], g).rect(10, 7, 3, 1, l).outline(K)
    out += s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(-2px)"), (100, "transform:translateY(0)")],
                  1.4, tail.svg(24, 65), "steps(3)")
    w = Px(30, 28)
    w.oval(18, 20, 9, 6, g).oval(21, 19, 6, 4, d)
    w.poly([(6, 12), (16, 12), (17, 24), (7, 24)], g).poly([(9, 16), (13, 16), (12, 23), (10, 23)], l)
    w.rect(6, 23, 5, 3, l).rect(13, 23, 5, 3, l)
    w.poly([(5, 1), (9, 6), (5, 8)], d).poly([(17, 1), (18, 8), (13, 6)], d)
    w.poly([(6, 5), (16, 5), (19, 10), (16, 15), (11, 17), (6, 15), (3, 10)], g)
    w.poly([(8, 11), (14, 11), (13, 16), (9, 16)], l).rect(10, 13, 3, 2, K)
    w.rect(7, 9, 2, 2, "#ffd166").rect(14, 9, 2, 2, "#ffd166")
    out += w.outline(K).svg(1, 50)
    e0, e1 = S.flying(0), S.flying(1)
    wings = s.cycle([(e0.svg(IW - e0.w - 1, 1), .5), (e1.svg(IW - e1.w - 1, 1), .5)])
    out += s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(3px)"), (100, "transform:translateY(0)")],
                  2.6, wings, "ease-in-out")
    return out


def _futbol(s, t, p):
    n = "#0e2a20"
    p.rect(0, 0, IW, IH, n)
    for x in range(0, IW, 12):
        p.rect(x, 50, 6, 28, "#2c9150").rect(x + 6, 50, 6, 28, "#34a35c")
    p.rect(0, 50, IW, 1, "#e9f6ec").rect(0, 68, IW, 1, "#e9f6ec")
    for x in (6, 50):  # floodlights
        p.rect(x + 1, 8, 1, 42, "#59627c").box(x - 3, 4, 10, 6, "#fff3c4", K)
    # player card in a glass case
    p.box(15, 7, 30, 42, "#e6c23a", K, "#fff0a8", "#a88418").rect(18, 10, 24, 24, "#1f6b46")
    p.poly([(18, 34), (20, 28), (27, 26), (33, 26), (40, 28), (42, 34)], "#d8dfec").rect(29, 26, 2, 8, "#e23b45")
    p.oval(30, 20, 4.6, 5.4, "#dfa27c").rect(25, 14, 10, 4, "#2c2224").dot(28, 20, K).dot(32, 20, K)
    p.rect(20, 37, 14, 1, "#59430a").rect(20, 40, 9, 1, "#59430a")
    for i, h in enumerate((3, 5, 7)):
        p.rect(35 + i * 2, 45 - h, 1, h, "#59430a")
    shine = Px(12, 42).poly([(6, 0), (10, 0), (4, 42), (0, 42)], "#ffffff")
    out = s.clip(16, 8, 28, 40, f'<g opacity=".35">' + s.anim([(0, "transform:translateX(-16px)"), (70, "transform:translateX(-16px)"), (100, "transform:translateX(34px)")],
                                                             4.5, shine.svg(14, 7), "linear", base="transform:translateX(-20px)") + "</g>")
    ball = ["...kkkkk...", ".kkwwkwwkk.", ".kwwwkwwwk.", "kwwwkkkwwwk", "kwwkkkkkwwk", "kkkwkkkwkkk", "kwwwwkwwwwk", "kwwwwwwwwwk", ".kkwwwwwkk.", ".kkkwwwkkk.", "...kkkkk..."]
    b = Px(11, 11).art(ball, {"k": "#14161e", "w": "#ffffff"})
    out += s.anim([(0, "transform:scaleX(1)"), (50, "transform:scaleX(.55)"), (100, "transform:scaleX(1)")], 1.2, Px(12, 2, "#1f6b3c").svg(24, 73), "ease-in-out", base="transform-origin:30px 74px")
    out += s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(-13px)"), (100, "transform:translateY(0)")], 1.2, b.svg(25, 63), "cubic-bezier(.3,.6,.7,.4)")
    return out


def _umay(s, t, p):
    for y in range(IH):
        p.rect(0, y, IW, 1, ("#0f2c4d", "#133a63", "#184a7a", "#205c92")[min(3, y // 18)])
    for x, y in ((6, 8), (50, 5), (12, 30), (54, 34), (30, 4), (44, 22)):
        p.dot(x, y, "#bfe9ff")
    c = (30, 40)
    nodes = [((10, 20), "#ffd166"), ((50, 18), "#7dffa8"), ((9, 60), "#ff8f8a"), ((51, 60), "#d9a8ff")]
    for (x, y), _ in nodes:
        p.line(x, y, *c, "#5aa7d6")
    out = ""
    for i, ((x, y), col) in enumerate(nodes):
        out += s.anim([(0, "transform:translate(0,0);opacity:1"), (90, f"transform:translate({c[0] - x}px,{c[1] - y}px);opacity:1"), (100, f"transform:translate({c[0] - x}px,{c[1] - y}px);opacity:0")],
                      2.4, Px(2, 2, "#ffffff").svg(x, y), "steps(14)", i * .7)
        n = Px(15, 15).oval(7.5, 7.5, 7, 7, K).oval(7.5, 7.5, 6, 6, col).oval(6.5, 6, 3.4, 3, mix(col, "#ffffff", .35))
        d = "#1a2238"
        if i == 0:      # briefcase
            n.rect(3, 6, 9, 6, d).frame(5, 4, 5, 3, d).rect(3, 8, 9, 1, col).rect(7, 8, 1, 2, d)
        elif i == 1:    # cup
            n.rect(5, 3, 5, 4, d).rect(6, 7, 3, 1, d).rect(7, 8, 1, 2, d).rect(5, 10, 5, 1, d).rect(3, 4, 9, 1, d).dot(3, 5, d).dot(11, 5, d).dot(4, 6, d).dot(10, 6, d)
        elif i == 2:    # coin
            n.rect(7, 3, 1, 9, d).rect(5, 6, 5, 1, d).rect(5, 8, 5, 1, d).rect(8, 11, 2, 1, d).dot(10, 10, d)
        else:           # people
            n.oval(7.5, 5.5, 2, 2, d).rect(5, 9, 5, 1, d).rect(4, 10, 7, 2, d)
        out += s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(-2px)"), (100, "transform:translateY(0)")], 2.6 + i * .3, n.svg(x - 7, y - 7), "steps(3)", i * .5)
    # mortarboard over a student
    q = Px(31, 32)
    q.poly([(6, 31), (8, 24), (13, 21), (18, 21), (23, 24), (25, 31)], "#e0394a").oval(15.5, 15, 6, 7, "#f0bd96").rect(10, 9, 11, 4, "#4a2c26")
    q.rect(12, 15, 2, 2, "#2b1a14").rect(17, 15, 2, 2, "#2b1a14").rect(14, 19, 3, 1, "#b9655c")
    q.poly([(15, 1), (30, 7), (15, 12), (1, 7)], "#22304f").line(1, 7, 15, 1, "#5d79b8").line(15, 1, 29, 7, "#5d79b8").outline(K)
    q.line(24, 8, 25, 14, "#ffd166").rect(24, 14, 3, 3, "#ffd166")
    out += q.svg(15, 24)
    return out


def _campus(s, t, p):
    for y in range(IH):
        p.rect(0, y, IW, 1, ("#fbc58a", "#f7a77c", "#e98a78", "#cf7480")[min(3, y // 14)])
    p.oval(47, 14, 6, 6, "#fff0bd").rect(0, 60, IW, 18, "#5c8a5a").rect(0, 60, IW, 1, "#86b87c").rect(22, 61, 16, 17, "#d9c7ad")
    p.box(4, 26, 52, 35, "#f3e6d2", K, "#ffffff", "#c9b495").box(2, 22, 56, 6, "#b6503f", K, "#e0776a")
    p.poly([(18, 23), (30, 12), (42, 23)], "#d96a55").line(18, 22, 30, 11, K).line(30, 11, 42, 22, K).oval(30, 19, 2.6, 2.6, "#fffaf0")
    for x in (9, 18, 38, 47):
        for y in (31, 43):
            p.box(x - 1, y, 7, 8, "#5f86b8", K).rect(x, y + 1, 5, 1, "#a9c9ec")
    p.box(25, 45, 11, 16, "#7c4a30", K).rect(30, 46, 1, 14, K).dot(28, 53, "#ffd166").dot(32, 53, "#ffd166")
    # a broken lamp post
    p.rect(9, 50, 2, 21, "#2a3042").rect(6, 48, 8, 3, "#2a3042")
    out = s.anim([(0, "opacity:1"), (8, "opacity:.1"), (14, "opacity:.9"), (20, "opacity:0"), (44, "opacity:0"), (50, "opacity:1"), (100, "opacity:1")], 6,
                 s.glow(10, 53, 7, 6, "#fff3a8", .3, 2) + Px(4, 2, "#fffbe0").svg(8, 51), base="opacity:.4")
    warn = Px(17, 15).poly([(8, 0), (17, 15), (0, 15)], "#ffc83d").outline(K)
    warn = Px(19, 17).blit(warn, 1, 1).outline(K).rect(9, 6, 2, 5, K).rect(9, 13, 2, 2, K)
    ok = Px(19, 17).oval(9.5, 8.5, 7.5, 7.5, K).oval(9.5, 8.5, 6.5, 6.5, "#35b26a").line(6, 9, 8, 11, "#fff", 2).line(8, 11, 13, 6, "#fff", 2)
    bob = s.cycle([(warn.svg(37, 56), 3), (ok.svg(37, 56), 3)])
    return out + s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(-2px)"), (100, "transform:translateY(0)")], 1.5, bob, "steps(3)")


def _exam(s, t, p):
    p.rect(0, 0, IW, IH, "#1f2233")
    for y in range(0, IH, 6):
        for x in range(-(y // 6 % 2) * 5, IW, 10):
            p.rect(x, y, 9, 5, "#2a2e44")
    p.rect(0, 62, IW, 16, "#3b4160").rect(0, 62, IW, 1, "#6d78a3")
    # heap as a small tree of slots
    n = [(30, 8), (18, 18), (42, 18), (12, 28), (24, 28), (36, 28), (48, 28)]
    for i, (x, y) in enumerate(n):
        if i:
            p.line(*n[(i - 1) // 2], x, y, "#8a7430")
    for i, (x, y) in enumerate(n):
        p.box(x - 4, y - 4, 9, 8, "#e6c23a" if i else "#ff8a5c", K, "#fff0a8").rect(x - 1, y - 1, 3, 1, "#59430a")
    out = ""
    for i, (x, y) in enumerate([n[0], n[1], n[4]]):
        out += s.show(Px(9, 8).frame(0, 0, 9, 8, "#ffffff").svg(x - 4, y - 4), 3.6, [(10 + i * 22, 30 + i * 22)])
    # conveyor queue running into the gate
    p.box(2, 66, 56, 7, "#22283c", K, "#59627c")
    dots = Px(70, 1)
    for x in range(0, 70, 5):
        dots.rect(x, 0, 2, 1, "#7f8aa8")
    out += s.clip(3, 69, 54, 1, s.anim([(0, "transform:translateX(0)"), (100, "transform:translateX(5px)")], .5, dots.svg(-6, 69), "steps(5)"))
    doc = Px(9, 11).box(0, 0, 9, 11, "#fdfdfb", K).rect(2, 3, 5, 1, "#8a94b5").rect(2, 5, 5, 1, "#8a94b5").rect(2, 7, 3, 1, "#8a94b5")
    row = "".join(doc.svg(-34 + i * 15, 56) for i in range(6))
    out += s.clip(0, 40, 46, 30, s.anim([(0, "transform:translateX(0)"), (100, "transform:translateX(15px)")], 1.5, row, "steps(15)"))
    g = Px(IW, IH).box(40, 38, 18, 29, "#e23b45", K, "#ff8c86").rect(43, 42, 12, 24, "#12141f")
    for i in range(3):
        g.rect(43 + i * 4 + 1, 42, 1, 9, "#aab3c6")
    g.box(42, 32, 14, 7, "#12141f", K)
    out += g.svg() + s.blink(Px(3, 3, "#7dffa8").svg(44, 34), 1.5) + s.blink(Px(3, 3, "#ff6a5a").svg(51, 34), 1.5, .75)
    return out


def _burkut(s, t, p):
    for y in range(IH):
        p.rect(0, y, IW, 1, ("#14183a", "#1f2352", "#3b2f5e", "#6b4560")[min(3, y // 20)])
    for x, y in ((7, 7), (18, 15), (49, 9), (40, 22), (11, 30), (53, 33)):
        p.dot(x, y, "#fff3c4")
    p.poly([(0, 66), (14, 50), (24, 62), (38, 46), (60, 68), (60, 78), (0, 78)], "#1a1630")
    a, b = S.flying(0), S.flying(1)
    wings = s.cycle([(a.svg((IW - a.w) // 2, 24), .5), (b.svg((IW - b.w) // 2, 24), .5)])
    return s.anim([(0, "transform:translateY(0)"), (50, "transform:translateY(-4px)"), (100, "transform:translateY(0)")], 2.6, wings, "ease-in-out")


def _circuits(s, t, p):
    p.rect(0, 0, IW, IH, "#0f4a37")
    traces = [((0, 14), (20, 14), (20, 28)), ((60, 20), (40, 20), (40, 28)), ((0, 62), (20, 62), (20, 50)), ((60, 58), (40, 58), (40, 50)), ((30, 0), (30, 28)), ((30, 78), (30, 50))]
    out = ""
    for i, tr in enumerate(traces):
        for a, b in zip(tr, tr[1:]):
            p.line(*a, *b, "#2f9e6f")
        p.rect(tr[0][0] - 1, tr[0][1] - 1, 3, 3, "#e6c23a")
        x, y = tr[1]
        out += s.blink(Px(3, 3, "#c8fff2").svg(x - 1, y - 1), 1.8, i * .3)
    for i in range(4):
        p.rect(18 + i * 7, 25, 3, 28, "#c3ccdd")
        p.rect(12, 31 + i * 5, 36, 2, "#c3ccdd")
    p.box(16, 28, 28, 22, "#1b1d28", K, "#454a60", "#0e0f17").dot(20, 32, "#ff5d6c")
    out += s.blink(Px(4, 4, "#ff5d6c").svg(8, 70), 1.2) + s.blink(Px(4, 4, "#7dffa8").svg(48, 70), 1.2, .6)
    return out


ART = {"burkut": _burkut, "circuits": _circuits, "solo-app": _solo, "otag": _otag, "futbol-vitrini": _futbol, "umay-hub": _umay, "campus-facility": _campus, "exam-gate": _exam}
LOCK = ["..kkk..", ".k...k.", ".k...k.", "kkkkkkk", "kkk.kkk", "kkk.kkk", "kkkkkkk"]


def build(t, c):
    s = Svg(W, H + 2 * GAP, 2, c["title"], c["text"] + (" Private repository." if c["private"] else ""))
    dark, a = t["name"] == "dark", c["accent"]
    p = Px(W, H, t["panel"])
    p.rect(1, H - 5, W - 2, 4, t["panel2"]).rect(0, 0, W, 3, mix(a, "#000000", .1))
    p.frame(0, 0, W, H, K).frame(1, 1, W - 2, H - 2, a).frame(2, 2, W - 4, H - 4, mix(a, "#000000", .45) if dark else mix(a, "#ffffff", .45))
    parts.corners(p, None, None)
    for x, y in ((1, 1), (W - 2, 1), (1, H - 2), (W - 2, H - 2), (2, 1), (1, 2), (W - 3, 1), (W - 2, 2), (2, H - 2), (1, H - 3), (W - 3, H - 2), (W - 2, H - 3)):
        p.dot(x, y, K)
    p.rect(IX - 1, IY - 1, IW + 2, IH + 2, K)
    x, room = 74, W - 74 - 7
    scale = 2 if font.width(c["title"], 2) <= room + 3 else 1
    font.draw(p, c["title"], x, 10, t["ink"], scale, bold=scale == 1)
    p.rect(x, 27, 26, 2, a).rect(x + 28, 27, 3, 2, a).rect(x + 33, 27, 1, 2, a)
    if c["private"]:
        q = Px(font.width("private") + 13, 11)
        q.rect(0, 0, q.w, 11, mix(a, t["panel"], .78)).art(LOCK, {"k": t["ink2"]}, 2, 1)
        font.draw(q, "private", 11, 1, t["ink2"])
        p.blit(q, W - 7 - q.w, 11)
    lines = font.wrap(c["text"], room)
    assert len(lines) <= 4, c["id"]
    for i, ln in enumerate(lines):
        font.draw(p, ln, x, 35 + i * 10, t["ink2"])
    tx = x
    for tag in c["tags"]:
        w = font.width(tag) + 8
        p.rect(tx, 77, w, 12, t["panel2"] if dark else "#fffdf7").frame(tx, 77, w, 12, t["line"]).rect(tx, 77, 3, 12, a)
        font.draw(p, tag, tx + 5, 79, t["ink"])
        tx += w + 2
    assert tx <= W - 2, c["id"]
    pic = Px(IW, IH)
    live = ART[c["id"]](s, t, pic)
    s.add(at(0, GAP, p.svg() + s.clip(IX, IY, IW, IH, at(IX, IY, pic.svg() + live))))
    return s.render()
