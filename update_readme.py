"""Generate the dark and light profile cards used by README.md."""
import os
from xml.sax.saxutils import escape

# ============ EDIT THESE ============
USER     = os.getenv("GH_USER", "AshwinKirbaa")
NAME     = "ashwin"
INFO = [
    ("OS",                    "Windows 11, Ubuntu Server, Android"),
    ("Education",             "B.E. CSE (2025–2029)"),
    ("College",               "Sri Shakthi Institute of Engineering"),
    ("Role",                  "Computer Science Student & Developer"),
    ("IDE",                   "VS Code, IntelliJ IDEA"),
    None,
    ("Languages.Programming", "Python, Java, JavaScript"),
    ("Languages.Computer",    "HTML, CSS, SQL, JSON"),
    ("Languages.Real",        "English, Tamil"),
    None,
    ("Hobbies.Software",      "AI, Web Dev, Automation"),
    ("Hobbies.Infrastructure", "Linux, Docker, Self-hosting"),
]
CONTACT = [
    ("Email",    "ashwinkirbaa17@gmail.com"),
    ("LinkedIn", "ashwin-kirbaa17"),
    ("GitHub",   USER),
]
# ====================================

THEMES = {
  "dark":  dict(bg="#0d1117", ascii="#c9d1d9", key="#ffa657", val="#79c0ff", head="#e6edf3", dots="#484f58"),
  "light": dict(bg="#ffffff", ascii="#24292f", key="#bc4c00", val="#0550ae", head="#1f2328", dots="#afb8c1"),
}
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"

def render(theme):
    c = THEMES[theme]
    art = open(f"ascii_{theme}.txt").read().split("\n")
    AFS, ALH = 8, 9                       # ascii font size / line height
    CW = AFS * 0.602                      # monospace cell width
    ART_W = int(max(len(l) for l in art) * CW) + 20
    X0 = ART_W + 20                       # info panel left
    PW = 470                              # info panel width
    W, FS, LH = X0 + PW + 20, 13, 21
    rows = [("head", f"{NAME}@{USER}")]
    rows += [("kv", *i) if i else ("gap",) for i in INFO]
    rows += [("gap",), ("head", "Contact")] + [("kv", *i) for i in CONTACT]
    H = max(len(art) * ALH + 30, len(rows) * LH + 50)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="100%" height="100%" rx="10" fill="{c["bg"]}"/>',
         f'<g font-family="{MONO}" font-size="{AFS}" fill="{c["ascii"]}" xml:space="preserve">']
    for i, l in enumerate(art):
        body = l.strip(" ")
        if body:
            lead = len(l) - len(l.lstrip(" "))     # position by offset: SVG collapses leading spaces
            o.append(f'<text x="{14 + lead*CW:.1f}" y="{22 + i*ALH}" style="white-space:pre" textLength="{len(body)*CW:.1f}" lengthAdjust="spacing">{escape(body)}</text>')
    o.append('</g>')
    o.append(f'<g font-family="{MONO}" font-size="{FS}">')
    y = 34
    for r in rows:
        if r[0] == "head":
            o.append(f'<text x="{X0}" y="{y}" fill="{c["head"]}" font-weight="bold">{escape(r[1])}</text>')
            o.append(f'<line x1="{X0 + len(r[1])*FS*0.602 + 10:.0f}" x2="{X0+PW}" y1="{y-4}" y2="{y-4}" stroke="{c["dots"]}"/>')
        elif r[0] == "kv":
            k, v = r[1], r[2]
            o.append(f'<text x="{X0}" y="{y}" fill="{c["key"]}">{escape(k)}:</text>')
            kx = X0 + (len(k) + 2) * FS * 0.602
            vx = X0 + PW - len(v) * FS * 0.602 - 6
            o.append(f'<line x1="{kx:.0f}" x2="{vx:.0f}" y1="{y-2}" y2="{y-2}" stroke="{c["dots"]}" stroke-dasharray="1 4" stroke-linecap="round"/>')
            o.append(f'<text x="{X0+PW}" y="{y}" fill="{c["val"]}" text-anchor="end">{escape(v)}</text>')
        y += LH if r[0] != "gap" else LH // 2
    o.append('</g></svg>')
    open(f"{theme}_mode.svg", "w").write("\n".join(o))

if __name__ == "__main__":
    for t in THEMES: render(t)
    print("SVGs updated")
