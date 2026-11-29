"""Rewrites the generated sections of README.md.

Each section lives between <!-- name starts --> and <!-- name ends -->.
A section whose source fails or comes back empty is left as it was.
Standard library only, so the workflow needs no install step.
"""

import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

USER = os.environ.get("GH_USER", "luangrezende")
MEDIUM_USER = os.environ.get("MEDIUM_USER", "").lstrip("@")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
README = Path(__file__).resolve().parent.parent / "README.md"

RECENT_LIMIT = 3
RELEASES_LIMIT = 3
POSTS_LIMIT = 3


def fetch(url, accept="application/vnd.github+json"):
    headers = {"Accept": accept, "User-Agent": "profile-readme-updater"}
    if TOKEN and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {TOKEN}"
    with urllib.request.urlopen(
        urllib.request.Request(url, headers=headers), timeout=30
    ) as resp:
        return resp.read()


def gh(path):
    return json.loads(fetch(f"https://api.github.com/{path}"))


def day(iso):
    return iso[:10]


def own_repos():
    repos = gh(f"users/{USER}/repos?type=owner&sort=pushed&per_page=100")
    return [
        r for r in repos if not r["fork"] and not r["archived"] and r["name"] != USER
    ]


# Commits that only tidy a repo (README, licence, CI) do not count as working on it.
HOUSEKEEPING = re.compile(r"^(docs|chore|ci|style)(\([^)]*\))?!?:")


def last_work(repo):
    """Date of the newest commit that is not housekeeping, or None."""
    for c in gh(f"repos/{USER}/{repo['name']}/commits?per_page=30"):
        if not HOUSEKEEPING.match(c["commit"]["message"]):
            return c["commit"]["committer"]["date"]
    return None


def recent_section(repos):
    worked = []
    for r in repos:
        when = last_work(r)
        if when:
            worked.append((when, r["name"], r["html_url"]))
    worked.sort(reverse=True)
    return "\n".join(
        f"- [{name}]({url}) <sub>{day(when)}</sub>"
        for when, name, url in worked[:RECENT_LIMIT]
    )


def releases_section(repos):
    releases = []
    for r in repos:
        # newest release per repo, so one busy repo does not fill the list
        for rel in gh(f"repos/{USER}/{r['name']}/releases?per_page=5"):
            if rel["draft"] or rel["prerelease"]:
                continue
            releases.append(
                (rel["published_at"], r["name"], rel["tag_name"], rel["html_url"])
            )
            break
    releases.sort(reverse=True)
    return "\n".join(
        f"- [{name} {tag}]({url}) <sub>{day(published)}</sub>"
        for published, name, tag, url in releases[:RELEASES_LIMIT]
    )


def medium_section():
    if not MEDIUM_USER:
        return ""
    root = ET.fromstring(
        fetch(f"https://medium.com/feed/@{MEDIUM_USER}", accept="application/rss+xml")
    )
    lines = []
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").split("?")[0]
        published = datetime.strptime(
            item.findtext("pubDate"), "%a, %d %b %Y %H:%M:%S %Z"
        )
        lines.append(f"- [{title}]({link}) <sub>{published:%Y-%m-%d}</sub>")
        if len(lines) == POSTS_LIMIT:
            break
    # heading lives inside the section, so nothing shows until there are posts
    return "#### Writing on Medium\n" + "\n".join(lines) if lines else ""


def replace(text, name, body):
    pattern = re.compile(
        rf"(<!-- {name} starts -->).*?(<!-- {name} ends -->)", re.DOTALL
    )
    if not pattern.search(text):
        print(f"marker '{name}' not found", file=sys.stderr)
        return text
    return pattern.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(2)}", text)


def main():
    text = README.read_text(encoding="utf-8")
    repos = own_repos()
    sections = {
        "recent": lambda: recent_section(repos),
        "releases": lambda: releases_section(repos),
        "medium": medium_section,
    }
    for name, build in sections.items():
        try:
            body = build()
        except (
            OSError,
            ValueError,
            KeyError,
            ET.ParseError,
        ) as exc:  # one broken source must not wipe the others
            print(f"{name}: {exc}", file=sys.stderr)
            continue
        if body:
            text = replace(text, name, body)
    README.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
