"""Contribution data: live from GitHub, else the last good copy, else a labelled sample."""
import datetime
import json
import os
import re
import urllib.request

API = "https://api.github.com/graphql"
QUERY = ("query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{"
         "weeks{contributionDays{date contributionCount}}}}}}")


def parse(reply, now):
    """Turn a GraphQL reply into our data shape; raise ValueError if it is not usable."""
    try:
        raw = reply["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
        weeks = [[{"date": str(d["date"]), "count": int(d["contributionCount"])} for d in w["contributionDays"]] for w in raw]
    except (KeyError, TypeError, ValueError) as e:
        raise ValueError("unexpected GraphQL reply") from e
    return check({"source": "live", "fetched": now, "weeks": [w for w in weeks if w]})


def check(d):
    """Validate shape, also for the cached file, before anything reaches an SVG."""
    if not isinstance(d, dict) or not isinstance(d.get("weeks"), list) or not 1 <= len(d["weeks"]) <= 60:
        raise ValueError("bad weeks")
    for w in d["weeks"]:
        if not isinstance(w, list) or not 1 <= len(w) <= 7:
            raise ValueError("bad week")
        for x in w:
            if not re.fullmatch(r"\d{4}-\d\d-\d\d", str(x.get("date"))) or type(x.get("count")) is not int or x["count"] < 0:
                raise ValueError("bad day")
            datetime.date.fromisoformat(x["date"])
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT[\d:]{8}Z|", str(d.get("fetched", ""))):
        raise ValueError("bad date")
    return d


def fetch(login, token, opener=urllib.request.urlopen):
    req = urllib.request.Request(API, json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
                                 {"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-kit"})
    with opener(req, timeout=20) as r:
        reply = json.load(r)
    return parse(reply, datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))


def load(path, source):
    with open(path, encoding="utf-8") as f:
        return {**check(json.load(f)), "source": source}


def resolve(login, fixture, cache=None, live=False, fetcher=fetch, log=print):
    """live -> cached copy -> sample. Never raises for network trouble."""
    if live:
        token = os.environ.get("GITHUB_TOKEN", "")
        try:
            if not token:
                raise ValueError("GITHUB_TOKEN is not set")
            return fetcher(login, token)
        except Exception as e:  # any API trouble must not break the profile
            log(f"live data failed: {type(e).__name__}: {e}")
        if cache and os.path.exists(cache):
            try:
                old = load(cache, "cached")
                if old.get("fetched"):
                    log("using the last good copy")
                    return old
            except (ValueError, OSError, AttributeError) as e:
                log(f"cache unusable: {e}")
    return load(fixture, "sample")
