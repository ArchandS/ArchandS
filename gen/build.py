#!/usr/bin/env python3
"""Generates the SVG cards for the ArchandS profile README (quantum / terminal theme).
Run from repo root:  python3 gen/build.py
Optional: put a square photo at assets/avatar.png to embed it in the atom's nucleus.
"""
import base64, json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
ICONS = json.load(open(os.path.join(ROOT, "gen", "icons.json")))

BG, PANEL, LINE = "#0a0e1a", "#101728", "#1e2a47"
CY, VI, GR = "#22d3ee", "#a78bfa", "#34d399"
TXT, DIM = "#e6edf7", "#8a98b5"
MONO = "'JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"
SANS = "'Inter','Segoe UI',Roboto,Arial,sans-serif"

esc = lambda s: html.escape(s, quote=True)
GRAD = (f'<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{CY}"/><stop offset="1" stop-color="{VI}"/></linearGradient>')

def write(name, body, w, h, defs=""):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{SANS}">'
        f'<defs>{GRAD}{defs}</defs>{body}</svg>')

def icon(slug, x, y, size=22, fill=CY):
    p = ICONS.get(slug)
    if not p:
        return (f'<rect x="{x+size*.15}" y="{y+size*.15}" width="{size*.7}" height="{size*.7}" rx="3" fill="none" stroke="{fill}" stroke-width="1.6"/>')
    return f'<path transform="translate({x},{y}) scale({size/24})" d="{p}" fill="{fill}"/>'

def window(w, h, title):
    return (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
            f'<path d="M1 36 V13 a12 12 0 0 1 12-12 H{w-13} a12 12 0 0 1 12 12 V36 Z" fill="#0d1424"/>'
            f'<line x1="1" x2="{w-1}" y1="36" y2="36" stroke="{LINE}"/>'
            f'<circle cx="22" cy="18" r="5" fill="{CY}" opacity=".9"/><circle cx="40" cy="18" r="5" fill="{VI}" opacity=".9"/><circle cx="58" cy="18" r="5" fill="{GR}" opacity=".9"/>'
            f'<text x="82" y="23" font-family="{MONO}" font-size="12.5" fill="{DIM}">{esc(title)}</text>')

# ---------------------------------------------------------------- header
def header():
    W, H = 840, 290
    defs = (f'<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{LINE}" stroke-width=".6" opacity=".55"/></pattern>'
            f'<radialGradient id="glow"><stop offset="0" stop-color="{CY}" stop-opacity=".35"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="card"><rect width="{W}" height="{H}" rx="16"/></clipPath><clipPath id="nuc"><circle r="26"/></clipPath>')
    cx, cy = 665, 145
    orbit = "M -105,0 a105,36 0 1,0 210,0 a105,36 0 1,0 -210,0"
    atom = f'<g transform="translate({cx},{cy})"><circle r="150" fill="url(#glow)"/>'
    for i, ang in enumerate((0, 60, 120)):
        col = (CY, VI, GR)[i]
        atom += (f'<g transform="rotate({ang})"><path d="{orbit}" fill="none" stroke="{col}" stroke-opacity=".55" stroke-width="1.4"/>'
                 f'<circle r="5.5" fill="{col}"><animateMotion dur="{5+i*1.5}s" repeatCount="indefinite" path="{orbit}"/></circle></g>')
    av = os.path.join(OUT, "avatar.png")
    if os.path.exists(av):
        b = base64.b64encode(open(av, "rb").read()).decode()
        atom += (f'<circle r="29" fill="url(#g)"/><image href="data:image/png;base64,{b}" x="-26" y="-26" width="52" height="52" clip-path="url(#nuc)" preserveAspectRatio="xMidYMid slice"/>')
    else:
        atom += f'<circle r="11" fill="url(#g)"><animate attributeName="r" values="10;14;10" dur="3s" repeatCount="indefinite"/></circle>'
    atom += '</g>'

    lines = ["AI + Quantum Technologies", "forecasting / nowcasting / CV", "building things that predict"]
    FS = 17; CW = FS * 0.6; DUR = 12; typing = ""
    for i, t in enumerate(lines):
        wpx = len(t) * CW; a, b = i / 3, (i + 1) / 3
        kt = f"0;{a:.4f};{a+0.1:.4f};{b-0.04:.4f};{b:.4f};1"
        typing += (
            f'<clipPath id="t{i}"><rect x="58" y="176" height="28" width="0"><animate attributeName="width" values="0;0;{wpx:.0f};{wpx:.0f};0;0" keyTimes="{kt}" dur="{DUR}s" repeatCount="indefinite"/></rect></clipPath>'
            f'<text x="58" y="196" font-family="{MONO}" font-size="{FS}" fill="{TXT}" clip-path="url(#t{i})">{esc(t)}</text>'
            f'<g><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt}" dur="{DUR}s" repeatCount="indefinite"/>'
            f'<rect y="178" width="3" height="19" fill="{CY}" x="58"><animate attributeName="x" values="58;58;{58+wpx:.0f};{58+wpx:.0f};58;58" keyTimes="{kt}" dur="{DUR}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;.15;1" dur="1s" repeatCount="indefinite"/></rect></g>')
    tag = lambda x, s: (f'<rect x="{x}" y="232" width="{len(s)*7.6+22:.0f}" height="26" rx="4" fill="none" stroke="{VI}" stroke-opacity=".7"/>'
                        f'<text x="{x+11}" y="249" font-family="{MONO}" font-size="12.5" fill="{VI}">{esc(s)}</text>')
    t1, t2 = "Tirupur, IN", "B.Tech @ Amrita"
    x2 = 58 + len(t1) * 7.6 + 22 + 10
    body = (f'<rect width="{W}" height="{H}" rx="16" fill="{BG}"/><g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="url(#grid)"/>{atom}</g>'
            f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{LINE}"/>'
            f'<text x="58" y="62" font-family="{MONO}" font-size="14" fill="{GR}">archand@tirupur:~$ <tspan fill="{DIM}">whoami</tspan></text>'
            f'<text x="56" y="136" font-size="64" font-weight="800" letter-spacing="-1" fill="url(#g)">ARCHAND S</text>'
            f'<text x="58" y="162" font-family="{MONO}" font-size="13" fill="{DIM}">// github.com/ArchandS</text>'
            f'{typing}{tag(58,t1)}{tag(x2,t2)}')
    write("header.svg", body, W, H, defs)

# --------------------------------------------------------------- buttons
def button(name, label, slug=None, glyph=None, w=160):
    H = 46
    ic = icon(slug, 16, 12, 22, CY) if slug else f'<text x="16" y="31" font-family="{MONO}" font-size="19" font-weight="800" fill="{CY}">in</text>'
    write(name, (f'<rect x=".5" y=".5" width="{w-1}" height="{H-1}" rx="8" fill="{PANEL}" stroke="{CY}" stroke-opacity=".6"/>{ic}'
                 f'<text x="50" y="29" font-family="{MONO}" font-size="14.5" fill="{TXT}">&gt; {esc(label)}</text>'), w, H)

# ----------------------------------------------------------------- about
def about():
    W = 840
    K = lambda s: (VI, s); S = lambda s: (GR, s); P = lambda s: (DIM, s); Y = lambda s: (CY, s); T = lambda s: (TXT, s)
    code = [
        [K("const "), T("archand "), P("= {")],
        [P("  "), Y("studying"), P(": "), S('"B.Tech AI (Quantum Technologies) @ Amrita"'), P(",")],
        [P("  "), Y("base"), P(":     "), S('"Tirupur, Tamil Nadu"'), P(",")],
        [P("  "), Y("building"), P(": ["), S('"RampSense"'), P(", "), S('"Respiratory Sound Cls"'), P(", "), S('"Flood Nowcasting"'), P("],")],
        [P("  "), Y("into"), P(":     ["), S('"forecasting"'), P(", "), S('"nowcasting"'), P(", "), S('"YOLO"'), P(", "), S('"DSA"'), P("],")],
        [P("};")],
    ]
    h = 36 + 30 + len(code) * 28 + 18
    body = window(W, h, "about.js")
    for i, segs in enumerate(code):
        y = 36 + 38 + i * 28
        body += f'<text x="26" y="{y}" font-family="{MONO}" font-size="13" fill="{LINE}" text-anchor="middle">{i+1}</text>'
        spans = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for c, t in segs)
        body += f'<text x="48" y="{y}" font-family="{MONO}" font-size="15" xml:space="preserve">{spans}</text>'
    write("about.svg", body, W, h)

# ------------------------------------------------------------------ tech
def tech():
    W = 840
    groups = [("languages", [("Python", "python"), ("Java", "openjdk"), ("JavaScript", "javascript"), ("HTML5", "html5"), ("CSS", "css")]),
              ("frameworks", [("PyTorch", "pytorch"), ("TensorFlow", "tensorflow"), ("React", "react"), ("Node.js", "nodedotjs"), ("FastAPI", "fastapi")]),
              ("data_science", [("NumPy", "numpy"), ("pandas", "pandas"), ("Matplotlib", None), ("Jupyter", "jupyter"), ("Colab", "googlecolab")]),
              ("ai_ml", [("CNN", "-"), ("LSTM / BiLSTM", "-"), ("ResNet", "-"), ("Attention", "-"), ("YOLO", "-"),
                         ("Neural ODEs", "-"), ("Ensemble Learning", "-"), ("Time-Series", "-"), ("Signal Processing", "-"), ("PSO", "-")]),
              ("dev_tools", [("Git", "git"), ("GitHub", "github"), ("Docker", "docker"), ("Postman", "postman"), ("Linux", "linux")])]
    rows = lambda items: (len(items) + 4) // 5
    h = 36 + 14 + sum(30 + rows(i) * 70 + 10 for _, i in groups) + 4
    body = window(W, h, "stack.config")
    y = 36 + 18
    for g, items in groups:
        body += f'<text x="26" y="{y+12}" font-family="{MONO}" font-size="13" fill="{VI}">[{g}]</text>'
        for i, (lab, slug) in enumerate(items):
            x = 26 + (i % 5) * 156; ty = y + 24 + (i // 5) * 70
            body += f'<rect x="{x}" y="{ty}" width="144" height="58" rx="8" fill="#0d1424" stroke="{LINE}"/>'
            if slug == "-":
                body += f'<text x="{x+72}" y="{ty+35}" text-anchor="middle" font-size="14" font-weight="600" fill="{TXT}">{esc(lab)}</text>'
            else:
                body += f'{icon(slug, x+14, ty+16, 26)}<text x="{x+50}" y="{ty+35}" font-size="14" font-weight="600" fill="{TXT}">{esc(lab)}</text>'
        y += 30 + rows(items) * 70 + 10
    write("tech.svg", body, W, h)

# -------------------------------------------------------------- projects
# Repo links: fix the three marked TODO if you have dedicated repos for them.
PROFILE = "https://github.com/ArchandS?tab=repositories"
PROJECTS = [
    ("01", "RampSense: Ramp-Aware Forecasting", "Ramp-event forecasting for solar PV & wind power.",
     ["Adapted an IEEE Access ramp method to PV + wind data",
      "Leakage-free pipeline, MSE + (1-F1) loss, Adam + PSO",
      "Wind ramp F1 ~0% to 45.6%; PV AP 0.167 to 0.290"],
     ["Python", "PyTorch", "LSTM", "PSO"], "https://github.com/ArchandS/rampsense"),
    ("02", "Respiratory Sound Classification", "Dual-branch ensemble on ICBHI 2017 breathing cycles.",
     ["6,898 cycles, 4 classes, patient-grouped split",
      "1D CNN + BiLSTM waveform and ResNet18 log-mel branch",
      "Soft-voting fusion, class weights, attention heat-maps"],
     ["Python", "PyTorch", "CNN", "BiLSTM", "ResNet18"], "https://github.com/ArchandS/respiratory-sound-classification"),
    ("03", "SSFP: Failure Pruning for Neural ODEs", "Sloppiness-guided search-space failure pruning.",
     ["Classifier predicts pfail(x) from lr, tol, width, depth",
      "Prunes NaN, solver-error and NFE/time-overrun runs",
      "Sloppiness analysis guides search, with audits"],
     ["Python", "PyTorch", "Neural ODE"], PROFILE),  # TODO: SSFP repo link
    ("04", "Urban Flood Nowcasting", "Rainfall + drainage coupled flood early warning.",
     ["AI-powered urban flood prediction system",
      "Nowcasting for Chennai's Velachery area",
      "Rainfall and drainage models coupled together"],
     ["React", "GIS", "ML"], "https://github.com/ArchandS/JALRAKSHAK-AI-Powered-Urban-Flood-Prediction-Early-Warning-System"),
    ("05", "Classical vs ML-Based AM Demodulation", "Signal-processing benchmark of two approaches.",
     ["Traditional amplitude demodulation vs ML methods",
      "Compared performance and signal accuracy",
      "Analysed computational trade-offs"],
     ["Python", "Machine Learning", "Signal Processing"], PROFILE),  # TODO: AM demodulation repo link
    ("06", "Bird Detection using YOLOv11", "Real-time bird detection in images.",
     ["Object detection model that identifies birds in images",
      "Built with YOLOv11 and deep learning techniques",
      "Improved accuracy in real-time detection scenarios"],
     ["Python", "YOLOv11", "Deep Learning", "Computer Vision"], PROFILE),  # TODO: Bird Detection repo link
]

def strip(name, title, right):
    W, H = 840, 44
    body = (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
            f'<circle cx="22" cy="22" r="5" fill="{CY}" opacity=".9"/><circle cx="40" cy="22" r="5" fill="{VI}" opacity=".9"/><circle cx="58" cy="22" r="5" fill="{GR}" opacity=".9"/>'
            f'<text x="82" y="27" font-family="{MONO}" font-size="13" fill="{DIM}">{esc(title)}</text>'
            f'<text x="{W-20}" y="27" text-anchor="end" font-family="{MONO}" font-size="12" fill="{GR}">{esc(right)}</text>'
            f'<rect x="1" y="{H-3}" width="{W-2}" height="2" rx="1" fill="url(#g)" opacity=".7"/>')
    write(name, body, W, H)

def projects():
    strip("projects.svg", "featured_projects/", "6 projects")
    W, H = 410, 238
    for n, name, sub, bullets, tags, _url in PROJECTS:
        b = (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
             f'<rect x="1" y="20" width="4" height="{H-40}" rx="2" fill="url(#g)"/>'
             f'<text x="{W-20}" y="44" text-anchor="end" font-family="{MONO}" font-size="26" font-weight="800" fill="{LINE}">{n}</text>'
             f'<text x="24" y="36" font-size="16" font-weight="700" fill="{CY}">{esc(name)}</text>'
             f'<text x="24" y="58" font-size="12.5" fill="{DIM}">{esc(sub)}</text>')
        for i, t in enumerate(bullets):
            y = 88 + i * 22
            b += (f'<circle cx="30" cy="{y-4}" r="2.5" fill="{VI}"/>'
                  f'<text x="42" y="{y}" font-size="12" fill="#b6c2da">{esc(t)}</text>')
        b += (f'<circle cx="30" cy="156" r="4" fill="{GR}"/>'
              f'<text x="42" y="160" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{GR}">{esc(" · ".join(tags))}</text>'
              f'<rect x="24" y="180" width="{W-48}" height="40" rx="8" fill="#151d33" stroke="{LINE}"/>'
              + icon("github", W/2-56, 190, 20, CY) +
              f'<text x="{W/2-28}" y="205" font-size="13.5" font-weight="700" fill="{CY}">Repo View</text>')
        write(f"card-{n}.svg", b, W, H)

def analytics():
    strip("analytics.svg", "github_analytics/", "auto-updated daily")

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    header(); about(); tech(); projects(); analytics()
    button("btn-github.svg", "github", "github"); button("btn-linkedin.svg", "linkedin"); button("btn-gmail.svg", "email", "gmail"); button("btn-leetcode.svg", "leetcode", "leetcode")
    print("ok")
