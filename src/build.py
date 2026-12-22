#!/usr/bin/env python3
"""Draws the profile artwork. Edit PROJECTS or RINGS, then run: python3 src/build.py"""
import base64, math, random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "assets"
NIGHT, IVORY, GOLD, MIST = "#070C1B", "#F5EFE6", "#D6A66A", "#B4BED2"

# name, line under the name, stars (x, y, size), lines between stars, fine lines
PROJECTS = [
    ("Amadeus", "AI agents that work together",
     [(0,118,5),(-48,100,3),(-80,34,4),(-58,-34,3),(-66,-80,4),(-96,-124,6),
      (48,100,3),(80,34,4),(58,-34,3),(66,-80,4),(96,-124,6),(-24,-80,2),(0,-80,2.5),(24,-80,2)],
     [(0,1),(1,2),(2,3),(3,4),(4,5),(0,6),(6,7),(7,8),(8,9),(9,10),(4,11),(11,12),(12,13),(13,9)],
     [(11,0),(12,0),(13,0)]),
    ("En Müsait", "Appointments for services",
     [(-46,-62,5),(46,-62,3.5),(0,0,4),(-46,62,3.5),(46,62,5),(0,34,2)],
     [(0,1),(0,2),(1,2),(2,3),(2,4),(3,4)], [(2,5)]),
    ("Career-Match", "Skills matched to jobs",
     [(-70,0,5),(-24,-44,3),(24,0,4),(-24,44,3),(-24,0,4),(24,-44,3),(70,0,5),(24,44,3)],
     [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4)], []),
    ("UGC Video Factory", "A prompt becomes a video",
     [(-74,-50,4),(74,-50,3),(74,50,4),(-74,50,3),(-20,-27,3),(30,0,5),(-20,27,3)],
     [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,4)], []),
    ("AI Dressly", "Virtual try-on",
     [(-15,-54,3),(0,-70,4),(15,-54,3),(0,-32,4),(-80,34,5),(80,34,5)],
     [(0,1),(1,2),(2,3),(3,4),(3,5),(4,5)], []),
    ("Gymble", "Fitness, on mobile",
     [(-42,-46,4),(-42,46,3),(-72,-26,3),(-72,26,4),(42,-46,3),(42,46,4),(72,-26,4),(72,26,3),(-42,0,2.5),(42,0,2.5)],
     [(0,8),(8,1),(0,2),(2,3),(3,1),(4,9),(9,5),(4,6),(6,7),(7,5),(8,9)], []),
]
# outermost ring first
RINGS = [
    ("Interface", ["Flutter", "Dart", "React", "Next.js", "TypeScript", "Tailwind CSS"]),
    ("Backend", ["NestJS", "Node.js", "Go", "PostgreSQL", "Redis"]),
    ("AI systems", ["Agent orchestration", "MCP", "Memory systems"]),
    ("Infrastructure", ["Docker", "Linux", "CI/CD", "Self-hosting"]),
]

def b64(name): return base64.b64encode((ROOT / name).read_bytes()).decode()

STYLE = f"""<style>
@font-face{{font-family:Fell;src:url(data:font/woff2;base64,FELL)}}
@font-face{{font-family:Ale;src:url(data:font/woff2;base64,{b64('alegreya-sans.woff2')})}}
.f{{font-family:Fell,Georgia,serif}}.a{{font-family:Ale,'Gill Sans',Arial,sans-serif}}
.tw{{animation:tw 5s ease-in-out infinite}}
@keyframes tw{{50%{{opacity:.25}}}}
.run{{stroke-dasharray:22 200;stroke-dashoffset:23;animation:run 12s linear infinite}}
@keyframes run{{0%{{stroke-dashoffset:23}}9%,100%{{stroke-dashoffset:-101}}}}
.flare{{transform-box:fill-box;transform-origin:center;animation:flare 10s ease-out infinite}}
@keyframes flare{{0%,57%{{opacity:0;transform:scale(.3)}}63%{{opacity:1;transform:scale(1)}}85%,100%{{opacity:0;transform:scale(1.5)}}}}
.comet{{stroke-dasharray:9 200;stroke-dashoffset:9;animation:comet 10s cubic-bezier(.45,0,.7,1) infinite}}
@keyframes comet{{0%,8%{{stroke-dashoffset:9}}60%,100%{{stroke-dashoffset:-101}}}}
.hand{{animation:hand 48s ease-in-out infinite alternate}}
@keyframes hand{{from{{transform:rotate(-74deg)}}to{{transform:rotate(74deg)}}}}
@media (prefers-reduced-motion:reduce){{.tw,.hand{{animation:none}}.run,.comet,.flare{{display:none}}}}
</style>"""

def svg(w, h, title, body):
    style = STYLE.replace("FELL", b64("fell-italic.woff2" if 'data-face="italic"' in body else "fell.woff2"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
            f'<title>{title}</title>{style}{body}</svg>')

def spark(x, y, r, color=IVORY, extra=""):
    """Four-pointed star, as in the cover painting."""
    k = r * .16
    pts = [(0,-r),(k,-k),(r,0),(k,k),(0,r),(-k,k),(-r,0),(-k,-k)]
    return f'<path d="M{" L".join(f"{x+a:.1f} {y+b:.1f}" for a,b in pts)}Z" fill="{color}" {extra}/>'

def dust(w, h, n, seed):
    rnd = random.Random(seed); out = []
    for i in range(n):
        x, y, r = rnd.uniform(24,w-24), rnd.uniform(24,h-24), rnd.choice([.7,.7,.9,1.2,1.6])
        c = rnd.choice([IVORY, IVORY, MIST, GOLD])
        tw = f' class="tw" style="animation-delay:-{rnd.uniform(0,5):.1f}s"' if i % 5 == 0 else ''
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}" opacity="{rnd.uniform(.2,.7):.2f}"{tw}/>')
    return "".join(out)

def frame(w, h):
    """Graduated border of a printed star chart."""
    d = []
    for x in range(30, w-29, 10):
        l = 8 if (x-30) % 50 == 0 else 4
        d.append(f"M{x} 14v{l}M{x} {h-14}v-{l}")
    for y in range(30, h-29, 10):
        l = 8 if (y-30) % 50 == 0 else 4
        d.append(f"M14 {y}h{l}M{w-14} {y}h-{l}")
    return (f'<g fill="none" stroke="{GOLD}"><rect x="14" y="14" width="{w-28}" height="{h-28}" opacity=".7"/>'
            f'<rect x="25" y="25" width="{w-50}" height="{h-50}" opacity=".3"/><path d="{"".join(d)}" opacity=".5"/></g>')

def ground(w, h, gx, gy):
    return (f'<defs><radialGradient id="g" gradientUnits="userSpaceOnUse" cx="{gx}" cy="{gy}" r="{max(w,h)*.7:.0f}">'
            f'<stop offset="0" stop-color="#1B2450"/><stop offset=".45" stop-color="#0E1631"/><stop offset="1" stop-color="{NIGHT}"/>'
            f'</radialGradient></defs><rect width="{w}" height="{h}" fill="url(#g)"/>')

def hero(mobile):
    w, ox = (750, 815) if mobile else (1600, 0)
    arc = "M735 500C745 380 820 300 903 265C1000 218 1110 192 1221 191L1459 190"
    b = [f'<defs><linearGradient id="s" x2="{0 if mobile else 1}" y2="{1 if mobile else 0}"><stop stop-color="{NIGHT}" stop-opacity=".75"/>'
         f'<stop offset=".6" stop-color="{NIGHT}" stop-opacity="0"/></linearGradient></defs>',
         f'<g transform="translate(-{ox} 0)"><image href="data:image/jpeg;base64,{b64("sky.jpg")}" width="1600" height="500"/></g>',
         f'<rect width="{w}" height="500" fill="url(#s)"/><g transform="translate(-{ox} 0)">',
         f'<path class="comet" pathLength="100" d="{arc}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" opacity=".35"/>',
         f'<path class="comet" pathLength="100" d="{arc}" fill="none" stroke="#FFF3DC" stroke-width="2.6" stroke-linecap="round"/>',
         f'<g class="flare"><circle cx="1503" cy="190" r="62" fill="none" stroke="{GOLD}" stroke-width="2"/>{spark(1503,190,58,"#FFF6E6")}</g>']
    for i,(x,y,r) in enumerate([(146,21,15),(854,30,14),(1313,315,20),(1475,54,14),(1409,245,9)]):
        b.append(spark(x,y,r,"#FFF0D4",f'class="tw" style="animation-delay:-{i*.9:.1f}s"'))
    b.append('</g>')
    if mobile:
        b.append(f'<text class="f" x="40" y="126" font-size="92" fill="{IVORY}">Emre Gürel</text>'
                 f'<text class="a" x="45" y="172" font-size="30" fill="{IVORY}">Full-stack engineer, AI systems</text>')
    else:
        b.append(f'<text class="f" x="98" y="248" font-size="146" fill="{IVORY}">Emre Gürel</text>'
                 f'<text class="a" x="105" y="312" font-size="36" fill="{IVORY}">Full-stack engineer, AI systems, product builder</text>')
    return svg(w, 500, "Emre Gürel, full-stack engineer", "".join(b))

def figure(i, p, cx, cy, s, ns, ls, drop):
    name, line, stars, edges, fine = p
    P = lambda k: (cx+stars[k][0]*s, cy+stars[k][1]*s)
    seg = lambda es: "".join("M%.1f %.1fL%.1f %.1f" % (*P(a),*P(b)) for a,b in es)
    o = [f'<path d="{seg(fine)}" stroke="{GOLD}" stroke-width="1" opacity=".45"/>',
         f'<path d="{seg(edges)}" stroke="{GOLD}" stroke-width="1.5" opacity=".75"/>']
    for n,(a,b_) in enumerate(edges):
        (x1,y1),(x2,y2) = P(a),P(b_)
        o.append(f'<path class="run" pathLength="100" style="animation-delay:{(n*.9+i*1.7)%12-12:.1f}s" d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="#FFF3DC" stroke-width="2.4" stroke-linecap="round"/>')
    for n,(x,y,r) in enumerate(stars):
        X,Y = P(n); R = r*max(1,s*.9)
        o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{R*2.4:.1f}" fill="{GOLD}" opacity=".16"/>')
        o.append(spark(X,Y,R*3,IVORY,f'class="tw" style="animation-delay:-{(n*1.7+i)%5:.1f}s"') if r>=4 else '')
        o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{R*.75:.1f}" fill="{IVORY}"/>')
    o.append(f'<text class="f" data-face="italic" x="{cx}" y="{cy+drop}" text-anchor="middle" font-size="{ns}" fill="{IVORY}">{name}</text>'
             f'<text class="a" x="{cx}" y="{cy+drop+ls*1.35:.0f}" text-anchor="middle" font-size="{ls}" fill="{MIST}">{line}</text>')
    return "".join(o)

def atlas(mobile):
    w,h = (600,1290) if mobile else (1200,740)
    if mobile:
        spots = [(300,205,1.25,50,25,210),(160,575,.95,33,20,120),(440,575,.95,33,20,120),
                 (160,835,.95,31,20,120),(440,835,.95,33,20,120),(300,1095,.95,33,20,120)]
        pole = (300,190)
    else:
        spots = [(235,315,1.6,62,25,262),(558,170,1.1,36,21,130),(796,170,1.1,36,21,130),
                 (1040,170,1.1,32,21,130),(677,505,1.15,36,21,112),(918,495,1.15,36,21,122)]
        pole = (235,300)
    x0,y0 = pole
    grid = "".join(f'<circle cx="{x0}" cy="{y0}" r="{r}"/>' for r in range(230,1300,170))
    grid += "".join(f'<path d="M{x0+230*math.cos(t):.0f} {y0+230*math.sin(t):.0f}L{x0+1400*math.cos(t):.0f} {y0+1400*math.sin(t):.0f}"/>'
                    for t in [math.radians(a) for a in range(0,360,20)])
    b = (ground(w,h,*pole) + f'<clipPath id="c"><rect x="25" y="25" width="{w-50}" height="{h-50}"/></clipPath>'
         f'<g clip-path="url(#c)" fill="none" stroke="{MIST}" stroke-width="1" opacity=".13">{grid}</g>'
         + dust(w,h,150,4) + frame(w,h) + '<g fill="none">'
         + "".join(figure(i,p,*spots[i]) for i,p in enumerate(PROJECTS)) + '</g>')
    return svg(w,h,"Star chart in which each project is a constellation: " + ", ".join(p[0] for p in PROJECTS), b)

def astrolabe(mobile):
    w,h = (600,400) if mobile else (1200,660)
    cx,cy = (300,318) if mobile else (600,592)
    rings = [(243,21),(193,20),(143,18.5),(93,16)] if mobile else [(495,31),(400,30),(305,28),(210,25)]
    gap = 50 if mobile else 95
    edges = [r+gap/2 for r,_ in rings] + [rings[-1][0]-gap/2]
    arc = lambda r: f"M{cx-r:.1f} {cy}A{r:.1f} {r:.1f} 0 0 1 {cx+r:.1f} {cy}"
    o = [ground(w,h,cx,cy), dust(w,h,90,9), frame(w,h)]
    o.append(f'<path d="{arc(edges[0])}Z" fill="{NIGHT}" opacity=".5"/><g fill="none" stroke="{GOLD}">'
             + "".join(f'<path d="{arc(e)}" opacity=".65"/>' for e in edges))
    t = ""
    for a in range(0,181,2):
        c,s = math.cos(math.radians(a)),math.sin(math.radians(a)); L = 10 if a%10==0 else 5
        t += f"M{cx+edges[0]*c:.1f} {cy-edges[0]*s:.1f}L{cx+(edges[0]-L)*c:.1f} {cy-(edges[0]-L)*s:.1f}"
    o.append(f'<path d="{t}" opacity=".5"/><path d="M{cx-edges[0]} {cy}H{cx+edges[0]}"/></g>')
    # sweeping rule
    o.append(f'<g transform="translate({cx} {cy})"><g class="hand"><path d="M0 0V-{edges[0]:.0f}" stroke="{GOLD}" stroke-width="1.5" opacity=".55"/>'
             f'{spark(0,-edges[0],11 if mobile else 16,"#FFF3DC")}</g></g>')
    for i,((r,fs),(label,words)) in enumerate(zip(rings,RINGS)):
        o.append(f'<path id="r{i}" d="{arc(r-fs*.3)}" fill="none"/>')
        est = [len(x)*fs*.47 for x in words]; total = math.pi*r
        space = (total-sum(est))/(len(words)); pos = space/2
        for k,(wd,e) in enumerate(zip(words,est)):
            o.append(f'<text class="f" font-size="{fs}" fill="{IVORY}" text-anchor="middle"><textPath href="#r{i}" startOffset="{(pos+e/2)/total*100:.2f}%">{wd}</textPath></text>')
            pos += e+space
            if k < len(words)-1:
                th = math.pi - (pos-space/2)/r
                o.append(spark(cx+r*math.cos(th),cy-r*math.sin(th),fs*.24,GOLD))
        e = edges[i]; dur = 34-6*i
        o.append(f'<g><animateMotion dur="{dur}s" begin="-{dur*(.2+.17*i):.1f}s" repeatCount="indefinite" path="{arc(e)}"/>'
                 f'<circle r="{9 if mobile else 13}" fill="{GOLD}" opacity=".2"/><circle r="{3.5 if mobile else 5}" fill="#FFF3DC"/></g>')
        lx, ly = max(cx-r, 64), cy+(24 if mobile else 30)+(20 if mobile and i%2 else 0)
        o.append(f'<text class="a" x="{lx}" y="{ly}" text-anchor="middle" font-size="{16 if mobile else 17.5}" fill="{GOLD}">{label}</text>')
    R = edges[-1]
    o.append(f'<path d="{arc(R*.42)}Z" fill="{GOLD}"/>' + "".join(
        f'<path d="M{cx+R*.52*math.cos(a):.1f} {cy-R*.52*math.sin(a):.1f}L{cx+R*(.78 if n%2 else .66)*math.cos(a):.1f} {cy-R*(.78 if n%2 else .66)*math.sin(a):.1f}" stroke="{GOLD}" stroke-width="2"/>'
        for n,a in enumerate(math.radians(x) for x in range(15,166,15))))
    return svg(w,h,"Astrolabe of tools. " + " ".join(f"{l}: {', '.join(x)}." for l,x in RINGS), "".join(o))

OUT.mkdir(exist_ok=True)
for name, fn in (("cover",hero),("atlas",atlas),("astrolabe",astrolabe)):
    for m in (False,True):
        f = OUT / f"{name}{'-mobile' if m else ''}.svg"; f.write_text(fn(m), encoding="utf-8"); print(f.name, f.stat().st_size)
