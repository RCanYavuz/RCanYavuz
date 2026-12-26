"""Scenery shared by the scenes: walls, Ankara, desk things, boxing gear."""
import math
import random

from . import font
from .px import Px, mix
from .sprites import K


def corners(p, bg=None, border=None):
    """Dark frame with stepped pixel corners; the cut corners stay transparent."""
    w, h = p.w, p.h
    if border:
        p.frame(0, 0, w, h, border)
        for x, y in ((1, 1), (w - 2, 1), (1, h - 2), (w - 2, h - 2), (2, 1), (1, 2), (w - 3, 1), (w - 2, 2),
                     (2, h - 2), (1, h - 3), (w - 3, h - 2), (w - 2, h - 3)):
            p.dot(x, y, border)
    for a in ((0, 0), (1, 0), (2, 0), (0, 1), (0, 2)):
        for x, y in (a, (w - 1 - a[0], a[1]), (a[0], h - 1 - a[1]), (w - 1 - a[0], h - 1 - a[1])):
            p.d[y][x] = bg
    return p


def corner_mask(w, h):
    """A border overlay so animated layers cannot spill over the frame."""
    p = Px(w, h)
    p.frame(0, 0, w, h, K)
    return p


def planks(p, x, y, w, h, t, seed=3):
    r = random.Random(seed)
    j, row = y, 0
    while j < y + h:
        rh = 5 + min(row, 4)
        p.rect(x, j, w, rh, t["floor"]).rect(x, j, w, 1, t["gap"])
        i = x - r.randrange(40)
        while i < x + w:
            L = r.randrange(38, 70)
            c = r.choice([t["floor"], t["floor2"], t["floor2"], mix(t["floor"], t["gap"], .2)])
            for b in range(j + 1, min(j + rh, y + h)):
                for a in range(max(i + 1, x), min(i + L, x + w)):
                    p.dot(a, b, c)
            for _ in range(3):  # wood grain
                a = i + r.randrange(4, L - 8)
                b = j + r.randrange(2, rh)
                if b < y + h:
                    for q in range(r.randrange(4, 12)):
                        if x <= a + q < x + w:
                            p.dot(a + q, b, mix(c, t["floor3"], .55))
            for b in range(j, min(j + rh, y + h)):
                if x <= i < x + w:
                    p.dot(i, b, t["gap"])
            i += L
        j += rh
        row += 1


def bricks(p, x, y, w, h, t, seed=5):
    r = random.Random(seed)
    p.rect(x, y, w, h, t["mortar"])
    for row, j in enumerate(range(y, y + h, 5)):
        for i in range(x - (row % 2) * 6, x + w, 12):
            c = r.choice([t["brick"], t["brick"], t["brick2"], t["brick3"]])
            for b in range(j, min(j + 4, y + h)):
                for a in range(max(i, x), min(i + 11, x + w)):
                    p.dot(a, b, mix(c, "#ffffff", .06) if b == j else c)


def ankara(w, h, t, seed=11, density=1.0):
    """Sky, hills with the castle, blocks of flats and Atakule."""
    p, r = Px(w, h), random.Random(seed)
    n = len(t["sky"])
    edges = [0, .34, .56, .72, .85, .94, 1.01]
    for y in range(h):
        k = y / h
        i = next(i for i in range(n) if k < edges[i + 1])
        p.rect(0, y, w, 1, t["sky"][i])
        if i + 1 < n and edges[i + 1] - k < 1.6 / h:   # dithered band edge
            for x in range((y % 2), w, 2):
                p.dot(x, y, t["sky"][i + 1])
    dark = t["name"] == "dark"
    if dark:
        for _ in range(int(w * h / 95 * density)):
            p.dot(r.randrange(w), r.randrange(int(h * .62)), r.choice(["#59649c", "#7d8ac0", "#cfe0ff"]))
    # hills
    for x in range(w):
        a = h * .74 - 5 * math.sin(x / w * 3.4 + .4) - 2 * math.sin(x / 9)
        p.rect(x, round(a), 1, h, t["hill"])
        if r.random() < .16:
            p.dot(x, round(a) + r.randrange(1, 6), t["lit"][0] if dark else t["hill2"])
    # castle on its hill
    cx, cy = int(w * .27), round(h * .58)
    p.poly([(cx - 17, h), (cx - 10, cy + 6), (cx - 6, cy + 4), (cx + 9, cy + 4), (cx + 15, cy + 8), (cx + 22, h)], t["hill2"])
    c, d = t["tower"], mix(t["tower"], t["hill2"], .5)
    p.rect(cx - 7, cy + 1, 17, 4, d)
    for i in (-8, -1, 7):
        p.rect(cx + i, cy - 2, 5, 7, c).rect(cx + i, cy - 3, 1, 1, c).rect(cx + i + 2, cy - 3, 1, 1, c).rect(cx + i + 4, cy - 3, 1, 1, c)
        p.dot(cx + i + 2, cy + 1, t["lit"][0])
    p.rect(cx + 1, cy - 8, 1, 5, d).rect(cx + 2, cy - 8, 3, 2, "#e0394a")
    # Atakule
    ax, top = int(w * .73), round(h * .34)
    p.rect(ax - 1, top, 3, h, c).rect(ax + 1, top, 1, h, d)
    p.rect(ax, top - 8, 1, 9, c).dot(ax, top - 9, "#ff5d5d")
    p.rect(ax - 3, top + 1, 7, 1, c).rect(ax - 5, top + 2, 11, 2, c).rect(ax - 6, top + 4, 13, 1, t["lit"][2] if dark else d)
    p.rect(ax - 5, top + 5, 11, 1, d).rect(ax - 3, top + 6, 7, 1, d)
    # blocks of flats
    for lay in (0, 1):
        x = -r.randrange(5)
        while x < w:
            bw = r.randrange(8, 14)
            bh = round(h * (r.uniform(.12, .25) if lay else r.uniform(.2, .33)))
            if lay == 0 and abs(x + bw / 2 - ax) < 9:
                bh = round(h * .14)
            col = t["bld"][lay] if lay else t["bld"][2]
            y0 = h - bh
            p.rect(x, y0, bw, bh, col).rect(x, y0, bw, 1, mix(col, "#ffffff", .1)).rect(x + bw - 1, y0, 1, bh, mix(col, "#000000", .2))
            if r.random() < .5:
                p.rect(x + 2, y0 - 2, 3, 2, col)
            else:
                p.rect(x + bw - 3, y0 - 4, 1, 4, col)
            for wy in range(y0 + 2, h - 1, 3):
                for wx in range(x + 2, x + bw - 2, 3):
                    q = r.random()
                    if q < (.42 if dark else .8):
                        p.dot(wx, wy, r.choice(t["lit"]))
                    elif dark:
                        p.dot(wx, wy, mix(col, "#000000", .3))
            x += bw + r.randrange(0, 2)
    return p


MOON = ["....mmmmm....", "..mmmmmmmmm..", ".mmmmnmmmmmm.", ".mmmnnmmmmmm.", "mmmmmmmmmnmmm", "mmmmmmmmnnnmm", "mmnmmmmmmnmmm",
        "mmmmmmmmmmmmm", "mmmmmnmmmmmmm", ".mmmmmmmmnmm.", ".mmmmmmmmmmm.", "..mmmmmmmmm..", "....mmmmm...."]


def moon():
    return Px(13, 13).art(MOON, {"m": "#fff0bd", "n": "#e8d08e"})


def sun():
    return Px(13, 13).art(MOON, {"m": "#fff3b0", "n": "#ffe98a"})


def cloud(c, c2, w=22):
    p = Px(w, 8)
    p.oval(w * .3, 5, w * .24, 3, c).oval(w * .55, 4, w * .26, 4, c).oval(w * .78, 5.5, w * .2, 2.5, c)
    return p.rect(3, 6, w - 6, 1, c2).rect(5, 7, w - 10, 1, c2)


def plane(t):
    """Small airliner heading right."""
    w, s = ("#e8eefc", "#9aa8cc") if t["name"] == "dark" else ("#ffffff", "#9fb0c4")
    rows = ["..r..............", "..rr.............", "..wwr....ww......", "..wwwwwwwwwwwwww.", ".wwbwbwbwbwbwwbbw",
            "...sssswwwwssss..", ".......wwws......", "......wwws.......", ".....wws........."]
    return Px(17, 9).art(rows, {"w": w, "s": s, "r": "#e0394a", "b": "#5b7fb8"})


def neon(p, text, x, y, face, halo, scale=2):
    """Text with a one-pixel tube halo."""
    q = Px(font.width(text, scale) + 6, 10 * scale + 8)
    font.draw(q, text, 3, 3 * scale + 1, face, scale)
    q.outline(halo)
    return p.blit(q, x - 3, y - 3 * scale - 1)


def glove(c="#e23b45", flip=False):
    """Boxing glove hanging fingers-down with its laces up. 13x17"""
    rows = [
        "...kkkkkk....", "..kwwwwwwk...", "..kwtwwtwk...", "..kwwttwwk...", "..krrrrrrkk..", ".krRRrrrrrrk.",
        ".kRRrrrrrkrrk", "krRrrrrrrkrrk", "krRrrrrrrkrrk", "krrrrrrrrkrdk", "krrrrrrrdkrdk", "krrrrrrrdkdk.",
        "krrrrrrddkk..", ".krrrrddddk..", ".kdrrddddk...", "..kddddkk....", "...kkkk......",
    ]
    pal = {"k": K, "w": "#f1f1f4", "t": "#9aa2b4", "r": c, "R": mix(c, "#ffffff", .4), "d": mix(c, "#000000", .32)}
    return Px(13, 17).art(rows, pal, flip=flip)


def heavy_bag(w=20, h=52, c="#a8323b"):
    """Bag with straps; drawn with its top centre at (w/2, 0)."""
    p = Px(w, h)
    d, l = mix(c, "#000000", .35), mix(c, "#ffffff", .22)
    p.rect(0, 2, w, h - 4, K).rect(2, 0, w - 4, h, K).rect(1, 1, w - 2, h - 2, K)
    p.rect(1, 2, w - 2, h - 4, c).rect(3, 1, w - 6, h - 2, c)
    p.rect(w - 5, 2, 4, h - 4, d).rect(3, 3, 2, h - 6, l).rect(5, 4, 1, h - 8, mix(c, l, .5))
    for y in (5, h - 13):
        p.rect(1, y, w - 2, 4, "#23242e").rect(3, y, 2, 4, "#4d5166").rect(1, y + 4, w - 2, 1, d)
    return p


def chain(n):
    p = Px(3, n)
    for y in range(n):
        p.dot(1, y, "#aab3c6" if y % 3 else "#5d6478")
        if y % 3 == 1:
            p.dot(0, y, "#6d758a").dot(2, y, "#6d758a")
    return p


def tea():
    """Tulip-shaped tea glass on a saucer. 9x9"""
    rows = [".kwwwwwk.", ".kaaAAak.", "..kaAak..", "..kaAak..", ".kaaAAak.", ".kaaaAak.", "..kaaak..", "kwwwwwrrk", ".kkkkkkk."]
    return Px(9, 9).art(rows, {"k": K, "w": "#eef4fb", "a": "#b5381c", "A": "#ff8b45", "r": "#d8444e"})


def headphones():
    """Blue over-ear headphones. 15x14"""
    rows = ["....kkkkkkk....", "..kkbbbbbbbkk..", ".kbbBBBBBBbbbk.", ".kbBkkkkkkkbbk.", "kbBk.......kbbk", "kbBk.......kbbk",
            "kddk.......kddk", "kBbdk.....kdbbk", "kBbdk.....kdbbk", "kBbdk.....kdbbk", "kbbdk.....kdbbk", ".kkkk.....kkkk."]
    return Px(15, 12).art(rows, {"k": K, "b": "#2468e0", "B": "#6fa8ff", "d": "#2a2f3f"})


def plant(t):
    p = Px(19, 28)
    g, G, d = "#2f8a55", "#5cc27c", "#1d5c3b"
    for a, L in ((-80, 15), (-105, 15), (-55, 14), (-130, 13), (-30, 11), (-155, 10)):
        r = math.radians(a)
        x, y = 9 + L * math.cos(r), 18 + L * math.sin(r)
        p.line(9, 18, x, y, g, 3).line(9, 18, x, y, G if a < -90 else d)
    p.outline(K)
    p.box(4, 18, 11, 3, "#d2694a", K, "#ec8c67").box(5, 20, 9, 8, "#b65338", K, None, "#8c3c29").rect(6, 21, 1, 5, "#d2694a")
    return p
