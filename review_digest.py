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
import sys
import json
import argparse
import urllib.request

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
    try:
        data = fetch(a.app_id, a.country)
    except Exception as e:
        print(f"fetch failed: {e}"); sys.exit(1)
    entries = data.get("feed", {}).get("entry", [])
    # first entry is app metadata when present; keep those with im:rating
    reviews = [e for e in entries if "im:rating" in e]
    print(f"\n  {len(reviews)} recent reviews (App Store {a.country.upper()})\n")
    for e in reviews[:a.limit]:
        stars = "★" * int(e["im:rating"]["label"]) + "☆" * (5 - int(e["im:rating"]["label"]))
        title = e.get("title", {}).get("label", "")
        author = e.get("author", {}).get("name", {}).get("label", "?")
        body = e.get("content", {}).get("label", "").replace("\n", " ")[:140]
        print(f"  {stars}  {title}  — {author}")
        print(f"     {body}\n")
    print("  (Play Store reviews need the Google Play Developer API — not public.)\n")


if __name__ == "__main__":
    main()
