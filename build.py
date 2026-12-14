"""Generates the animated SVGs used in README.md.  Run:  python build.py"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)

MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,monospace"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"

C = dict(
    bg="#0d0f14", panel="#141821", panel2="#10131a", line="#232937",
    text="#d7dae0", dim="#6b7385", red="#ff2d20", red2="#ff6a5c",
    blue="#54c5f8", navy="#02569b", purple="#a68cf5", green="#8fd18a",
    yellow="#f5c46a", orange="#ff9e64",
)

BASE_CSS = f"""
text{{font-family:{MONO}}}
.sans{{font-family:{SANS}}}
.in{{opacity:0;animation:in .5s ease-out forwards;animation-delay:var(--d,0s)}}
@keyframes in{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
.type{{animation:type var(--t,1s) steps(var(--n,20)) forwards;animation-delay:var(--d,0s)}}
@keyframes type{{to{{transform:translateX(var(--w))}}}}
.blink{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
.pulse{{animation:pulse 2s ease-in-out infinite}}@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
.grow{{transform-box:fill-box;transform-origin:left center;transform:scaleX(0);animation:grow 1.4s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:var(--d,0s)}}
@keyframes grow{{to{{transform:scaleX(1)}}}}
.drift{{animation:drift 14s ease-in-out infinite alternate}}@keyframes drift{{to{{transform:translate(40px,25px)}}}}
.drift2{{animation:drift 18s ease-in-out infinite alternate-reverse}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important;transform:none!important}}.cover{{display:none}}}}
"""


def svg(w, h, label, body, extra_css=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(label)}"><style>{BASE_CSS}{extra_css}</style>{body}</svg>'
    )


def frame(w, h, glow=True):
    g = ""
    if glow:
        g = (
            '<defs><radialGradient id="gr" r=".5"><stop offset="0" stop-color="#ff2d20" stop-opacity=".22"/>'
            '<stop offset="1" stop-color="#ff2d20" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="gb" r=".5"><stop offset="0" stop-color="#54c5f8" stop-opacity=".16"/>'
            '<stop offset="1" stop-color="#54c5f8" stop-opacity="0"/></radialGradient>'
            '<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">'
            '<circle cx="1" cy="1" r="1" fill="#ffffff" fill-opacity=".05"/></pattern></defs>'
        )
    s = g + f'<rect width="{w}" height="{h}" rx="18" fill="{C["bg"]}"/>'
    if glow:
        s += f'<rect width="{w}" height="{h}" rx="18" fill="url(#dots)"/>'
        s += f'<circle class="drift" cx="120" cy="80" r="300" fill="url(#gr)"/>'
        s += f'<circle class="drift2" cx="{w-120}" cy="{h-80}" r="320" fill="url(#gb)"/>'
    s += f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="18" fill="none" stroke="{C["line"]}"/>'
    return s


def t(x, y, s, fill=None, size=13, weight=None, cls="", anchor=None, extra=""):
    a = f' fill="{fill}"' if fill else ""
    a += f' font-size="{size}"'
    if weight:
        a += f' font-weight="{weight}"'
    if cls:
        a += f' class="{cls}"'
    if anchor:
        a += f' text-anchor="{anchor}"'
    return f'<text x="{x}" y="{y}"{a}{extra}>{s}</text>'


def spans(tokens):
    """tokens: list of (text, colour) -> tspans, whitespace kept."""
    return "".join(f'<tspan fill="{c}">{escape(s)}</tspan>' for s, c in tokens)


# ------------------------------------------------------------------ hero.svg
def hero():
    W, H = 1000, 950
    b = frame(W, H)

    # --- header
    b += f'<g class="in" style="--d:.1s">{t(48, 70, "~/rahul $ whoami", C["dim"], 14)}</g>'
    b += (f'<g class="in" style="--d:.3s"><text x="46" y="128" class="sans" font-size="54" font-weight="800" '
          f'fill="#fff" letter-spacing="-1">Rahul <tspan fill="{C["red"]}">Dandapat</tspan></text></g>')
    b += (f'<g class="in" style="--d:.5s">{t(48, 164, "Full-Stack Web Developer  ·  PHP  ·  Laravel  ·  Flutter", C["text"], 17, 500, "sans")}</g>')

    pills = [("4+ years shipping", C["red2"]), ("HRMS · ERP · POS", C["yellow"]),
             ("REST & mobile APIs", C["blue"]), ("AWS · VPS · Nginx", C["green"])]
    x = 48
    for i, (p, col) in enumerate(pills):
        pw = len(p) * 7.6 + 28
        b += (f'<g class="in" style="--d:{.7 + i*.12:.2f}s"><rect x="{x}" y="186" width="{pw:.0f}" height="28" rx="14" '
              f'fill="{col}" fill-opacity=".1" stroke="{col}" stroke-opacity=".45"/>'
              f'{t(x + pw/2, 205, escape(p), col, 12.5, 600, anchor="middle")}</g>')
        x += pw + 10

    # status chip (top right)
    b += (f'<g class="in" style="--d:.4s"><rect x="{W-268}" y="50" width="220" height="34" rx="17" fill="{C["panel"]}" stroke="{C["line"]}"/>'
          f'<circle class="pulse" cx="{W-248}" cy="67" r="5" fill="{C["green"]}"/>'
          f'{t(W-236, 72, "currently @ IT Meeras", C["text"], 13)}</g>')

    # --- editor window
    ex, ey, ew, eh = 32, 244, W - 64, 460
    b += f'<g class="in" style="--d:1s">'
    b += f'<rect x="{ex}" y="{ey}" width="{ew}" height="{eh}" rx="12" fill="{C["panel"]}" stroke="{C["line"]}"/>'
    b += f'<path d="M{ex} {ey+38}h{ew}" stroke="{C["line"]}"/>'
    for i, col in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        b += f'<circle cx="{ex+20+i*18}" cy="{ey+19}" r="5.5" fill="{col}"/>'
    tabs = [("RahulDandapat.php", True, C["purple"]), ("pubspec.yaml", False, C["blue"]), ("deploy.sh", False, C["green"])]
    tx = ex + 92
    for name, active, col in tabs:
        tw = len(name) * 7.3 + 34
        if active:
            b += f'<rect x="{tx}" y="{ey+6}" width="{tw:.0f}" height="32" rx="6" fill="{C["panel2"]}"/>'
            b += f'<path d="M{tx} {ey+37}h{tw:.0f}" stroke="{C["red"]}" stroke-width="2"/>'
        b += f'<circle cx="{tx+14}" cy="{ey+22}" r="3.5" fill="{col}"/>'
        b += t(tx + 24, ey + 27, name, C["text"] if active else C["dim"], 12.5)
        tx += tw + 6
    b += '</g>'

    K, V, S, N, P, F, D, T_ = C["purple"], C["red2"], C["green"], C["orange"], C["text"], C["blue"], C["dim"], C["yellow"]
    code = [
        [("<?php", K)],
        [],
        [("namespace ", K), ("App\\Developers", T_), (";", P)],
        [],
        [("final class ", K), ("RahulDandapat ", T_), ("extends ", K), ("FullStackDeveloper", T_)],
        [("{", P)],
        [("    protected ", K), ("string ", F), ("$role      ", V), ("= ", P), ("'Full-Stack Web Developer'", S), (";", P)],
        [("    protected ", K), ("int    ", F), ("$experience", V), (" = ", P), ("4", N), (";  ", P), ("// years, and counting", D)],
        [("    protected ", K), ("array  ", F), ("$backend   ", V), ("= ", P), ("['PHP', 'Laravel', 'CodeIgniter', 'MySQL']", S), (";", P)],
        [("    protected ", K), ("array  ", F), ("$mobile    ", V), ("= ", P), ("['Flutter', 'Dart', 'REST APIs']", S), (";", P)],
        [("    protected ", K), ("array  ", F), ("$cloud     ", V), ("= ", P), ("['AWS EC2', 'Lightsail', 'Nginx', 'Linux VPS']", S), (";", P)],
        [],
        [("    public function ", K), ("builds", F), ("(): ", P), ("array", F)],
        [("    {", P)],
        [("        return ", K), ("['HRMS', 'ERP / POS', 'Healthcare', 'Law-firm CMS', 'Visa portals']", S), (";", P)],
        [("    }", P)],
        [],
        [("    public function ", K), ("cares", F), ("(): ", P), ("string", F)],
        [("    {", P)],
        [("        return ", K), ("'clean code, fast queries, secure APIs, calm deploys'", S), (";", P)],
        [("    }", P)],
        [("}", P)],
    ]
    cy0 = ey + 64
    for i, line in enumerate(code):
        y = cy0 + i * 16.6
        d = 1.3 + i * 0.09
        b += f'<g class="in" style="--d:{d:.2f}s">'
        b += t(ex + 40, y, str(i + 1), "#3b4252", 11.5, anchor="end")
        if line:
            b += f'<text x="{ex+56}" y="{y}" font-size="12.5" xml:space="preserve">{spans(line)}</text>'
        b += '</g>'
    # editor status bar
    sy = ey + eh - 22
    b += (f'<g class="in" style="--d:3.4s"><path d="M{ex} {sy-6}h{ew}" stroke="{C["line"]}"/>'
          f'{t(ex+18, sy+10, "⎇ main", C["red2"], 11.5)}{t(ex+90, sy+10, "✓ 0 problems", C["green"], 11.5)}'
          f'{t(ex+ew-18, sy+10, "PHP · Laravel · Flutter   UTF-8   LF", C["dim"], 11.5, anchor="end")}</g>')

    # --- terminal
    tx0, ty0, tw0, th0 = 32, 722, W - 64, 200
    b += (f'<g class="in" style="--d:3.5s"><rect x="{tx0}" y="{ty0}" width="{tw0}" height="{th0}" rx="12" fill="{C["panel2"]}" stroke="{C["line"]}"/>'
          f'{t(tx0+18, ty0+24, "TERMINAL", C["dim"], 11, 700, extra=" letter-spacing=\"1.5\"")}'
          f'{t(tx0+tw0-18, ty0+24, "rahul@prod — bash", C["dim"], 11, anchor="end")}</g>')
    prompt = "rahul@prod:~$ "
    term = [
        ("cmd", "git push origin main && php artisan migrate --force"),
        ("ok", "✓ pushed to GitHub   ✓ migrations ran   ✓ config cached"),
        ("cmd", "sudo nginx -t && sudo systemctl reload nginx"),
        ("ok", "✓ nginx ok   ✓ HTTPS live on AWS EC2 · Route 53"),
        ("cmd", "flutter build apk --release"),
        ("ok", "✓ app-release.apk built, talking to the Laravel API"),
    ]
    d = 3.9
    cw = 7.55  # approx glyph width at 12.5px
    y = ty0 + 52
    for kind, s in term:
        if kind == "cmd":
            b += f'<g class="in" style="--d:{d:.2f}s">{t(tx0+18, y, escape(prompt), C["red2"], 12.5, extra=" xml:space=\"preserve\"")}</g>'
            px = tx0 + 18 + len(prompt) * 7.0
            width = len(s) * cw + 4
            dur = len(s) * 0.028
            b += f'<g class="in" style="--d:{d:.2f}s"><svg x="{px:.0f}" y="{y-14}" width="{width:.0f}" height="20" overflow="hidden">'
            b += t(0, 14, escape(s), C["text"], 12.5)
            b += (f'<rect class="type cover" style="--d:{d+.1:.2f}s;--t:{dur:.2f}s;--n:{len(s)};--w:{width:.0f}px" '
                  f'width="{width:.0f}" height="20" fill="{C["panel2"]}"/></svg></g>')
            d += dur + 0.35
        else:
            b += f'<g class="in" style="--d:{d:.2f}s">{t(tx0+34, y, escape(s), C["green"], 12.5)}</g>'
            d += 0.45
        y += 19.5
    b += (f'<g class="in" style="--d:{d:.2f}s">{t(tx0+18, y, escape(prompt), C["red2"], 12.5)}'
          f'<rect class="blink" x="{tx0+18+len(prompt)*7.0:.0f}" y="{y-12}" width="8" height="15" fill="{C["red"]}"/></g>')
    # the terminal grows past the box with the final prompt line: make sure H fits
    return svg(W, H, "Rahul Dandapat, Full-Stack Web Developer: PHP, Laravel, Flutter, MySQL, AWS.", b)


# --------------------------------------------------------------- journey.svg
def journey():
    jobs = [
        ("a1f9c2e", "HEAD -> main", "IT Meeras", "Full-Stack Developer", "Jul 2026 – now",
         ["End-to-end web apps, frontend and backend", "Flutter apps with AI-assisted workflows", "Ships to Linux VPS and AWS from GitHub"]),
        ("7be04d1", "contract", "Millennium", "Contract Web Developer", "Jan – Mar 2026",
         ["Internal HRMS for HR workflows", "Client ERP / POS management system", "Mobile APIs for the ERP / POS app"]),
        ("3c8d5a0", None, "Webhibe", "Web Developer, Laravel / LAMP", "Jan – Nov 2025",
         ["My Rehab Care: query time −35%", "JWT + OAuth 2.0 APIs for iOS and Android", "PayU & Razorpay, admin tasks −40%"]),
        ("e42b7f9", None, "Fluorescent Inc.", "Web Developer", "Jun – Dec 2024",
         ["MarkMyMatter law-firm system with RBAC", "Page load 3.2 s → 1.1 s", "Fake sign-ups −60% via email verification"]),
        ("91d0a6b", None, "Prasarnet Technologies", "Junior Web Developer", "Aug 2023 – Jan 2024",
         ["FileYourVisa: 10,000+ monthly visitors", "WooCommerce builds, +25% conversions", "PageSpeed 85+"]),
        ("05f3e18", None, "Mass Manufacturing Automation", "Trainee Developer", "Apr 2022 – Jun 2023",
         ["Ekal Abhiyan NGO platform, 50,000+ users", "PDF / Excel reporting exports", "Response time −30%"]),
    ]
    W, row = 1000, 118
    top = 96
    H = top + len(jobs) * row + 92
    b = frame(W, H)
    b += f'<g class="in" style="--d:.1s">{t(40, 50, "$ git log --graph --career", C["dim"], 14)}</g>'
    b += f'<g class="in" style="--d:.2s"><text x="{W-40}" y="52" class="sans" font-size="22" font-weight="800" fill="#fff" text-anchor="end">Experience</text></g>'

    gx = 70
    y_end = top + len(jobs) * row + 10
    b += f'<path class="grow" style="--d:.3s;transform-origin:center top" d="M{gx} {top+10}V{y_end}" stroke="{C["line"]}" stroke-width="3"/>'
    b += f'<path d="M{gx} {top+10}V{top+row*2+10}" stroke="{C["red"]}" stroke-width="3" stroke-opacity=".7" class="in" style="--d:.5s"/>'
    for i, (h, ref, co, role, when, pts) in enumerate(jobs):
        y = top + i * row + 20
        d = .5 + i * .28
        col = C["red"] if i == 0 else (C["yellow"] if i == 1 else C["blue"])
        b += f'<g class="in" style="--d:{d:.2f}s">'
        if i == 0:
            b += f'<circle class="pulse" cx="{gx}" cy="{y}" r="14" fill="{col}" fill-opacity=".25"/>'
        b += f'<circle cx="{gx}" cy="{y}" r="7.5" fill="{C["bg"]}" stroke="{col}" stroke-width="3"/>'
        b += f'<rect x="{gx+30}" y="{y-26}" width="{W-gx-70}" height="{row-14}" rx="12" fill="{C["panel"]}" stroke="{C["line"]}"/>'
        b += t(gx + 50, y - 2, h, C["yellow"], 12.5)
        hx = gx + 50 + 66
        if ref:
            rw = len(ref) * 7.3 + 18
            b += f'<rect x="{hx}" y="{y-16}" width="{rw:.0f}" height="20" rx="10" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".5"/>'
            b += t(hx + rw/2, y - 2, escape(ref), col, 11.5, 600, anchor="middle")
            hx += rw + 12
        b += f'<text x="{hx}" y="{y-1}" class="sans" font-size="17" font-weight="700" fill="#fff">{escape(co)}</text>'
        b += t(W - 60, y - 2, escape(when), C["dim"], 12.5, anchor="end")
        b += f'<text x="{gx+50}" y="{y+22}" class="sans" font-size="14" font-weight="600" fill="{col}">{escape(role)}</text>'
        px = gx + 50
        # bullets on one line split in columns
        colw = (W - gx - 110) / 3
        for j, p in enumerate(pts):
            b += f'<text x="{px + j*colw:.0f}" y="{y+52}" class="sans" font-size="12.5" fill="{C["text"]}"><tspan fill="{col}">▸ </tspan>{escape(p)}</text>'
        b += '</g>'
    # root commit: education
    y = top + len(jobs) * row + 40
    d = .5 + len(jobs) * .28
    b += (f'<g class="in" style="--d:{d:.2f}s"><circle cx="{gx}" cy="{y}" r="7.5" fill="{C["bg"]}" stroke="{C["green"]}" stroke-width="3"/>'
          f'{t(gx+30, y+5, "(root)", C["green"], 12.5)}'
          f'<text x="{gx+90}" y="{y+5}" class="sans" font-size="14.5" fill="{C["text"]}"><tspan font-weight="700" fill="#fff">B.Tech</tspan>'
          f'  ·  College of Engineering and Management, Kolaghat  ·  MAKAUT, West Bengal</text></g>')
    return svg(W, H, "Experience: IT Meeras, Millennium, Webhibe, Fluorescent Inc., Prasarnet Technologies, Mass Manufacturing Automation. B.Tech from CEM Kolaghat (MAKAUT).", b)


# ---------------------------------------------------------------- impact.svg
def impact():
    W = 1000
    cards = [
        ("3.2s → 1.1s", "page load", "MySQL tuning + query caching", .66, C["red"]),
        ("−35%", "query time", "Eloquent schema redesign", .35, C["red2"]),
        ("−60%", "fake sign-ups", "email verification API", .60, C["yellow"]),
        ("−40%", "admin task time", "Backpack for Laravel panels", .40, C["orange"]),
        ("50,000+", "users served", "Ekal Abhiyan NGO platform", 1.0, C["blue"]),
        ("10,000+", "monthly visitors", "FileYourVisa portal", .8, C["blue"]),
        ("85+", "PageSpeed score", "minify, compress, index", .85, C["green"]),
        ("+25%", "sales conversions", "WooCommerce builds", .25, C["green"]),
    ]
    cols, cw, ch, gap = 4, 220, 150, 16
    top = 92
    H = top + 2 * ch + gap + 40
    b = frame(W, H)
    b += f'<g class="in" style="--d:.1s">{t(40, 50, "$ php artisan benchmark --since=2022", C["dim"], 14)}</g>'
    b += f'<g class="in" style="--d:.2s"><text x="{W-40}" y="52" class="sans" font-size="22" font-weight="800" fill="#fff" text-anchor="end">Impact</text></g>'
    x0 = (W - (cols * cw + (cols - 1) * gap)) / 2
    for i, (big, what, how, frac, col) in enumerate(cards):
        r, c = divmod(i, cols)
        x = x0 + c * (cw + gap)
        y = top + r * (ch + gap)
        d = .3 + i * .12
        b += f'<g class="in" style="--d:{d:.2f}s">'
        b += f'<rect x="{x:.0f}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}"/>'
        b += f'<path d="M{x+18:.0f} {y}h40" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'
        b += f'<text x="{x+18:.0f}" y="{y+52}" class="sans" font-size="30" font-weight="800" fill="#fff">{escape(big)}</text>'
        b += f'<text x="{x+18:.0f}" y="{y+76}" class="sans" font-size="14" font-weight="600" fill="{col}">{escape(what)}</text>'
        b += t(x + 18, y + 98, escape(how), C["dim"], 11)
        b += f'<rect x="{x+18:.0f}" y="{y+118}" width="{cw-36}" height="6" rx="3" fill="{C["line"]}"/>'
        b += f'<rect class="grow" style="--d:{d+.4:.2f}s" x="{x+18:.0f}" y="{y+118}" width="{(cw-36)*frac:.0f}" height="6" rx="3" fill="{col}"/>'
        b += '</g>'
    return svg(W, H, "Impact: page load 3.2s to 1.1s, query time down 35%, fake sign-ups down 60%, admin task time down 40%, 50,000+ users, 10,000+ monthly visitors, PageSpeed 85+, conversions up 25%.", b)


for name, fn in [("hero", hero), ("journey", journey), ("impact", impact)]:
    (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
    print("wrote", name)
