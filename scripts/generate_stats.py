"""Render public activity and the project index without modifying the README."""
from collections import Counter
from pathlib import Path
from html import escape
from datetime import timedelta
from update_projects import snapshot, TODAY, SINCE, USER

A = Path("assets")
C, V, G, W, M = "#59e9fc", "#bc9aff", "#61e6b4", "#eef6ff", "#b4c6df"
COLORS = [C, V, G, "#f7bf84", "#90a4fc", "#e9a4da"]


def text(x, y, value, size=18, color=W):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial,sans-serif" '
            f'font-size="{size}" font-weight="600">{escape(str(value))}</text>')


def rect(x, y, w, h, color, r=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>'


def svg(title, body, height, bg="#0a152b"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" '
            f'viewBox="0 0 900 {height}"><title>{escape(title)}</title>'
            + rect(0, 0, 900, height, bg, 16) + body + '</svg>\n')


def history(projects):
    events = sorted({(date, p["name"], sha) for p in projects if not p["fork"]
                     for date, sha in p["commits"] if str(SINCE) <= date[:10] <= str(TODAY)}, reverse=True)
    counts = Counter(date[:10] for date, _, _ in events)
    return events, [counts[str(SINCE + timedelta(days=i))] for i in range(365)]


def streak(days):
    length = 0
    for n in reversed(days if days[-1] else days[:-1]):
        if not n:
            break
        length += 1
    return length


def render(projects, followers):
    events, days = history(projects)
    owned = [p for p in projects if not p["fork"]]
    stars = sum(p["stars"] for p in owned)
    body = text(26, 34, "PUBLIC GITHUB   /   " + str(TODAY) + " UTC", 17, C)
    for i, (title, value) in enumerate([("Repositories", len(projects)), ("Stars", stars),
            ("Followers", followers if followers is not None else "—"), ("Commits · 365d", len(events)),
            ("Day streak", streak(days))]):
        x = 26 + i * 174
        body += text(x, 91, value, 38, COLORS[i]) + text(x, 121, title, 18, M)
    weeks = [sum(days[max(0, i-7):i]) for i in range(8,366,7)]
    body += text(26, 162, "Weekly commits   /   52 weeks", 17, M)
    for i, count in enumerate(weeks):
        h = round(76*count/max(1, max(weeks)))
        body += rect(26+i*16.4, 253-h, 12, h+3, G if count else "#344864", 2)
    body += text(26, 283, str(SINCE+timedelta(days=1)), 15, M) + text(786, 283, TODAY, 15, M)
    langs = Counter(p["language"] for p in owned if p["language"])
    bar = text(24, 33, "PRIMARY LANGUAGE   /   REPOSITORY COUNT", 17, C)
    items = langs.most_common()
    if len(items)>6:
        items = items[:5]+[("Other", sum(v for _, v in items[5:]))]
    start = 24
    for i, (lang, n) in enumerate(items):
        w = 852*n/sum(langs.values())
        bar += rect(round(start), 55, max(1, round(w)-2), 14, COLORS[i])
        start += w
        x, y = 25+(i%3)*286, 107+(i//3)*36
        bar += rect(x, y-13, 13, 13, COLORS[i]) + text(x+22,y, f"{lang} · {n}",18)
    url = "https://github.com/" + USER + "/"
    def link(p):
        return f"[{p['name']}]({url}{p['name']})"
    lines = ["# Public activity · " + str(TODAY) + " UTC", "", "## Recent commits", ""]
    for date, name, sha in events[:8]:
        lines.append(f"- {date[:10]} · [{name} · {sha[:7]}]({url}{name}/commit/{sha})")
    lines += ["", "## Most starred", ""]
    lines += [f"- {link(p)} · {p['stars']}" for p in sorted(owned,key=lambda p:-p['stars'])[:5]
              if p["stars"]] or ["No stars on original repositories yet."]
    lines += ["", "## Recently pushed · all public repositories", "",
              "Repository | Last push (UTC) | Primary language | Stars", "---|---|---|---:"]
    latest = sorted(projects, key=lambda p:p["updated"], reverse=True)
    for p in latest:
        lines.append(f"{link(p)} | {p['updated'][:10]} | {p['language'] or '—'} | {p['stars']}")
    feed = text(25,34,"RECENT COMMITS",17,C)+text(468,34,"RECENT PUSHES",17,G)
    for i, (date, name, sha) in enumerate(events[:4]):
        feed += text(25,74+i*33,date[5:10]+"   "+name[:24]+"   "+sha[:7],17)
    for i,p in enumerate(latest[:4]):
        feed += text(468,74+i*33,p["updated"][5:10]+"   "+p["name"][:34],17)
    winners = [p for p in sorted(owned,key=lambda x:-x["stars"]) if p["stars"]][:3]
    note = "   ·   ".join(p["name"][:20]+" ("+str(p["stars"])+")" for p in winners)
    feed += text(25,215,"Most starred   /   "+(note or "No stars yet"),16,M)
    return {"assets/github-stats.svg":svg("Public metrics", body, 302),
            "assets/languages.svg":svg("Primary languages",bar,163),
            "assets/recent.svg":svg("Public project activity",feed,238),
            "ACTIVITY.md":"\n".join(lines)+"\n"}


if __name__ == "__main__":
    for filename, content in render(*snapshot()).items():
        Path(filename).write_text(content)

