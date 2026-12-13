"""
Builds every image card for the GitHub profile README, in light and dark versions.

    python tools/build_svgs.py

Writes assets/light/*.svg and assets/dark/*.svg. Edit the CONTENT below, re-run, commit.
SVGs are shown by GitHub as images, so: no scripts, no web fonts, no external images.
CSS animations inside the SVG do work.
"""
from pathlib import Path
from html import escape as esc

ROOT = Path(__file__).resolve().parent.parent
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "light": dict(bg="#ffffff", card="#f6f8f6", line="#d8e0db", text="#1b2420", muted="#5b6660",
                  accent="#2f7d5b", accent2="#a65d43", soft="#e4f1ea", soft2="#f8ebe4", head1="#1f3a30", head2="#2f6b54"),
    "dark": dict(bg="#0d1117", card="#151b23", line="#2a333d", text="#e6edf3", muted="#9aa7b2",
                 accent="#4fbf8b", accent2="#e08a68", soft="#12261e", soft2="#2a1a14", head1="#0f241d", head2="#1f4d3d"),
}

# ============================ CONTENT ============================
NAME = "Naveen Mogilipalem"
ROLE = "Product Manager"
TAGLINE = "I turn complex problems into products people adopt."
CHIPS = ["B2B SaaS", "Payments", "Data & Analytics", "AI Products"]

WHOAMI = [
    ("role", "Product Manager · 5+ years"),
    ("focus", "B2B SaaS · payments · data & AI products"),
    ("shipped_at", "Vertafore · Deloitte USI"),
    ("strengths", "discovery · prioritisation · stakeholder alignment"),
    ("recognition", "Employee of the Year, Vertafore"),
    ("location", "Hyderabad, India"),
    ("status", "open to PM / PO roles in India"),
]

IMPACT = [
    ("1 → 5", "states adopted online", "payments in year one"),
    ("70%", "first-year adoption", "payers and state users"),
    ("−15%", "churn on DCM", "data-driven prioritisation"),
    ("+25%", "product performance", "from NPS and error-rate work"),
]

PROJECTS = [  # (file id, emoji, tag, title, line)
    ("health", "🏥", "CASE STUDY + PROTOTYPE", "Cashless Health-Claim Companion", "AI pre-check tested against launch gates"),
    ("spotify", "🎧", "CAPSTONE", "Spotify: Podcast Chapters", "AI chapters and previews for long episodes"),
    ("miro", "🧩", "CAPSTONE", "Miro: Board to Action List", "Workshop sticky notes to owned Jira actions"),
    ("mmt", "✈️", "FEATURE PROPOSAL", "MakeMyTrip: Refund Tracker", "Where's my refund, and when will it land?"),
    ("meesho", "🛍️", "FEATURE PROPOSAL", "Meesho: Fewer Failed COD", "Cutting cash-on-delivery returns"),
    ("sense", "🧠", "PRODUCT SENSE", "6 Product Sense Exercises", "RCA · guesstimate · teardown · metrics"),
]

JOURNEY = [  # (when, title, where)
    ("Sep 2021", "Implementation Engineer", "Vertafore"),
    ("→", "Product Owner II", "DCM · Sircon · payments"),
    ("★", "Employee of the Year", "Vertafore"),
    ("Dec 2025", "Senior Product Analyst", "Deloitte USI"),
    ("Now", "Next: Product Manager", "open to roles in India"),
]

TOOLKIT = [
    ("plan & deliver", ["Jira", "Confluence", "Azure DevOps", "MS Office"]),
    ("analyse", ["SQL", "Python", "Google Analytics", "Mixpanel", "Tableau"]),
    ("design", ["Figma", "Visily", "Miro"]),
    ("craft", ["Discovery", "RICE", "PRDs", "Go-to-market", "KPIs", "AI evaluation"]),
]
# ================================================================


def svg(w, h, body, t, title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">
<title>{esc(title)}</title>
<style>
  .f {{ font-family: {FONT}; }} .m {{ font-family: {MONO}; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .35; }} }}
  @keyframes shift {{ 0% {{ transform: translateX(0); }} 50% {{ transform: translateX(-60px); }} 100% {{ transform: translateX(0); }} }}
  @keyframes blink {{ 0%,49% {{ opacity: 1; }} 50%,100% {{ opacity: 0; }} }}
  .in {{ }}
  .pulse {{ animation: pulse 2.2s ease-in-out infinite; }}
  .blink {{ animation: blink 1.1s step-end infinite; }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
{body}
</svg>
'''


def header(t):
    w, h = 1000, 260
    chips, x = [], 56
    for c in CHIPS:
        cw = 22 + len(c) * 9.2
        chips.append(f'<g class="in" style="animation-delay:.6s"><rect x="{x}" y="190" width="{cw:.0f}" height="34" rx="17" fill="#ffffff" fill-opacity=".12" stroke="#ffffff" stroke-opacity=".28"/>'
                     f'<text x="{x + cw / 2:.0f}" y="212" text-anchor="middle" class="f" font-size="15" font-weight="600" fill="#ffffff">{esc(c)}</text></g>')
        x += cw + 10
    dots = "".join(f'<circle cx="{cx}" cy="{cy}" r="1.6" fill="#fff" fill-opacity=".14"/>' for cx in range(20, 1100, 34) for cy in range(18, 260, 34))
    body = f'''<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['head1']}"/><stop offset=".62" stop-color="{t['head2']}"/><stop offset="1.25" stop-color="#a65d43"/></linearGradient>
  <radialGradient id="glow" cx=".85" cy=".1" r=".6"><stop offset="0" stop-color="#e08a68" stop-opacity=".45"/><stop offset="1" stop-color="#e08a68" stop-opacity="0"/></radialGradient>
  <clipPath id="c"><rect width="{w}" height="{h}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#c)">
  <rect width="{w}" height="{h}" fill="url(#g)"/>
  <g style="animation: shift 14s ease-in-out infinite">{dots}</g>
  <rect width="{w}" height="{h}" fill="url(#glow)"/>
  <text x="56" y="62" class="f in" font-size="14" font-weight="600" letter-spacing="3" fill="#bfe3cf">{esc(ROLE.upper())} · HYDERABAD, INDIA</text>
  <text x="54" y="122" class="f in" style="animation-delay:.15s" font-size="54" font-weight="800" fill="#ffffff">{esc(NAME)}</text>
  <text x="56" y="162" class="f in" style="animation-delay:.3s" font-size="21" fill="#e3efe8">{esc(TAGLINE)}</text>
  {''.join(chips)}
  <g transform="translate(790 56)" class="in" style="animation-delay:.45s">
    <rect width="156" height="148" rx="16" fill="#0a1914" fill-opacity=".35" stroke="#ffffff" stroke-opacity=".18"/>
    <circle cx="24" cy="26" r="5" fill="#4fbf8b" class="pulse"/>
    <text x="38" y="31" class="f" font-size="13" font-weight="600" fill="#d3e6dc">open to work</text>
    <text x="20" y="76" class="f" font-size="34" font-weight="800" fill="#ffffff">5+ yrs</text>
    <text x="20" y="100" class="f" font-size="13" fill="#d3e6dc">owning B2B SaaS</text>
    <text x="20" y="118" class="f" font-size="13" fill="#d3e6dc">products end to end</text>
  </g>
</g>'''
    return svg(w, h, body, t, f"{NAME} — {ROLE}")


def section(t, num, label):
    w, h = 1000, 54
    body = f'''<text x="2" y="36" class="m" font-size="15" fill="{t['accent']}">{num}</text>
<text x="40" y="36" class="m" font-size="15" fill="{t['muted']}">—</text>
<text x="64" y="37" class="f" font-size="22" font-weight="700" fill="{t['text']}">{esc(label)}</text>
<line x1="{80 + len(label) * 12}" y1="30" x2="{w - 2}" y2="30" stroke="{t['line']}" stroke-width="1.5"/>
<circle cx="{w - 6}" cy="30" r="4" fill="{t['accent2']}"/>'''
    return svg(w, h, body, t, f"{num} — {label}")


def whoami(t):
    w, h = 1000, 92 + len(WHOAMI) * 30
    rows = []
    for i, (k, v) in enumerate(WHOAMI):
        y = 92 + i * 30
        rows.append(f'<g class="in" style="animation-delay:{.08 * i:.2f}s">'
                    f'<text x="40" y="{y}" class="m" font-size="16" fill="{t["accent"]}">{esc(k)}</text>'
                    f'<text x="190" y="{y}" class="m" font-size="16" fill="{t["muted"]}">:</text>'
                    f'<text x="212" y="{y}" class="f" font-size="17" fill="{t["text"]}">{esc(v)}</text></g>')
    body = f'''<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{t['card']}" stroke="{t['line']}"/>
<circle cx="30" cy="30" r="6" fill="#ff5f57"/><circle cx="50" cy="30" r="6" fill="#febc2e"/><circle cx="70" cy="30" r="6" fill="#28c840"/>
<text x="96" y="35" class="m" font-size="14" fill="{t['muted']}">naveen@product ~ $ cat whoami.yaml</text>
<line x1="1" y1="54" x2="{w - 1}" y2="54" stroke="{t['line']}"/>
{''.join(rows)}
<rect x="212" y="{h - 26}" width="10" height="18" fill="{t['accent']}" class="blink"/>'''
    return svg(w, h, body, t, "whoami: " + "; ".join(f"{k} {v}" for k, v in WHOAMI))


def impact(t):
    w, h = 1000, 150
    gap, cw = 16, (1000 - 16 * 3) / 4
    cards = []
    for i, (big, l1, l2) in enumerate(IMPACT):
        x = i * (cw + gap)
        col = t["accent"] if i % 2 == 0 else t["accent2"]
        soft = t["soft"] if i % 2 == 0 else t["soft2"]
        cards.append(f'''<g class="in" style="animation-delay:{.12 * i:.2f}s">
<rect x="{x + 1:.0f}" y="1" width="{cw - 2:.0f}" height="{h - 2}" rx="14" fill="{soft}" stroke="{t['line']}"/>
<rect x="{x + 1:.0f}" y="1" width="6" height="{h - 2}" rx="3" fill="{col}"/>
<text x="{x + 26:.0f}" y="64" class="f" font-size="40" font-weight="800" fill="{col}">{esc(big)}</text>
<text x="{x + 26:.0f}" y="98" class="f" font-size="16" font-weight="600" fill="{t['text']}">{esc(l1)}</text>
<text x="{x + 26:.0f}" y="121" class="f" font-size="14" fill="{t['muted']}">{esc(l2)}</text></g>''')
    return svg(w, h, "".join(cards), t, "Impact: " + "; ".join(f"{a} {b} {c}" for a, b, c in IMPACT))


def project(t, p, i):
    _id, emoji, tag, title, line = p
    w, h = 480, 150
    col = t["accent"] if i % 2 == 0 else t["accent2"]
    body = f'''<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{t['card']}" stroke="{t['line']}"/>
<rect x="22" y="24" width="60" height="60" rx="14" fill="{t['soft'] if i % 2 == 0 else t['soft2']}"/>
<text x="52" y="66" text-anchor="middle" font-size="30">{emoji}</text>
<text x="100" y="40" class="m" font-size="12" letter-spacing="1" fill="{col}">{esc(tag)}</text>
<text x="100" y="68" class="f" font-size="20" font-weight="700" fill="{t['text']}">{esc(title)}</text>
<text x="100" y="94" class="f" font-size="15" fill="{t['muted']}">{esc(line)}</text>
<text x="{w - 24}" y="{h - 22}" text-anchor="end" class="f" font-size="14" font-weight="600" fill="{col}">open →</text>'''
    return svg(w, h, body, t, f"{title}: {line}")


def journey(t):
    w, h = 1000, 160
    n = len(JOURNEY)
    M = 110
    step = (w - 2 * M) / (n - 1)
    parts = [f'<line x1="{M}" y1="70" x2="{w - M}" y2="70" stroke="{t["line"]}" stroke-width="3" stroke-linecap="round"/>',
             f'<line x1="{M}" y1="70" x2="{w - M}" y2="70" stroke="{t["accent"]}" stroke-width="3" stroke-linecap="round" stroke-dasharray="{w}" stroke-dashoffset="{w}" style="animation: draw 2.2s ease-out .2s forwards"/>',
             '<style>@keyframes draw { to { stroke-dashoffset: 0; } }</style>']
    for i, (when, title, where) in enumerate(JOURNEY):
        x = M + i * step
        last = i == n - 1
        col = t["accent2"] if last else t["accent"]
        dot = (f'<circle cx="{x:.0f}" cy="70" r="13" fill="{col}" fill-opacity=".2" class="pulse"/>' if last else "")
        parts.append(f'''<g class="in" style="animation-delay:{.25 + .3 * i:.2f}s">{dot}
<circle cx="{x:.0f}" cy="70" r="8" fill="{t['bg']}" stroke="{col}" stroke-width="4"/>
<text x="{x:.0f}" y="40" text-anchor="middle" class="m" font-size="13" fill="{col}">{esc(when)}</text>
<text x="{x:.0f}" y="112" text-anchor="middle" class="f" font-size="16" font-weight="700" fill="{t['text']}">{esc(title)}</text>
<text x="{x:.0f}" y="136" text-anchor="middle" class="f" font-size="14" fill="{t['muted']}">{esc(where)}</text></g>''')
    return svg(w, h, "".join(parts), t, "Journey: " + " → ".join(f"{a} {b} at {c}" for a, b, c in JOURNEY))


def toolkit(t):
    w = 1000
    rows, y = [], 28
    for label, items in TOOLKIT:
        rows.append(f'<text x="0" y="{y + 20}" class="m" font-size="14" fill="{t["accent"]}">{esc(label)}</text>')
        x = 170
        for it in items:
            cw = 26 + len(it) * 8.6
            rows.append(f'<rect x="{x}" y="{y}" width="{cw:.0f}" height="30" rx="15" fill="{t["card"]}" stroke="{t["line"]}"/>'
                        f'<text x="{x + cw / 2:.0f}" y="{y + 20}" text-anchor="middle" class="f" font-size="14" fill="{t["text"]}">{esc(it)}</text>')
            x += cw + 8
        y += 44
    return svg(w, y + 4, "".join(rows), t, "Toolkit: " + "; ".join(f"{l}: {', '.join(i)}" for l, i in TOOLKIT))


def footer(t):
    w, h = 1000, 70
    body = f'''<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="35" fill="{t['card']}" stroke="{t['line']}"/>
<circle cx="36" cy="35" r="6" fill="{t['accent']}" class="pulse"/>
<text x="54" y="41" class="m" font-size="15" fill="{t['muted']}">status:</text>
<text x="124" y="41" class="f" font-size="16" fill="{t['text']}">looking for my next Product Manager role in India · always happy to talk product, payments and AI</text>'''
    return svg(w, h, body, t, "Status: looking for my next Product Manager role in India")


def main():
    for name, t in THEMES.items():
        out = ROOT / "assets" / name
        out.mkdir(parents=True, exist_ok=True)
        files = {
            "header.svg": header(t), "whoami.svg": whoami(t), "impact.svg": impact(t),
            "journey.svg": journey(t), "toolkit.svg": toolkit(t), "footer.svg": footer(t),
            "s01.svg": section(t, "01", "whoami"), "s02.svg": section(t, "02", "impact"),
            "s03.svg": section(t, "03", "projects"), "s04.svg": section(t, "04", "journey"),
            "s05.svg": section(t, "05", "toolkit"),
        }
        for i, p in enumerate(PROJECTS):
            files[f"p-{p[0]}.svg"] = project(t, p, i)
        for fn, content in files.items():
            (out / fn).write_text(content, encoding="utf-8")
    print("Built", len(files), "cards x", len(THEMES), "themes")


if __name__ == "__main__":
    main()
