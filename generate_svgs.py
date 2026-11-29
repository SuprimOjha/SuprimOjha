import os, random, math, html

OUT = os.path.dirname(os.path.abspath(__file__))
A = OUT + "/assets"
os.makedirs(A, exist_ok=True)
FONT = "font-family=\"'JetBrains Mono','Fira Code',Consolas,Menlo,monospace\""


def w(name, s):
    with open(f"{A}/{name}", "w", encoding="utf-8") as f:
        f.write(s)


def svg(W, H, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}" {FONT}>\n<defs>{defs}</defs>\n{body}\n</svg>\n')


def wave(y0, a, p, W, H, fill, opacity, dur, rev=False):
    n = math.ceil((W + p) / p) + 1
    d = f"M0 {y0} " + "".join(f"c {p/4:g} {-a:g} {3*p/4:g} {a:g} {p:g} 0 " for _ in range(n)) + f"V{H} H0 Z"
    frm, to = ("0 0", f"{-p} 0") if not rev else (f"{-p} 0", "0 0")
    return (f'<path d="{d}" fill="{fill}" opacity="{opacity}">'
            f'<animateTransform attributeName="transform" type="translate" from="{frm}" to="{to}" '
            f'dur="{dur}s" repeatCount="indefinite"/></path>')


CY, VI, PK, GR = "#36BCF7", "#A78BFA", "#F472B6", "#7EE787"

# ---------------------------------------------------------------- 1. header
random.seed(7)
parts = ""
for i in range(24):
    x = random.randint(20, 880); y = random.randint(30, 200)
    r = random.choice([1.2, 1.8, 2.4]); d = random.uniform(4, 9)
    c = random.choice([CY, VI, PK])
    parts += (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"><animate attributeName="cy" '
              f'values="{y};{y-30};{y}" dur="{d:.1f}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values=".15;.9;.15" dur="{d:.1f}s" repeatCount="indefinite"/></circle>')
defs = f'''
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1020"/><stop offset="1" stop-color="#1b1145"/></linearGradient>
<linearGradient id="txt" x1="0" y1="0" x2="1" y2="0" spreadMethod="reflect">
<stop offset="0" stop-color="{CY}"/><stop offset=".5" stop-color="{VI}"/><stop offset="1" stop-color="{PK}"/>
<animateTransform attributeName="gradientTransform" type="translate" from="-1 0" to="1 0" dur="6s" repeatCount="indefinite"/></linearGradient>
<clipPath id="clip"><rect width="900" height="260" rx="22"/></clipPath>
<filter id="glow"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'''
body = f'''<g clip-path="url(#clip)">
<rect width="900" height="260" fill="url(#bg)"/>
{parts}
<text x="450" y="118" text-anchor="middle" font-size="58" font-weight="800" letter-spacing="5" fill="url(#txt)" filter="url(#glow)">SUPRIM OJHA
<animate attributeName="opacity" values="0;1" dur="1.6s" fill="freeze"/></text>
<text x="450" y="158" text-anchor="middle" font-size="15" letter-spacing="3" fill="#9fb0d9">STUDENT DEVELOPER  ·  INDEPENDENT LEARNER  ·  AI &amp; SYSTEMS
<animate attributeName="opacity" values="0;1" dur="2.4s" fill="freeze"/></text>
<text x="450" y="186" text-anchor="middle" font-size="12" letter-spacing="2" fill="{CY}" opacity=".8">// from Nepal, building in public</text>
{wave(205, 56, 450, 900, 260, VI, .28, 9)}
{wave(215, 50, 450, 900, 260, CY, .30, 6, True)}
{wave(228, 44, 450, 900, 260, PK, .30, 12)}
</g>'''
w("header.svg", svg(900, 260, body, defs))

# ---------------------------------------------------------------- 2. birds
random.seed(11)
defs = f'''
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1020"/><stop offset=".55" stop-color="#312e81"/><stop offset="1" stop-color="#fb923c"/></linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#fde68a"/><stop offset=".6" stop-color="#fb923c" stop-opacity=".7"/><stop offset="1" stop-color="#fb923c" stop-opacity="0"/></radialGradient>
<clipPath id="clip"><rect width="900" height="240" rx="22"/></clipPath>'''
stars = ""
for i in range(40):
    x = random.randint(10, 890); y = random.randint(8, 120); d = random.uniform(1.5, 4)
    stars += f'<circle cx="{x}" cy="{y}" r="1.2" fill="#fff"><animate attributeName="opacity" values=".1;1;.1" dur="{d:.1f}s" repeatCount="indefinite"/></circle>'
clouds = ""
for i in range(4):
    y = random.randint(40, 150); s = random.uniform(.7, 1.4); d = random.randint(40, 70)
    clouds += (f'<g opacity=".12" fill="#fff"><animateTransform attributeName="transform" type="translate" '
               f'from="-150 {y}" to="1050 {y}" dur="{d}s" begin="-{random.randint(0, d)}s" repeatCount="indefinite"/>'
               f'<g transform="scale({s:.2f})"><ellipse cx="0" cy="0" rx="60" ry="13"/><ellipse cx="34" cy="-9" rx="34" ry="14"/><ellipse cx="-30" cy="-6" rx="26" ry="11"/></g></g>')
D1 = "M-16 5 Q-8 -11 0 0 Q8 -11 16 5"
D2 = "M-16 -7 Q-8 5 0 0 Q8 5 16 -7"
D3 = "M-16 -1 Q-8 -6 0 0 Q8 -6 16 -1"
birds = ""
cols = ["#ffffff", "#fde68a", "#fbcfe8", "#bae6fd"]
for i in range(10):
    y0 = random.randint(35, 170); dur = random.uniform(9, 17); s = random.uniform(.7, 1.5)
    fl = random.uniform(1.4, 2.1)
    path = f"M-60 {y0} C 200 {y0-60}, 450 {y0+60}, 960 {y0-random.randint(0, 40)}"
    birds += (f'<g><animateMotion dur="{dur:.1f}s" begin="-{random.uniform(0, dur):.1f}s" repeatCount="indefinite" path="{path}"/>'
              f'<g transform="scale({s:.2f})"><path d="{D1}" fill="none" stroke="{random.choice(cols)}" stroke-width="2.4" '
              f'stroke-linecap="round" stroke-linejoin="round"><animate attributeName="d" values="{D1};{D3};{D2};{D3};{D1};{D1}" '
              f'keyTimes="0;.15;.3;.45;.6;1" dur="{fl:.2f}s" repeatCount="indefinite"/></path></g></g>')
body = f'''<g clip-path="url(#clip)">
<rect width="900" height="240" fill="url(#sky)"/>
{stars}
<circle cx="720" cy="235" r="90" fill="url(#sun)"><animate attributeName="r" values="86;102;86" dur="5s" repeatCount="indefinite"/></circle>
{clouds}
{birds}
<path d="M0 240 L0 215 Q120 190 240 214 T480 212 T720 216 T900 205 V240 Z" fill="#0b1020"/>
</g>'''
w("birds-sky.svg", svg(900, 240, body, defs))

# ---------------------------------------------------------------- 3. typing
lines = [("Building software that solves real problems", CY),
         ("Exploring AI and intelligent systems", VI),
         ("Learning through research and experimentation", PK)]
defs = ""; body = ""
for i, (t, c) in enumerate(lines):
    W = round(len(t) * 13.2); x0 = (900 - W) // 2; b = i * 4
    kt = "0;0.133;0.283;0.325;1"
    defs += (f'<clipPath id="c{i}"><rect x="{x0-2}" y="8" width="0" height="50"><animate attributeName="width" '
             f'values="0;{W+4};{W+4};0;0" keyTimes="{kt}" dur="12s" begin="{b}s" repeatCount="indefinite"/></rect></clipPath>')
    body += (f'<text x="{x0}" y="42" font-size="22" font-weight="600" fill="{c}" textLength="{W}" '
             f'lengthAdjust="spacingAndGlyphs" clip-path="url(#c{i})">{t}</text>')
    body += (f'<rect x="{x0}" y="20" width="3" height="26" rx="1.5" fill="{c}" opacity="0">'
             f'<animate attributeName="x" values="{x0};{x0+W};{x0+W};{x0};{x0}" keyTimes="{kt}" dur="12s" begin="{b}s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.3;0.31;1" dur="12s" begin="{b}s" repeatCount="indefinite"/></rect>')
w("typing.svg", svg(900, 66, body, defs))

# ---------------------------------------------------------------- 4. divider
defs = f'''<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CY}" stop-opacity="0"/><stop offset=".5" stop-color="{VI}"/><stop offset="1" stop-color="{PK}" stop-opacity="0"/></linearGradient>
<filter id="glow"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'''
body = f'''<rect x="20" y="11" width="860" height="2" rx="1" fill="url(#g)"/>
<circle r="4" fill="#fff" filter="url(#glow)"><animateMotion dur="6s" repeatCount="indefinite" path="M20 12 H880 H20"/></circle>
<g fill="{CY}"><rect x="446" y="8" width="8" height="8" transform="rotate(45 450 12)"><animate attributeName="opacity" values=".3;1;.3" dur="2s" repeatCount="indefinite"/></rect></g>'''
w("divider.svg", svg(900, 24, body, defs))

# ---------------------------------------------------------------- 5. terminal
P = [("suprim@nepal", GR), (":", "#e6edf3"), ("~", "#79c0ff"), ("$ ", "#e6edf3")]
rows = [
    P + [("whoami", "#e6edf3")],
    [("student · independent developer · learner", "#ffa657")],
    P + [("cat interests.txt", "#e6edf3")],
    [("AI  Systems  Agents  Robotics  Simulation  SciComp", "#d2a8ff")],
    P + [("./build --keep-learning", "#e6edf3")],
    [("[ok] ", GR), ("compiling curiosity... done", "#8b949e")],
    P,
]
body = '''<rect width="760" height="300" rx="14" fill="#0d1117" stroke="#30363d"/>
<path d="M0 14 a14 14 0 0 1 14 -14 H746 a14 14 0 0 1 14 14 V40 H0 Z" fill="#161b22"/>
<circle cx="24" cy="20" r="6" fill="#ff5f56"/><circle cx="46" cy="20" r="6" fill="#ffbd2e"/><circle cx="68" cy="20" r="6" fill="#27c93f"/>
<text x="380" y="25" text-anchor="middle" font-size="12" fill="#8b949e">suprim@nepal: ~</text>'''
CYC = 16
for i, segs in enumerate(rows):
    t = i * 1.5 / CYC; y = 72 + i * 28
    ts = "".join(f'<tspan fill="{c}">{html.escape(s)}</tspan>' for s, c in segs)
    body += (f'<text x="26" y="{y}" font-size="14" xml:space="preserve" opacity="0">{ts}'
             f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{t:.4f};{t+0.01:.4f};0.95;1" dur="{CYC}s" repeatCount="indefinite"/></text>')
cx = 26 + 16 * 8.4
body += (f'<rect x="{cx}" y="{72+6*28-13}" width="9" height="17" fill="#e6edf3"><animate attributeName="opacity" '
         f'values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')
w("terminal.svg", svg(760, 300, body))

# ---------------------------------------------------------------- 6. orbit
def chip(label, c, ang, dur):
    wd = len(label) * 8 + 24
    return (f'<g transform="rotate({ang})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="{360 if dur>0 else -360}" dur="{abs(dur)}s" repeatCount="indefinite"/>'
            f'<g transform="translate(RADIUS 0)"><g><animateTransform attributeName="transform" type="rotate" from="{-ang}" to="{-ang-(360 if dur>0 else -360)}" dur="{abs(dur)}s" repeatCount="indefinite"/>'
            f'<rect x="{-wd/2}" y="-13" width="{wd}" height="26" rx="13" fill="{c}" fill-opacity=".14" stroke="{c}"/>'
            f'<text y="4" text-anchor="middle" font-size="12" font-weight="600" fill="{c}">{label}</text></g></g></g></g>')

rings = [(78, 22, ["Systems", "ML", "Agents"], [CY, VI, PK]),
         (138, -34, ["Robotics", "Simulation", "SciComp", "Research"], [GR, "#FDBA74", CY, VI]),
         (196, 48, ["Python", "C++", "Linux", "Git", "Math"], [PK, CY, GR, "#FDBA74", VI])]
body = '<rect width="600" height="440" rx="22" fill="#0b1020"/><g transform="translate(300 220)">'
for r, dur, labs, cs in rings:
    body += (f'<circle r="{r}" fill="none" stroke="#2b3563" stroke-dasharray="3 7"><animate attributeName="stroke-dashoffset" '
             f'from="0" to="{-100 if dur>0 else 100}" dur="{abs(dur)/2}s" repeatCount="indefinite"/></circle>')
    n = len(labs)
    for k, (lb, c) in enumerate(zip(labs, cs)):
        body += chip(lb, c, round(360 / n * k), dur).replace("RADIUS", str(r))
defs = f'''<radialGradient id="core"><stop offset="0" stop-color="{VI}"/><stop offset="1" stop-color="{CY}"/></radialGradient>'''
body += f'''<circle r="36" fill="none" stroke="{VI}"><animate attributeName="r" values="36;62;36" dur="3s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0;.8" dur="3s" repeatCount="indefinite"/></circle>
<circle r="34" fill="url(#core)"/><text y="6" text-anchor="middle" font-size="18" font-weight="800" fill="#0b1020">SO</text></g>'''
w("skills-orbit.svg", svg(600, 440, body, defs))

# ---------------------------------------------------------------- 7. bars
items = [("Systems Programming", 72, CY, VI), ("Machine Learning", 78, VI, PK), ("Autonomous Agents", 66, PK, "#FDBA74"),
         ("Robotics & Simulation", 58, GR, CY), ("Scientific Computing", 64, "#FDBA74", PK)]
defs = ""; body = '<rect width="700" height="300" rx="20" fill="#0b1020"/>'
for i, (lb, v, c1, c2) in enumerate(items):
    y = 40 + i * 50; bw = round(380 * v / 100)
    defs += f'<linearGradient id="b{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    body += (f'<text x="28" y="{y+14}" font-size="13" fill="#c9d1d9">{html.escape(lb)}</text>'
             f'<rect x="230" y="{y}" width="380" height="18" rx="9" fill="#161b22"/>'
             f'<rect x="230" y="{y}" width="0" height="18" rx="9" fill="url(#b{i})"><animate attributeName="width" values="0;{bw};{bw};0" '
             f'keyTimes="0;.2;.9;1" dur="9s" begin="{i*0.3}s" repeatCount="indefinite"/></rect>'
             f'<text x="622" y="{y+14}" font-size="12" font-weight="700" fill="{c1}">{v}%</text>')
w("skill-bars.svg", svg(700, 300, body, defs))

# ---------------------------------------------------------------- 8. neural
random.seed(5)
layers = [4, 6, 6, 3]; xs = [90, 260, 440, 610]
pos = []
for L, x in zip(layers, xs):
    gap = 200 / (L - 1) if L > 1 else 0
    pos.append([(x, 40 + gap * j) for j in range(L)])
lcols = [CY, VI, VI, PK]
body = '<rect width="700" height="290" rx="20" fill="#0b1020"/>'
for a in range(3):
    for p in pos[a]:
        for q in pos[a + 1]:
            d = random.uniform(1.2, 3.2)
            body += (f'<line x1="{p[0]}" y1="{p[1]:.0f}" x2="{q[0]}" y2="{q[1]:.0f}" stroke="{lcols[a]}" stroke-opacity=".35" stroke-dasharray="4 10">'
                     f'<animate attributeName="stroke-dashoffset" from="28" to="0" dur="{d:.1f}s" repeatCount="indefinite"/></line>')
for li, layer in enumerate(pos):
    for p in layer:
        d = random.uniform(1.5, 3.5)
        body += (f'<circle cx="{p[0]}" cy="{p[1]:.0f}" r="7" fill="{lcols[li]}"><animate attributeName="opacity" values=".4;1;.4" dur="{d:.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="r" values="6;9;6" dur="{d:.1f}s" repeatCount="indefinite"/></circle>')
for x, t in zip([90, 350, 610], ["input", "hidden layers", "output"]):
    body += f'<text x="{x}" y="274" text-anchor="middle" font-size="12" fill="#8b9cc7" letter-spacing="2">{t}</text>'
w("neural-net.svg", svg(700, 290, body))

# ---------------------------------------------------------------- 9. code rain
random.seed(3)
chars = "01{}</>;=+*#()[]"
H = 220
cols = ""
for i in range(36):
    x = 10 + i * 19.5; n = random.randint(7, 12); d = random.uniform(4, 9)
    ts = ""
    for j in range(n):
        o = .12 + .8 * (j / n)
        fill = "#ffffff" if j == n - 1 else CY
        ts += f'<tspan x="{x}" dy="16" fill="{fill}" fill-opacity="{o:.2f}">{html.escape(random.choice(chars))}</tspan>'
    cols += (f'<g><animateTransform attributeName="transform" type="translate" from="0 {-n*16}" to="0 {H}" dur="{d:.1f}s" '
             f'begin="-{random.uniform(0, d):.1f}s" repeatCount="indefinite"/><text x="{x}" y="0" font-size="14">{ts}</text></g>')
defs = '<clipPath id="clip"><rect width="700" height="220" rx="20"/></clipPath>'
body = f'''<g clip-path="url(#clip)"><rect width="700" height="220" fill="#070b14"/>{cols}
<rect x="130" y="82" width="440" height="56" rx="14" fill="#070b14" fill-opacity=".85" stroke="{VI}"/>
<text x="350" y="118" text-anchor="middle" font-size="21" font-weight="700" fill="#fff">while (learning) {{ build(); }}</text></g>'''
w("code-rain.svg", svg(700, 220, body, defs))

# ---------------------------------------------------------------- 10. radar
cx, cy, R = 310, 220, 190
defs = f'''<linearGradient id="sw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CY}" stop-opacity="0"/><stop offset="1" stop-color="{CY}" stop-opacity=".55"/></linearGradient>'''
body = '<rect width="620" height="440" rx="22" fill="#0b1020"/>'
for k in (.25, .5, .75, 1):
    body += f'<circle cx="{cx}" cy="{cy}" r="{R*k}" fill="none" stroke="#243056"/>'
body += (f'<line x1="{cx-R}" y1="{cy}" x2="{cx+R}" y2="{cy}" stroke="#243056"/><line x1="{cx}" y1="{cy-R}" x2="{cx}" y2="{cy+R}" stroke="#243056"/>')
a40 = math.radians(40)
body += (f'<g transform="translate({cx} {cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/>'
         f'<path d="M0 0 L{R} 0 A{R} {R} 0 0 0 {R*math.cos(a40):.1f} {-R*math.sin(a40):.1f} Z" fill="url(#sw)"/>'
         f'<line x1="0" y1="0" x2="{R}" y2="0" stroke="{CY}" stroke-width="2"/></g></g>')
pts = [("SYSTEMS", 20, .70, CY), ("MACHINE LEARNING", 80, .85, VI), ("AGENTS", 140, .60, PK),
       ("ROBOTICS", 200, .80, GR), ("SIMULATION", 260, .55, "#FDBA74"), ("SCI-COMPUTING", 320, .75, CY)]
for lb, ang, fr, c in pts:
    a = math.radians(ang); x = cx + R * fr * math.cos(a); y = cy + R * fr * math.sin(a)
    t = ang / 360 * 6
    anchor = "start" if math.cos(a) > .25 else ("end" if math.cos(a) < -.25 else "middle")
    tx = x + (12 if anchor == "start" else -12 if anchor == "end" else 0); ty = y + (4 if anchor != "middle" else (22 if math.sin(a) > 0 else -14))
    body += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{c}"/>'
             f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="none" stroke="{c}" stroke-width="2" opacity="0"><animate attributeName="r" values="5;20" dur="6s" begin="{t:.2f}s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="1;0;0" keyTimes="0;.25;1" dur="6s" begin="{t:.2f}s" repeatCount="indefinite"/></circle>'
             f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="12" font-weight="700" fill="{c}" opacity=".4">{lb}'
             f'<animate attributeName="opacity" values=".4;1;.4;.4" keyTimes="0;.03;.4;1" dur="6s" begin="{t:.2f}s" repeatCount="indefinite"/></text>')
body += f'<circle cx="{cx}" cy="{cy}" r="4" fill="#fff"/>'
w("radar.svg", svg(620, 440, body, defs))

# ---------------------------------------------------------------- 11. quote + running pets
defs = '<filter id="glow"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
body = ""
for i, (t, c) in enumerate([("Build to understand.", CY), ("Experiment to discover.", VI), ("Engineer to solve.", PK)]):
    y = 38 + i * 36; b = i * 0.7
    body += (f'<text x="450" y="{y}" text-anchor="middle" font-size="27" font-weight="800" fill="{c}" filter="url(#glow)" opacity="0">{t}'
             f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="9s" begin="{b}s" repeatCount="indefinite"/>'
             f'<animateTransform attributeName="transform" type="translate" values="0 14;0 0;0 0;0 -10" keyTimes="0;.15;.85;1" dur="9s" begin="{b}s" repeatCount="indefinite"/></text>')

# Shared running track for the three pixel pets.
body += '<path d="M0 201 H900" stroke="#64748b" stroke-width="1" opacity=".35"/>'
body += ('''<g transform="translate(0 110)">
  <!-- Running cat -->
  <g>
    <animateTransform attributeName="transform" type="translate" from="-100 0" to="1000 0" dur="9s" repeatCount="indefinite"/>
    <g fill="#94a3b8">
      <rect x="20" y="55" width="34" height="23" rx="8"/>
      <rect x="42" y="44" width="23" height="23" rx="7"/>
      <path d="M45 47 L46 35 L54 44 Z"/><path d="M57 44 L65 34 L66 49 Z"/>
      <rect x="15" y="51" width="8" height="5" rx="3"/>
      <path d="M20 58 Q0 43 8 36" fill="none" stroke="#94a3b8" stroke-width="5" stroke-linecap="round"/>
    </g>
    <g fill="#64748b">
      <rect x="27" y="74" width="6" height="13"><animate attributeName="y" values="74;81;74" dur=".3s" repeatCount="indefinite"/></rect>
      <rect x="45" y="74" width="6" height="13"><animate attributeName="y" values="81;74;81" dur=".3s" repeatCount="indefinite"/></rect>
    </g>
  </g>
  <!-- Running dog -->
  <g>
    <animateTransform attributeName="transform" type="translate" from="-250 0" to="1000 0" dur="8s" repeatCount="indefinite"/>
    <g fill="#c08457">
      <rect x="20" y="55" width="38" height="23" rx="7"/>
      <rect x="49" y="46" width="23" height="22" rx="7"/>
      <path d="M50 49 Q35 35 42 55"/><rect x="67" y="55" width="9" height="6" rx="3"/>
      <path d="M20 58 Q5 44 10 39" fill="none" stroke="#c08457" stroke-width="5" stroke-linecap="round"/>
    </g>
    <g fill="#a16207">
      <rect x="28" y="74" width="6" height="13"><animate attributeName="y" values="74;81;74" dur=".25s" repeatCount="indefinite"/></rect>
      <rect x="49" y="74" width="6" height="13"><animate attributeName="y" values="81;74;81" dur=".25s" repeatCount="indefinite"/></rect>
    </g>
  </g>
  <!-- Running rabbit -->
  <g>
    <animateTransform attributeName="transform" type="translate" from="-400 0" to="1000 0" dur="10s" repeatCount="indefinite"/>
    <g fill="#cbd5e1">
      <rect x="20" y="55" width="34" height="24" rx="9"/>
      <rect x="47" y="45" width="22" height="22" rx="8"/>
      <rect x="49" y="23" width="7" height="25" rx="4" transform="rotate(-12 52 35)"/>
      <rect x="60" y="24" width="7" height="24" rx="4" transform="rotate(12 63 36)"/>
      <circle cx="20" cy="63" r="6"/>
    </g>
    <g fill="#94a3b8">
      <rect x="27" y="74" width="6" height="13"><animate attributeName="y" values="74;81;74" dur=".28s" repeatCount="indefinite"/></rect>
      <rect x="47" y="74" width="6" height="13"><animate attributeName="y" values="81;74;81" dur=".28s" repeatCount="indefinite"/></rect>
    </g>
  </g>
</g>''')
w("quote.svg", svg(900, 220, body, defs))

# ---------------------------------------------------------------- 12. footer waves
body = (wave(70, 70, 450, 900, 160, CY, .25, 10) + wave(90, 62, 450, 900, 160, VI, .32, 7, True) +
        wave(112, 52, 450, 900, 160, PK, .40, 12))
w("footer-waves.svg", svg(900, 160, f'<clipPath id="c"><rect width="900" height="160"/></clipPath><g clip-path="url(#c)">{body}</g>'))

# ---------------------------------------------------------------- 13. heartbeat
beat = "h40 l6 -6 l6 6 h18 l5 8 l9 -46 l11 58 l5 -20 h14 l8 -12 l8 12 h40 "
d = "M25 40 " + beat * 5 + "h25"
defs = f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GR}"/><stop offset="1" stop-color="{CY}"/></linearGradient><filter id="glow"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
body = (f'<path d="{d}" pathLength="1000" fill="none" stroke="#243056" stroke-width="2"/>'
        f'<path d="{d}" pathLength="1000" fill="none" stroke="url(#g)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" '
        f'stroke-dasharray="180 820" filter="url(#glow)"><animate attributeName="stroke-dashoffset" from="0" to="-1000" dur="3.5s" repeatCount="indefinite"/></path>')
w("heartbeat.svg", svg(900, 80, body, defs))

# ---------------------------------------------------------------- 14. buttons
def button(name, label, c1, c2):
    defs = (f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
            '<clipPath id="cl"><rect x="2" y="2" width="216" height="52" rx="26"/></clipPath>')
    body = (f'<rect x="2" y="2" width="216" height="52" rx="26" fill="#0d1117" stroke="url(#g)" stroke-width="2"><animate attributeName="stroke-opacity" values="1;.45;1" dur="3s" repeatCount="indefinite"/></rect>'
            '<g clip-path="url(#cl)"><rect x="-60" y="0" width="36" height="56" fill="#fff" opacity=".12" transform="skewX(-20)"><animate attributeName="x" values="-60;270" dur="3.2s" repeatCount="indefinite"/></rect></g>'
            f'<circle cx="38" cy="28" r="5" fill="{c1}"><animate attributeName="r" values="4;7;4" dur="2s" repeatCount="indefinite"/></circle>'
            f'<text x="60" y="34" font-size="17" font-weight="700" fill="url(#g)">{label}</text>')
    w(name, svg(220, 56, body, defs))

button("btn-github.svg", "GitHub", CY, VI)
button("btn-linkedin.svg", "LinkedIn", VI, PK)
button("btn-email.svg", "Email me", PK, "#FDBA74")

# ---------------------------------------------------------------- 15. section titles
def title(name, text, c1, c2):
    defs = (f'<linearGradient id="t" x1="0" y1="0" x2="1" y2="0" spreadMethod="reflect"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>'
            '<animateTransform attributeName="gradientTransform" type="translate" from="-1 0" to="1 0" dur="5s" repeatCount="indefinite"/></linearGradient>')
    body = (f'<text x="450" y="38" text-anchor="middle" font-size="28" font-weight="800" letter-spacing="6" fill="url(#t)">‹ {text} ›</text>'
            f'<rect x="450" y="52" width="0" height="3" rx="1.5" fill="url(#t)"><animate attributeName="x" values="450;330;330;450" keyTimes="0;.3;.8;1" dur="5s" repeatCount="indefinite"/>'
            '<animate attributeName="width" values="0;240;240;0" keyTimes="0;.3;.8;1" dur="5s" repeatCount="indefinite"/></rect>')
    w(name, svg(900, 64, body, defs))

title("title-about.svg", "ABOUT ME", CY, VI)
title("title-radar.svg", "FOCUS RADAR", VI, PK)
title("title-orbit.svg", "TECH ORBIT", GR, CY)
title("title-progress.svg", "SKILL PROGRESS", PK, "#FDBA74")
title("title-neural.svg", "NEURAL LAB", CY, PK)
title("title-github.svg", "GITHUB STATS", VI, CY)
title("title-connect.svg", "CONNECT", "#FDBA74", PK)

print(sorted(os.listdir(A)))
