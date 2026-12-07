#!/usr/bin/env python3
"""Builds the SVG cards for the GitHub profile README of Muhammad Ahmad Zia.

Runs daily in GitHub Actions. Reads public data only:
  - GitHub GraphQL (contribution calendar, stars, followers) with the workflow's GITHUB_TOKEN
  - npm downloads API and pypistats.org for package downloads

Writes assets/header.svg, assets/skyline.svg and assets/stats.svg.
Colours follow ahmadzia.com: #0d2018, #3a7a4e, #c5dfc9, #f3f0e8.
Standard library only.
"""
import base64, datetime as dt, json, math, os, pathlib, random, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
USER = os.environ.get("PROFILE_USER", "MuhammadAhmadZia")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

NPM = ["agent-traffic-gate", "agentic-commerce-readiness", "ai-carbon-report", "ai-disclosure-check",
       "ai-privacy-check", "ai-ready-audit", "ai-traffic-insights", "astro-ai-ready", "astro-seo-check",
       "dpp-readiness", "green-claims-check", "green-site-audit", "llm-cost-shield", "llm-store-review",
       "payguard-check", "rag-content-guard", "returns-reducer", "right-size-model", "shopbot-shield",
       "store-bot-accuracy-test", "storefront-vitals", "vibe-storeguard", "webmcp-store-tools"]
PYPI = ["model-file-guard", "llm-cost-shield", "shopbot-shield", "rag-content-guard", "green-batch-ai",
        "tabular-model-robustness", "ai-traffic-insights", "sdg-alignment", "greeninfer",
        "green-ai-research-kit", "parallel-inference-tuner"]
TOOLS = "30+"

DARK, DARK2, GREEN, MINT, CREAM = "#0d2018", "#16352a", "#3a7a4e", "#c5dfc9", "#f3f0e8"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def get_json(url, data=None, headers=None, timeout=20):
    req = urllib.request.Request(url, data=data, headers={"User-Agent": "ahmadzia-profile", **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def github():
    """Contribution calendar for the last year, total stars and followers."""
    if not TOKEN:
        return None
    q = """query($login:String!){user(login:$login){followers{totalCount}
      repositories(first:100, ownerAffiliations:OWNER, privacy:PUBLIC){nodes{stargazerCount}}
      contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""
    body = json.dumps({"query": q, "variables": {"login": USER}}).encode()
    d = get_json("https://api.github.com/graphql", body, {"Authorization": f"bearer {TOKEN}"})["data"]["user"]
    cal = d["contributionsCollection"]["contributionCalendar"]
    weeks = [[(x["date"], x["contributionCount"]) for x in w["contributionDays"]] for w in cal["weeks"]]
    return {"weeks": weeks, "total": cal["totalContributions"],
            "stars": sum(n["stargazerCount"] for n in d["repositories"]["nodes"]),
            "followers": d["followers"]["totalCount"]}


def npm_downloads():
    try:
        d = get_json("https://api.npmjs.org/downloads/point/last-month/" + ",".join(NPM))
        live = [v for v in d.values() if v]
        return sum(v.get("downloads", 0) for v in live), len(live)
    except Exception as e:
        print("npm downloads unavailable:", e, file=sys.stderr)
        return None, 0


def pypi_downloads():
    total, ok = 0, False
    for p in PYPI:
        try:
            total += get_json(f"https://pypistats.org/api/packages/{p}/recent")["data"]["last_month"]
            ok = True
        except Exception as e:
            print(f"pypistats {p}:", e, file=sys.stderr)
    return total if ok else None


def fmt(n):
    if n is None:
        return "new"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 10_000:
        return f"{n / 1000:.0f}K"
    if n >= 1000:
        return f"{n / 1000:.1f}K"
    return f"{n:,}"


def defs(extra=""):
    return f"""<defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{DARK}"/><stop offset="1" stop-color="{DARK2}"/></linearGradient>
    <radialGradient id="glow" cx="0.82" cy="0.1" r="0.7"><stop offset="0" stop-color="{GREEN}" stop-opacity="0.55"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
    <radialGradient id="glow2" cx="0.1" cy="1" r="0.6"><stop offset="0" stop-color="{MINT}" stop-opacity="0.12"/><stop offset="1" stop-color="{MINT}" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{MINT}" stroke-opacity="0.05"/></pattern>
    {extra}
  </defs>"""


def frame(w, h):
    return f"""<rect width="{w}" height="{h}" rx="22" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" rx="22" fill="url(#grid)"/>
  <rect width="{w}" height="{h}" rx="22" fill="url(#glow)"/>
  <rect width="{w}" height="{h}" rx="22" fill="url(#glow2)"/>
  <rect x="14" y="14" width="{w - 28}" height="{h - 28}" rx="16" fill="none" stroke="{MINT}" stroke-opacity="0.22"/>"""


def header_svg(stars):
    W, H = 1000, 300
    img = ""
    photo = ROOT / "assets" / "avatar.jpg"
    if photo.exists():
        img = base64.b64encode(photo.read_bytes()).decode()
    chips = ["AI cost", "AI security", "AI search visibility", "Green AI"]
    x, chip_svg = 70, []
    for c in chips:
        w = 26 + len(c) * 8.6
        chip_svg.append(f'<rect x="{x}" y="222" width="{w:.0f}" height="34" rx="17" fill="{MINT}" fill-opacity="0.08" stroke="{MINT}" stroke-opacity="0.45"/>'
                        f'<text x="{x + w / 2:.0f}" y="244" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="600" fill="{CREAM}">{c}</text>')
        x += w + 12
    avatar = (f'<clipPath id="av"><circle cx="128" cy="112" r="58"/></clipPath>'
              f'<image href="data:image/jpeg;base64,{img}" x="70" y="54" width="116" height="116" clip-path="url(#av)" preserveAspectRatio="xMidYMid slice"/>') if img else ""
    stat = f"{TOOLS}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Muhammad Ahmad Zia (Ahmad Zia), AI consultant for ecommerce and green AI researcher</title>
  <desc id="d">Profile card: cheaper, safer and greener AI for online stores. {TOOLS} free open-source tools and agent skills on npm and PyPI. ahmadzia.com</desc>
  {defs()}
  <style>
    .arc{{stroke-dasharray:420;stroke-dashoffset:420;animation:draw 2.4s ease-out .3s forwards}}
    @keyframes draw{{to{{stroke-dashoffset:0}}}}
    .ring{{animation:pulse 4s ease-in-out infinite}}
    @keyframes pulse{{0%,100%{{stroke-opacity:.9}}50%{{stroke-opacity:.35}}}}
    @media (prefers-reduced-motion:reduce){{.arc{{animation:none;stroke-dashoffset:0}}.ring{{animation:none}}}}
  </style>
  {frame(W, H)}
  {avatar}
  <circle class="ring" cx="128" cy="112" r="62" fill="none" stroke="{MINT}" stroke-width="3"/>
  <text x="214" y="70" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{MINT}">@{USER}</text>
  <path class="arc" d="M440 66 C 500 50, 570 52, 640 70" fill="none" stroke="{MINT}" stroke-opacity="0.5" stroke-width="1.5"/>
  <text x="212" y="128" font-family="{SERIF}" font-size="42" font-weight="700" fill="{CREAM}">Muhammad Ahmad Zia</text>
  <text x="214" y="164" font-family="{SANS}" font-size="18" fill="{MINT}">Cheaper, safer and greener AI for online stores</text>
  <text x="214" y="190" font-family="{SANS}" font-size="14" fill="{CREAM}" fill-opacity="0.7">AI consultant since 2020 · Green AI researcher, University of Lahore</text>
  {''.join(chip_svg)}
  <line x1="770" y1="70" x2="770" y2="200" stroke="{MINT}" stroke-opacity="0.2"/>
  <text x="868" y="128" text-anchor="middle" font-family="{SANS}" font-size="62" font-weight="800" fill="{CREAM}">{stat}</text>
  <text x="868" y="156" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="2.5" fill="{MINT}">OPEN-SOURCE TOOLS</text>
  <text x="868" y="182" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{CREAM}" fill-opacity="0.65">npm · PyPI · agent skills</text>
  <text x="{W - 34}" y="{H - 30}" text-anchor="end" font-family="{MONO}" font-size="13" font-weight="600" fill="{MINT}">ahmadzia.com</text>
</svg>
"""


LEVELS = ["#1d3a2c", "#2b5a3e", GREEN, "#6fa77d", MINT]


def shade(hexc, f):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(c * f))) for c in (r, g, b))


def skyline_svg(cal, preview=False):
    W, H = 1000, 360
    weeks = cal["weeks"]
    counts = [c for w in weeks for _, c in w]
    mx = max(counts) if counts else 0
    active = sum(1 for c in counts if c)
    busiest = ""
    if mx:
        busiest = max(((d, c) for w in weeks for d, c in w), key=lambda t: t[1])
    dx, dy = 7.6, 3.9
    ox, oy = 395, 95
    blocks = []
    cells = [(wi, di, c) for wi, w in enumerate(weeks) for di, (_, c) in enumerate(w)]
    cells.sort(key=lambda t: (t[0] + t[1], t[0]))
    for wi, di, c in cells:
        x = ox + (wi - di) * dx
        y = oy + (wi + di) * dy
        if c == 0:
            lvl, h = 0, 2
        else:
            q = c / mx
            lvl = 1 if q < .25 else 2 if q < .5 else 3 if q < .75 else 4
            h = 4 + math.sqrt(q) * 70
        col = LEVELS[lvl]
        top = f"{x:.1f},{y - h:.1f} {x + dx:.1f},{y + dy - h:.1f} {x:.1f},{y + 2 * dy - h:.1f} {x - dx:.1f},{y + dy - h:.1f}"
        left = f"{x - dx:.1f},{y + dy - h:.1f} {x:.1f},{y + 2 * dy - h:.1f} {x:.1f},{y + 2 * dy:.1f} {x - dx:.1f},{y + dy:.1f}"
        right = f"{x:.1f},{y + 2 * dy - h:.1f} {x + dx:.1f},{y + dy - h:.1f} {x + dx:.1f},{y + dy:.1f} {x:.1f},{y + 2 * dy:.1f}"
        delay = (wi + di) * 0.025
        blocks.append(f'<g class="b" style="animation-delay:{delay:.2f}s"><polygon points="{left}" fill="{shade(col, .62)}"/>'
                      f'<polygon points="{right}" fill="{shade(col, .8)}"/><polygon points="{top}" fill="{col}"/></g>')
    total = cal["total"]
    note = "Preview with sample data" if preview else f"Updated {dt.date.today():%d %b %Y}"
    busy = f"Busiest day: {busiest[1]}" if busiest else "Busiest day: n/a"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Contribution skyline of {USER}: {total:,} contributions in the last year</title>
  <desc id="d">An isometric city where each building is one day of GitHub contributions; taller means more. {active} active days.</desc>
  {defs()}
  <style>
    .b{{opacity:0;animation:rise .7s ease-out forwards}}
    @keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
    @media (prefers-reduced-motion:reduce){{.b{{animation:none;opacity:1}}}}
  </style>
  {frame(W, H)}
  <text x="54" y="74" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="2.5" fill="{MINT}">CONTRIBUTION SKYLINE</text>
  <text x="52" y="128" font-family="{SANS}" font-size="52" font-weight="800" fill="{CREAM}">{fmt(total)}</text>
  <text x="54" y="156" font-family="{SANS}" font-size="15" fill="{CREAM}" fill-opacity="0.85">contributions in the last year</text>
  <text x="54" y="196" font-family="{SANS}" font-size="14" fill="{MINT}">{active} active days</text>
  <text x="54" y="220" font-family="{SANS}" font-size="14" fill="{MINT}">{busy}</text>
  <g transform="translate(54 262)">
    {''.join(f'<rect x="{i * 22}" y="0" width="16" height="16" rx="3" fill="{c}"/>' for i, c in enumerate(LEVELS))}
    <text x="0" y="36" font-family="{SANS}" font-size="11" fill="{CREAM}" fill-opacity="0.6">less → more</text>
  </g>
  <g>{''.join(blocks)}</g>
  <text x="54" y="{H - 30}" font-family="{MONO}" font-size="11" fill="{CREAM}" fill-opacity="0.5">{note}</text>
  <text x="{W - 34}" y="{H - 30}" text-anchor="end" font-family="{MONO}" font-size="13" font-weight="600" fill="{MINT}">ahmadzia.com</text>
</svg>
"""


def stats_svg(items):
    W, H = 1000, 210
    tiles = []
    tw, gap = 214, 18
    for i, (label, value, sub) in enumerate(items):
        x = 48 + i * (tw + gap)
        tiles.append(f"""<g>
    <rect x="{x}" y="58" width="{tw}" height="112" rx="14" fill="{DARK}" fill-opacity="0.55" stroke="{MINT}" stroke-opacity="0.3"/>
    <text x="{x + 20}" y="86" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="1.5" fill="{MINT}">{label.upper()}</text>
    <text x="{x + 20}" y="134" font-family="{SANS}" font-size="38" font-weight="800" fill="{CREAM}">{value}</text>
    <text x="{x + 20}" y="156" font-family="{SANS}" font-size="12" fill="{CREAM}" fill-opacity="0.6">{sub}</text>
  </g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
  <title id="t">Open-source reach: {', '.join(f'{l} {v}' for l, v, _ in items)}</title>
  {defs()}
  {frame(W, H)}
  <text x="50" y="44" font-family="{SERIF}" font-size="20" font-weight="700" fill="{CREAM}">Open-source reach</text>
  {''.join(tiles)}
  <text x="{W - 34}" y="{H - 22}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{CREAM}" fill-opacity="0.5">updated daily</text>
</svg>
"""


def sample_calendar():
    random.seed(7)
    start = dt.date.today() - dt.timedelta(days=364)
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)
    weeks = []
    for w in range(53):
        days = []
        for d in range(7):
            day = start + dt.timedelta(days=w * 7 + d)
            if day > dt.date.today():
                break
            burst = 3 if 30 < w < 40 or w > 47 else 1
            c = 0 if random.random() < 0.35 else int(random.expovariate(0.35) * burst)
            days.append((day.isoformat(), c))
        weeks.append(days)
    return {"weeks": weeks, "total": sum(c for w in weeks for _, c in w), "stars": 0, "followers": 0}


def main():
    ASSETS.mkdir(exist_ok=True)
    preview = "--preview" in sys.argv
    cal = None if preview else github()
    if cal is None:
        preview = True
        cal = sample_calendar()
    npm, npm_live = (None, len(NPM)) if preview else npm_downloads()
    pypi = None if preview else pypi_downloads()
    (ASSETS / "header.svg").write_text(header_svg(cal["stars"]))
    (ASSETS / "skyline.svg").write_text(skyline_svg(cal, preview))
    (ASSETS / "stats.svg").write_text(stats_svg([
        ("Tools", str(TOOLS), "free, MIT licensed"),
        ("npm downloads", fmt(npm), f"last 30 days, {npm_live} packages"),
        ("PyPI downloads", fmt(pypi), "last 30 days, 11 packages"),
        ("GitHub stars", fmt(cal["stars"]) if not preview else "new", f"{cal['followers']} followers" if not preview else "across all repos"),
    ]))
    print("built", "preview" if preview else "live")


if __name__ == "__main__":
    main()
