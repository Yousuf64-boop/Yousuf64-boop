"""Read only public, owner-managed repository metadata."""
import json
import os
from urllib.request import Request, urlopen
from datetime import datetime, timedelta, timezone

USER = "Yousuf64-boop"
TODAY = datetime.now(timezone.utc).date()
SINCE = TODAY - timedelta(days=364)


def get(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(Request("https://api.github.com/" + path, headers=headers), timeout=20) as r:
        return json.load(r)


def pages(path):
    for page in range(1, 101):
        rows = get(f"{path}&per_page=100&page={page}")
        if not isinstance(rows, list):
            raise ValueError("Expected a public list")
        yield from rows
        if len(rows) < 100:
            return
    raise RuntimeError("Pagination limit reached")


def snapshot():
    user = get("users/" + USER)
    projects = []
    for repo in pages(f"users/{USER}/repos?type=owner"):
        if repo["private"] or repo["visibility"] != "public" or repo["owner"]["login"] != USER:
            continue
        name = repo["name"]
        commits = []
        if not repo["fork"] and repo["pushed_at"][:10] >= str(SINCE):
            from urllib.error import HTTPError
            try:
                for item in pages(f"repos/{USER}/{name}/commits?author={USER}&since={SINCE}T00:00:00Z"):
                    if (item.get("author") or {}).get("login") == USER:
                        commits.append([item["commit"]["author"]["date"], item["sha"]])
            except HTTPError as e:
                if e.code != 409:  # Empty repositories have no commit history
                    raise
        projects.append(dict(name=name, stars=repo["stargazers_count"], language=repo["language"],
                             updated=repo["pushed_at"], fork=repo["fork"], commits=commits))
    if not projects or len(projects) != user["public_repos"]:
        raise ValueError("Incomplete inventory, keeping previous snapshot")
    return projects, user["followers"]

