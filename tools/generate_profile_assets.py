"""Generate the junwalla73 personal-profile SVG assets in the Jango Labs visual system.

Static, self-contained SVG: no scripts, no external fonts or images.
Run: python3 gen_personal.py <org generator path> <output dir>
"""
import math, random, sys
from pathlib import Path

# reuse the palette and drawing helpers from the organization-profile generator (everything before its first asset)
src = Path(sys.argv[1]).read_text()
exec(src[:src.index("# ---------------------------------------------------------------- hero")].replace("OUT = Path(sys.argv[1])\nOUT.mkdir(parents=True, exist_ok=True)\n", ""))
OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)


def contours(cx, cy, n, base, step, squash, rot, col, op0, seed):
    """Fine topographic contour lines: an exploration motif."""
    rnd = random.Random(seed); out = []
    phase = [rnd.uniform(0, 6.28) for _ in range(3)]
    for k in range(n):
        r = base + k * step; pts = []
        for i in range(0, 361, 6):
            a = math.radians(i)
            wob = 1 + 0.07 * math.sin(3 * a + phase[0]) + 0.05 * math.sin(5 * a + phase[1] + k * 0.15) + 0.03 * math.sin(2 * a + phase[2])
            x0, y0 = r * wob * math.cos(a), r * wob * math.sin(a) * squash
            ro = math.radians(rot)
            pts.append((cx + x0 * math.cos(ro) - y0 * math.sin(ro), cy + x0 * math.sin(ro) + y0 * math.cos(ro)))
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
        op = max(0.03, op0 - k * 0.012)
        out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-opacity="{op:.3f}" stroke-width="1"/>')
    return "\n".join(out)


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1600, 520
    b = [background(W, H, 18, "ph", glow=(0.5, 0.45, 0.6), glow2=(0.92, 0.85, 0.4))]
    b.append(contours(1390, 430, 16, 40, 26, 0.55, -12, CYAN, 0.24, 3))
    b.append(contours(170, 70, 12, 30, 24, 0.6, 18, BLUE, 0.2, 9))
    cx, cy = 800, 262
    for rx, ry, rot, op in [(690, 170, -6, .10), (590, 136, -6, .15), (740, 196, 8, .06)]:
        b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" fill="none" stroke="{BLUE}" stroke-opacity="{op}"/>')
    for ang, rx, ry, rot, r in [(205, 690, 170, -6, 3), (338, 590, 136, -6, 2.4), (25, 740, 196, 8, 2.2)]:
        a, ro = math.radians(ang), math.radians(rot)
        x0, y0 = rx * math.cos(a), ry * math.sin(a)
        x, y = cx + x0 * math.cos(ro) - y0 * math.sin(ro), cy + x0 * math.sin(ro) + y0 * math.cos(ro)
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*4}" fill="{CYAN}" fill-opacity="0.08"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{CYAN}"/>')
    b.append(f'<defs><radialGradient id="phplate" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{NAVY}" stop-opacity="0.85"/><stop offset="1" stop-color="{NAVY}" stop-opacity="0"/></radialGradient>'
             f'<linearGradient id="phtype" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C8D7E8"/></linearGradient></defs>')
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="620" ry="170" fill="url(#phplate)"/>')
    b.append(t(cx, 236, "JANGO UNWALLA", 80, "url(#phtype)", 600, "middle", ls=24))
    b.append(f'<line x1="{cx-34}" y1="274" x2="{cx+34}" y2="274" stroke="{CYAN}" stroke-opacity="0.8" stroke-width="1.5"/>')
    b.append(t(cx, 316, "BUSINESS & TECHNOLOGY EXECUTIVE", 18, CYAN, 600, "middle", ls=6))
    b.append(t(cx, 348, "CHIEF KNOWLEDGE OFFICER   ·   APPLIED AI INNOVATOR", 16, MUTED, 600, "middle", ls=5))
    b.append(t(cx, 398, "Turning strategy, knowledge and AI into work that matters", 22, MUTED, 300, "middle", ls=0.3))
    b.append(frame(W, H, 18))
    return svg(W, H, "\n".join(b), "Jango Unwalla — Business and Technology Executive, Chief Knowledge Officer, Applied AI Innovator.")


# ---------------------------------------------------------------- philosophy
def philosophy():
    W, H = 1600, 420
    b = [background(W, H, 18, "pp", glow=(0.15, 0.5, 0.55))]
    b.append(contours(1460, 210, 10, 30, 22, 0.7, 0, BLUE, 0.16, 5))
    b.append(f'<rect x="88" y="96" width="3" height="228" fill="{CYAN}"/>')
    b.append(overline(126, 118, "Philosophy"))
    lines = ["AI should take on the repetitive, low-value work —",
             "so people have more time for judgment,",
             "strategy and creativity."]
    for i, ln in enumerate(lines):
        b.append(t(126, 186 + i * 52, ln, 40, WHITE if i < 2 else CYAN, 400 if i < 2 else 500, ls=-0.4))
    b.append(t(126, 336, "Technology is worth adopting when it gives people back time and attention for the decisions only they can make.", 19, MUTED, 300))
    b.append(frame(W, H, 18))
    return svg(W, H, "\n".join(b), "Philosophy: AI should take on the repetitive, low-value work so people have more time for judgment, strategy and creativity.")


# ---------------------------------------------------------------- focus areas
def icon(kind, x, y):
    c, s = CYAN, []
    if kind == "compass":
        s += [f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="{c}" stroke-width="1.4"/>',
              f'<path d="M{x} {y-11} L{x+4} {y} L{x} {y+11} L{x-4} {y} Z" fill="{c}" fill-opacity="0.8"/>']
    elif kind == "transform":
        s += [f'<rect x="{x-16}" y="{y-12}" width="14" height="14" fill="none" stroke="{c}" stroke-opacity="0.5" stroke-width="1.4"/>',
              f'<rect x="{x+2}" y="{y-2}" width="14" height="14" rx="7" fill="none" stroke="{c}" stroke-width="1.4"/>',
              f'<path d="M{x-6} {y+8} Q{x-6} {y+14} {x} {y+14}" fill="none" stroke="{c}" stroke-width="1.2"/>']
    elif kind == "auto":
        for i in range(3):
            s.append(f'<circle cx="{x-12+i*12}" cy="{y}" r="4" fill="{c if i==2 else "none"}" stroke="{c}" stroke-width="1.4"/>')
        s.append(f'<path d="M{x-8} {y} H{x-4} M{x+4} {y} H{x+8}" stroke="{c}" stroke-width="1.4"/>')
        s.append(f'<path d="M{x-14} {y-12} A16 16 0 0 1 {x+14} {y-12}" fill="none" stroke="{c}" stroke-opacity="0.5" stroke-width="1.2"/>')
    elif kind == "knowledge":
        for i, (dx, dy) in enumerate([(0, -12), (-12, 8), (12, 8)]):
            s.append(f'<line x1="{x}" y1="{y}" x2="{x+dx}" y2="{y+dy}" stroke="{c}" stroke-opacity="0.6" stroke-width="1.2"/>')
            s.append(f'<circle cx="{x+dx}" cy="{y+dy}" r="4" fill="{NAVY}" stroke="{c}" stroke-width="1.4"/>')
        s.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{c}"/>')
    elif kind == "product":
        s += [f'<path d="M{x} {y-16} L{x+14} {y-8} L{x+14} {y+8} L{x} {y+16} L{x-14} {y+8} L{x-14} {y-8} Z" fill="none" stroke="{c}" stroke-width="1.4"/>',
              f'<path d="M{x-14} {y-8} L{x} {y} L{x+14} {y-8} M{x} {y} V{y+16}" fill="none" stroke="{c}" stroke-opacity="0.6" stroke-width="1.2"/>']
    elif kind == "agents":
        s.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
        for i in range(6):
            a = math.radians(i * 60 - 90)
            s.append(f'<line x1="{x+7*math.cos(a):.1f}" y1="{y+7*math.sin(a):.1f}" x2="{x+13*math.cos(a):.1f}" y2="{y+13*math.sin(a):.1f}" stroke="{c}" stroke-opacity="0.5"/>')
            s.append(f'<circle cx="{x+16*math.cos(a):.1f}" cy="{y+16*math.sin(a):.1f}" r="2.6" fill="none" stroke="{c}" stroke-width="1.2"/>')
    elif kind == "code":
        s += [f'<path d="M{x-8} {y-10} L{x-17} {y} L{x-8} {y+10} M{x+8} {y-10} L{x+17} {y} L{x+8} {y+10}" fill="none" stroke="{c}" stroke-width="1.5"/>',
              f'<line x1="{x+3}" y1="{y-13}" x2="{x-3}" y2="{y+13}" stroke="{c}" stroke-opacity="0.6" stroke-width="1.4"/>']
    elif kind == "human":
        s += [f'<circle cx="{x}" cy="{y-7}" r="5.5" fill="none" stroke="{c}" stroke-width="1.4"/>',
              f'<path d="M{x-11} {y+14} Q{x-11} {y+2} {x} {y+2} Q{x+11} {y+2} {x+11} {y+14}" fill="none" stroke="{c}" stroke-width="1.4"/>',
              f'<path d="M{x-19} {y-12} A22 22 0 0 0 {x-19} {y+12} M{x+19} {y-12} A22 22 0 0 1 {x+19} {y+12}" fill="none" stroke="{c}" stroke-opacity="0.5" stroke-width="1.2"/>']
    return "\n".join(s)


AREAS = [
    ("compass", "Executive leadership", "& business strategy", ["Setting direction and turning", "strategy into measurable work."]),
    ("transform", "Enterprise", "transformation", ["Modernizing how organizations", "work, decide and deliver."]),
    ("auto", "AI & intelligent", "automation", ["Applying AI where it removes", "friction from everyday work."]),
    ("knowledge", "Knowledge", "management", ["Making what an organization", "knows findable and trusted."]),
    ("product", "Product concept", "& innovation", ["Shaping ideas into products", "people actually use."]),
    ("agents", "Multi-agent", "systems", ["Specialist agents, clear hand-", "offs, one point of control."]),
    ("code", "AI-assisted software", "development", ["Directing AI to build working", "software, with human review."]),
    ("human", "Responsible, human-", "centered AI", ["Evidence, transparency and", "people in the loop."]),
]


def focus():
    W, H = 1600, 760
    b = [background(W, H, 18, "fa", glow=(0.5, 0.0, 0.7))]
    b.append(overline(88, 96, "Experience & interests"))
    b.append(t(88, 146, "Where business, knowledge and AI meet", 42, WHITE, 500, ls=-0.4))
    cw, ch, gx, gy = (W - 176 - 3 * 24) / 4, 250, 24, 24
    for i, (ic, h1, h2, d) in enumerate(AREAS):
        col, row = i % 4, i // 4
        x, y = 88 + col * (cw + gx), 196 + row * (ch + gy)
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{ch}" rx="16" fill="{NAVY2}" fill-opacity="0.45" stroke="{BLUE}" stroke-opacity="0.26"/>')
        b.append(f'<circle cx="{x+50:.1f}" cy="{y+56}" r="28" fill="{BLUE}" fill-opacity="0.10" stroke="{BLUE}" stroke-opacity="0.3"/>')
        b.append(icon(ic, round(x + 50, 1), y + 56))
        b.append(t(round(x + 28, 1), y + 130, h1, 22, WHITE, 600, ls=-0.2))
        b.append(t(round(x + 28, 1), y + 158, h2, 22, WHITE, 600, ls=-0.2))
        for k, ln in enumerate(d):
            b.append(t(round(x + 28, 1), y + 196 + k * 26, ln, 17, MUTED, 300))
    b.append(frame(W, H, 18))
    return svg(W, H, "\n".join(b), "Experience and interests: executive leadership and business strategy; enterprise transformation; AI and intelligent automation; knowledge management; product conceptualization and innovation; multi-agent systems; AI-assisted software development; responsible, human-centered AI.")


# ---------------------------------------------------------------- Jango Labs feature
def jango_labs():
    W, H = 1600, 560
    b = [background(W, H, 18, "jl", glow=(0.78, 0.5, 0.55), glow2=(0.05, 0.1, 0.35))]
    cx, cy = 1230, 280
    for r, op, dash in [(230, .10, ""), (180, .2, ""), (124, .3, "3 6"), (70, .5, "")]:
        da = f' stroke-dasharray="{dash}"' if dash else ""
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLUE}" stroke-opacity="{op}"{da}/>')
    b.append(f'<defs><radialGradient id="jlcore"><stop offset="0" stop-color="{BLUE}" stop-opacity="0.5"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient></defs>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="120" fill="url(#jlcore)"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="52" fill="{NAVY2}" stroke="{CYAN}" stroke-width="1.5"/>')
    b.append(t(cx, cy + 6, "JL", 26, WHITE, 600, "middle", ls=4))
    names = ["AI Universe", "The Oracle", "Global Defense Intelligence", "GeoFusion AI", "GovCon Agent", "AI PhotoVault", "Prompt Library"]
    for i, n in enumerate(names):
        a = math.radians(-90 + i * (360 / 7))
        x, y = cx + 180 * math.cos(a), cy + 180 * math.sin(a)
        b.append(f'<line x1="{cx+52*math.cos(a):.1f}" y1="{cy+52*math.sin(a):.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{BLUE}" stroke-opacity="0.3"/>')
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="{CYAN}" fill-opacity="0.1"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{NAVY}" stroke="{CYAN}" stroke-width="1.4"/>')
    x = 88
    b.append(overline(x, 116, "Independent AI innovation initiative"))
    b.append(t(x, 192, "Jango Labs", 72, WHITE, 600, ls=-1))
    for i, ln in enumerate(["My independent initiative for applied AI: practical",
                            "systems that run privately, show their evidence",
                            "and leave consequential decisions to people."]):
        b.append(t(x, 250 + i * 36, ln, 25, MUTED, 300))
    for i, (n, l) in enumerate([("7", "public projects"), ("MIT", "open-source licence"), ("Local", "AI by default")]):
        sx = x + i * 200
        b.append(f'<line x1="{sx}" y1="400" x2="{sx+160}" y2="400" stroke="{BLUE}" stroke-opacity="0.45"/>')
        b.append(t(sx, 450, n, 40, WHITE, 500))
        b.append(t(sx, 478, l, 16, MUTED, 400))
    b.append(t(x, 524, "EXPLORE THE PORTFOLIO  →", 14, CYAN, 600, ls=2.6))
    b.append(frame(W, H, 18))
    return svg(W, H, "\n".join(b), "Jango Labs — my independent AI innovation initiative. Seven public projects, MIT licensed, local AI by default. Explore the portfolio.")


# ---------------------------------------------------------------- compact flagship tiles
def tile(fname, kicker, title, line1, line2, status, alt, size=36):
    W, H = 520, 300
    b = [background(W, H, 18, fname[:3], glow=(0.9, 0.0, 0.8))]
    b.append(overline(36, 64, kicker))
    b.append(t(36, 116, title, size, WHITE, 600, ls=-0.5))
    b.append(t(36, 160, line1, 18, MUTED, 300))
    b.append(t(36, 186, line2, 18, MUTED, 300))
    b.append(f'<line x1="36" y1="224" x2="{W-36}" y2="224" stroke="{BLUE}" stroke-opacity="0.22"/>')
    b.append(t(36, 262, status, 13, WHITE, 600, ls=1.2, opacity=0.85))
    b.append(t(W - 36, 262, "VIEW  →", 13, CYAN, 600, "end", ls=2.2))
    b.append(frame(W, H, 18))
    return fname, svg(W, H, "\n".join(b), alt)


TILES = [
    tile("flagship-ai-universe.svg", "Flagship platform", "AI Universe", "Ten specialist agents, one safety", "gateway, the owner in control.", "IN ACTIVE USE  ·  1.0.0-RC.1  ·  445 TESTS",
         "AI Universe — private multi-agent AI ecosystem. In active use; Community Edition v1.0.0-rc.1, 445 tests."),
    tile("flagship-oracle.svg", "AI second brain", "The Oracle", "Local-first knowledge with answers", "that arrive with their evidence.", "IN ACTIVE USE  ·  1.0.0-RC.1  ·  313 TESTS",
         "The Oracle — local-first AI second brain with cited answers. In active use; Community Edition v1.0.0-rc.1, 313 tests."),
    tile("flagship-gdi.svg", "Defense intelligence", "Global Defense Intelligence", "Cited defense reporting on an", "interactive 3D globe.", "IN ACTIVE USE  ·  1.0.0-RC.1  ·  262 TESTS",
         "Global Defense Intelligence — cited defense reporting on a 3D globe. In active use; Community Edition v1.0.0-rc.1, 262 tests.", size=29),
]


# ---------------------------------------------------------------- beyond the office
def beyond():
    W, H = 1600, 400
    b = [background(W, H, 18, "bo", glow=(0.8, 1.1, 0.7), glow2=(0.75, 0.25, 0.3))]
    # horizon: layered ridgelines in fine strokes
    rnd = random.Random(11)
    b.append(f'<defs><linearGradient id="ridgefade" gradientUnits="userSpaceOnUse" x1="760" y1="0" x2="{W}" y2="0">'
             f'<stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="0.3" stop-color="{CYAN}" stop-opacity="1"/>'
             f'<stop offset="1" stop-color="{CYAN}" stop-opacity="1"/></linearGradient></defs>')
    for k, (base, amp, op) in enumerate([(300, 46, .30), (322, 34, .22), (344, 24, .15)]):
        pts, x = [], 760
        while x <= W:
            pts.append((x, base - amp * (0.55 + 0.45 * math.sin(x / 90 + k)) * (0.6 + 0.4 * math.sin(x / 37 + k * 2)) - rnd.uniform(0, 6)))
            x += 20
        d = "M" + " L".join(f"{px:.0f} {py:.1f}" for px, py in pts)
        b.append(f'<path d="{d}" fill="none" stroke="url(#ridgefade)" stroke-opacity="{op}" stroke-width="1.2"/>')
    # low sun with an aperture-like ring
    sx, sy = 1290, 170
    for r, op in [(54, .5), (78, .2), (104, .1)]:
        b.append(f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="none" stroke="{CYAN}" stroke-opacity="{op}"/>')
    b.append(f'<circle cx="{sx}" cy="{sy}" r="30" fill="{CYAN}" fill-opacity="0.14"/>')
    # a flight path: travel
    b.append(f'<path d="M900 120 Q1080 30 1250 96" fill="none" stroke="{WHITE}" stroke-opacity="0.35" stroke-dasharray="2 7" stroke-width="1.4"/>')
    b.append(f'<circle cx="900" cy="120" r="3" fill="{WHITE}" fill-opacity="0.7"/>')
    # a bird in flight: wildlife, drawn as two arcs
    for bx, by, sc in [(1060, 210, 1.0), (1110, 188, 0.7)]:
        b.append(f'<path d="M{bx-16*sc} {by} Q{bx-8*sc} {by-9*sc} {bx} {by} Q{bx+8*sc} {by-9*sc} {bx+16*sc} {by}" fill="none" stroke="{WHITE}" stroke-opacity="0.7" stroke-width="1.6"/>')
    b.append(overline(88, 116, "Beyond the office"))
    b.append(t(88, 176, "Wildlife photography, travel", 40, WHITE, 500, ls=-0.4))
    b.append(t(88, 226, "and exploration.", 40, WHITE, 500, ls=-0.4))
    b.append(t(88, 286, "Patience, observation and curiosity — in the field and at work.", 20, MUTED, 300))
    b.append(frame(W, H, 18))
    return svg(W, H, "\n".join(b), "Beyond the office: wildlife photography, travel and exploration.")


def footer():
    W, H = 1600, 220
    b = [background(W, H, 18, "pf", glow=(0.5, 1.2, 0.8))]
    cx = 800
    b.append(t(cx, 92, "JANGO UNWALLA", 24, WHITE, 600, "middle", ls=11))
    b.append(f'<line x1="{cx-22}" y1="116" x2="{cx+22}" y2="116" stroke="{CYAN}" stroke-opacity="0.8"/>')
    b.append(t(cx, 156, "Business & technology executive  ·  creator of Jango Labs", 18, MUTED, 300, "middle"))
    b.append(frame(W, H, 18))
    return svg(W, H, "\n".join(b), "Jango Unwalla — business and technology executive, creator of Jango Labs.")


files = {"profile-hero.svg": hero(), "philosophy.svg": philosophy(), "focus-areas.svg": focus(),
         "jango-labs-feature.svg": jango_labs(), "beyond-the-office.svg": beyond(), "footer.svg": footer()}
for n, c in TILES:
    files[n] = c
for n, c in files.items():
    (OUT / n).write_text(c)
print("\n".join(sorted(files)))
