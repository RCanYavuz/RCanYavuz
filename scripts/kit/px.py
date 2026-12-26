"""A tiny pixel canvas that turns into compact SVG paths.

One canvas cell is one SVG user unit, so all coordinates stay short integers.
"""
import math


def mix(a, b, t):
    """Blend two #rrggbb colours; t=0 gives a, t=1 gives b."""
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(pa, pb))


class Px:
    def __init__(self, w, h, fill=None):
        self.w, self.h = w, h
        self.d = [[fill] * w for _ in range(h)]

    # -- drawing ---------------------------------------------------------
    def dot(self, x, y, c):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            self.d[y][x] = c
        return self

    def get(self, x, y):
        return self.d[y][x] if 0 <= x < self.w and 0 <= y < self.h else None

    def rect(self, x, y, w, h, c):
        for j in range(max(0, y), min(self.h, y + h)):
            for i in range(max(0, x), min(self.w, x + w)):
                self.d[j][i] = c
        return self

    def frame(self, x, y, w, h, c):
        self.rect(x, y, w, 1, c).rect(x, y + h - 1, w, 1, c)
        return self.rect(x, y, 1, h, c).rect(x + w - 1, y, 1, h, c)

    def box(self, x, y, w, h, c, o, hi=None, lo=None):
        """Outlined block with an optional lit top edge and shaded bottom edge."""
        self.rect(x, y, w, h, o).rect(x + 1, y + 1, w - 2, h - 2, c)
        if hi:
            self.rect(x + 1, y + 1, w - 2, 1, hi)
        if lo:
            self.rect(x + 1, y + h - 2, w - 2, 1, lo)
        return self

    def poly(self, pts, c):
        ys = [p[1] for p in pts]
        for y in range(math.floor(min(ys)), math.ceil(max(ys)) + 1):
            yc, xs = y + .5, []
            for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
                if (y1 <= yc) != (y2 <= yc):
                    xs.append(x1 + (yc - y1) * (x2 - x1) / (y2 - y1))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]):
                for x in range(math.ceil(a - .5), math.ceil(b - .5)):
                    self.dot(x, y, c)
        return self

    def oval(self, cx, cy, rx, ry, c):
        for y in range(math.floor(cy - ry), math.ceil(cy + ry) + 1):
            for x in range(math.floor(cx - rx), math.ceil(cx + rx) + 1):
                if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1:
                    self.dot(x, y, c)
        return self

    def line(self, x1, y1, x2, y2, c, t=1):
        """Line with thickness t (round ends when t > 1)."""
        if t > 1:
            r = t / 2
            for y in range(math.floor(min(y1, y2) - r), math.ceil(max(y1, y2) + r) + 1):
                for x in range(math.floor(min(x1, x2) - r), math.ceil(max(x1, x2) + r) + 1):
                    px, py = x + .5, y + .5
                    L = (x2 - x1) ** 2 + (y2 - y1) ** 2 or 1
                    k = max(0, min(1, ((px - x1) * (x2 - x1) + (py - y1) * (y2 - y1)) / L))
                    if math.hypot(px - x1 - k * (x2 - x1), py - y1 - k * (y2 - y1)) <= r:
                        self.dot(x, y, c)
            return self
        n = max(abs(x2 - x1), abs(y2 - y1), 1)
        for i in range(int(n) + 1):
            self.dot(round(x1 + (x2 - x1) * i / n), round(y1 + (y2 - y1) * i / n), c)
        return self

    def art(self, rows, pal, x=0, y=0, flip=False):
        """Draw rows of characters; characters missing from pal are transparent."""
        for j, r in enumerate(rows):
            for i, ch in enumerate(reversed(r) if flip else r):
                if ch in pal:
                    self.dot(x + i, y + j, pal[ch])
        return self

    def blit(self, o, x=0, y=0, flip=False):
        for j in range(o.h):
            for i in range(o.w):
                c = o.d[j][o.w - 1 - i if flip else i]
                if c:
                    self.dot(x + i, y + j, c)
        return self

    # -- whole-canvas effects ---------------------------------------------
    def outline(self, c):
        """Put a 1px outline around everything already drawn."""
        add = [(x, y) for y in range(self.h) for x in range(self.w)
               if not self.d[y][x] and any(
                   self.get(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
        for x, y in add:
            self.d[y][x] = c
        return self

    def rim(self, base, lit, dx=-1, dy=-1):
        """Recolour base pixels whose neighbour towards the light is empty."""
        hit = [(x, y) for y in range(self.h) for x in range(self.w) if self.d[y][x] == base
               and (not self.get(x + dx, y) or not self.get(x, y + dy))]
        for x, y in hit:
            self.d[y][x] = lit
        return self

    # -- output -------------------------------------------------------------
    def svg(self, x=0, y=0):
        """Greedy rectangle merge, one <path> per colour."""
        used = [[False] * self.w for _ in range(self.h)]
        paths = {}
        for j in range(self.h):
            row, i = self.d[j], 0
            while i < self.w:
                c = row[i]
                if not c or used[j][i]:
                    i += 1
                    continue
                e = i
                while e < self.w and row[e] == c and not used[j][e]:
                    e += 1
                b = j + 1
                while b < self.h and all(
                        self.d[b][k] == c and not used[b][k] for k in range(i, e)):
                    for k in range(i, e):
                        used[b][k] = True
                    b += 1
                w = e - i
                paths.setdefault(c, []).append(f"M{i + x} {j + y}h{w}v{b - j}h-{w}z")
                i = e
        return "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in paths.items())


class Svg:
    """Collects markup and only the CSS that is used."""

    def __init__(self, w, h, scale, title, desc):
        self.w, self.h, self.scale = w, h, scale
        self.title, self.desc = title, desc
        self.body, self.css, self.defs, self.n = [], {}, {}, 0

    def add(self, *parts):
        self.body.extend(p.svg() if isinstance(p, Px) else p for p in parts)
        return self

    def rule(self, key, text):
        self.css[key] = text

    def anim(self, frames, dur, body, timing="steps(1,end)", delay=0, base="", attrs=""):
        """Wrap body in a group animated through frames: [(percent, css), ...]."""
        k = "".join(f"{p:g}%{{{c}}}" for p, c in frames)
        name = next((n for n, t in self.css.items() if t == f"@keyframes {n}{{{k}}}"), None)
        if not name:
            self.n += 1
            name = f"k{self.n}"
            self.rule(name, f"@keyframes {name}{{{k}}}")
        dl = f" {-delay:g}s" if delay else ""
        style = f"{base}{';' if base else ''}animation:{name} {dur:g}s {timing}{dl} infinite"
        cls = next((c[1:] for c, t in self.css.items() if t == f"{c}{{{style}}}"), None)
        if not cls:
            self.n += 1
            cls = f"a{self.n}"
            self.rule("." + cls, f".{cls}{{{style}}}")
        return f'<g class="{cls}"{attrs}>{body}</g>'

    def cycle(self, shots, delay=0):
        """Frame animation. shots: [(svg, seconds), ...]; the first one is the still.

        A picture that returns several times is written only once.
        """
        total, t, spans = sum(sec for _, sec in shots), 0, {}
        for body, sec in shots:
            spans.setdefault(body, []).append((round(100 * t / total, 2), round(100 * (t + sec) / total, 2)))
            t += sec
        out = []
        for i, (body, on) in enumerate(spans.items()):
            if not body:
                continue
            fr = {0: 0}
            for a, b in on:
                fr[a] = 1
                fr[b] = 0
            fr[100] = 1 if on[-1][1] >= 100 else 0
            fr = [(p, f"opacity:{v}") for p, v in sorted(fr.items())]
            out.append(self.anim(fr, total, body, delay=delay, base="opacity:0" if i else ""))
        return "".join(out)

    def show(self, body, dur, on, delay=0, still=False):
        """Visible only in the windows on=[(from%, to%), ...]."""
        fr = [(0, "opacity:0")]
        for a, b in on:
            fr = [f for f in fr if f[0] != a] + [(a, "opacity:1"), (b, "opacity:0")]
        return self.anim(sorted(fr), dur, body, delay=delay, base="" if still else "opacity:0")

    def blink(self, body, dur=2, delay=0, low=.2, duty=50):
        return self.anim([(0, "opacity:1"), (duty, f"opacity:{low:g}"), (100, f"opacity:{low:g}")],
                         dur, body, delay=delay)

    def glow(self, cx, cy, rx, ry, c, op=.12, steps=4):
        """Stepped pixel glow: stacked translucent ovals."""
        out = []
        for i in range(steps):
            k = 1 - i / steps
            p = Px(int(2 * rx * k) + 3, int(2 * ry * k) + 3)
            p.oval(p.w / 2, p.h / 2, rx * k, ry * k, c)
            out.append(p.svg(int(cx - p.w / 2), int(cy - p.h / 2)))
        return "".join(f'<g opacity="{op:g}">{o}</g>' for o in out)

    def clip(self, x, y, w, h, body):
        self.n += 1
        i = f"c{self.n}"
        self.defs[i] = f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
        return f'<g clip-path="url(#{i})">{body}</g>'

    def render(self):
        css = "".join(self.css.values()) + \
            "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
        esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w * self.scale:g}" '
                f'height="{self.h * self.scale:g}" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'shape-rendering="crispEdges"><title>{esc(self.title)}</title>'
                f'<desc>{esc(self.desc)}</desc><style>{css}</style>'
                f'<defs>{"".join(self.defs.values())}</defs>{"".join(self.body)}</svg>\n')


def at(x, y, body):
    if isinstance(body, Px):
        return body.svg(x, y)
    return f'<g transform="translate({x} {y})">{body}</g>'
