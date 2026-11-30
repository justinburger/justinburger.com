#!/usr/bin/env python3
"""Refresh data/repos.json from the public GitHub API.

Usage:
    python3 scripts/fetch_repos.py            # keep the old file if GitHub cannot be reached
    python3 scripts/fetch_repos.py --strict   # exit 1 instead

Only public repositories are ever listed: the /users/<name>/repos endpoint
returns nothing else, and private ones are filtered out again below.
Set GITHUB_TOKEN to raise the rate limit (GitHub Actions does this).
Set GITHUB_USER to list a different account.
"""

import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

USER = os.environ.get("GITHUB_USER", "justinburger")
OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "repos.json"
API = "https://api.github.com/users/{user}/repos?type=owner&sort=pushed&per_page=100&page={page}"


def get(url):
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "site-build",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def fetch():
    found, page = [], 1
    while True:
        batch = get(API.format(user=USER, page=page))
        found.extend(batch)
        if len(batch) < 100:
            return found
        page += 1


def trim(repo):
    license_info = repo.get("license") or {}
    spdx = license_info.get("spdx_id")
    return {
        "name": repo["name"],
        "url": repo["html_url"],
        "description": (repo.get("description") or "").strip(),
        "homepage": (repo.get("homepage") or "").strip(),
        "language": repo.get("language") or "",
        "license": spdx if spdx and spdx != "NOASSERTION" else "",
        "topics": repo.get("topics") or [],
        "stars": repo.get("stargazers_count", 0),
        "forks": repo.get("forks_count", 0),
        "fork": bool(repo.get("fork")),
        "archived": bool(repo.get("archived")),
        "created": repo.get("created_at") or "",
        # An empty repository has no push date; fall back to when it was made.
        "updated": repo.get("pushed_at") or repo.get("created_at") or "",
    }


def main():
    strict = "--strict" in sys.argv[1:]
    try:
        raw = fetch()
    except (urllib.error.URLError, TimeoutError, ValueError) as error:
        print("fetch_repos: could not reach GitHub (%s)" % error, file=sys.stderr)
        if strict or not OUT.exists():
            return 1
        print("fetch_repos: keeping the existing %s" % OUT.name, file=sys.stderr)
        return 0

    repos = [trim(r) for r in raw if not r.get("private")]
    repos.sort(key=lambda r: (r["updated"], r["name"]), reverse=True)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"user": USER, "repos": repos}, indent=2) + "\n")
    own = sum(1 for r in repos if not r["fork"])
    print("fetch_repos: %d public repositories (%d own, %d forks)" % (len(repos), own, len(repos) - own))
    return 0


if __name__ == "__main__":
    sys.exit(main())
