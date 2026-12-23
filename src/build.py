#!/usr/bin/env python3
"""Draws the profile artwork. Edit PROJECTS or RINGS, then run: python3 src/build.py"""
import base64, math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "assets"
RED, YELLOW, SKY, BLUE, PINK, PLUM, NIGHT, CREAM = (
    "#F4532F", "#FFC02E", "#A8DDEA", "#1557C0", "#FF9DB5", "#45195C", "#0D1230", "#FFF3DB")

# ---------------------------------------------------------------- cover
# Every letter fills a 230 x 460 panel and is made of blocks and arcs, stroke 62.
O = "M0 115A115 115 0 0 1 230 115V345A115 115 0 0 1 0 345ZM62 115V345A53 53 0 0 0 168 345V115A53 53 0 0 0 62 115Z"
LETTERS = [  # sky, letter, sun, shape
    (RED, CREAM, YELLOW, O),
    (YELLOW, PLUM, CREAM, "M0 0H62V345A53 53 0 0 0 168 345V0H230V345A115 115 0 0 1 0 345Z"),
    (SKY, BLUE, YELLOW, "M0 0H115A115 115 0 0 1 115 230A115 115 0 0 1 230 345V460H168V345A53 53 0 0 0 62 345V460H0ZM62 62V168H115A53 53 0 0 0 115 62Z"),
    (RED, CREAM, YELLOW, "M0 460V115A115 115 0 0 1 230 115V460H168V322H62V460ZM62 260H168V115A53 53 0 0 0 62 115Z"),
    (PINK, BLUE, RED, "M0 0H62L168 262V0H230V460H168L62 198V460H0Z"),
    (PLUM, YELLOW, CREAM, O),
    (NIGHT, SKY, CREAM, "M230 0H115A115 115 0 0 0 0 115V146A115 115 0 0 0 115 261A53 53 0 0 1 168 314V345A53 53 0 0 1 115 398H0V460H115A115 115 0 0 0 230 345V314A115 115 0 0 0 115 199A53 53 0 0 1 62 146V115A53 53 0 0 1 115 62H230Z"),
]

def cover():
    W, H, r = 1610, 460, 42
    # The sun hops from one letter's opening to the next and becomes a moon in the last two.
    stops = [(115,345),(115,115),(345,225),(570,115),(805,135),(1055,62),(1265,115),(1265,345),(1452,330)]
    step = 94/len(stops); keys = []
    for k,(x,y) in enumerate(stops):
        t = f"{{transform:translate({x}px,{y}px)}}"
        keys.append(f"{k*step:.2f}%,{(k+.6)*step:.2f}%{t}")
    css = (".s{transform:translate(115px,345px);animation:day 27s ease-in-out infinite}"
           "@keyframes day{" + "".join(keys) + "95%{transform:translate(1452px,560px)}95.01%{transform:translate(115px,560px)}100%{transform:translate(115px,345px)}}"
           "@media (prefers-reduced-motion:reduce){.s{animation:none}}")
    b = []
    for i,(sky,ink,sun,d) in enumerate(LETTERS):
        x = i*230
        moon = f'<circle cx="19" cy="-12" r="{r-6}" fill="{sky}"/>' if i > 4 else ''
        b.append(f'<path d="M{x} 0H{W}V{H}H{x}z" fill="{sky}"/><clipPath id="c{i}"><path d="M{x+1} 0h228v{H}h-228z"/></clipPath>'
                 f'<g clip-path="url(#c{i})"><g class="s"><circle r="{r}" fill="{sun}"/>{moon}</g></g>'
                 f'<path transform="translate({x} 0)" d="{d}" fill="{ink}" fill-rule="evenodd"/>')
    return page(W, H, "OURANOS", "".join(b), css, font=False)

# ---------------------------------------------------------------- projects
# name, line, stars, lines between them, panel colour, drawing colour, text colour
PROJECTS = [
    ("Amadeus", "AI agents that work together",
     [(0,118),(-62,92),(-84,30),(-58,-38),(-66,-86),(-96,-128),(62,92),(84,30),(58,-38),(66,-86),(96,-128),(-24,-86),(24,-86)],
     [(0,1),(1,2),(2,3),(3,4),(4,5),(0,6),(6,7),(7,8),(8,9),(9,10),(4,9),(11,0),(12,0)], BLUE, CREAM, CREAM),
    ("En Müsait", "Appointments for services", [(-46,-62),(46,-62),(0,0),(-46,62),(46,62)],
     [(0,1),(0,2),(1,2),(2,3),(2,4),(3,4)], YELLOW, RED, NIGHT),
    ("Career-Match", "Skills matched to jobs",
     [(-74,0),(-25,-48),(24,0),(-25,48),(-24,0),(25,-48),(74,0),(25,48)],
     [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4)], SKY, BLUE, NIGHT),
    ("UGC Video Factory", "A prompt becomes a video",
     [(-78,-54),(78,-54),(78,54),(-78,54),(-18,-26),(30,0),(-18,26)],
     [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,4)], PINK, PLUM, NIGHT),
    ("AI Dressly", "Virtual try-on", [(-22,-52),(0,-72),(20,-52),(0,-28),(-88,38),(88,38)],
     [(0,1),(1,2),(2,3),(3,4),(3,5),(4,5)], PLUM, PINK, CREAM),
    ("Gymble", "Fitness, on mobile", [(-46,-50),(-46,50),(-80,-28),(-80,28),(46,-50),(46,50),(80,-28),(80,28),(-46,0),(46,0)],
     [(0,1),(2,3),(4,5),(6,7),(8,9),(0,2),(1,3),(4,6),(5,7)], RED, YELLOW, NIGHT),
]

def projects(mobile):
    if mobile:
        W, H = 600, 1270
        cells = [(0,0,600,490),(0,490,300,260),(300,490,300,260),(0,750,300,260),(300,750,300,260),(0,1010,600,260)]
    else:
        W, H = 1200, 720
        cells = [(0,0,396,720),(396,0,262,360),(658,0,262,360),(920,0,280,360),(396,360,402,360),(798,360,402,360)]
    css = (".p{stroke-dasharray:14 400;stroke-dashoffset:15;animation:p 9s linear infinite}"
           "@keyframes p{0%{stroke-dashoffset:15}8%,100%{stroke-dashoffset:-101}}"
           "@media (prefers-reduced-motion:reduce){.p{display:none}}")
    b = []
    for i,((x,y,w,h),(name,line,st,ed,bg,ink,txt)) in enumerate(zip(cells,PROJECTS)):
        big = i == 0
        s = (1.2 if mobile else 1.55) if big else (.92 if mobile else 1.12)
        ns, ls = (54, 25) if big else ((26, 18.5) if mobile else (26.5, 19))
        m = 24 if mobile else 24
        cx, cy = x+w/2, y+(h-ns-ls-m*1.2)/2+(8 if big else 4)
        sw = 13 if big else 9
        P = [(cx+a*s, cy+c*s) for a,c in st]
        seg = lambda a,c: "M%.1f %.1fL%.1f %.1f" % (*P[a],*P[c])
        b.append(f'<path d="M{x} {y}h{w}v{h}h-{w}z" fill="{bg}"/>'
                 f'<path d="{"".join(seg(*e) for e in ed)}" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round" fill="none"/>'
                 + "".join(f'<circle cx="{a:.1f}" cy="{c:.1f}" r="{sw*1.15:.1f}" fill="{ink}"/>' for a,c in P)
                 + "".join(f'<path class="p" pathLength="100" style="animation-delay:{(n*.7+i*1.3)%9-9:.1f}s" d="{seg(*e)}" stroke="{bg}" stroke-width="{sw*.5:.1f}"/>' for n,e in enumerate(ed))
                 + f'<text x="{x+m}" y="{y+h-m-ls*1.3:.0f}" font-size="{ns}" class="b" letter-spacing="-.02em" fill="{txt}">{name}</text>'
                 f'<text x="{x+m}" y="{y+h-m}" font-size="{ls}" fill="{txt}">{line}</text>')
    return page(W, H, "Projects: " + ", ".join(p[0] for p in PROJECTS), "".join(b), css)

# ---------------------------------------------------------------- tools, outermost ring first
RINGS = [
    ("Interface", BLUE, CREAM, ["Flutter", "Dart", "React", "Next.js", "TypeScript", "Tailwind CSS"]),
    ("Backend", SKY, NIGHT, ["NestJS", "Node.js", "Go", "PostgreSQL", "Redis"]),
    ("AI systems", PINK, NIGHT, ["Agent orchestration", "MCP", "Memory systems"]),
    ("Infrastructure", RED, NIGHT, ["Docker", "Linux", "CI/CD", "Self-hosting"]),
]

def tools(mobile):
    W, H = (600, 366) if mobile else (1200, 680)
    cx, cy = W/2, (308 if mobile else 612)
    R, gap = (286, 50) if mobile else (580, 101)
    sizes = (20, 19, 17.5, 15) if mobile else (33, 32, 30, 26)
    arc = lambda r: f"M{cx-r:.1f} {cy}A{r:.1f} {r:.1f} 0 0 1 {cx+r:.1f} {cy}"
    core = R-4*gap
    css = (f".o{{transform-origin:{cx}px {cy}px;animation:o 40s linear infinite}}@keyframes o{{from{{transform:rotate(-8deg)}}to{{transform:rotate(188deg)}}}}"
           "@media (prefers-reduced-motion:reduce){.o{animation:none}}")
    b = [f'<path d="M0 0h{W}v{H}h-{W}z" fill="{NIGHT}"/><clipPath id="h"><path d="M0 0h{W}v{cy}h-{W}z"/></clipPath>']
    for i,((label,bg,txt,words),fs) in enumerate(zip(RINGS,sizes)):
        e = R-i*gap; r = e-gap/2-fs*.34
        b.append(f'<path d="{arc(e)}Z" fill="{bg}"/><path id="r{i}" d="{arc(r)}" fill="none"/>')
        est = [len(x)*fs*.53 for x in words]; total = math.pi*r
        space = (total-sum(est))/len(words); pos = space/2
        for k,(wd,l) in enumerate(zip(words,est)):
            b.append(f'<text font-size="{fs}" class="b" fill="{txt}" text-anchor="middle"><textPath href="#r{i}" startOffset="{(pos+l/2)/total*100:.2f}%">{wd}</textPath></text>')
            pos += l+space
        lx = cx-e+gap/2
        ly = cy+((22 + 20*(i%2)) if mobile else 38)
        b.append(f'<text x="{max(lx,48):.0f}" y="{ly}" font-size="{15.5 if mobile else 17}" text-anchor="middle" fill="{CREAM}">{label}</text>')
    b.append(f'<path d="{arc(core)}Z" fill="{YELLOW}"/>')
    for i in range(1,4):  # a small body riding each ring's edge
        d = 34+i*9
        b.append(f'<g clip-path="url(#h)"><g class="o" style="animation-duration:{d}s;animation-delay:-{d*(.12+.21*i):.1f}s">'
                 f'<circle cx="{cx-R+i*gap}" cy="{cy}" r="{6 if mobile else 11}" fill="{YELLOW}"/></g></g>')
    return page(W, H, "Tools. " + " ".join(f"{l}: {', '.join(w)}." for l,_,_,w in RINGS), "".join(b), css)

def page(w, h, title, body, css, font=True):
    if font:
        f = base64.b64encode((ROOT / "jost.woff2").read_bytes()).decode()
        css = f"@font-face{{font-family:J;font-weight:400 700;src:url(data:font/woff2;base64,{f})}}text{{font-family:J,Futura,Arial,sans-serif;font-weight:500}}.b{{font-weight:700}}" + css
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{title}</title><style>{css}</style>{body}</svg>'

for name, art in (("ouranos", cover()), ("projects", projects(False)), ("projects-mobile", projects(True)),
                  ("tools", tools(False)), ("tools-mobile", tools(True))):
    f = OUT / f"{name}.svg"; f.write_text(art, encoding="utf-8"); print(f.name, f.stat().st_size)
