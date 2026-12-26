"""Social preview pictures for repositories: the project card, redrawn large at 1280x640."""
from . import cards, font, parts
from .px import Px, Svg, at, mix
from .theme import DARK

W, H = 640, 320   # shown at 2x


def build(c, repo, detail):
    """c: an entry of cards.CARDS, repo: its GitHub name, detail: technologies for the tag row."""
    s = Svg(W, H, 2, c["title"], c["text"])
    t, a = DARK, c["accent"]
    u = lambda w, h, fill=None: Px(w, h, fill)
    # a dim night Ankara behind a panel, drawn at 4 units per pixel
    sky = parts.ankara(W // 4, H // 4, t, 23, .8)
    s.add(f'<g transform="scale(4)">{sky.svg()}</g>')
    p = u(W // 2, H // 2)
    p.rect(8, 8, W // 2 - 16, H // 2 - 16, "#07060c").rect(9, 9, W // 2 - 18, H // 2 - 18, a).rect(11, 11, W // 2 - 22, H // 2 - 22, t["panel"])
    parts.corners(q := u(W // 2 - 16, H // 2 - 16).blit(p, -8, -8))
    s.add(f'<g transform="scale(2)">{q.svg(8, 8)}</g>')
    # the card's own picture, 3x
    pic = u(cards.IW, cards.IH)
    live = cards.ART[c["id"]](s, t, pic)
    s.add(at(36, 43, f'<g transform="scale(3)">{u(62, 80, "#07060c").svg(-1, -1)}{s.clip(0, 0, cards.IW, cards.IH, pic.svg() + live)}</g>'))
    x, room = 240, W - 240 - 34
    p = u(W, H)
    size = 5 if font.width(c["title"], 5) <= room else 4
    font.draw(p, c["title"], x, 52, t["ink"], size)
    p.rect(x, 104, 90, 5, a).rect(x + 97, 104, 10, 5, a).rect(x + 114, 104, 4, 5, a)
    lines = font.wrap(c["text"], room, 3)
    assert len(lines) <= 4, c["id"]
    for i, ln in enumerate(lines):
        font.draw(p, ln, x, (124 if len(lines) < 4 else 118) + i * (29 if len(lines) < 4 else 27), mix(t["ink2"], "#ffffff", .3), 3)
    tx = x
    for tag in detail:
        w = font.width(tag, 2) + 18
        p.rect(tx, 236, w, 24, t["panel2"]).frame(tx, 236, w, 24, t["line"]).rect(tx, 236, 5, 24, a)
        font.draw(p, tag, tx + 11, 240, t["ink"], 2)
        tx += w + 6
    assert tx <= W - 28, c["id"]
    font.draw(p, f"github.com/RCanYavuz/{repo}", x, 270, t["ink2"], 2)
    s.add(p)
    return s.render()
