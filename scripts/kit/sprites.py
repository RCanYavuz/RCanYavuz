"""Original pixel characters: Rıza, BÜRKÜT the golden eagle and four helpers."""
import math

from .px import Px, mix

K = "#0b0a10"  # shared outline

# --------------------------------------------------------------------------
# Rıza, front view
# --------------------------------------------------------------------------
FACE_PAL = {
    "k": K, "h": "#1b1416", "i": "#2c2224", "H": "#4a3a3b",      # hair
    "f": "#5b4037",                                              # faded sides
    "s": "#dfa27c", "L": "#f0bd96", "S": "#bf7f5e", "T": "#a4664b",  # skin
    "b": "#2f1f1b", "B": "#4b322a", "m": "#3b2822",              # beard, moustache
    "w": "#f7f1ea", "e": "#2b1a14", "r": "#b9655c",              # eyes, lips
    "g": "#11131b", "G": "#6fa6d8", "c": "#dff0ff",              # sunglasses
}
LEATHER = {"o": K, "d": "#15161e", "m": "#22242f", "l": "#363a4a", "h": "#5a6178", "x": "#7f88a3"}
SWEATER = "#101222"


SKIN,LIT,SH,DK="#d99877","#ecb393","#bf7d5f","#995c47"
BLUSH="#d58d70"
HAIR,HAIR2,HAIR3,FADE="#15111a","#2b242d","#48404a","#5b4644"
BEARD,BEARD2,MOUS,STUB="#38241f","#5d3b2c","#6b4534","#96664f"

def head(shut=False, shades=False):
    p=Px(35,40)
    p.oval(5,21,2,3.4,SKIN).oval(30,21,2,3.4,SKIN)
    p.line(4,19,4,23,SH).line(30,19,30,23,SH)
    # broad face, full cheeks, high forehead
    p.poly([(8,6),(27,6),(29,10),(30,17),(30,25),(29,30),(25,35),(21,37),(14,37),(10,35),(6,30),(5,25),(5,17),(6,10)],SKIN)
    p.poly([(12,9),(22,9),(21,12),(13,12)],LIT)
    p.line(28,15,28,25,SH).line(29,18,29,24,SH)
    p.rect(8,23,4,1,BLUSH).rect(9,22,2,1,BLUSH).rect(24,23,4,1,BLUSH).rect(25,22,2,1,BLUSH)
    # faded sides down to the ears
    p.poly([(5,9),(8,8),(7,13),(7,18),(5,19)],FADE).poly([(30,9),(27,8),(28,13),(28,18),(30,19)],FADE)
    # hair: swept up and back, the volume to one side, temples receding
    p.poly([(5,13),(5,8),(7,5),(12,4),(17,2),(22,0),(28,0),(32,2),(34,6),(32,6),(32,12),(30,15),
            (29,11),(27,9),(25,8),(21,9),(16,7),(11,7),(10,7),(7,9)],HAIR)
    for a,b,c,d in ((11,6,17,3),(15,6,23,2),(20,6,28,3),(25,7,30,5),(8,6,11,4)):
        p.line(a,b,c,d,HAIR2)
    p.line(18,3,24,1,HAIR3).line(25,4,29,4,HAIR3)
    # thick dark brows, straight, a little knit
    p.rect(9,15,5,2,HAIR).rect(8,16,2,1,HAIR).rect(14,16,2,2,HAIR)
    p.rect(21,15,5,2,HAIR).rect(25,16,2,1,HAIR).rect(19,16,2,2,HAIR)
    p.rect(17,15,1,3,SH)
    # heavy-lidded brown eyes
    for x in (9,21):
        if shut:
            p.rect(x,19,5,1,DK)
        else:
            p.rect(x,18,5,1,"#4a2a22").rect(x,19,5,1,"#efe2d8").rect(x+1,19,3,1,"#4b291a").dot(x+2,19,"#160c0a")
            p.rect(x+1,20,3,1,SH)
    # broad nose with a round tip
    p.line(16,18,16,22,LIT).line(19,19,19,22,SH)
    p.rect(15,22,6,3,SKIN).rect(16,22,3,2,LIT).rect(14,23,1,2,SH).rect(21,23,1,2,SH)
    p.rect(15,25,6,1,DK).rect(17,25,2,1,SH)
    # beard: clean upper cheeks, a slanted line from the ears to the moustache
    p.poly([(5,22),(7,23),(8,27),(11,28),(13,27),(22,27),(24,28),(27,27),(28,23),(30,22),(30,28),(28,33),(24,38),(20,40),(15,40),(11,38),(7,33),(5,28)],BEARD)
    for x,y in ((8,28),(9,29),(10,28),(25,28),(26,27),(24,29),(27,25),(7,26)):
        p.dot(x,y,STUB)
    p.poly([(12,28),(15,26),(17,27),(18,27),(20,26),(23,28),(24,31),(21,29),(14,29),(11,31)],MOUS)
    p.rect(14,29,8,1,"#8e4c45").rect(14,30,8,1,"#cf8577").rect(15,31,6,1,"#b96d62")
    for x,y in ((10,33),(13,34),(17,33),(22,34),(25,32),(15,36),(20,36),(18,38),(12,37),(23,37),(16,35),(19,34),(9,31),(26,30)):
        p.dot(x,y,BEARD2)
    if shades:
        for x in (10,20):
            p.rect(x,5,6,3,"#11131b").dot(x+1,5,"#8fc4ee").dot(x+2,6,"#8fc4ee")
        p.rect(16,6,4,1,"#11131b")
    return p.outline(K)


def torso():
    """Shoulders and chest of the leather jacket, arms drawn separately. 54x34"""
    p, c = Px(54, 34), LEATHER
    p.poly([(19, 1), (35, 1), (46, 6), (51, 12), (53, 34), (1, 34), (3, 12), (8, 6)], c["m"])
    # quilted shoulder panels
    p.poly([(9, 6), (18, 2), (19, 7), (8, 11)], c["l"]).poly([(45, 6), (36, 2), (35, 7), (46, 11)], c["l"])
    for i in range(3):
        p.line(9 + i * 3, 7 - i, 9 + i * 3, 10 - i, c["d"]).line(44 - i * 3, 7 - i, 44 - i * 3, 10 - i, c["d"])
    p.line(8, 5, 18, 1, c["h"]).line(36, 1, 45, 5, c["h"])
    # sweater, neck and open zip
    p.poly([(21, 0), (33, 0), (32, 34), (23, 34)], SWEATER)
    p.poly([(22, 0), (32, 0), (28, 6), (26, 6)], "#b87857").poly([(24, 0), (30, 0), (27, 4)], "#8f5842")
    p.line(21, 3, 26, 7, "#23263c").line(32, 3, 27, 7, "#23263c")
    p.line(27, 8, 27, 12, "#8e97ad").dot(27, 13, "#d8dfec")
    for y in range(6, 34):
        p.dot(22, y, c["x"] if y % 2 else c["l"]).dot(32, y, c["x"] if y % 2 else c["l"])
    # collar
    p.poly([(17, 0), (22, 0), (24, 9), (18, 6)], c["l"]).poly([(37, 0), (32, 0), (30, 9), (36, 6)], c["l"])
    p.line(17, 0, 18, 5, c["h"]).line(37, 0, 36, 5, c["h"])
    # chest pockets with flaps
    for x in (11, 35):
        p.rect(x, 14, 8, 1, c["h"]).rect(x, 15, 8, 3, c["l"]).rect(x, 18, 8, 1, c["d"]).dot(x + 4, 17, c["x"])
        p.rect(x, 19, 1, 8, c["d"]).rect(x + 7, 19, 1, 8, c["d"])
    return p.outline(c["o"])


def arm(up=0):
    """Left arm reaching to the keyboard, hand at the bottom. 18x24"""
    p, c = Px(18, 24), LEATHER
    p.line(5, 5, 4, 13, c["m"], 8).line(4, 13, 11, 17 - up, c["m"], 7)
    p.line(3, 4, 2, 11, c["l"], 2).line(2, 13, 8, 18 - up, c["d"], 2)
    p.line(2, 4, 1, 10, c["h"]).line(5, 12, 10, 14 - up, c["l"]).dot(6, 11, c["h"])
    p.line(11, 14 - up, 10, 19 - up, c["h"], 1)
    p.poly([(11, 14 - up), (15, 15 - up), (17, 18 - up), (16, 21 - up), (11, 20 - up)], FACE_PAL["s"])
    p.line(12, 15 - up, 15, 16 - up, FACE_PAL["L"]).dot(13, 20 - up, FACE_PAL["S"]).dot(15, 20 - up, FACE_PAL["S"])
    return p.outline(K)


# --------------------------------------------------------------------------
# BÜRKÜT, the golden eagle (faces left)
# --------------------------------------------------------------------------
EAGLE_PAL = {
    "k": "#120a08", "g": "#e2a23a", "G": "#ffd069", "o": "#b9752a", "n": "#7d4a24", "m": "#9c6230",
    "D": "#4a2a18", "d": "#613820", "c": "#c98a45", "y": "#ffc83d", "Y": "#fff0a8", "b": "#3b3f4c",
    "B": "#6b7284", "w": "#fff6d8", "e": "#1a0d08",
}
EAGLE = [
    "...........kkkkkkk..........",
    ".........kkGGGGgggkk........",
    ".......kkGGGGggggGggk.......",
    ".....kkkkkkGgggggGGggk......",
    "...kkyyyykkkkggggggGggk.....",
    "..kyYYyyykwekoggggggGggk....",
    ".kyyyyyyykeekoggggGggGok....",
    ".kBByyyyyykkggggggGGggok....",
    ".kBbkkkyykkgggggGggGgook....",
    ".kbbk..kkoggggggGGggogok....",
    ".kbk....koogggGggGgoogok....",
    "..k.....kmogogGGgogoonnkk...",
    "......kmcmogoggogognnnndk...",
    ".....kmcmmcmoogoonnndnnddk..",
    "....kcmmcmmcmmonnnndnnddnk..",
    "....kmcmmcmmcmnnnddnnddnndk.",
    "...kcmmcmmcmmmnnddnnddnndDk.",
    "...kmmcmmcmmcnnddnnddnnddDk.",
    "...kmcmmcmmcmnndnnddnnddnDDk",
    "...kmmcmmcmmmndnnddnnddnDdDk",
    "...kmcmmcmmcmnnnddnnddnDdDDk",
    "...kmmcmmcmmnnnddnnddnDdDDDk",
    "....kmmcmmcmnnddnnddnDdDDDk.",
    "....kmcmmcmmnnnnddnnDdDDDDk.",
    ".....kmmcmmcnnnddnnDdDDDDk..",
    "......kmmcmmmnnnnnDdDDDDDk..",
    ".......kkmmcmnkknDdDDDDDk...",
    ".........kkmmk.kkDdDDDDDk...",
    "........kkyykkkyykkDDDDDk...",
    ".......kyykyykyykyykDdDDk...",
    ".......kk.kkkkk.kkkkDDDDk...",
    "....................kDdDDk..",
    "....................kdDDDk..",
    ".....................kkkk...",
]


def eagle(shut=False, look=False):
    rows = list(EAGLE)
    if shut:
        rows[5] = rows[5].replace("wek", "ook")
        rows[6] = rows[6].replace("eek", "kkk")
    if look:  # head turned over the shoulder
        for i in range(12):
            rows[i] = (rows[i][::-1] + "...")[2:30]
    return Px(28, 34).art(rows, EAGLE_PAL)


def eagle_wing(n):
    """Raised wing behind the perched bird. 26x30; n is the lift 0..1."""
    p, c = Px(30, 34), EAGLE_PAL
    root = (3, 30)
    for i, (a, L) in enumerate(((78, 27), (68, 29), (57, 29), (46, 27), (35, 24), (24, 20), (13, 16))):
        a = math.radians(a * (.55 + .45 * n))
        x, y = root[0] + L * math.cos(a), root[1] - L * math.sin(a)
        p.line(*root, x, y, c["D"] if i % 2 else c["d"], 4)
        p.line(*root, root[0] + (x - root[0]) * .72, root[1] + (y - root[1]) * .72, c["n"], 4)
    for i, a in enumerate((74, 58, 42, 26)):
        a = math.radians(a * (.55 + .45 * n))
        p.line(*root, root[0] + 14 * math.cos(a), root[1] - 14 * math.sin(a), c["m"] if i % 2 else c["c"], 3)
    return p.outline(c["k"])


FLY_BODY = [
    "......................kkkkk.....",
    "....................kkgGGGgkk...",
    "kkkkk..........kkkkkggGGGogwkkk.",
    "kDdDdkkk...kkkkmmnnngggGggekyyyk",
    ".kDDdDddkkkmmnnnmnnnmgggggkkkkbk",
    ".kdDDdDdnnmmcmmcmmcnmmggggk..kk.",
    "kDdDdkknnnmcmmcmmcmmmcmggk......",
    "kkkkk..kkknnmmcmmcmmcmkkk.......",
    "..........kkkyymmmmkkk..........",
    ".............kykkkk.............",
]


def flying(phase):
    """Eagle in flight, facing right. phase: 0 up, 1 level, 2 down, 3 level. 40x44"""
    p, c = Px(40, 44), EAGLE_PAL
    by = 18 + (0, 1, 0, -1)[phase]

    def wing(rx, ry, angs, lens, dark):
        for i, (a, L) in enumerate(zip(angs, lens)):
            a = math.radians(a)
            x, y = rx + L * math.cos(a), ry - L * math.sin(a)
            w.line(rx, ry, x, y, (c["D"] if dark or i % 2 else c["d"]), 3)
            k = .7
            w.line(rx, ry, rx + (x - rx) * k, ry + (y - ry) * k, c["d"] if dark else c["n"], 3)
            if not dark:
                w.line(rx, ry, rx + (x - rx) * .42, ry + (y - ry) * .42, c["m"] if i % 2 else c["c"], 3)

    sets = {0: ((100, 111, 122, 133, 144), (20, 19, 18, 15, 12)),
            1: ((150, 158, 166, 174, 182), (19, 20, 18, 16, 13)),
            2: ((250, 240, 230, 220, 209), (20, 19, 17, 14, 12)),
            3: ((195, 188, 181, 174, 167), (18, 19, 18, 16, 13))}
    angs, lens = sets[phase]
    w = Px(40, 44)
    wing(22, by + 4, [a - 14 for a in angs], [n - 2 for n in lens], True)
    p.blit(w.outline(c["k"]))
    p.art(FLY_BODY, c, 4, by)
    w = Px(40, 44)
    wing(19, by + 4, angs, lens, False)
    return p.blit(w.outline(c["k"]))


# --------------------------------------------------------------------------
# Helpers. Four animals of our own, none of them anybody's logo.
# --------------------------------------------------------------------------
HOG_PAL = {"k": K, "q": "#4b3a5e", "Q": "#6d5688", "u": "#33d6b8", "U": "#c8fff2", "f": "#f0c79a",
           "F": "#d79f70", "e": "#17101c", "w": "#fff", "n": "#1d1420", "r": "#ee8f83"}
HOG = [  # hedgehog with LED-tipped spines
    ".....k..k..k.........",
    "...kkukkukkukk.......",
    "..kuqQkqQkqQkukk.....",
    ".kkqQqqQqqQqqQkukk...",
    "kuqQqqQqqQqqQqqkkkk..",
    ".kqqqQqqQqqQqqffffk..",
    "kuqQqqQqqQqqQffwefFk.",
    ".kqqQqqQqqQqffffeeffkk",
    "kuqqqqQqqQqqffffffffnn",
    ".kqQqqqqQqqfffrrffffkk",
    "..kqqQqqqqfffffffffk.",
    "...kkkFffffffffkkkk..",
    ]
HOG_LEGS = (["....kFFk...kFFk......", "....kkkk...kkkk......"],
            ["...kFFk.....kFFk.....", "...kkkk.....kkkk....."])

COON_PAL = {"k": K, "g": "#7d8797", "G": "#a8b2c1", "d": "#3a4150", "w": "#f3f6fa", "e": "#10131b",
            "n": "#14161e", "t": "#565f70", "p": "#d99a9a", "a": "#ffb84d", "E": "#ffffff"}
COON = [  # raccoon with an amber scarf, walking right
    "................kk....kk..",
    "...............kGgk..kgGk.",
    "...............kgpgkkgpgk.",
    "..kkk.........kgGGGGGGggk.",
    ".kGGGk.......kgGGgggGGGggk",
    ".kttttk......kwwwdgdwwwwgk",
    "kGGGGGk.....kwdddddwdddwwk",
    "ktttttk.kkkkkwddEedwdEedwk",
    "kGGGGGkkgGGGgkddeedwdeedk.",
    ".kttttkgGGGGGgkwddwwwddwk.",
    ".kGGGGGgGGGGGggkwwwnnwwk..",
    "..kttttgGGgggggakkkkkkkk..",
    "...kkkgggggggggaaaaaak....",
    ".....kggggggggggaakk......",
]
COON_LEGS = ([".....kddkk.kddkkddk.......", ".....kkkk..kkkkkkkk......."],
             ["....kddk..kddk.kddk.......", "....kkkk..kkkk.kkkk......."])

JELLY_PAL = {"k": "#23103a", "j": "#b06cf0", "J": "#d9a8ff", "v": "#8a48d0", "W": "#fbeaff",
             "e": "#1d0b30", "m": "#ff9ecb", "a": "#ff8fc6"}
JELLY = [
    "....kkkkkkkk....",
    "..kkJJJJjjjjkk..",
    ".kJJWWJjjjjjjvk.",
    ".kJWWJjjjjjjjvk.",
    "kJJWJjjjjjjjjjvk",
    "kJJjjWejjjWejjvk",
    "kJjjjeejjjeejjvk",
    "kJjmmjjeejjmmjvk",
    "kjjjjjjjjjjjjvvk",
    "kvjJvjJvjJvjJvvk",
    ".kkvkkvkkvkkvkk.",
]
JELLY_ARMS = (["..k.a..j..a..j..", "..a..j..a..j.a..", ".j..a..j..a...j.", ".a..j..a...j..a.", "..j..a..j..a....", ".....j.....j...."],
              ["..a..j..a..j.a..", ".a..j..a..j...j.", "..j..a..j..a..a.", "...a..j..a..j...", "..j..a...j.a....", ".......j........"])

TORT_PAL = {"k": K, "s": "#2f8f5b", "S": "#55c07c", "h": "#1d6644", "c": "#ffe27a", "b": "#a8d46a",
            "B": "#c9ec8e", "d": "#7da94a", "e": "#14200f", "w": "#fff", "r": "#e98a6f"}
TORT = [  # tortoise with a hex-cell shell
    "......kkkkkkkk..........",
    "....kksSSkSSSskk........",
    "...ksSSSkcSSSkSsk..kkkk.",
    "..ksSSkkSSkkSSkssk.kBBBbk",
    ".ksskkSSSSkSSSkkshkBbwebk",
    ".kskSSkSSkkSSkSSkhkbbeebk",
    "ksskSSSkkSSkkSSSkhkbbbrbk",
    "khhkkkkhhkkkhhkkkhkbbbkk.",
    ".kkhhhhhhhhhhhhhhkbbbk..",
    "kbkkkkkkkkkkkkkkkbbbk...",
    ".kkbbbbbbbbbbbbbbbbk....",
]
TORT_LEGS = (["...kddk.....kddk........", "...kkkk.....kkkk........"],
             ["..kddk.......kddk.......", "..kkkk.......kkkk......."])


def _walker(body, legs, pal, w):
    out = []
    for lg in legs:
        out.append(Px(w, len(body) + 2).art(body + list(lg), pal))
    return out


def hog():
    return _walker(HOG, HOG_LEGS, HOG_PAL, 22)


def coon():
    return _walker(COON, COON_LEGS, COON_PAL, 26)


def jelly():
    return [Px(16, 17).art(JELLY + a, JELLY_PAL) for a in JELLY_ARMS]


def tort():
    return _walker(TORT, TORT_LEGS, TORT_PAL, 25)


COON_SIT = [  # raccoon seated, facing us
    "...kk........kk...",
    "..kGgk......kgGk..",
    "..kgpgkkkkkkgpgk..",
    "..kgGGGGGGGGGGgk..",
    ".kgGGGGgddgGGGGgk.",
    ".kwwwwwgddgwwwwwk.",
    "kwwddddwddwddddwwk",
    "kwdddEedwwdEeddDwk",
    "kwdddeedwwdeeddDwk",
    ".kwddddwwwwddddwk.",
    ".kkwwwwwnnwwwwwkk.",
    "...kkwwwwwwwwkk...",
    "..kkaaaaaaaaaakk..",
    ".kgGkaaaaaaaakGgk.",
    ".kgGGkwwaawwkGGgk.",
    "kgGGgkwwwwwwkgGGgk",
]


def coon_sit():
    return Px(18, 16).art(COON_SIT, {**COON_PAL, "D": COON_PAL["d"]})


# --------------------------------------------------------------------------
# Rıza training: hood up, blue headphones, black and white kit, blue and white gloves. Side view, facing right.
# --------------------------------------------------------------------------
HOOD_PAL = {**FACE_PAL, "h": "#22242f", "H": "#3d4256", "d": "#11131b", "u": "#2468e0", "U": "#7db2ff", "n": "#173f94"}
HOOD = [
    "........kkkkkkkkkk..........",
    "......kkuuuuuuuuuukk........",
    ".....kuuUUUUuuuuuuuuk.......",
    "....khhHHHHHhhhhhhuuhk......",
    "...khHHhhhhhhhhhhuuuhhk.....",
    "..khHhhhhhhhhhuuhhhhdddk....",
    "..khHhhhhhhhhuUuddddsssdk...",
    "..khhhhhhhhhhuUudssssLLLk...",
    ".khHhhhhhhhhhuUudssssLLLk...",
    ".khHhhhhhhhhhuUudsssbbbbbk..",
    ".khhhhhhhhkkkuuudsssssswek..",
    ".khhhhhhhkuUUuukdsssssswek..",
    ".khhhhhhkuUUuuunkssssssssLk.",
    ".khhhhhhkuUuuuunksssSssssLLk",
    ".khhhhhhkuUuuuunkbbbssssssLk",
    ".khhhhhhkuUuuuunkbbbbssmmkk.",
    ".khhhhhhkuuuuunnkbbbbbmmmmk.",
    "..khhhhhhkuuunnkdbbbBbbrrk..",
    "..khhhhhhhkkkkkhdbbbbBbbmmk.",
    "..khhhhhhhhhhhhhdbbbbbBbbbk.",
    "...khhhhhhhhhhhhhdddbbbbbk..",
    "...khhhhhhhhhhhhhhhhdkkkk...",
    "....kkhhhhhhhhhhhhhhk.......",
]
GLOVE_SIDE = [
    "....kkkkkkk...", "..kkrRRRRrrkk.", "kkwkrRRrrrrrrk", "kwwkrRrrrrrrrk", "kwtkrrrrrrrrrk", "kwwkrrrkkkrrdk",
    "kwtkrrkrrrkddk", "kkwkrrkrrrkdk.", "..kkdddkkkkk..", "....kkkk......",
]
GLOVE_PAL = {"k": K, "r": "#2468e0", "R": "#7db2ff", "d": "#173f94", "w": "#f1f1f4", "t": "#9aa2b4"}

POSES = {  # shoulder lean, head shift, near arm (elbow, glove), far arm (elbow, glove)
    "guard": (0, 0, (28, 48), (39, 39), (44, 46), (50, 33)),
    "bounce": (0, 1, (28, 49), (39, 40), (43, 47), (50, 34)),
    "jab": (2, 2, (30, 48), (40, 39), (50, 36), (63, 32)),
    "cross": (5, 4, (47, 38), (63, 34), (46, 46), (50, 40)),
}


def fighter(pose):
    """84x86 frame, feet at y=84."""
    lean, hs, ne, ng, fe, fg = POSES[pose]
    dy = 1 if pose == "bounce" else 0
    J, JL, JH, JD = "#22242f", "#343848", "#4d546c", "#14161e"
    out = Px(84, 86)

    def limb(pts, w, c, hi=None, stripe=False):
        q = Px(84, 86)
        for (a, b), (e, f) in zip(pts, pts[1:]):
            q.line(a, b, e, f, c, w)
        if hi:
            for (a, b), (e, f) in zip(pts, pts[1:]):
                q.line(a - 1, b - w / 2 + 1.5, e - 1, f - w / 2 + 1.5, hi, 1.6)
        if stripe:
            (a, b), (e, f) = pts[0], pts[1]
            q.line(a, b, e, f, "#f1f1f4", 3)
            q.line(a - 2, b - 1, e - 2, f - 1, "#8e97ad")
        out.blit(q.outline(K))

    def glove(x, y):
        g = Px(14, 10).art(GLOVE_SIDE, GLOVE_PAL)
        out.blit(g, x - 7, y - 5)

    hip = (27 + lean // 2, 56 + dy)
    # far arm and far (front) leg
    limb([(37 + lean, 36 + dy), (fe[0], fe[1] + dy), (fg[0] - 5, fg[1] + 1 + dy)], 8, JD, J)
    glove(fg[0], fg[1] + dy)
    limb([(hip[0] + 5, hip[1]), (42, 67), (42, 79)], 10, "#191b25", "#262a38")
    shoe = ["..kkkkk....", ".kddddwkkk.", "kdddddwwwwk", "kwwwwwwwwwk", "kkkkkkkkkkk"]
    sp = {"k": K, "d": "#181a22", "w": "#f1f1f4"}
    out.art(shoe, sp, 37, 80)
    # near (back) leg
    back = 17 + (2 if pose == "cross" else 0)
    limb([(hip[0] - 1, hip[1]), (24, 68), (back, 79)], 11, J, JL)
    out.line(hip[0] - 2, hip[1] + 6, 22, 70, "#f1f1f4").line(22, 70, back - 1, 77, "#f1f1f4")
    out.art(shoe, sp, back - 6, 80)
    # torso
    q = Px(84, 86)
    a = lean
    q.poly([(21 + a, 31 + dy), (39 + a, 31 + dy), (43 + a, 38 + dy), (42 + a // 2, 58 + dy), (19 + a // 2, 58 + dy), (17 + a, 40 + dy)], J)
    q.poly([(36 + a, 33 + dy), (43 + a, 38 + dy), (42 + a // 2, 57 + dy), (37 + a // 2, 57 + dy)], JD)
    q.poly([(18 + a, 38 + dy), (22 + a, 33 + dy), (23 + a // 2, 54 + dy), (19 + a // 2, 56 + dy)], JL)
    q.line(39 + a, 34 + dy, 39 + a // 2, 56 + dy, "#8e97ad")
    q.rect(19 + a // 2, 55 + dy, 24, 3, JD).rect(19 + a // 2, 55 + dy, 24, 1, JH)
    q.line(24 + a, 35 + dy, 38 + a, 35 + dy, "#f1f1f4", 2.4).line(24 + a, 33 + dy, 38 + a, 33 + dy, "#f1f1f4")
    out.blit(q.outline(K))
    out.art(HOOD, HOOD_PAL, 16 + hs, 9 + dy)
    # near arm
    limb([(25 + a, 38 + dy), (ne[0], ne[1] + dy), (ng[0] - 5, ng[1] + 1 + dy)], 9, J, JL, True)
    glove(ng[0], ng[1] + dy)
    return out
