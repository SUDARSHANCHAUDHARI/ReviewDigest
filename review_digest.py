#!/usr/bin/env python3
"""
review_digest.py — ReviewDigest (SudarshanTechLabs)   [App Store side network-verifiable]

Pulls recent App Store customer reviews via Apple's public RSS feed and prints a digest
(rating, title, author, snippet). Play Store has no public feed — that side needs the
Google Play Developer API (noted below). Stdlib only (urllib).

Usage:
  python3 review_digest.py <appstore_numeric_id> [--country us] [--limit 15]
  python3 review_digest.py --about
"""
import re
import sys
import json
import argparse
import urllib.request

# Review text is untrusted: drop C0/C1 control chars (ESC, BEL, CSI...) so a review
# cannot send terminal escape sequences (OSC 52 clipboard, title, hyperlinks).
_CTRL = re.compile(r"[\x00-\x1f\x7f-\x9f]")


def clean(s) -> str:
    return _CTRL.sub(" ", str(s))


def rating(e) -> int:
    try:
        return max(0, min(5, int(e["im:rating"]["label"])))
    except (KeyError, TypeError, ValueError):
        return 0


ABOUT = ("\n  ReviewDigest v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def fetch(app_id: str, country: str):
    url = (f"https://itunes.apple.com/{country}/rss/customerreviews/"
           f"id={app_id}/sortBy=mostRecent/json")
    req = urllib.request.Request(url, headers={"User-Agent": "ReviewDigest/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="ReviewDigest — recent App Store reviews")
    ap.add_argument("app_id")
    ap.add_argument("--country", default="us")
    ap.add_argument("--limit", type=int, default=15)
    a = ap.parse_args()
    if not a.app_id.isdigit() or not re.fullmatch(r"[A-Za-z]{2}", a.country):
        print("app_id must be numeric and --country a 2-letter code"); sys.exit(2)
    try:
        data = fetch(a.app_id, a.country)
    except Exception as e:
        print(f"fetch failed: {e}"); sys.exit(1)
    feed = data.get("feed", {}) if isinstance(data, dict) else {}
    entries = feed.get("entry") if isinstance(feed, dict) else None
    # a single entry comes back as an object, not a list; any other shape
    # (null, a string, a number) is a feed we cannot read
    if isinstance(entries, dict):
        entries = [entries]
    elif not isinstance(entries, list):
        entries = []
    # first entry is app metadata when present; keep those with im:rating
    reviews = [e for e in entries if isinstance(e, dict) and "im:rating" in e]
    print(f"\n  {len(reviews)} recent reviews (App Store {a.country.upper()})\n")
    for e in reviews[:max(0, a.limit)]:
        n = rating(e)
        stars = "★" * n + "☆" * (5 - n)
        title = clean(e.get("title", {}).get("label", ""))
        author = clean(e.get("author", {}).get("name", {}).get("label", "?"))
        body = clean(e.get("content", {}).get("label", ""))[:140]
        print(f"  {stars}  {title}  — {author}")
        print(f"     {body}\n")
    print("  (Play Store reviews need the Google Play Developer API — not public.)\n")


if __name__ == "__main__":
    main()
