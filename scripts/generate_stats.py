#!/usr/bin/env python3
"""Generate lifetime GitHub contribution statistics as an SVG.

Uses GitHub's contributionsCollection, so commit counts are qualifying GitHub
commit contributions, not every raw commit object in every repository.
"""
import json
import os
import sys
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = os.environ.get("GITHUB_USERNAME", "SuprimOjha")
TOKEN = os.environ.get("GH_STATS_TOKEN") or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
OUTPUT = Path("assets/github-stats.svg")
API_URL = "https://api.github.com/graphql"

QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    createdAt
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
      totalIssueContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      contributionCalendar { totalContributions }
    }
  }
}
"""

def graphql(from_dt: datetime, to_dt: datetime) -> dict:
    payload = json.dumps({
        "query": QUERY,
        "variables": {
            "login": USERNAME,
            "from": from_dt.isoformat().replace("+00:00", "Z"),
            "to": to_dt.isoformat().replace("+00:00", "Z"),
        },
    }).encode()
    request = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "github-profile-stats-generator",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.loads(response.read().decode())
    if result.get("errors"):
        raise RuntimeError(json.dumps(result["errors"], indent=2))
    return result["data"]["user"]

def main() -> None:
    if not TOKEN:
        raise SystemExit("Missing GITHUB_TOKEN (or GH_TOKEN).")
    now = datetime.now(timezone.utc)
    profile = graphql(datetime(now.year, 1, 1, tzinfo=timezone.utc), now)
    if not profile:
        raise SystemExit(f"GitHub user not found: {USERNAME}")

    created = datetime.fromisoformat(profile["createdAt"].replace("Z", "+00:00"))
    totals = {
        "commits": 0,
        "contributions": 0,
        "pull_requests": 0,
        "issues": 0,
        "reviews": 0,
    }

    # Query one calendar year at a time for reliable lifetime aggregation.
    for year in range(created.year, now.year + 1):
        start = datetime(year, 1, 1, tzinfo=timezone.utc)
        end = min(datetime(year + 1, 1, 1, tzinfo=timezone.utc), now)
        if end <= start:
            continue
        user = graphql(start, end)
        collection = user["contributionsCollection"]
        totals["commits"] += collection["totalCommitContributions"]
        totals["contributions"] += collection["contributionCalendar"]["totalContributions"]
        totals["pull_requests"] += collection["totalPullRequestContributions"]
        totals["issues"] += collection["totalIssueContributions"]
        totals["reviews"] += collection["totalPullRequestReviewContributions"]

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    cards = [
        ("COMMITS", totals["commits"], "#58a6ff"),
        ("CONTRIBUTIONS", totals["contributions"], "#3fb950"),
        ("PULL REQUESTS", totals["pull_requests"], "#bc8cff"),
        ("ISSUES", totals["issues"], "#f0883e"),
    ]
    width, height, gap, card_w = 760, 150, 12, 181
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Lifetime GitHub contribution statistics for {escape(USERNAME)}">',
        '<rect width="100%" height="100%" rx="14" fill="#0d1117"/>',
        '<text x="22" y="25" fill="#8b949e" font-family="Segoe UI,Arial,sans-serif" font-size="11" letter-spacing="1.5">LIFETIME GITHUB ACTIVITY</text>',
    ]
    for index, (label, value, accent) in enumerate(cards):
        x = 20 + index * (card_w + gap)
        parts.extend([
            f'<rect x="{x}" y="40" width="{card_w}" height="91" rx="10" fill="#161b22" stroke="#30363d"/>',
            f'<rect x="{x}" y="40" width="4" height="91" rx="2" fill="{accent}"/>',
            f'<text x="{x + 16}" y="68" fill="#8b949e" font-family="Segoe UI,Arial,sans-serif" font-size="10" letter-spacing=".8">{label}</text>',
            f'<text x="{x + 16}" y="108" fill="#f0f6fc" font-family="Segoe UI,Arial,sans-serif" font-size="29" font-weight="700">{value:,}</text>',
        ])
    parts.append(f'<text x="{width - 20}" y="145" text-anchor="end" fill="#6e7681" font-family="Segoe UI,Arial,sans-serif" font-size="9">Updated {date.today().isoformat()} · GitHub contribution records</text>')
    parts.append("</svg>")
    OUTPUT.write_text("\n".join(parts), encoding="utf-8")
    print(json.dumps(totals, indent=2))
    print(f"Updated {OUTPUT}")

if __name__ == "__main__":
    main()
