"""Refresh the activity card and the "Recently updated" list in the profile README.

Uses only the Python standard library. Only public repositories are read.
Everything outside the recent:start / recent:end markers is left untouched.
"""
import argparse
import json
import os
import re
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

USER = "sivahari1"
ROOT = Path(__file__).resolve().parent.parent
RECENT_COUNT = 5
# Practice and superseded repositories to leave out of the list and the card.
HIDE = {USER, "hello-everybody", "new-repo", "tet_repo", "datasciencecoursera",
        "Federated-HealthCare", "ToneCraft", "FlipBook_v01", "FlipBook-DRM",
        "flipbook-static-production", "Flipbook-static", "flipbook", "powersimulator"}
THEMES = {
    "dark": dict(bg="#0d1117", border="#30363d", text="#e6edf3", muted="#8b949e"),
    "light": dict(bg="#ffffff", border="#d0d7de", text="#1f2328", muted="#59636e"),
}
BAR = ["#2f81f7", "#3fb950", "#d29922", "#a371f7", "#db6d28"]


def fetch_repos():
    repos, page = [], 1
    while True:
        url = f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}"
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"}
        if os.environ.get("GITHUB_TOKEN"):
            headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
            batch = json.load(r)
        repos += batch
        if len(batch) < 100:
            return repos
        page += 1


def select(repos):
    keep = [r for r in repos if not (r.get("private") or r.get("fork") or r.get("archived"))
            and r["name"] not in HIDE]
    return sorted(keep, key=lambda r: r["pushed_at"], reverse=True)


def parse(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def recent_list(repos):
    lines = []
    for r in repos[:RECENT_COUNT]:
        desc = re.sub(r"\s+", " ", r.get("description") or "").strip()
        desc = escape(desc, quote=False).replace("[", "\\[").replace("]", "\\]")
        when = parse(r["pushed_at"]).strftime("%d %b %Y")
        lines.append(f"- [{r['name']}](https://github.com/{USER}/{r['name']})"
                     + (f": {desc}" if desc else "") + f" ({when})")
    return "\n".join(lines)


def card(repos, theme, now):
    c = THEMES[theme]
    active = sum(parse(r["pushed_at"]) > now - timedelta(days=365) for r in repos)
    langs = Counter(r["language"] for r in repos if r.get("language")).most_common(5)
    total = sum(n for _, n in langs) or 1
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="190" viewBox="0 0 640 190" '
           f'role="img" aria-label="GitHub activity" font-family="Segoe UI, Helvetica, Arial, sans-serif">',
           f'<rect x="0.5" y="0.5" width="639" height="189" rx="8" fill="{c["bg"]}" stroke="{c["border"]}"/>']
    stats = [(len(repos), "projects"), (active, "updated in the past year"), (len(langs), "main languages")]
    for i, (n, label) in enumerate(stats):
        x = 28 + i * 205
        out.append(f'<text x="{x}" y="54" font-size="30" font-weight="600" fill="{c["text"]}">{n}</text>'
                   f'<text x="{x}" y="77" font-size="13" fill="{c["muted"]}">{label}</text>')
    x = 28.0
    for i, (_, n) in enumerate(langs):
        w = 584 * n / total
        out.append(f'<rect x="{x:.1f}" y="106" width="{max(w - 3, 1):.1f}" height="10" rx="3" fill="{BAR[i]}"/>')
        x += w
    for i, (lang, n) in enumerate(langs):
        x = 28 + i * 118
        out.append(f'<circle cx="{x + 5}" cy="143" r="5" fill="{BAR[i]}"/>'
                   f'<text x="{x + 16}" y="147" font-size="12" fill="{c["text"]}">{escape(lang.replace("Jupyter Notebook", "Jupyter")[:12])} ({n})</text>')
    out.append(f'<text x="28" y="174" font-size="11" fill="{c["muted"]}">Counted by main language per project. '
               f'Refreshed {now:%d %b %Y}.</text></svg>')
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", help="read repositories from a JSON file instead of GitHub")
    args = ap.parse_args()
    repos = select(json.loads(Path(args.data).read_text()) if args.data else fetch_repos())
    if not repos:
        raise SystemExit("No repositories returned; leaving the profile unchanged.")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    block = f"<!-- recent:start -->\n{recent_list(repos)}\n<!-- recent:end -->"
    text, n = re.subn(r"<!-- recent:start -->.*?<!-- recent:end -->", lambda _: block, text, flags=re.S)
    if n != 1:
        raise SystemExit("Expected exactly one recent:start/recent:end block in README.md.")
    now = datetime.now(timezone.utc)
    (ROOT / "assets").mkdir(exist_ok=True)
    for theme in THEMES:
        (ROOT / "assets" / f"stats-{theme}.svg").write_text(card(repos, theme, now), encoding="utf-8")
    readme.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
