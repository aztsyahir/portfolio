"""Generate original SVG illustrations for the portfolio (project screens, skill tiles, hero, decor)."""
import os, random, sys

OUT = sys.argv[1]
os.makedirs(f"{OUT}/projects", exist_ok=True)
os.makedirs(f"{OUT}/skills", exist_ok=True)
os.makedirs(f"{OUT}/decor", exist_ok=True)

FONT = "Segoe UI, Inter, Helvetica, Arial, sans-serif"
MONO = "Consolas, Menlo, monospace"
INK = "#D7E2EA"
MUTED = "#8A94A3"
PANEL = "#16181D"
PANEL2 = "#1D2027"
LINE = "#2A2E37"


def T(x, y, s, size=16, fill=INK, weight=400, anchor="start", family=FONT, ls=0, op=1):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{ls}" opacity="{op}">{s}</text>')


def R(x, y, w, h, fill, r=12, stroke=None, sw=1, op=1):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{st} opacity="{op}"/>'


def pill(x, y, label, color, size=13, pad=12, h=26, solid=False):
    w = int(len(label) * size * 0.62) + pad * 2
    bg = color if solid else color
    op = 1 if solid else 0.16
    fg = "#0C0C0C" if solid else color
    return (R(x, y, w, h, bg, r=h / 2, op=op) +
            T(x + w / 2, y + h / 2 + size * 0.36, label, size, fg, 600, "middle", ls=0.5)), w


def frame(w, h, accent, body, seed=0):
    rnd = random.Random(seed)
    gid = f"g{seed}"
    grid = "".join(
        f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke="#ffffff" stroke-opacity="0.025"/>' for x in range(0, w, 40)
    ) + "".join(
        f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="#ffffff" stroke-opacity="0.025"/>' for y in range(0, h, 40)
    )
    gx, gy = rnd.choice([(0.85, 0.1), (0.15, 0.15), (0.9, 0.9), (0.1, 0.85)])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<defs>
<linearGradient id="bg{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#15161B"/><stop offset="1" stop-color="#0E0F12"/></linearGradient>
<radialGradient id="gl{gid}" cx="{gx}" cy="{gy}" r="0.7"><stop offset="0" stop-color="{accent}" stop-opacity="0.35"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#bg{gid})"/>{grid}<rect width="{w}" height="{h}" fill="url(#gl{gid})"/>
{body}
</svg>'''


def window(x, y, w, h, title=""):
    s = R(x, y, w, h, PANEL, 18, LINE)
    s += f'<path d="M{x} {y+18} a18 18 0 0 1 18 -18 h{w-36} a18 18 0 0 1 18 18 v22 h-{w} z" fill="{PANEL2}"/>'
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        s += f'<circle cx="{x+22+i*18}" cy="{y+20}" r="5.5" fill="{c}"/>'
    if title:
        s += T(x + w / 2, y + 25, title, 13, MUTED, 500, "middle")
    return s


def qr(x, y, size, seed, fg="#0C0C0C", bg="#FFFFFF"):
    n = 25
    m = size / n
    rnd = random.Random(seed)
    s = R(x - m * 2, y - m * 2, size + m * 4, size + m * 4, bg, 10)

    def finder(cx, cy):
        return (f'<rect x="{x+cx*m}" y="{y+cy*m}" width="{7*m}" height="{7*m}" fill="{fg}"/>'
                f'<rect x="{x+(cx+1)*m}" y="{y+(cy+1)*m}" width="{5*m}" height="{5*m}" fill="{bg}"/>'
                f'<rect x="{x+(cx+2)*m}" y="{y+(cy+2)*m}" width="{3*m}" height="{3*m}" fill="{fg}"/>')

    for i in range(n):
        for j in range(n):
            if (i < 8 and j < 8) or (i < 8 and j > n - 9) or (i > n - 9 and j < 8):
                continue
            if rnd.random() < 0.48:
                s += f'<rect x="{x+i*m:.1f}" y="{y+j*m:.1f}" width="{m+0.3:.1f}" height="{m+0.3:.1f}" fill="{fg}"/>'
    s += finder(0, 0) + finder(n - 7, 0) + finder(0, n - 7)
    return s


def save(path, svg):
    with open(f"{OUT}/{path}", "w", encoding="utf-8") as f:
        f.write(svg)


# ---------------------------------------------------------------- Mi-VAMS (teal)
A = "#2DD4BF"
b = window(60, 40, 680, 320, "Mi-VAMS · Digital Pass")
b += R(100, 90, 230, 240, "#FFFFFF", 16) + qr(135, 115, 160, 11)
b += T(360, 120, "VISITOR PASS", 13, A, 600, ls=2)
b += T(360, 158, "Guest Visitor", 30, INK, 600)
b += T(360, 192, "Host  ·  IT Infrastructure", 16, MUTED)
b += T(360, 218, "Thu, 12 Nov  ·  10:00 – 12:00", 16, MUTED)
b += T(360, 244, "Zone  ·  Level 3, Block B", 16, MUTED)
p, _ = pill(360, 272, "APPROVED", A, solid=True)
b += p
p, _ = pill(470, 272, "QR VALID", A)
b += p
save("projects/vams-1.svg", frame(800, 400, A, b, 1))

b = window(50, 40, 700, 480, "Live Occupancy")
for i, (lbl, val, c) in enumerate([("On site", "128", A), ("Expected today", "42", INK), ("Overdue", "3", "#F87171")]):
    x = 80 + i * 222
    b += R(x, 85, 200, 100, PANEL2, 14, LINE)
    b += T(x + 18, 115, lbl, 14, MUTED)
    b += T(x + 18, 165, val, 42, c, 700)
bars = [18, 34, 62, 88, 96, 74, 81, 66, 52, 30, 14]
for i, v in enumerate(bars):
    x = 92 + i * 56
    hgt = v * 2.4
    b += R(x, 470 - hgt, 34, hgt, A, 6, op=0.25 + v / 140)
    b += T(x + 17, 492, f"{8+i}", 12, MUTED, 400, "middle")
b += T(80, 222, "Visitors on site by hour", 15, INK, 500)
save("projects/vams-2.svg", frame(800, 560, A, b, 2))

b = window(40, 40, 820, 660, "Mi-VAMS · Admin")
b += R(40, 80, 190, 620, "#121418", 0)
for i, item in enumerate(["Dashboard", "Visitors", "Group Visits", "Contractors", "Staff Pass", "Audit Log"]):
    y = 120 + i * 46
    if i == 1:
        b += R(56, y - 22, 158, 36, A, 10, op=0.15)
    b += T(76, y + 2, item, 15, A if i == 1 else MUTED, 500)
steps = ["Pre-register", "Approval", "Check-in", "Check-out"]
for i, s_ in enumerate(steps):
    x = 280 + i * 150
    done = i < 3
    b += f'<circle cx="{x}" cy="130" r="14" fill="{A if done else PANEL2}" stroke="{A}" stroke-width="2"/>'
    if done:
        b += f'<path d="M{x-6} 130 l4 4 l8 -9" stroke="#0C0C0C" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    if i < 3:
        b += f'<line x1="{x+18}" y1="130" x2="{x+132}" y2="130" stroke="{A}" stroke-width="2" stroke-opacity="{0.9 if i < 2 else 0.3}"/>'
    b += T(x, 168, s_, 13, INK if done else MUTED, 500, "middle")
b += T(260, 225, "Today's visitors", 18, INK, 600)
rows = [("Visitor 0142", "Group visit", "CHECKED IN", A), ("Contractor 0088", "Permit-to-work", "ON SITE", "#FBBF24"),
        ("Visitor 0143", "Pre-registered", "APPROVED", "#60A5FA"), ("Staff TP-219", "Temporary pass", "ACTIVE", A),
        ("Visitor 0139", "Meeting", "OVERDUE", "#F87171"), ("Visitor 0144", "Delivery", "PENDING", MUTED)]
for i, (n, t, st, c) in enumerate(rows):
    y = 250 + i * 70
    b += R(260, y, 570, 56, PANEL2, 12)
    b += f'<circle cx="290" cy="{y+28}" r="14" fill="{c}" opacity="0.25"/>'
    b += T(316, y + 25, n, 15, INK, 500) + T(316, y + 44, t, 12, MUTED)
    p, w = pill(0, 0, st, c, 11)
    b += f'<g transform="translate({810-w},{y+15})">{p}</g>'
save("projects/vams-3.svg", frame(900, 740, A, b, 3))

# ---------------------------------------------------------------- Mi-CORE (amber / energy)
A = "#FACC15"
GREEN = "#34D399"
b = window(60, 40, 680, 320, "Mi-CORE · Energy Overview")
for i, (lbl, val, unit, c) in enumerate([("Solar PV", "412", "kW", A), ("BESS", "86", "% SoC", GREEN), ("Grid", "57", "kW", "#60A5FA")]):
    x = 90 + i * 212
    b += R(x, 90, 190, 110, PANEL2, 14, LINE)
    b += T(x + 18, 120, lbl, 14, MUTED)
    b += T(x + 18, 172, val, 40, c, 700) + T(x + 18 + len(val) * 25, 172, unit, 14, MUTED)
b += T(90, 240, "Generation today", 15, INK, 500)
pts = [(90 + i * 27, 330 - v) for i, v in enumerate([4, 6, 10, 20, 34, 50, 62, 70, 74, 72, 66, 54, 40, 26, 14, 8, 5, 4, 4, 4, 4, 4, 4])]
d = "M" + " L".join(f"{x} {y}" for x, y in pts)
b += f'<path d="{d} L{pts[-1][0]} 330 L90 330 Z" fill="{A}" opacity="0.15"/>'
b += f'<path d="{d}" stroke="{A}" stroke-width="3" fill="none" stroke-linejoin="round"/>'
save("projects/micore-1.svg", frame(800, 400, A, b, 21))

b = window(50, 40, 700, 480, "Alarms")
al = [("CRITICAL", "Inverter 03 · Over-temperature", "2 min ago", "#F87171"),
      ("MAJOR", "BESS Rack 2 · Cell imbalance", "14 min ago", "#FB923C"),
      ("MINOR", "Meter DPM-07 · Comms timeout", "32 min ago", A),
      ("CLEARED", "PV String 12 · Low output", "1 h ago", GREEN),
      ("CLEARED", "Grid · Voltage sag", "3 h ago", GREEN),
      ("INFO", "Daily report generated", "6 h ago", "#60A5FA")]
for i, (sev, msg, t, c) in enumerate(al):
    y = 85 + i * 70
    b += R(80, y, 640, 56, PANEL2, 12)
    b += R(80, y, 6, 56, c, 3)
    p, w = pill(0, 0, sev, c, 11)
    b += f'<g transform="translate(104,{y+15})">{p}</g>'
    b += T(230, y + 34, msg, 15, INK, 500) + T(700, y + 34, t, 13, MUTED, 400, "end")
save("projects/micore-2.svg", frame(800, 560, A, b, 22))

b = window(40, 40, 820, 660, "Mi-CORE · Dashboard")
b += R(40, 80, 190, 620, "#121418", 0)
for i, item in enumerate(["Dashboard", "Solar PV", "BESS", "Power Meters", "Alarms", "Reports", "Admin"]):
    y = 120 + i * 46
    if i == 0:
        b += R(56, y - 22, 158, 36, A, 10, op=0.15)
    b += T(76, y + 2, item, 15, A if i == 0 else MUTED, 500)
b += T(260, 120, "Power flow · live", 18, INK, 600)
p, _ = pill(430, 102, "LIVE", GREEN)
b += p
nodes = [(330, 230, "PV", A), (545, 230, "SITE", INK), (760, 230, "GRID", "#60A5FA"), (545, 390, "BESS", GREEN)]
for (x1, y1), (x2, y2), c in [((330, 230), (545, 230), A), ((545, 230), (760, 230), "#60A5FA"), ((545, 230), (545, 390), GREEN)]:
    b += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="3" stroke-dasharray="8 8" opacity="0.8"/>'
for x, y, lbl, c in nodes:
    b += f'<circle cx="{x}" cy="{y}" r="44" fill="{PANEL2}" stroke="{c}" stroke-width="3"/>' + T(x, y + 6, lbl, 15, c, 700, "middle", ls=1)
b += T(260, 480, "Energy trend · last 7 days", 15, INK, 500)
for i, (s_, g) in enumerate([(62, 20), (70, 16), (48, 30), (76, 12), (80, 10), (66, 18), (72, 14)]):
    x = 280 + i * 78
    b += R(x, 670 - s_ * 1.8, 26, s_ * 1.8, A, 5, op=0.85)
    b += R(x + 30, 670 - g * 1.8, 26, g * 1.8, "#60A5FA", 5, op=0.6)
save("projects/micore-3.svg", frame(900, 740, A, b, 23))

# ---------------------------------------------------------------- FraudX (orange)
A = "#FB923C"
b = window(60, 40, 680, 320, "FraudX · Payment Risk")
cx, cy, r = 230, 270, 120
b += f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy}" stroke="{LINE}" stroke-width="22" fill="none" stroke-linecap="round"/>'
b += f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r*0.83:.0f} {cy-r*0.56:.0f}" stroke="url(#risk)" stroke-width="22" fill="none" stroke-linecap="round"/>'
b += f'<defs><linearGradient id="risk"><stop offset="0" stop-color="#34D399"/><stop offset="0.5" stop-color="#FBBF24"/><stop offset="1" stop-color="#F87171"/></linearGradient></defs>'
b += T(cx, cy - 30, "82", 64, INK, 700, "middle") + T(cx, cy, "HIGH RISK", 14, "#F87171", 600, "middle", ls=2)
b += T(400, 110, "Why this was flagged", 16, INK, 600)
for i, reason in enumerate(["New recipient, first transfer", "Amount 6x above user average", "Device changed in last 24h", "Velocity: 4 transfers / 10 min"]):
    y = 145 + i * 40
    b += f'<circle cx="410" cy="{y-5}" r="5" fill="{A}"/>' + T(426, y, reason, 15, MUTED)
p, _ = pill(400, 300, "HOLD FOR REVIEW", "#F87171", solid=True)
b += p
save("projects/fraudx-1.svg", frame(800, 400, A, b, 4))

b = window(50, 40, 700, 480, "Live Transactions")
tx = [("TXN-48213", "RM 2,450.00", "BLOCK", "#F87171"), ("TXN-48212", "RM 35.90", "APPROVE", "#34D399"),
      ("TXN-48211", "RM 820.00", "REVIEW", "#FBBF24"), ("TXN-48210", "RM 12.00", "APPROVE", "#34D399"),
      ("TXN-48209", "RM 1,100.00", "REVIEW", "#FBBF24"), ("TXN-48208", "RM 60.50", "APPROVE", "#34D399")]
for i, (tid, amt, st, c) in enumerate(tx):
    y = 85 + i * 70
    b += R(80, y, 640, 56, PANEL2, 12)
    b += R(80, y, 6, 56, c, 3)
    b += T(108, y + 34, tid, 15, INK, 500, family=MONO) + T(330, y + 34, amt, 16, INK, 600)
    p, w = pill(0, 0, st, c, 12)
    b += f'<g transform="translate({700-w},{y+15})">{p}</g>'
save("projects/fraudx-2.svg", frame(800, 560, A, b, 5))


def box(x, y, w, h, title, sub, c):
    return (R(x, y, w, h, PANEL2, 16, c, 1.5) + T(x + w / 2, y + h / 2 - 2, title, 17, INK, 600, "middle") +
            T(x + w / 2, y + h / 2 + 22, sub, 13, MUTED, 400, "middle"))


def arrow(x1, y1, x2, y2, c=MUTED):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2" marker-end="url(#ah)"/>')


b = '<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#8A94A3"/></marker></defs>'
b += T(450, 80, "HYBRID FRAUD INTELLIGENCE PIPELINE", 15, A, 600, "middle", ls=2)
b += R(70, 110, 760, 230, A, 24, A, 1.5, op=0.06) + T(95, 140, "CLOUD", 13, A, 600, ls=2)
b += R(70, 380, 760, 300, "#60A5FA", 24, "#60A5FA", 1.5, op=0.06) + T(95, 410, "ON-PREMISE", 13, "#60A5FA", 600, ls=2)
b += box(100, 170, 200, 120, "E-Wallet Events", "transactions stream", A)
b += box(350, 170, 200, 120, "Ingestion", "queue + storage", A)
b += box(600, 170, 200, 120, "Risk Engine", "rules + ML scoring", A)
b += box(100, 450, 200, 120, "FastAPI", "secure backend", "#60A5FA")
b += box(350, 450, 200, 120, "Supabase", "RBAC · audit trail", "#60A5FA")
b += box(600, 450, 200, 120, "AI Analyst", "evidence-based reasons", "#60A5FA")
b += arrow(300, 230, 345, 230) + arrow(550, 230, 595, 230) + arrow(700, 290, 700, 445)
b += arrow(600, 510, 555, 510) + arrow(350, 510, 305, 510)
for i, (lbl, c) in enumerate([("APPROVE", "#34D399"), ("REVIEW", "#FBBF24"), ("BLOCK", "#F87171")]):
    p, _ = pill(250 + i * 140, 610, lbl, c)
    b += p
save("projects/fraudx-3.svg", frame(900, 740, A, b, 6))

# ---------------------------------------------------------------- Kiosk (blue)
A = "#60A5FA"
b = window(60, 40, 680, 320, "MyDigital ID · Verification")
b += f'<circle cx="240" cy="200" r="100" fill="none" stroke="{A}" stroke-width="3" stroke-dasharray="14 10"/>'
b += f'<circle cx="240" cy="180" r="34" fill="none" stroke="{INK}" stroke-width="3"/>'
b += f'<path d="M180 262 q60 -70 120 0" fill="none" stroke="{INK}" stroke-width="3"/>'
b += T(400, 140, "Verify your identity", 26, INK, 600)
b += T(400, 172, "Scan the QR with the MyDigital ID app", 15, MUTED)
b += R(400, 205, 280, 10, LINE, 5) + R(400, 205, 196, 10, A, 5)
b += T(400, 240, "Verifying…  70%", 14, A, 500)
p, _ = pill(400, 270, "SECURE SESSION", A)
b += p
save("projects/kiosk-1.svg", frame(800, 400, A, b, 7))

b = window(50, 40, 700, 480, "Anti-Tampering · Kiosk Mode")
b += f'<path d="M210 110 l90 34 v80 c0 70 -50 110 -90 128 c-40 -18 -90 -58 -90 -128 v-80 z" fill="{A}" fill-opacity="0.15" stroke="{A}" stroke-width="3"/>'
b += f'<path d="M172 236 l26 26 l52 -60" stroke="{A}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
b += T(210, 420, "KIOSK MODE ON", 16, A, 600, "middle", ls=2)
for i, lbl in enumerate(["Lock app to foreground", "Block system gestures", "Disable status bar", "Auto-restart on crash", "Admin PIN to exit"]):
    y = 110 + i * 76
    b += R(380, y, 340, 58, PANEL2, 12)
    b += T(400, y + 35, lbl, 15, INK, 500)
    b += R(650, y + 17, 50, 26, A, 13) + f'<circle cx="687" cy="{y+30}" r="10" fill="#0C0C0C"/>'
save("projects/kiosk-2.svg", frame(800, 560, A, b, 8))

b = ""
b += f'<ellipse cx="450" cy="690" rx="200" ry="22" fill="#000" opacity="0.5"/>'
b += R(330, 60, 240, 630, "#1E2230", 30, "#3A4152", 2)
b += R(350, 80, 200, 300, "#0B0D12", 16, A, 1.5)
b += f'<circle cx="450" cy="200" r="46" fill="none" stroke="{A}" stroke-width="3" stroke-dasharray="10 8"/>'
b += T(450, 290, "Welcome", 20, INK, 600, "middle") + T(450, 315, "Tap to start", 13, MUTED, 400, "middle")
b += R(395, 335, 110, 28, A, 14) + T(450, 354, "START", 12, "#0C0C0C", 700, "middle", ls=1)
b += R(380, 410, 140, 70, "#11141B", 12, "#3A4152") + R(400, 440, 100, 6, A, 3, op=0.7)
b += T(450, 505, "MyKad / QR", 12, MUTED, 400, "middle")
b += R(400, 530, 100, 14, "#11141B", 7, "#3A4152")
b += R(300, 680, 300, 20, "#2A3040", 10)
b += T(150, 150, "FULL STANDEE", 14, A, 600, ls=2) + T(150, 178, "KIOSK", 30, INK, 700)
b += T(150, 215, "UAT · manuals", 14, MUTED) + T(150, 238, "deployment", 14, MUTED)
b += T(640, 560, "Android", 14, MUTED) + T(640, 583, "kiosk app", 14, MUTED)
save("projects/kiosk-3.svg", frame(900, 740, A, b, 9))

# ---------------------------------------------------------------- UltimateNav (lime)
A = "#A3E635"
b = window(60, 40, 680, 320, "UltimateNav · Discover")
x = 90
for lbl in ["Mixed", "Open", "Selangor", "Beginner"]:
    p, w = pill(x, 82, lbl, A)
    b += p
    x += w + 10
for i, (n, d, l) in enumerate([("Spring Hat Tourney", "14 Mar", "Shah Alam"), ("Beach Ultimate", "02 Apr", "Port Dickson"), ("Uni League Day", "20 Apr", "Melaka")]):
    x = 90 + i * 210
    b += R(x, 130, 195, 200, PANEL2, 16, LINE)
    b += R(x, 130, 195, 90, A, 16, op=0.14)
    b += f'<circle cx="{x+97}" cy="175" r="26" fill="none" stroke="{A}" stroke-width="3"/><circle cx="{x+97}" cy="175" r="9" fill="{A}"/>'
    b += T(x + 16, 250, n, 15, INK, 600) + T(x + 16, 276, d, 13, A, 500) + T(x + 16, 300, l, 13, MUTED)
save("projects/nav-1.svg", frame(800, 400, A, b, 10))

b = window(50, 40, 700, 480, "Events near you")
b += R(70, 80, 660, 420, "#12161A", 12)
b += '<path d="M70 300 C 200 250, 300 380, 450 300 S 650 200, 730 260" stroke="#2A3340" stroke-width="18" fill="none"/>'
b += '<path d="M260 80 C 280 200, 220 300, 300 500" stroke="#2A3340" stroke-width="12" fill="none"/>'
b += '<path d="M560 80 L 520 500" stroke="#2A3340" stroke-width="10" fill="none"/>'
b += R(600, 360, 110, 110, "#1A2A1A", 14) + R(90, 100, 120, 80, "#1A2A1A", 14)
for (px, py, big) in [(330, 230, True), (520, 330, False), (180, 380, False), (620, 170, False)]:
    s_ = 1.4 if big else 1
    b += (f'<g transform="translate({px},{py}) scale({s_})"><path d="M0 0 c-14 -18 -20 -26 -20 -36 a20 20 0 0 1 40 0 c0 10 -6 18 -20 36z" '
          f'fill="{A if big else INK}"/><circle cx="0" cy="-36" r="7" fill="#0C0C0C"/></g>')
b += R(360, 130, 210, 62, PANEL, 12, A, 1.5) + T(376, 156, "Spring Hat Tourney", 14, INK, 600) + T(376, 178, "2.4 km · 14 Mar", 12, MUTED)
save("projects/nav-2.svg", frame(800, 560, A, b, 11))

b = window(40, 40, 820, 660, "UltimateNav · Event")
b += R(70, 90, 760, 200, A, 18, op=0.16)
b += f'<circle cx="700" cy="190" r="70" fill="none" stroke="{A}" stroke-width="4"/><circle cx="700" cy="190" r="24" fill="{A}"/>'
b += T(100, 160, "SELANGOR · MIXED DIVISION", 13, A, 600, ls=2)
b += T(100, 210, "Spring Hat Tourney", 38, INK, 700)
b += T(100, 250, "14 March · Shah Alam Stadium Field 3", 16, MUTED)
for i, (k, v) in enumerate([("Teams", "16"), ("Format", "7 v 7"), ("Fee", "RM 25")]):
    x = 70 + i * 256
    b += R(x, 320, 240, 96, PANEL2, 14) + T(x + 20, 355, k, 13, MUTED) + T(x + 20, 395, v, 28, INK, 700)
b += T(70, 470, "Schedule", 18, INK, 600)
for i, (t, e) in enumerate([("08:00", "Registration & warm-up"), ("09:00", "Pool games"), ("14:00", "Finals & spirit awards")]):
    y = 495 + i * 52
    b += R(70, y, 760, 42, PANEL2, 10) + T(90, y + 27, t, 14, A, 600, family=MONO) + T(170, y + 27, e, 14, INK)
save("projects/nav-3.svg", frame(900, 740, A, b, 12))

# ---------------------------------------------------------------- Skill tiles (420x270)
SKILLS = [
    ("React + Vite", "Frontend", "#61DAFB"), ("Spring Boot", "Backend", "#6DB33F"), ("PostgreSQL", "Database", "#7EA6D8"),
    ("Supabase", "Backend-as-a-service", "#3ECF8E"), ("Java", "Language", "#F89820"), ("REST APIs", "Integration", "#C084FC"),
    ("Row Level Security", "Data security", "#2DD4BF"), ("MyDigital ID SSO", "Identity", "#60A5FA"),
    ("Requirements · IREB", "CPRE certified", "#F472B6"), ("UAT & Deployment", "Delivery", "#FBBF24"),
    ("FastAPI", "Backend", "#34D399"), ("Figma", "Design", "#A78BFA"),
]
for i, (name, cat, c) in enumerate(SKILLS):
    rnd = random.Random(100 + i)
    b = T(32, 50, cat.upper(), 13, c, 600, ls=2)
    # abstract code lines
    for j in range(5):
        w = rnd.randint(60, 170)
        indent = rnd.choice([0, 0, 20, 40])
        b += R(250 + indent, 40 + j * 20, w - indent, 8, c, 4, op=0.18 + 0.1 * (j % 2))
    b += f'<circle cx="370" cy="200" r="70" fill="none" stroke="{c}" stroke-opacity="0.25" stroke-width="2"/>'
    b += f'<circle cx="370" cy="200" r="40" fill="none" stroke="{c}" stroke-opacity="0.45" stroke-width="2"/>'
    size = 36 if len(name) < 14 else 28
    b += T(32, 225, name, size, INK, 700)
    save(f"skills/skill-{i+1:02d}.svg", frame(420, 270, c, b, 200 + i))

# ---------------------------------------------------------------- Hero illustration (transparent)
hero = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 1000" width="1040" height="1000">
<defs>
<linearGradient id="scr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B1E26"/><stop offset="1" stop-color="#101217"/></linearGradient>
<linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BBCCD7"/><stop offset="1" stop-color="#646973"/></linearGradient>
<linearGradient id="glow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B600A8"/><stop offset="0.5" stop-color="#7621B0"/><stop offset="1" stop-color="#BE4C00"/></linearGradient>
<radialGradient id="halo" cx="0.5" cy="0.55" r="0.5"><stop offset="0" stop-color="#7621B0" stop-opacity="0.55"/><stop offset="1" stop-color="#7621B0" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="520" cy="560" rx="500" ry="430" fill="url(#halo)"/>
<!-- stand -->
<path d="M440 820 h160 l30 150 h-220 z" fill="url(#body)"/>
<rect x="330" y="960" width="380" height="40" rx="14" fill="url(#body)"/>
<!-- monitor -->
<rect x="110" y="300" width="820" height="540" rx="34" fill="url(#body)"/>
<rect x="132" y="322" width="776" height="496" rx="20" fill="url(#scr)"/>
<rect x="132" y="322" width="776" height="44" rx="20" fill="#20232C"/>
<circle cx="164" cy="344" r="7" fill="#FF5F57"/><circle cx="188" cy="344" r="7" fill="#FEBC2E"/><circle cx="212" cy="344" r="7" fill="#28C840"/>
{T(520, 350, "Portfolio.tsx", 15, MUTED, 500, "middle", MONO)}
'''
code = [
    [("const ", "#C084FC"), ("developer", "#60A5FA"), (" = {", INK)],
    [("  name: ", INK), ("'Aizat Syahir'", "#A3E635"), (",", INK)],
    [("  role: ", INK), ("'Software Developer'", "#A3E635"), (",", INK)],
    [("  stack: [", INK), ("'React'", "#A3E635"), (", ", INK), ("'Spring Boot'", "#A3E635"), (",", INK)],
    [("          ", INK), ("'PostgreSQL'", "#A3E635"), (", ", INK), ("'Supabase'", "#A3E635"), ("],", INK)],
    [("  focus: ", INK), ("'secure, reliable systems'", "#A3E635"), (",", INK)],
    [("  based: ", INK), ("'Selangor, MY'", "#A3E635"), (",", INK)],
    [("};", INK)],
    [("", INK)],
    [("export default ", "#C084FC"), ("developer", "#60A5FA"), (";", INK)],
]
for li, parts in enumerate(code):
    y = 420 + li * 36
    hero += T(160, y, f"{li+1:>2}", 19, "#4B5263", 400, family=MONO)
    x = 210
    spans = "".join(f'<tspan fill="{c}">{t.replace(" ", "&#160;")}</tspan>' for t, c in parts)
    hero += f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="21">{spans}</text>'
hero += f'<rect x="212" y="{420+8*36-22}" width="3" height="26" fill="#BBCCD7"/>'
# floating cards
hero += f'''
<g transform="translate(20,150) rotate(-8)">
  <rect width="250" height="140" rx="24" fill="url(#glow)"/>
  {T(28, 50, "QR PASS", 15, "#fff", 600, ls=3)}
  {T(28, 100, "Approved", 30, "#fff", 700)}
  <circle cx="210" cy="40" r="14" fill="#fff" fill-opacity="0.9"/>
</g>
<g transform="translate(770,120) rotate(7)">
  <rect width="240" height="150" rx="24" fill="#1B1E26" stroke="#BBCCD7" stroke-width="3"/>
  <path d="M120 30 l44 16 v34 c0 32 -24 50 -44 58 c-20 -8 -44 -26 -44 -58 v-34 z" fill="#2DD4BF" fill-opacity="0.2" stroke="#2DD4BF" stroke-width="4"/>
  <path d="M102 82 l13 13 l26 -30" stroke="#2DD4BF" stroke-width="6" fill="none" stroke-linecap="round"/>
</g>
<g transform="translate(830,640) rotate(-6)">
  <ellipse cx="80" cy="30" rx="80" ry="26" fill="#BBCCD7"/>
  <path d="M0 30 v90 a80 26 0 0 0 160 0 v-90" fill="#646973"/>
  <ellipse cx="80" cy="30" rx="80" ry="26" fill="#D7E2EA"/>
  <path d="M0 75 a80 26 0 0 0 160 0" stroke="#BBCCD7" stroke-width="3" fill="none"/>
</g>
</svg>'''
save("hero.svg", hero)

# ---------------------------------------------------------------- About decor (transparent, 3D-ish)
DEF = '''<defs>
<linearGradient id="m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E9F1F6"/><stop offset="1" stop-color="#7C8592"/></linearGradient>
<linearGradient id="p" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D946EF"/><stop offset="0.5" stop-color="#7621B0"/><stop offset="1" stop-color="#BE4C00"/></linearGradient>
<linearGradient id="d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A0E57"/><stop offset="1" stop-color="#1C0624"/></linearGradient>
</defs>'''


def decor(name, body):
    save(f"decor/{name}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">{DEF}{body}</svg>')


# code brackets </>
br = ""
for dx, fill in [(14, "url(#d)"), (0, "url(#p)")]:
    br += (f'<g transform="translate({dx},{dx})">'
           f'<path d="M150 90 L60 200 L150 310" stroke="{fill}" stroke-width="46" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path d="M250 90 L340 200 L250 310" stroke="{fill}" stroke-width="46" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path d="M225 70 L175 330" stroke="{fill}" stroke-width="40" fill="none" stroke-linecap="round"/></g>')
br += '<path d="M140 104 L78 180" stroke="#fff" stroke-opacity="0.45" stroke-width="10" stroke-linecap="round"/>'
decor("code", br)

# database cylinder
db = '<ellipse cx="200" cy="350" rx="130" ry="26" fill="#000" opacity="0.35"/>'
for i in range(3)[::-1]:
    y = 110 + i * 70
    db += f'<path d="M80 {y} v60 a120 36 0 0 0 240 0 v-60" fill="url(#m)"/><path d="M80 {y+60} a120 36 0 0 0 240 0" stroke="#5B6470" stroke-width="3" fill="none"/>'
db += '<ellipse cx="200" cy="110" rx="120" ry="36" fill="#F4F8FB"/><ellipse cx="200" cy="110" rx="80" ry="20" fill="#D7E2EA"/>'
db += '<circle cx="280" cy="200" r="8" fill="#2DD4BF"/><circle cx="280" cy="270" r="8" fill="#2DD4BF"/>'
decor("database", db)

# shield
sh = ('<path d="M214 54 l140 52 v110 c0 96 -76 150 -140 176 c-64 -26 -140 -80 -140 -176 v-110 z" fill="url(#d)"/>'
      '<path d="M200 40 l140 52 v110 c0 96 -76 150 -140 176 c-64 -26 -140 -80 -140 -176 v-110 z" fill="url(#p)"/>'
      '<path d="M140 210 l42 42 l84 -96" stroke="#fff" stroke-width="28" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
      '<path d="M90 110 l100 -38" stroke="#fff" stroke-opacity="0.4" stroke-width="10" stroke-linecap="round"/>')
decor("shield", sh)

# QR cube (isometric)
q = ('<path d="M200 50 L340 130 L200 210 L60 130 Z" fill="#F4F8FB"/>'
     '<path d="M60 130 L200 210 L200 360 L60 280 Z" fill="url(#m)"/>'
     '<path d="M340 130 L200 210 L200 360 L340 280 Z" fill="#646973"/>')
rnd = random.Random(7)
for i in range(7):
    for j in range(7):
        if (i < 2 and j < 2) or rnd.random() < 0.45:
            # map grid (i,j) onto top face
            x0 = 200 + (i - j) * 20 - 0
            y0 = 50 + (i + j) * 11.43
            q += f'<path d="M{x0} {y0} l20 11.43 l-20 11.43 l-20 -11.43 z" fill="#1C0624"/>'
decor("qr", q)
print("assets written to", OUT)
