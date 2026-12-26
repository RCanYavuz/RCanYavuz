#!/usr/bin/env python3
"""Render every SVG of the profile. Python 3.11+, standard library only.

  python3 scripts/build.py                 offline, sample contributions (labelled)
  python3 scripts/build.py --live          real contributions, needs GITHUB_TOKEN
  python3 scripts/build.py --check         fail if dist/ is not what the code renders
"""
import argparse
import json
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from kit import cards, crew, data, gym, office, skyline, toolbox  # noqa: E402
from kit.theme import THEMES  # noqa: E402

LOGIN = "RCanYavuz"
FIXTURE = ROOT / "tests" / "fixtures" / "contributions.sample.json"


def render(contrib):
    out = {}
    for n, t in THEMES.items():
        out[f"office-{n}.svg"] = office.build(t)
        out[f"gym-{n}.svg"] = gym.build(t)
        out[f"crew-{n}.svg"] = crew.build(t)
        out[f"skyline-{n}.svg"] = skyline.build(t, contrib)
        out[f"toolbox-{n}.svg"] = toolbox.build(t)
        for name, scene in (("office", office), ("gym", gym), ("toolbox", toolbox), ("crew", crew)):   # phone cuts
            out[f"{name}-narrow-{n}.svg"] = scene.build(t, narrow=True)
        out[f"skyline-narrow-{n}.svg"] = skyline.build(t, contrib, narrow=True)
        for c in cards.CARDS:
            out[f"card-{c['id']}-{n}.svg"] = cards.build(t, c)
    return out


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--out", type=pathlib.Path, default=ROOT / "dist")
    a.add_argument("--live", action="store_true")
    a.add_argument("--cache", help="contributions.json from an earlier live run")
    a.add_argument("--login", default=os.environ.get("PROFILE_LOGIN") or LOGIN)
    a.add_argument("--check", action="store_true")
    a = a.parse_args(argv)
    contrib = data.resolve(a.login, FIXTURE, a.cache, a.live)
    files = render(contrib)
    if a.check:
        bad = [n for n, s in files.items() if not (a.out / n).exists() or (a.out / n).read_text(encoding="utf-8") != s]
        print("out of date: " + ", ".join(bad) if bad else "dist is up to date")
        return 1 if bad else 0
    a.out.mkdir(parents=True, exist_ok=True)
    for n, s in files.items():
        (a.out / n).write_text(s, encoding="utf-8")
    if contrib["source"] != "sample":   # keep the last good copy, never the sample
        (a.out / "contributions.json").write_text(json.dumps({**contrib, "source": "live"}, separators=(",", ":")), encoding="utf-8")
    print(f"{len(files)} files, data: {contrib['source']}, largest {max(len(s.encode()) for s in files.values()) // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
