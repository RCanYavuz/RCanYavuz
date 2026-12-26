import copy
import io
import json
import os
import pathlib
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402
from kit import cards, data, font, skyline, social, toolbox  # noqa: E402
from kit.px import Px, Svg  # noqa: E402
from kit.theme import THEMES  # noqa: E402

SAMPLE = data.load(build.FIXTURE, "sample")
FILES = build.render(SAMPLE)
NOW = "2026-12-25T10:00:00Z"


def reply(weeks):
    return {"data": {"user": {"contributionsCollection": {"contributionCalendar": {"weeks": [
        {"contributionDays": [{"date": d["date"], "contributionCount": d["count"]} for d in w]} for w in weeks]}}}}}


class Canvas(unittest.TestCase):
    def test_paths_cover_exactly_the_drawn_cells(self):
        p = Px(9, 7).rect(1, 1, 5, 4, "#111111").dot(3, 2, "#222222").oval(6, 4, 2, 2, "#333333")
        seen = {}
        for col, d in re.findall(r'fill="(#\w+)" d="([^"]+)"', p.svg()):
            for x, y, w, h in re.findall(r"M(\d+) (\d+)h(\d+)v(\d+)", d):
                for j in range(int(y), int(y) + int(h)):
                    for i in range(int(x), int(x) + int(w)):
                        self.assertNotIn((i, j), seen)
                        seen[i, j] = col
        self.assertEqual(seen, {(x, y): c for y, r in enumerate(p.d) for x, c in enumerate(r) if c})

    def test_cycle_shows_exactly_one_frame_at_any_time(self):
        s = Svg(1, 1, 1, "", "")
        s.cycle([("<a/>", 1), ("<b/>", .5), ("<a/>", 1), ("<c/>", .5)])
        tracks = [[(float(p), int(v)) for p, v in re.findall(r"([\d.]+)%\{opacity:(\d)\}", r)]
                  for k, r in s.css.items() if not k.startswith(".")]
        for t in (0, 20, 33.4, 49, 50.1, 70, 83.4, 99):
            self.assertEqual(sum([v for p, v in tr if p <= t][-1] for tr in tracks), 1, t)


class Font(unittest.TestCase):
    def test_turkish_letters_are_distinct(self):
        for a, b in ("ıi", "Iİ", "sş", "SŞ", "gğ", "GĞ", "uü", "UÜ", "oö", "OÖ", "cç", "CÇ"):
            self.assertNotEqual(font.glyph(a), font.glyph(b), a + b)

    def test_every_printed_character_has_a_glyph(self):
        text = "Rıza Can Yavuz BÜRKÜT jab · cross · commit private" + "".join(c["title"] + c["text"] + "".join(c["tags"]) for c in cards.CARDS) + toolbox.ALT
        for ch in set(text) - {" "}:
            self.assertIn(font._MARK.get(ch, (ch,))[0], font._G)


class Files(unittest.TestCase):
    def test_svgs_are_valid_small_and_self_contained(self):
        self.assertEqual(len(FILES), 36)
        for n, s in FILES.items():
            with self.subTest(n):
                tags = {e.tag.split("}")[1] for e in ET.fromstring(s).iter()}
                self.assertLessEqual(tags, {"svg", "title", "desc", "style", "defs", "clipPath", "rect", "g", "path"})
                self.assertLess(len(s.encode()), 300_000)
                self.assertNotRegex(s.replace('xmlns="http://www.w3.org/2000/svg"', ""), r"https?:|href|@import|@font-face|\son\w+=")
                self.assertIn("@media(prefers-reduced-motion:reduce)", s)

    def test_every_class_and_clip_exists(self):
        for n, s in FILES.items():
            for c in set(re.findall(r'class="(\w+)"', s)):
                self.assertIn(f".{c}{{", s, n)
            for c in set(re.findall(r"url\(#(\w+)\)", s)):
                self.assertIn(f'id="{c}"', s, n)
            for k in set(re.findall(r"animation:(k\d+)", s)):
                self.assertIn(f"@keyframes {k}{{", s, n)

    def test_no_product_names_in_the_art(self):
        for n, s in FILES.items():
            self.assertNotRegex(s, r"(?i)claude|gemini|\bgpt|openai|nvidia|anthropic", n)

    def test_output_is_deterministic(self):
        self.assertEqual(FILES, build.render(SAMPLE))

    def test_committed_dist_is_current(self):
        for n, s in FILES.items():
            self.assertTrue((ROOT / "dist" / n).read_text(encoding="utf-8") == s, f"{n} is stale, run scripts/build.py")


class Data(unittest.TestCase):
    quiet = staticmethod(lambda *_: None)

    def test_parse_live_reply(self):
        d = data.parse(reply(SAMPLE["weeks"]), NOW)
        self.assertEqual((d["source"], d["weeks"]), ("live", SAMPLE["weeks"]))

    def test_bad_replies_are_rejected(self):
        for bad in ({}, {"errors": []}, {"data": {"user": None}}, reply([]), reply([[{"date": "<script>", "count": 1}]]),
                    reply([[{"date": "2026-13-01", "count": 1}]]), reply([[{"date": "2026-01-01", "count": -1}]])):
            with self.assertRaises(ValueError):
                data.parse(bad, NOW)

    def test_fetch_sends_login_as_a_variable(self):
        got = {}

        def opener(req, timeout):
            got.update(body=json.loads(req.data), auth=req.get_header("Authorization"))
            return io.BytesIO(json.dumps(reply(SAMPLE["weeks"])).encode())
        self.assertEqual(data.fetch("someone", "t0", opener)["source"], "live")
        self.assertEqual((got["body"]["variables"], got["auth"]), ({"login": "someone"}, "bearer t0"))

    def test_fallback_chain(self):
        def down(*_):
            raise OSError("down")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"GITHUB_TOKEN": "x"}):
            c = pathlib.Path(tmp, "c.json")
            go = lambda f=down: data.resolve("u", build.FIXTURE, str(c), True, f, self.quiet)
            self.assertEqual(go()["source"], "sample")
            c.write_text("{broken")
            self.assertEqual(go()["source"], "sample")
            c.write_text(json.dumps({"fetched": NOW, "weeks": SAMPLE["weeks"]}))
            self.assertEqual(go()["source"], "cached")
            self.assertEqual(go(lambda *_: {"source": "live"})["source"], "live")
        with mock.patch.dict(os.environ, clear=True):
            self.assertEqual(data.resolve("u", build.FIXTURE, None, True, down, self.quiet)["source"], "sample")

    def test_labels(self):
        t = THEMES["dark"]
        texts = {}
        for src in ("sample", "cached", "live"):
            texts[src] = ET.fromstring(skyline.build(t, {**SAMPLE, "source": src, "fetched": NOW}))[1].text
        self.assertIn("SAMPLE DATA", texts["sample"])
        self.assertIn("as of 2026-12-25", texts["cached"])
        self.assertNotRegex(texts["live"], "SAMPLE|as of")

    def test_cache_file_is_written_only_for_real_data(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch("builtins.print"):
            build.main(["--out", tmp])
            self.assertFalse(pathlib.Path(tmp, "contributions.json").exists())
            with mock.patch.object(data, "resolve", return_value={**SAMPLE, "source": "live", "fetched": NOW}):
                build.main(["--out", tmp])
            data.load(pathlib.Path(tmp, "contributions.json"), "cached")

    def test_stats_and_heights(self):
        w = [[{"date": "2026-01-01", "count": c}] for c in (1, 2, 0, 5)]
        self.assertEqual(skyline.stats({"weeks": w}), {"total": 8, "active": 3, "streak": 2, "best": 5})
        h = skyline.heights(w)
        self.assertEqual((h[2], h[3]), (0, 56))
        self.assertLess(h[0], h[1])

    def test_empty_and_new_accounts_render(self):
        zero = copy.deepcopy(SAMPLE)
        for wk in zero["weeks"]:
            for d in wk:
                d["count"] = 0
        for d in (zero, {**SAMPLE, "weeks": SAMPLE["weeks"][:1]}):
            for t in THEMES.values():
                for narrow in (False, True):
                    ET.fromstring(skyline.build(t, d, narrow))


class Docs(unittest.TestCase):
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_images_exist_and_come_in_pairs(self):
        for n in re.findall(r'(?:srcset|src)="([^"]+)"', self.readme):
            self.assertIn(n.rsplit("/", 1)[1], FILES)
        self.assertEqual(len(re.findall(r"<picture>", self.readme)), 9)
        self.assertEqual(len(re.findall(r"scheme: dark", self.readme)), len(re.findall(r"scheme: light", self.readme)))

    def test_phones_get_a_narrow_picture_first(self):
        for n in ("office", "gym", "skyline", "toolbox", "crew"):
            pic = next(p for p in re.findall(r"<picture>.*?</picture>", self.readme) if f"{n}-dark.svg" in p)
            got = [(m, f.rsplit("/", 1)[1]) for m, f in re.findall(r'<source media="([^"]+)" srcset="([^"]+)"', pic)]
            d, li = "(prefers-color-scheme: dark)", "(prefers-color-scheme: light)"
            phone = "(max-width: 600px) and "
            self.assertEqual(got, [(phone + d, f"{n}-narrow-dark.svg"), (phone + li, f"{n}-narrow-light.svg"), (d, f"{n}-dark.svg"), (li, f"{n}-light.svg")])
            box = lambda f: int(re.search(r'viewBox="0 0 (\d+)', FILES[f])[1])
            self.assertLessEqual(box(f"{n}-narrow-dark.svg"), 242)
            self.assertLess(box(f"{n}-narrow-dark.svg"), box(f"{n}-dark.svg"))

    def test_cards_stack_on_phones_and_say_their_tags(self):
        self.assertNotIn('width="49%"', self.readme)
        for c in cards.CARDS:
            alt = re.search(rf'card-{c["id"]}-light.svg" alt="([^"]+)" width="400"', self.readme)
            if alt:
                self.assertIn(c["text"], alt[1])
                self.assertIn(c["tags"][0], alt[1])

    def test_toolbox_alt_matches_the_drawers(self):
        self.assertIn(f'alt="{toolbox.ALT}"', self.readme)

    def test_social_previews_render(self):
        for c in cards.CARDS:
            if not c["private"]:
                ET.fromstring(social.build(c, "repo", c["tags"]))

    def test_private_projects_are_not_linked(self):
        self.assertNotRegex(self.readme, r"(?i)github\.com/RCanYavuz/(solo|orkestra|otag)")
        # Coursework cards stay off the page while their repos are private.
        for c in cards.CARDS:
            if c["id"] in ("campus-facility", "exam-gate"):
                self.assertNotIn(f"card-{c['id']}-", self.readme)
                continue
            if f"card-{c['id']}-" not in self.readme:
                continue
            linked = re.search(rf'<a href="[^"]+"><picture><source[^>]+card-{c["id"]}-', self.readme)
            self.assertEqual(bool(linked), not c["private"] and c.get("repo", True), c["id"])

    def test_workflow_is_least_privilege_and_pinned(self):
        w = (ROOT / ".github/workflows/profile.yml").read_text()
        self.assertIn("\npermissions: {}\n", w)
        self.assertEqual(re.findall(r"^\s+(\w+): write", w, re.M), ["contents"])
        for u in re.findall(r"uses: (\S+)", w):
            self.assertRegex(u, r"@[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
