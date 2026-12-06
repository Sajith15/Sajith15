"""Renders an animated contribution graph SVG from the GitHub GraphQL API.

Usage: GITHUB_TOKEN=... GH_USER=Sajith15 python contrib_graph.py assets/contrib.svg
"""
import json
import os
import sys
import urllib.request
from datetime import date

USER = os.environ.get("GH_USER", "Sajith15")
TOKEN = os.environ["GITHUB_TOKEN"]
OUT = sys.argv[1] if len(sys.argv) > 1 else "assets/contrib.svg"

QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
  totalContributions weeks{contributionDays{date weekday contributionCount}}}}}}"""

req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
    headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json", "User-Agent": "contrib-graph"},
)
cal = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = cal["weeks"]
total = cal["totalContributions"]

days = [d for w in weeks for d in w["contributionDays"]]
counts = sorted(d["contributionCount"] for d in days if d["contributionCount"] > 0)


def level(c):
    if c == 0 or not counts:
        return 0
    q = [counts[int(len(counts) * p)] for p in (0.25, 0.5, 0.75)]
    return 1 + sum(c > t for t in q)


best = max(days, key=lambda d: d["contributionCount"])
longest = cur = 0
for d in days:
    cur = cur + 1 if d["contributionCount"] else 0
    longest = max(longest, cur)
current = 0
for d in reversed(days):
    if d["contributionCount"]:
        current += 1
    elif d["date"] != days[-1]["date"]:
        break
active = sum(1 for d in days if d["contributionCount"])

# ---------------------------------------------------------------- layout
MONO = "'JetBrains Mono','Fira Code','SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SANS = "'Inter','Segoe UI',system-ui,-apple-system,Arial,sans-serif"
W, H = 1000, 268
CELL, GAP = 13, 3
STEP = CELL + GAP
X0, Y0 = 1000 - 24 - len(weeks) * STEP + GAP, 110
COLORS = ["#161b22", "#123a4a", "#0e7490", "#06b6d4", "#67e8f9"]

cells = []  # (week, weekday, count, level)
for wi, w in enumerate(weeks):
    for d in w["contributionDays"]:
        cells.append((wi, d["weekday"], d["contributionCount"], level(d["contributionCount"]), d["date"]))

# serpentine order for the worm
order = sorted(cells, key=lambda c: (c[0], c[1] if c[0] % 2 == 0 else -c[1]))


def center(c):
    return X0 + c[0] * STEP + CELL / 2, Y0 + c[1] * STEP + CELL / 2


pts = [center(c) for c in order]
cum = [0.0]
for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
    cum.append(cum[-1] + ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5)
length = cum[-1]
T = 24.0       # seconds for one full pass
START = 2.2    # worm starts after the grid has popped in
pos = {(c[0], c[1]): cum[i] / length * T for i, c in enumerate(order)}
path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)

rects = []
for wi, wd, cnt, lv, dt in cells:
    x, y = X0 + wi * STEP, Y0 + wd * STEP
    pop = 0.15 + (wi + wd) * 0.018
    eat = START + pos[(wi, wd)]
    rects.append(
        f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{COLORS[lv]}" '
        f'style="animation-delay:{pop:.2f}s,{eat:.2f}s"><title>{dt}: {cnt}</title></rect>'
    )

months, last = [], None
for wi, w in enumerate(weeks):
    m = date.fromisoformat(w["contributionDays"][0]["date"]).strftime("%b")
    if m != last and wi < len(weeks) - 2:
        months.append(f'<text x="{X0 + wi * STEP}" y="{Y0 - 10}" class="m">{m}</text>')
    last = m

trail = ""
for k, r in enumerate([4.2, 3.4, 2.6, 1.8]):
    b = START + 0.09 * (k + 1)
    trail += (f'<circle r="{r}" fill="#e879f9" opacity="{0.7 - k*0.14:.2f}" visibility="hidden">'
              f'<set attributeName="visibility" to="visible" begin="{b:.2f}s"/>'
              f'<animateMotion dur="{T}s" begin="{b:.2f}s" repeatCount="indefinite" calcMode="paced"><mpath href="#worm"/></animateMotion></circle>')

best_d = date.fromisoformat(best["date"]).strftime("%b %d")
stats = [("total", f"{total:,}"), ("best day", f'{best["contributionCount"]}'), ("longest streak", f"{longest}d"), ("active days", f"{active}")]
stat_svg = ""
for i, (k, v) in enumerate(stats):
    x = 360 + i * 160
    stat_svg += (f'<g class="st" style="animation-delay:{0.3 + i*0.15:.2f}s"><text x="{x}" y="58" class="v">{v}</text>'
                 f'<text x="{x}" y="76" class="k">{k}</text></g>')

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{total:,} contributions in the last year, with a glowing worm crawling through the graph.">
  <defs>
    <filter id="glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <path id="worm" d="{path}"/>
  </defs>
  <style>
    text {{ font-family: {MONO}; fill: #8b949e; font-size: 11px; }}
    .m {{ font-size: 10.5px; }}
    .v {{ font-family: {SANS}; font-size: 24px; font-weight: 800; fill: #e6edf3; }}
    .k {{ font-size: 10.5px; letter-spacing: .06em; }}
    .st {{ opacity: 0; animation: in .6s ease forwards; }}
    @keyframes in {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
    rect {{ transform-box: fill-box; transform-origin: center; transform: scale(0);
            animation: pop .35s cubic-bezier(.3,1.6,.5,1) forwards, eat {T}s linear infinite; }}
    @keyframes pop {{ to {{ transform: scale(1); }} }}
    @keyframes eat {{ 0% {{ opacity: 1; }} .6% {{ opacity: .1; }} 70% {{ opacity: .1; }} 100% {{ opacity: 1; }} }}
  </style>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="#0a0e14" stroke="#30363d" style="animation:none;transform:none"/>
  <text x="24" y="40" style="font-size:12.5px"><tspan fill="#60a5fa" font-weight="700">~</tspan> <tspan fill="#3fb950" font-weight="700">&#10095;</tspan> <tspan fill="#e6edf3">git log --since=1.year | wc -l</tspan></text>
  <text x="24" y="66" style="font-size:11px">last 12 months on GitHub</text>
  {stat_svg}
  <text x="{X0 - 8}" y="{Y0 + 1*STEP + 10}" text-anchor="end" class="m">Mon</text>
  <text x="{X0 - 8}" y="{Y0 + 3*STEP + 10}" text-anchor="end" class="m">Wed</text>
  <text x="{X0 - 8}" y="{Y0 + 5*STEP + 10}" text-anchor="end" class="m">Fri</text>
  {''.join(months)}
  {''.join(rects)}
  <g filter="url(#glow)">
    {trail}
    <circle r="5.5" fill="#f0abfc" visibility="hidden"><set attributeName="visibility" to="visible" begin="{START}s"/>
      <animateMotion dur="{T}s" begin="{START}s" repeatCount="indefinite" calcMode="paced"><mpath href="#worm"/></animateMotion></circle>
  </g>
  <g transform="translate({W-24} {H-18})">
    <text text-anchor="end" class="m">less <tspan fill="{COLORS[1]}">&#9632;</tspan><tspan fill="{COLORS[2]}">&#9632;</tspan><tspan fill="{COLORS[3]}">&#9632;</tspan><tspan fill="{COLORS[4]}">&#9632;</tspan> more</text>
  </g>
  <text x="24" y="{H-18}" class="m">updated {date.today():%b %d, %Y}</text>
</svg>
"""
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(svg)
print(f"wrote {OUT}: {total} contributions, {len(cells)} days")
