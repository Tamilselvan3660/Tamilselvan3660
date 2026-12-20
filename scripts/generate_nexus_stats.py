import collections
import datetime
import html
import json
import os
import urllib.request

USERNAME = os.environ.get("GITHUB_USER", "Tamilselvan3660")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "nexus-live-stats.svg")


def fetch_json(url: str):
    headers = {"User-Agent": "NexusEliteStats/1.0", "Accept": "application/vnd.github+json"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    user = fetch_json(f"https://api.github.com/users/{USERNAME}")
    repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")

    public_repos = int(user.get("public_repos", len(repos)))
    followers = int(user.get("followers", 0))
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in repos)

    lang_counts = collections.Counter()
    for r in repos:
        if not r.get("fork") and r.get("language"):
            lang_counts[r["language"]] += 1

    top_langs = lang_counts.most_common(5)
    total_lang_repos = sum(c for _, c in top_langs) or 1
    updated = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d UTC")

    lang_rows = []
    y = 84
    bar_colors = ["#00E5FF", "#C7D0DC", "#8493A8", "#4D647D", "#2E4057"]
    for idx, (lang, count) in enumerate(top_langs):
        pct = round((count / total_lang_repos) * 100)
        bar_w = max(14, int((count / total_lang_repos) * 280))
        color = bar_colors[idx % len(bar_colors)]
        lang_rows.append(
            f'<text x="640" y="{y}" font-family="ui-monospace, Menlo, Consolas, monospace" font-size="11.5" fill="#F5F7FA">{html.escape(lang)}</text>'
            f'<text x="1156" y="{y}" text-anchor="end" font-family="ui-monospace, Menlo, Consolas, monospace" font-size="11" fill="#8493A8">{count} repos ({pct}%)</text>'
            f'<rect x="760" y="{y - 10}" width="280" height="8" rx="4" fill="#101824"/>'
            f'<rect x="760" y="{y - 10}" width="{bar_w}" height="8" rx="4" fill="{color}"/>'
        )
        y += 30

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 240" width="1200" height="240" role="img" aria-label="Live GitHub Intelligence for {html.escape(USERNAME)}">
  <defs>
    <linearGradient id="stBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0A101A"/>
      <stop offset="100%" stop-color="#05070B"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="1198" height="238" rx="10" fill="url(#stBg)" stroke="#1C2B3D" stroke-width="1.2"/>
  <line x1="20" y1="1" x2="180" y2="1" stroke="#00E5FF" stroke-width="2"/>

  <text x="24" y="34" font-family="ui-monospace, Menlo, Consolas, monospace" font-size="12" letter-spacing="2.2" fill="#00E5FF">LIVE GITHUB INTELLIGENCE // {html.escape(USERNAME.upper())}</text>
  <text x="1176" y="34" text-anchor="end" font-family="ui-monospace, Menlo, Consolas, monospace" font-size="10.5" fill="#8493A8">SYNCED {updated}</text>
  <line x1="24" y1="48" x2="1176" y2="48" stroke="#152030" stroke-width="1"/>

  <!-- Left 4 Metric Tiles -->
  <g transform="translate(24, 68)" font-family="ui-monospace, Menlo, Consolas, monospace">
    <rect x="0" y="0" width="132" height="142" rx="8" fill="#070C14" stroke="#1B2A3C"/>
    <text x="16" y="32" font-size="10.5" fill="#8493A8">PUBLIC REPOS</text>
    <text x="16" y="88" font-size="34" font-weight="700" fill="#F5F7FA">{public_repos}</text>
    <text x="16" y="124" font-size="10" fill="#00E5FF">VERIFIED API</text>

    <rect x="148" y="0" width="132" height="142" rx="8" fill="#070C14" stroke="#1B2A3C"/>
    <text x="164" y="32" font-size="10.5" fill="#8493A8">TOTAL STARS</text>
    <text x="164" y="88" font-size="34" font-weight="700" fill="#F5F7FA">{total_stars}</text>
    <text x="164" y="124" font-size="10" fill="#C7D0DC">GITHUB REPOS</text>

    <rect x="296" y="0" width="132" height="142" rx="8" fill="#070C14" stroke="#1B2A3C"/>
    <text x="312" y="32" font-size="10.5" fill="#8493A8">TOTAL FORKS</text>
    <text x="312" y="88" font-size="34" font-weight="700" fill="#F5F7FA">{total_forks}</text>
    <text x="312" y="124" font-size="10" fill="#C7D0DC">OPEN SOURCE</text>

    <rect x="444" y="0" width="132" height="142" rx="8" fill="#070C14" stroke="#1B2A3C"/>
    <text x="460" y="32" font-size="10.5" fill="#8493A8">FOLLOWERS</text>
    <text x="460" y="88" font-size="34" font-weight="700" fill="#F5F7FA">{followers}</text>
    <text x="460" y="124" font-size="10" fill="#00E5FF">COMMUNITY</text>
  </g>

  <!-- Vertical Divider -->
  <line x1="618" y1="68" x2="618" y2="210" stroke="#182434" stroke-width="1"/>

  <!-- Right Language Distribution -->
  <text x="640" y="64" font-family="ui-monospace, Menlo, Consolas, monospace" font-size="11" letter-spacing="1.6" fill="#C7D0DC">PRIMARY LANGUAGES (OWNED REPOS)</text>
  {"".join(lang_rows)}
</svg>
"""
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUT_PATH} (repos={public_repos}, stars={total_stars}, forks={total_forks}, followers={followers})")


if __name__ == "__main__":
    main()
