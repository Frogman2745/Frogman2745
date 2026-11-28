"""Generate the animated SVGs used by the profile README.

Run:  python scripts/build_profile_svgs.py   (standard library only)
Writes assets/*.svg. Edit the DATA below, never the SVGs by hand.

Design rules
- Every number on a card is copied from the project's own README or
  profile-facts.md. Do not add one that a reader cannot check.
- CSS animations only (no SMIL), so the prefers-reduced-motion rule
  switches every effect off. The un-animated state is the finished
  frame: if animation is off, nothing is hidden.
- GitHub serves these through <img>, so no scripts and no web fonts.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"

BG, PANEL, LINE = "#07070B", "#0E0E14", "#23232D"
TEXT, MUTED, DIM = "#F5F5F7", "#9A9AA6", "#4A4A55"
VIOLET, AMBER, GREEN, RED, BLUE = "#A78BFA", "#F5A623", "#10B981", "#F87171", "#60A5FA"
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,Menlo,monospace"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, body, extra_css="", label=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
<title>{esc(label)}</title>
<style>
  .mono{{font-family:{MONO}}} .sans{{font-family:{SANS}}}
  .fb{{transform-box:fill-box}}
  @keyframes rise{{from{{opacity:0;transform:translateY(10px)}}}}
  @keyframes fade{{from{{opacity:0}}}}
  @keyframes edge{{to{{stroke-dashoffset:-1000}}}}
  @keyframes blink{{50%{{opacity:.15}}}}
  .rise{{animation:rise .7s cubic-bezier(.2,.8,.2,1) both}}
  .edge{{stroke-dasharray:90 910;animation:edge 7s linear infinite}}
  .blink{{animation:blink 1.4s steps(2) infinite}}
  {extra_css}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
</style>
<defs>
  <linearGradient id="spectrum" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{VIOLET}"/><stop offset=".5" stop-color="{AMBER}"/><stop offset="1" stop-color="{GREEN}"/>
  </linearGradient>
  <radialGradient id="glow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{VIOLET}" stop-opacity=".16"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/>
  </radialGradient>
</defs>
{body}
</svg>
"""


def frame(w, h, accent):
    # The glow is clipped to the card so it can't show square edges past the rounded corner.
    return f"""<clipPath id="card"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18"/></clipPath>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{PANEL}" stroke="{LINE}"/>
<circle cx="{w-60}" cy="40" r="150" fill="url(#glow)" clip-path="url(#card)"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="none" stroke="{accent}" stroke-width="2" pathLength="1000" class="edge" opacity=".9"/>"""


# --------------------------------------------------------------------------
# Project cards (580 x 300). Left: words. Right: a small animated scene.
# --------------------------------------------------------------------------
W, H = 580, 300


def card(no, lane, title, metric, metric_label, chips, accent, scene, label, scene_css=""):
    chip_x, chip_svg = 28, []
    for c in chips:
        w = 14 + 7.6 * len(c)
        chip_svg.append(f'<g class="rise" style="animation-delay:{.55 + .06*len(chip_svg):.2f}s">'
                        f'<rect x="{chip_x}" y="248" width="{w:.0f}" height="24" rx="12" fill="#ffffff08" stroke="{LINE}"/>'
                        f'<text x="{chip_x + 7}" y="264" class="mono" font-size="11.5" fill="{MUTED}">{esc(c)}</text></g>')
        chip_x += w + 8
    t1, _, t2 = title.partition("\n")
    body = f"""{frame(W, H, accent)}
<g class="rise" style="animation-delay:.05s">
  <circle cx="34" cy="38" r="4.5" fill="{accent}" class="blink"/>
  <text x="46" y="42" class="mono" font-size="11.5" letter-spacing="1.6" fill="{MUTED}">{no} · {esc(lane)}</text>
</g>
<g class="rise" style="animation-delay:.15s">
  <text x="28" y="84" class="sans" font-size="25" font-weight="700" fill="{TEXT}">{esc(t1)}</text>
  {f'<text x="28" y="114" class="sans" font-size="25" font-weight="700" fill="{TEXT}">{esc(t2)}</text>' if t2 else ''}
</g>
<g class="rise" style="animation-delay:.3s">
  <text x="28" y="{180 if t2 else 162}" class="sans" font-size="38" font-weight="800" fill="{accent}">{esc(metric)}</text>
  <text x="28" y="{204 if t2 else 186}" class="mono" font-size="12" fill="{MUTED}">{esc(metric_label)}</text>
</g>
{''.join(chip_svg)}
<g transform="translate(330 58)">{scene}</g>"""
    return svg(W, H, body, scene_css, label)


def scene_hash_chain(accent):
    # Five decision blocks; a verification pulse walks the chain, then a check.
    blocks = []
    for i in range(5):
        y = i * 34
        blocks.append(f"""<g class="blk" style="animation-delay:{i*.45:.2f}s">
  <rect x="20" y="{y}" width="150" height="26" rx="6" fill="#ffffff06" stroke="{LINE}"/>
  <text x="32" y="{y+17}" class="mono" font-size="11" fill="{MUTED}">#{i+1} {['a3f9','7c21','e04b','19d6','b8e2'][i]}…</text>
  <circle cx="152" cy="{y+13}" r="5" fill="{accent}" class="dot" style="animation-delay:{i*.45:.2f}s"/>
</g>""")
        if i < 4:
            blocks.append(f'<line x1="95" y1="{y+26}" x2="95" y2="{y+34}" stroke="{DIM}" stroke-width="2"/>')
    check = f"""<g class="ok"><rect x="20" y="174" width="150" height="20" rx="10" fill="{accent}" fill-opacity=".14"/>
<text x="95" y="188" text-anchor="middle" class="mono" font-size="10.5" font-weight="700" fill="{accent}">CHAIN VERIFIED</text></g>"""
    css = f"""@keyframes dot{{0%,8%{{opacity:.15}}12%,100%{{opacity:1}}}}
.dot{{animation:dot 4.6s ease-out infinite}}
@keyframes ok{{0%,55%{{opacity:0}}62%,100%{{opacity:1}}}}
.ok{{animation:ok 4.6s ease-out infinite}}"""
    return "".join(blocks) + check, css


def scene_filings(accent):
    docs = []
    for i, name in enumerate(["MSFT", "GOOGL", "AMZN"]):
        x = i * 72
        lines = "".join(f'<rect x="{x+10}" y="{36+j*12}" width="{36 if j % 3 == 2 else 48}" height="4" rx="2" fill="{DIM}"/>' for j in range(9))
        docs.append(f"""<g>
  <rect x="{x}" y="10" width="64" height="150" rx="6" fill="#ffffff06" stroke="{LINE}"/>
  <text x="{x+32}" y="28" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{TEXT}">{name}</text>
  {lines}
  <rect x="{x+6}" y="34" width="52" height="10" rx="3" fill="{accent}" fill-opacity=".35" class="scan" style="animation-delay:{i*.6:.1f}s"/>
  <g class="tick" style="animation-delay:{i*.6:.1f}s"><circle cx="{x+32}" cy="176" r="10" fill="{accent}"/>
  <path d="M{x+27} 176 l4 4 l7 -8" stroke="{PANEL}" stroke-width="2.4" fill="none" stroke-linecap="round"/></g>
</g>""")
    css = """@keyframes scan{0%{transform:translateY(0);opacity:0}10%{opacity:1}60%{transform:translateY(96px);opacity:1}70%,100%{transform:translateY(96px);opacity:0}}
.scan{animation:scan 3.6s ease-in-out infinite}
@keyframes tick{0%,58%{opacity:0;transform:scale(.4)}66%,100%{opacity:1;transform:scale(1)}}
.tick{transform-box:fill-box;transform-origin:center;animation:tick 3.6s ease-out infinite}"""
    return "".join(docs), css


def scene_bars(accent):
    # On-time share of measured arrivals, Jan-Feb 2025, from the project's dashboard.
    data = [("HA", 84.65), ("WN", 84.16), ("NK", 81.64), ("DL", 80.47),
            ("UA", 79.93), ("AS", 79.45), ("AA", 78.63), ("G4", 75.62)]
    bars = []
    for i, (code, v) in enumerate(data):
        h = (v - 70) / 16 * 140
        x = 8 + i * 27
        bars.append(f"""<rect x="{x}" y="{165-h:.1f}" width="18" height="{h:.1f}" rx="3" fill="{accent}" fill-opacity="{.95 - i*.07:.2f}" class="bar fb" style="animation-delay:{.4 + i*.09:.2f}s"/>
<text x="{x+9}" y="182" text-anchor="middle" class="mono" font-size="9.5" fill="{MUTED}">{code}</text>""")
    axis = f'<line x1="2" y1="165" x2="226" y2="165" stroke="{DIM}"/><text x="2" y="200" class="mono" font-size="9.5" fill="{DIM}">on-time %, axis from 70</text>'
    css = """@keyframes grow{from{transform:scaleY(0)}}
.bar{transform-origin:bottom;animation:grow .9s cubic-bezier(.2,.8,.2,1) both}"""
    return axis + "".join(bars), css


def scene_three_way(accent):
    nodes = [("PO", 10, 10), ("RECEIPT", 150, 10), ("INVOICE", 80, 150)]
    out = []
    for name, x, y in nodes:
        out.append(f"""<g><rect x="{x}" y="{y}" width="72" height="34" rx="7" fill="#ffffff06" stroke="{LINE}"/>
<text x="{x+36}" y="{y+21}" text-anchor="middle" class="mono" font-size="10.5" font-weight="700" fill="{TEXT}">{name}</text></g>""")
    out.append(f"""<g fill="none" stroke-width="2">
<path d="M46 44 L116 92" stroke="{accent}" class="flow"/>
<path d="M186 44 L116 92" stroke="{accent}" class="flow" style="animation-delay:.3s"/>
<path d="M116 150 L116 108" stroke="{accent}" class="flow" style="animation-delay:.6s"/>
</g>
<circle cx="116" cy="100" r="15" fill="{PANEL}" stroke="{accent}" stroke-width="2"/>
<path d="M109 100 l5 5 l9 -10" stroke="{accent}" stroke-width="2.6" fill="none" stroke-linecap="round" class="pop fb"/>
<g class="flag"><rect x="160" y="84" width="76" height="22" rx="11" fill="{RED}" fill-opacity=".16"/>
<text x="198" y="99" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{RED}">EXCEPTION</text></g>""")
    css = """@keyframes flow{from{stroke-dashoffset:0}to{stroke-dashoffset:-24}}
.flow{stroke-dasharray:6 6;animation:flow .8s linear infinite}
@keyframes pop{0%,30%{transform:scale(0)}40%,100%{transform:scale(1)}}
.pop{transform-origin:center;animation:pop 3s ease-out infinite}
@keyframes flag{0%,55%{opacity:0}62%,90%{opacity:1}100%{opacity:0}}
.flag{animation:flag 3s ease-out infinite}"""
    return "".join(out), css


def scene_radar(accent):
    cx, cy, r = 115, 100, 92
    rings = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r*k:.0f}" fill="none" stroke="{LINE}"/>' for k in (1, .66, .33))
    body = f"""{rings}
<line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{LINE}"/><line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="{LINE}"/>
<g class="sweep"><path d="M{cx} {cy} L{cx+r} {cy} A{r} {r} 0 0 0 {cx+r*0.866:.1f} {cy-r*0.5:.1f} Z" fill="{accent}" fill-opacity=".22"/>
<line x1="{cx}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{accent}" stroke-width="2"/></g>
<rect x="{cx-6}" y="{cy-6}" width="12" height="12" rx="2" fill="{TEXT}"/>
<text x="{cx+10}" y="{cy+20}" class="mono" font-size="9" fill="{MUTED}">BASE</text>
<g class="fire"><circle cx="{cx+52}" cy="{cy-50}" r="7" fill="{RED}"/><circle cx="{cx+52}" cy="{cy-50}" r="13" fill="none" stroke="{RED}" class="ring fb"/></g>
<g class="fire" style="animation-delay:.7s"><circle cx="{cx-58}" cy="{cy+34}" r="7" fill="{RED}"/><circle cx="{cx-58}" cy="{cy+34}" r="13" fill="none" stroke="{RED}" class="ring fb" style="animation-delay:.7s"/></g>
<g class="ac1"><path d="M{cx} {cy} l-5 9 h10 z" fill="{AMBER}"/></g>
<g class="ac2"><path d="M{cx} {cy} l-5 9 h10 z" fill="{AMBER}"/></g>"""
    css = f"""@keyframes spin{{to{{transform:rotate(-360deg)}}}}
.sweep{{transform-origin:{cx}px {cy}px;animation:spin 4s linear infinite}}
@keyframes ring{{from{{transform:scale(.5);opacity:1}}to{{transform:scale(1.6);opacity:0}}}}
.ring{{transform-origin:center;animation:ring 1.6s ease-out infinite}}
@keyframes ac1{{0%{{transform:translate(0,0)}}45%,55%{{transform:translate(48px,-44px)}}100%{{transform:translate(0,0)}}}}
@keyframes ac2{{0%{{transform:translate(0,0)}}45%,55%{{transform:translate(-54px,30px)}}100%{{transform:translate(0,0)}}}}
.ac1{{animation:ac1 6s ease-in-out infinite}} .ac2{{animation:ac2 6s ease-in-out infinite;animation-delay:1.2s}}"""
    return body, css


def scene_browser(accent):
    blocks = [(12, 40, 206, 34, accent, .35), (12, 82, 98, 54, BLUE, .25), (118, 82, 100, 54, AMBER, .25),
              (12, 144, 206, 12, DIM, 1), (12, 162, 150, 12, DIM, 1)]
    out = [f"""<rect x="0" y="0" width="230" height="190" rx="10" fill="#ffffff06" stroke="{LINE}"/>
<rect x="0" y="0" width="230" height="26" rx="10" fill="#ffffff08"/>
<circle cx="14" cy="13" r="4" fill="{RED}"/><circle cx="28" cy="13" r="4" fill="{AMBER}"/><circle cx="42" cy="13" r="4" fill="{GREEN}"/>
<rect x="58" y="7" width="160" height="12" rx="6" fill="#ffffff0a"/><text x="66" y="17" class="mono" font-size="8.5" fill="{MUTED}">froghausstudios.com</text>"""]
    for i, (x, y, w, h, c, o) in enumerate(blocks):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}" fill-opacity="{o}" class="rise" style="animation-delay:{.5 + i*.15:.2f}s"/>')
    out.append(f'<path d="M180 120 l0 16 l4 -4 l4 8 l3 -1 l-4 -8 l6 0 z" fill="{TEXT}" class="cur"/>')
    css = """@keyframes cur{0%,100%{transform:translate(0,0)}50%{transform:translate(-60px,-50px)}}
.cur{animation:cur 5s ease-in-out infinite}"""
    return "".join(out), css


def scene_tactical(accent):
    # Stylized tactical display: grid, flight tracks, pulsing incidents, a locked target.
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="190" stroke="{LINE}"/>' for x in range(0, 231, 46))
    grid += "".join(f'<line x1="0" y1="{y}" x2="230" y2="{y}" stroke="{LINE}"/>' for y in range(0, 191, 38))
    body = f"""<rect x="0" y="0" width="230" height="190" rx="8" fill="#ffffff04" stroke="{LINE}"/>{grid}
<path d="M40 30 L70 60 L62 96 L96 128 L120 176" fill="none" stroke="{accent}" stroke-opacity=".35" stroke-width="10" stroke-linejoin="round"/>
<g class="inc"><circle cx="66" cy="52" r="6" fill="{RED}"/><circle cx="66" cy="52" r="12" fill="none" stroke="{RED}" class="ring fb"/></g>
<g class="inc"><circle cx="150" cy="120" r="6" fill="{RED}"/><circle cx="150" cy="120" r="12" fill="none" stroke="{RED}" class="ring fb" style="animation-delay:.8s"/></g>
<path d="M20 160 Q110 40 200 30" fill="none" stroke="{DIM}" stroke-dasharray="4 5"/>
<g class="t1"><path d="M0 -5 L10 0 L0 5 L2 0 Z" fill="{AMBER}"/></g>
<g class="t2"><path d="M0 -5 L10 0 L0 5 L2 0 Z" fill="{accent}"/></g>
<g class="lock fb"><rect x="136" y="106" width="28" height="28" fill="none" stroke="{accent}" stroke-width="2" stroke-dasharray="7 14"/></g>
<text x="8" y="184" class="mono" font-size="9" fill="{MUTED}">TARGETS 53 · SYNTHETIC</text>"""
    css = """@keyframes ring{from{transform:scale(.5);opacity:1}to{transform:scale(1.7);opacity:0}}
.ring{transform-origin:center;animation:ring 1.6s ease-out infinite}
@keyframes t1{0%{transform:translate(20px,160px) rotate(-50deg)}50%{transform:translate(110px,96px) rotate(-30deg)}100%{transform:translate(200px,30px) rotate(-10deg)}}
.t1{transform:translate(110px,96px) rotate(-30deg);animation:t1 5s linear infinite}
@keyframes t2{0%,100%{transform:translate(190px,170px) rotate(200deg)}50%{transform:translate(160px,132px) rotate(220deg)}}
.t2{transform:translate(160px,132px) rotate(220deg);animation:t2 4s ease-in-out infinite}
@keyframes lock{0%,100%{transform:scale(1.3);opacity:.4}50%{transform:scale(1);opacity:1}}
.lock{transform-origin:center;animation:lock 2s ease-in-out infinite}"""
    return body, css


CARDS = [
    ("security-evidence-workbench", "01", "GRC / SECURITY ANALYST", "Security Evidence\nWorkbench", "1,769",
     "CISA KEV entries, SHA-256 pinned", ["Python", "SQLite", "NIST CSF 2.0"], GREEN, scene_hash_chain,
     "Security Evidence Workbench: 1,769 CISA KEV entries pinned by SHA-256, hash-linked review log"),
    ("cyber-disclosure-monitor", "02", "GRC", "Cyber Disclosure\nEvidence Monitor", "6 / 6",
     "10-K Item 1C anchors matched", ["Python", "SEC EDGAR", "hash chain"], VIOLET, scene_filings,
     "Cyber Disclosure Evidence Monitor: 6 of 6 anchors matched in Microsoft, Alphabet and Amazon 10-K filings"),
    ("airline-reliability", "03", "DATA / REPORTING", "Airline Reliability\nAnalytics", "1,158,590",
     "flights reconciled, Jan–Feb 2025", ["Python", "SQLite", "Power BI"], BLUE, scene_bars,
     "Airline Reliability Analytics: 1,158,590 flights reconciled; on-time rate by carrier"),
    ("three-way-match", "04", "DATA / OPERATIONS", "Three-Way Match &\nReconciliation", "96% · 84.4%",
     "precision · recall vs. seeded truth", ["SQL", "Excel", "Power BI"], AMBER, scene_three_way,
     "Three-Way Match: 96 percent precision and 84.4 percent recall under lenient matching, synthetic data"),
    ("tankerline", "05", "OPERATIONS / AI OPS", "Tankerline", "0",
     "hard-constraint violations · 120 scenarios", ["OR-Tools CP-SAT", "FastAPI"], RED, scene_radar,
     "Tankerline: 0 hard-constraint violations across 120 seeded scenarios; a solver proposes and a human approves every plan"),
    ("osiris", "06", "OPERATIONS", "OSIRIS\nTactical Map", "54",
     "Vitest tests in CI · synthetic data", ["React 19", "TypeScript", "Canvas 2D"], "#22D3EE", scene_tactical,
     "OSIRIS tactical map: React and TypeScript wildfire-operations simulation, 54 tests in CI, synthetic data"),
    ("froghaus-studios", "07", "CLIENT WORK", "Froghaus Studios", "1 client",
     "SoCal Marine Services · in progress", ["React", "Vercel", "Node"], VIOLET, scene_browser,
     "Froghaus Studios: web design and development; client site for SoCal Marine Services in progress"),
]


# --------------------------------------------------------------------------
# Headline (1180 x 190) and career timeline (1180 x 250)
# --------------------------------------------------------------------------
def headline():
    roles = ["SECURITY / GRC", "DATA & REPORTING", "OPERATIONS & LOGISTICS", "AI OPERATIONS"]
    x, parts = 150, []
    for i, r in enumerate(roles):
        parts.append(f'<text x="{x}" y="160" class="mono role" font-size="14" font-weight="700" letter-spacing="1.5" style="animation-delay:{i*1.5:.1f}s">{esc(r)}</text>')
        x += 9.2 * len(r) + 34
        if i < 3:
            parts.append(f'<text x="{x-24}" y="160" class="mono" font-size="14" fill="{DIM}">/</text>')
    body = f"""{frame(1180, 190, VIOLET)}
<text x="40" y="66" class="sans" font-size="34" font-weight="800" fill="{TEXT}">Former CAL FIRE air base manager</text>
<rect x="38" y="36" width="600" height="40" fill="{PANEL}" class="type1"/>
<text x="40" y="112" class="sans" font-size="34" font-weight="800" fill="url(#spectrum)">building security, data, and automation tools.</text>
<rect x="38" y="82" width="790" height="42" fill="{PANEL}" class="type2"/>
<rect x="835" y="86" width="14" height="32" fill="{AMBER}" class="blink"/>
<text x="40" y="160" class="mono" font-size="13" letter-spacing="1.6" fill="{MUTED}">OPEN TO ▸</text>
{''.join(parts)}"""
    css = f"""@keyframes wipe{{from{{transform:scaleX(1)}}to{{transform:scaleX(0)}}}}
.type1,.type2{{transform-box:fill-box;transform-origin:right;transform:scaleX(0);animation:wipe 1.1s steps(32) both}}
.type2{{animation-duration:1.5s;animation-timing-function:steps(46);animation-delay:1.2s}}
.role{{fill:{TEXT}}}
@keyframes role{{0%,22%{{fill:{AMBER}}}26%,100%{{fill:{TEXT}}}}}
.role{{animation:role 6s linear infinite}}"""
    return svg(1180, 190, body, css,
               "Former CAL FIRE air base manager building security, data, and automation tools. "
               "Open to security / GRC, data and reporting, operations and logistics, AI operations.")


def timeline():
    stops = [  # from profile-facts.md
        (110, "2014–2020", "Seal Beach Lifeguard Assn.", "Area Supervisor · Rescue Diver", BLUE),
        (360, "2020–2024", "CAL FIRE", "Air Base Manager / Firefighter / EMT", RED),
        (610, "2024–2025", "Gold's Gym SoCal", "Maintenance & Logistics Manager", AMBER),
        (840, "2025–now", "Froghaus Studios", "Founder & developer", VIOLET),
        (1070, "Jan 2027", "WGU", "B.S. Cybersecurity & IA", GREEN),
    ]
    nodes = []
    for i, (x, when, org, role, c) in enumerate(stops):
        d = .5 + i * .35
        nodes.append(f"""<g class="rise" style="animation-delay:{d:.2f}s">
  <circle cx="{x}" cy="120" r="11" fill="{PANEL}" stroke="{c}" stroke-width="3"/>
  <circle cx="{x}" cy="120" r="4" fill="{c}"/>
  <text x="{x}" y="88" text-anchor="middle" class="mono" font-size="13" font-weight="700" fill="{c}">{esc(when)}</text>
  <text x="{x}" y="160" text-anchor="middle" class="sans" font-size="16" font-weight="700" fill="{TEXT}">{esc(org)}</text>
  <text x="{x}" y="182" text-anchor="middle" class="sans" font-size="12.5" fill="{MUTED}">{esc(role)}</text>
</g>""")
    body = f"""{frame(1180, 230, AMBER)}
<text x="40" y="44" class="mono" font-size="12" letter-spacing="2" fill="{MUTED}">FLIGHT LOG</text>
<line x1="110" y1="120" x2="1070" y2="120" stroke="{DIM}" stroke-width="2"/>
<line x1="110" y1="120" x2="1070" y2="120" stroke="url(#spectrum)" stroke-width="3" pathLength="1000" class="draw"/>
<line x1="1070" y1="120" x2="1070" y2="120" stroke="{GREEN}"/>
{''.join(nodes)}
<g class="plane"><path d="M0 -6 L14 0 L0 6 L3 0 Z" fill="{AMBER}"/></g>
<text x="1070" y="210" text-anchor="middle" class="mono" font-size="10.5" fill="{DIM}">upcoming</text>"""
    css = """@keyframes draw{from{stroke-dashoffset:1000}to{stroke-dashoffset:0}}
.draw{stroke-dasharray:1000;animation:draw 2.4s cubic-bezier(.4,0,.2,1) both}
@keyframes fly{from{transform:translate(110px,120px)}to{transform:translate(1036px,120px)}}
.plane{transform:translate(1036px,120px);animation:fly 2.4s cubic-bezier(.4,0,.2,1) both}"""
    return svg(1180, 230, body, css,
               "Career timeline: Seal Beach Lifeguard Association 2014 to 2020; CAL FIRE air base manager, "
               "firefighter and EMT 2020 to 2024; Gold's Gym SoCal 2024 to 2025; Froghaus Studios 2025 to now; "
               "WGU B.S. Cybersecurity and Information Assurance begins January 2027.")


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "headline.svg").write_text(headline(), encoding="utf-8")
    (OUT / "timeline.svg").write_text(timeline(), encoding="utf-8")
    for slug, no, lane, title, metric, mlabel, chips, accent, scene_fn, label in CARDS:
        scene, css = scene_fn(accent)
        (OUT / f"card-{slug}.svg").write_text(
            card(no, lane, title, metric, mlabel, chips, accent, scene, label, css), encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "SVGs to", OUT)


if __name__ == "__main__":
    main()
