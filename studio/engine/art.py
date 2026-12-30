# Cartoon scene builder: returns SVG strings 1080x1920
import random
W,H=1080,1920

_TID=[0]
def toon(inner, outline="#1a1420", ow=4):
    """Calidad v4 (31/12/2026): cartoon finish for characters/objects: dark outline + shading on the lower-right
    edges + light rim on the upper-left. Works on any SVG group."""
    _TID[0]+=1; i=_TID[0]
    f=(f'<filter id="tn{i}" x="-25%" y="-25%" width="150%" height="150%" color-interpolation-filters="sRGB">'
       f'<feMorphology in="SourceAlpha" operator="dilate" radius="{ow}" result="d"/>'
       f'<feFlood flood-color="{outline}"/><feComposite in2="d" operator="in" result="ol"/>'
       f'<feOffset in="SourceAlpha" dx="-12" dy="-16" result="o1"/><feGaussianBlur in="o1" stdDeviation="7" result="b1"/>'
       f'<feComposite in="SourceAlpha" in2="b1" operator="out" result="m1"/>'
       f'<feFlood flood-color="#000" flood-opacity=".30"/><feComposite in2="m1" operator="in" result="sh"/>'
       f'<feOffset in="SourceAlpha" dx="9" dy="12" result="o2"/><feGaussianBlur in="o2" stdDeviation="5" result="b2"/>'
       f'<feComposite in="SourceAlpha" in2="b2" operator="out" result="m2"/>'
       f'<feFlood flood-color="#fff" flood-opacity=".28"/><feComposite in2="m2" operator="in" result="hl"/>'
       f'<feMerge><feMergeNode in="ol"/><feMergeNode in="SourceGraphic"/><feMergeNode in="sh"/><feMergeNode in="hl"/></feMerge></filter>')
    return f'<g><defs>{f}</defs><g filter="url(#tn{i})">{inner}</g></g>'
SKIN={"light":"#F2C9A0","tan":"#D9A066","brown":"#8D5524","dark":"#5C3A1E"}
def player(x,y,s=1.0,skin="light",hair="short",haircol="#2b1d14",shirt="#d62828",shirt2=None,stripes=False,shorts="#ffffff",num="9",numcol="#ffffff",pose="stand",face="smile",flip=False,ball=False,mouth=None,hands=None,tilt=0,legs=None,boots="#111"):
    sk=SKIN[skin]; t=f'translate({x},{y}) rotate({tilt}) scale({-s if flip else s},{s})'
    o=[f'<g transform="{t}">']
    shadow=f'<g transform="{t}"><ellipse cx="0" cy="430" rx="150" ry="26" fill="rgba(0,0,0,.28)"/></g>'
    # legs + boots
    lc=legs or sk
    o.append(f'<rect x="-62" y="250" width="50" height="150" rx="22" fill="{lc}"/><rect x="12" y="250" width="50" height="150" rx="22" fill="{lc}"/>')
    if not legs: o.append(f'<rect x="-66" y="300" width="58" height="80" rx="14" fill="{shirt}"/><rect x="8" y="300" width="58" height="80" rx="14" fill="{shirt}"/>')
    o.append(f'<path d="M-70 392 h66 v28 h-86 a14 14 0 0 1 20 -28z" fill="{boots}"/><path d="M4 392 h66 a14 14 0 0 1 20 28 h-86z" fill="{boots}"/>')
    o.append(f'<rect x="-78" y="200" width="156" height="90" rx="26" fill="{legs or shorts}"/>')
    # arms as thick round lines: shoulder -> hand
    hands=hands or {"celebrate":((-185,-110),(185,-110)),"sad":((-118,250),(118,250)),"stand":((-150,240),(150,240))}[pose if pose in ("celebrate","sad") else "stand"]
    def limb(sx,hx,hy,col,w):
        return f'<line x1="{sx}" y1="85" x2="{hx}" y2="{hy}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    arms="".join(limb(sx,hx,hy,sk,44)+f'<circle cx="{hx}" cy="{hy}" r="28" fill="{sk}"/>' for sx,(hx,hy) in zip((-88,88),hands))
    sleeves="".join(f'<line x1="{sx}" y1="85" x2="{sx+(hx-sx)*0.35:.0f}" y2="{85+(hy-85)*0.35:.0f}" stroke="{shirt}" stroke-width="62" stroke-linecap="round"/>' for sx,(hx,hy) in zip((-88,88),hands))
    o.append(arms)
    # torso
    o.append(f'<clipPath id="c{num}{x}"><rect x="-100" y="40" width="200" height="190" rx="40"/></clipPath><rect x="-100" y="40" width="200" height="190" rx="40" fill="{shirt}"/>')
    if stripes and shirt2:
        o.append(f'<g clip-path="url(#c{num}{x})">'+"".join(f'<rect x="{-100+i*50+12}" y="40" width="25" height="190" fill="{shirt2}"/>' for i in range(4))+'</g>')
    elif shirt2:
        o.append(f'<rect x="-100" y="40" width="200" height="22" rx="10" fill="{shirt2}"/>')
    o.append(f'<rect x="-100" y="40" width="200" height="190" rx="40" fill="url(#tg)"/>'); o.append(sleeves)
    o.append(f'<text x="0" y="175" font-family="DejaVu Sans" font-weight="bold" font-size="96" text-anchor="middle" fill="{numcol}" stroke="rgba(0,0,0,.25)" stroke-width="3" {"transform=scale(-1,1)" if flip else ""} >{num if not flip else ""}</text>' if not flip else f'<text x="0" y="175" font-family="DejaVu Sans" font-weight="bold" font-size="96" text-anchor="middle" fill="{numcol}" transform="scale(-1,1)">{num}</text>')
    # neck + head
    o.append(f'<rect x="-26" y="10" width="52" height="45" fill="{sk}"/>')
    o.append(f'<circle cx="0" cy="-90" r="118" fill="{sk}"/><circle cx="0" cy="-90" r="118" fill="url(#hg)"/>')
    o.insert(1,'<defs><radialGradient id="hg" cx=".38" cy=".3" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></radialGradient>'
             '<linearGradient id="tg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient></defs>')
    o.append(f'<circle cx="-118" cy="-80" r="22" fill="{sk}"/><circle cx="118" cy="-80" r="22" fill="{sk}"/>')
    if hair=="short": o.append(f'<path d="M-118 -100 Q-120 -215 0 -212 Q120 -215 118 -100 Q100 -160 0 -165 Q-100 -160 -118 -100z" fill="{haircol}"/>')
    elif hair=="curly": o.append("".join(f'<circle cx="{cx}" cy="{cy}" r="34" fill="{haircol}"/>' for cx,cy in [(-95,-150),(-55,-190),(0,-205),(55,-190),(95,-150),(-112,-105),(112,-105)]))
    elif hair=="buzz": o.append(f'<path d="M-116 -110 Q-110 -210 0 -208 Q110 -210 116 -110 Q90 -150 0 -152 Q-90 -150 -116 -110z" fill="{haircol}" opacity=".85"/>')
    elif hair=="slick": o.append(f'<path d="M-120 -90 Q-130 -225 10 -215 Q125 -205 118 -95 Q95 -175 -20 -168 Q-95 -160 -120 -90z" fill="{haircol}"/>')
    # face
    if face=="sad":
        o.append('<ellipse cx="-42" cy="-90" rx="13" ry="16" fill="#222"/><ellipse cx="42" cy="-90" rx="13" ry="16" fill="#222"/>')
        o.append('<path d="M-66 -122 l40 12 M66 -122 l-40 12" stroke="#222" stroke-width="8" stroke-linecap="round"/>')
        o.append('<path d="M-38 -18 Q0 -48 38 -18" stroke="#222" stroke-width="9" fill="none" stroke-linecap="round"/>')
        o.append('<path d="M-46 -70 q-10 30 0 50 q10 -20 0 -50z" fill="#5ec8ff"/>')
    elif face=="shock":
        o.append('<circle cx="-42" cy="-95" r="20" fill="#fff" stroke="#222" stroke-width="5"/><circle cx="42" cy="-95" r="20" fill="#fff" stroke="#222" stroke-width="5"/><circle cx="-42" cy="-95" r="8" fill="#222"/><circle cx="42" cy="-95" r="8" fill="#222"/>')
        o.append('<ellipse cx="0" cy="-30" rx="20" ry="26" fill="#5a1a1a"/>')
    elif face=="joy":
        o.append('<path d="M-60 -95 q18 -22 36 0 M24 -95 q18 -22 36 0" stroke="#222" stroke-width="9" fill="none" stroke-linecap="round"/>')
        o.append('<path d="M-55 -45 Q0 25 55 -45 Z" fill="#5a1a1a"/><path d="M-40 -40 Q0 -30 40 -40 L38 -32 Q0 -22 -38 -32z" fill="#fff"/>')
    if face not in ("sad","shock","joy"):
        o.append('<ellipse cx="-42" cy="-95" rx="22" ry="25" fill="#fff"/><ellipse cx="42" cy="-95" rx="22" ry="25" fill="#fff"/>'
                 '<ellipse cx="-39" cy="-92" rx="13" ry="16" fill="#2b1d14"/><ellipse cx="45" cy="-92" rx="13" ry="16" fill="#2b1d14"/>'
                 '<circle cx="-35" cy="-98" r="5" fill="#fff"/><circle cx="49" cy="-98" r="5" fill="#fff"/>'
                 f'<path d="M-66 -132 q24 -12 46 -2 M20 -134 q24 -10 46 2" stroke="{haircol}" stroke-width="9" fill="none" stroke-linecap="round"/>')
        if mouth is None: o.append('<path d="M-40 -40 Q0 -5 40 -40" stroke="#222" stroke-width="9" fill="none" stroke-linecap="round"/>')
    if mouth is not None and face in ("smile","joy"):
        if face=="joy": o.pop(); o.pop()
        if face=="joy": o.append('<path d="M-60 -95 q18 -22 36 0 M24 -95 q18 -22 36 0" stroke="#222" stroke-width="9" fill="none" stroke-linecap="round"/>')
        hgt=8+46*mouth; o.append(f'<ellipse cx="0" cy="{-30+hgt*0.15:.1f}" rx="{30+8*mouth:.1f}" ry="{hgt/2:.1f}" fill="#5a1a1a" stroke="#222" stroke-width="5"/>')
        if mouth>0.25: o.append(f'<ellipse cx="0" cy="{-30+hgt*0.15+hgt*0.28:.1f}" rx="{16+4*mouth:.1f}" ry="{hgt*0.16:.1f}" fill="#e05a6a"/>')
    o.append('<ellipse cx="-72" cy="-55" rx="18" ry="10" fill="rgba(255,90,90,.35)"/><ellipse cx="72" cy="-55" rx="18" ry="10" fill="rgba(255,90,90,.35)"/>')
    if ball: o.append(ball_svg(150,370,55))
    o.append('</g>'); return shadow+toon("".join(o))
_BID=[0]
def ball_svg(cx,cy,r,old=False,rot=0):
    import math
    if old:
        return f'<g transform="rotate({rot} {cx} {cy})"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#a0632a" stroke="#4a2a10" stroke-width="5"/><path d="M{cx-r} {cy} Q{cx} {cy-r*0.5} {cx+r} {cy} M{cx} {cy-r} Q{cx+r*0.4} {cy} {cx} {cy+r} M{cx-r*0.7} {cy-r*0.7} Q{cx} {cy-r*0.2} {cx+r*0.7} {cy+r*0.7}" stroke="#4a2a10" stroke-width="5" fill="none"/></g>'
    _BID[0]+=1; i=_BID[0]
    def pent(px,py,pr,ang):
        return " ".join(f"{px+pr*math.cos(math.radians(ang+k*72-90)):.1f},{py+pr*math.sin(math.radians(ang+k*72-90)):.1f}" for k in range(5))
    o=[f'<defs><radialGradient id="bs{i}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".65" stop-color="#e9edf2"/><stop offset="1" stop-color="#9aa3ad"/></radialGradient>'
       f'<clipPath id="bc{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>']
    o.append(f'<ellipse cx="{cx}" cy="{cy+r*0.98}" rx="{r*0.8}" ry="{r*0.16}" fill="rgba(0,0,0,.25)"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#bs{i})"/>')
    g=[f'<g clip-path="url(#bc{i})"><g transform="rotate({rot} {cx} {cy})">']
    pr=r*0.33
    g.append(f'<polygon points="{pent(cx,cy,pr,0)}" fill="#1b1f24"/>')
    for k in range(5):
        ang=math.radians(k*72-90); d=r*0.92
        px,py=cx+d*math.cos(ang),cy+d*math.sin(ang)
        g.append(f'<polygon points="{pent(px,py,pr*0.95,k*72+36)}" fill="#1b1f24"/>')
        # seams from central pentagon vertex to outer pentagon
        vx,vy=cx+pr*math.cos(ang),cy+pr*math.sin(ang)
        mx,my=cx+(d-pr*0.95)*math.cos(ang),cy+(d-pr*0.95)*math.sin(ang)
        g.append(f'<line x1="{vx:.1f}" y1="{vy:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="#3a3f46" stroke-width="{max(2,r*0.035):.1f}"/>')
    g.append('</g></g>'); o+=g
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#2a2f36" stroke-width="{max(3,r*0.05):.1f}"/>')
    o.append(f'<ellipse cx="{cx-r*0.35}" cy="{cy-r*0.45}" rx="{r*0.28}" ry="{r*0.16}" fill="#fff" opacity=".7" transform="rotate(-30 {cx-r*0.35} {cy-r*0.45})"/>')
    return "<g>"+"".join(o)+"</g>"
def bg_stadium(night=True,seed=1):
    """Calidad v4: stadium with depth: sky glow, roof, three tiers of fans with rows, floodlight beams, haze,
    perspective grass with mowing stripes, touchline and ad boards."""
    random.seed(seed)
    top,mid=("#081430","#1f3f78") if night else ("#5aa9e6","#bfe3ff")
    o=[f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{mid}"/></linearGradient>'
       '<radialGradient id="glow"><stop offset="0" stop-color="#fffbe0" stop-opacity=".95"/><stop offset=".35" stop-color="#fff6c8" stop-opacity=".35"/><stop offset="1" stop-color="#fffbe0" stop-opacity="0"/></radialGradient>'
       '<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbe0" stop-opacity=".28"/><stop offset="1" stop-color="#fffbe0" stop-opacity="0"/></linearGradient>'
       '<linearGradient id="grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b7d35"/><stop offset=".5" stop-color="#36a043"/><stop offset="1" stop-color="#2a8a37"/></linearGradient>'
       '<linearGradient id="tier" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2440"/><stop offset="1" stop-color="#2c3a60"/></linearGradient>'
       '<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe3ff" stop-opacity="0"/><stop offset="1" stop-color="#cfe3ff" stop-opacity=".22"/></linearGradient></defs>',
       '<rect width="1080" height="1920" fill="url(#sky)"/>']
    if night:
        for _ in range(40): o.append(f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(20,420)}" r="{random.choice((1.5,2,2.5))}" fill="#fff" opacity="{random.uniform(.3,.8):.2f}"/>')
    # roof
    o.append('<path d="M-20 560 Q540 430 1100 560 L1100 610 Q540 485 -20 610Z" fill="#c9d3e6"/><path d="M-20 610 Q540 485 1100 610 L1100 640 Q540 515 -20 640Z" fill="#6b7896"/>')
    for x in range(0,1081,90): o.append(f'<line x1="{x}" y1="{560-130*(1-((x-540)/540)**2)+40:.0f}" x2="{x}" y2="{640-125*(1-((x-540)/540)**2)+30:.0f}" stroke="#8a96b3" stroke-width="5"/>')
    # floodlights + beams
    for x in (130,950):
        o.append(f'<polygon points="{x-70},300 {x+70},300 {x+360 if x<540 else x+120},1150 {x-120 if x<540 else x-360},1150" fill="url(#beam)"/>')
        o.append(f'<rect x="{x-7}" y="320" width="14" height="380" fill="#3a4666"/><rect x="{x-90}" y="248" width="180" height="78" rx="10" fill="#2a3550"/>')
        for k in range(3):
            for j in range(2): o.append(f'<circle cx="{x-60+k*60}" cy="{270+j*34}" r="14" fill="#fffde8"/>')
        o.append(f'<circle cx="{x}" cy="287" r="300" fill="url(#glow)"/>')
    # three tiers of crowd (far = small/faded, near = bigger)
    cols=["#e63946","#f1faee","#ffd166","#06d6a0","#118ab2","#ef476f","#ffffff","#ffb703"]
    tiers=[(650,800,6,.55),(800,960,8,.72),(960,1120,10,.9)]
    for k,(y0,y1,r,op) in enumerate(tiers):
        o.append(f'<path d="M0 {y0+20} Q540 {y0-110} 1080 {y0+20} V{y1} H0z" fill="url(#tier)" opacity="{.85+.05*k:.2f}"/>')
        for yy in range(y0, y1, int(r*2.6)):
            o.append(f'<path d="M0 {yy+22} Q540 {yy-100} 1080 {yy+22}" stroke="#0f1830" stroke-width="2" fill="none" opacity=".35"/>')
        for _ in range(int(260+90*k)):
            x=random.randint(0,1080); y=random.randint(y0,y1-6)
            if y < y0+20-130*(1-((x-540)/540)**2)+8: continue
            c=random.choice(cols)
            o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op}"/><circle cx="{x}" cy="{y-r*1.6:.0f}" r="{r*.7:.1f}" fill="#f2c9a0" opacity="{op*.8:.2f}"/>')
    o.append('<rect x="0" y="640" width="1080" height="500" fill="url(#haze)"/>')
    # ad boards
    o.append('<rect x="0" y="1112" width="1080" height="34" fill="#11182c"/>')
    for i,x in enumerate(range(0,1080,180)): o.append(f'<rect x="{x+6}" y="1116" width="168" height="26" rx="4" fill="{["#ffd60a","#4cc9f0","#f72585"][i%3]}" opacity=".85"/>')
    # grass with perspective stripes
    o.append('<rect x="0" y="1146" width="1080" height="774" fill="url(#grass)"/>')
    ys=[1146]; h=26
    while ys[-1]<1920: ys.append(ys[-1]+h); h*=1.22
    for k in range(0,len(ys)-1,2): o.append(f'<rect x="0" y="{ys[k]:.0f}" width="1080" height="{ys[k+1]-ys[k]:.0f}" fill="#ffffff" opacity=".055"/>')
    o.append('<line x1="0" y1="1150" x2="1080" y2="1150" stroke="#fff" stroke-width="7" opacity=".9"/>')
    o.append('<path d="M140 1920 L420 1150 M940 1920 L660 1150" stroke="#fff" stroke-width="6" opacity=".35"/>')
    return "".join(o)
def bg_pitch():
    o=['<rect width="1080" height="1920" fill="#2f8a3a"/>']
    for i in range(0,1920,160): o.append(f'<rect x="0" y="{i}" width="1080" height="80" fill="#34983f"/>')
    o.append('<g stroke="#fff" stroke-width="10" fill="none" opacity=".9"><rect x="60" y="80" width="960" height="1760"/><line x1="60" y1="960" x2="1020" y2="960"/><circle cx="540" cy="960" r="200"/><rect x="300" y="80" width="480" height="260"/><rect x="300" y="1580" width="480" height="260"/></g><circle cx="540" cy="960" r="14" fill="#fff"/>')
    return "".join(o)
def bg_scoreboard(home,away,hs,as_,hc,ac,note=""):
    o=['<defs><linearGradient id="sb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05060a"/><stop offset="1" stop-color="#1a1d2b"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sb)"/>']
    for i in range(0,1080,36):
        for j in range(0,1920,36): pass
    o.append('<rect x="70" y="760" width="940" height="430" rx="30" fill="#0d0f16" stroke="#333a52" stroke-width="8"/>')
    o.append(f'<rect x="100" y="790" width="420" height="90" rx="14" fill="{hc}"/><rect x="560" y="790" width="420" height="90" rx="14" fill="{ac}"/>')
    o.append(f'<text x="310" y="852" font-family="DejaVu Sans" font-weight="bold" font-size="50" text-anchor="middle" fill="#fff" stroke="#000" stroke-width="2">{home}</text><text x="770" y="852" font-family="DejaVu Sans" font-weight="bold" font-size="50" text-anchor="middle" fill="#fff" stroke="#000" stroke-width="2">{away}</text>')
    o.append(f'<text x="310" y="1120" font-family="DejaVu Sans Mono" font-weight="bold" font-size="250" text-anchor="middle" fill="#ffb703">{hs}</text><text x="540" y="1100" font-family="DejaVu Sans" font-weight="bold" font-size="120" text-anchor="middle" fill="#666">-</text><text x="770" y="1120" font-family="DejaVu Sans Mono" font-weight="bold" font-size="250" text-anchor="middle" fill="#ffb703">{as_}</text>')
    if note: o.append(f'<text x="540" y="1270" font-family="DejaVu Sans" font-weight="bold" font-size="46" text-anchor="middle" fill="#9aa3c0">{note}</text>')
    return "".join(o)
def bg_trophyroom():
    o=['<defs><radialGradient id="tr" cx=".5" cy=".55" r=".7"><stop offset="0" stop-color="#7a4b00"/><stop offset="1" stop-color="#1a0f00"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#tr)"/>']
    for i in range(14): o.append(f'<rect x="{-200+i*110}" y="0" width="40" height="1920" fill="#ffd166" opacity=".05" transform="rotate(20 540 960)"/>')
    o.append('<rect x="0" y="1500" width="1080" height="420" fill="#2a1a05"/><rect x="0" y="1490" width="1080" height="20" fill="#5c3b0a"/>')
    return "".join(o)
def trophy(x,y,s=1.0,label=""):
    o=f'<g transform="translate({x},{y}) scale({s})"><path d="M-90 -260 h180 q0 170 -90 200 q-90 -30 -90 -200z" fill="#ffd23f" stroke="#b8860b" stroke-width="6"/><path d="M-90 -230 q-70 0 -60 60 q10 50 70 60" stroke="#ffd23f" stroke-width="18" fill="none"/><path d="M90 -230 q70 0 60 60 q-10 50 -70 60" stroke="#ffd23f" stroke-width="18" fill="none"/><rect x="-20" y="-60" width="40" height="70" fill="#ffd23f"/><rect x="-75" y="10" width="150" height="50" rx="8" fill="#5a3d1e"/><rect x="-95" y="60" width="190" height="40" rx="8" fill="#3e2a14"/>'
    if label: o+=f'<text x="0" y="45" font-family="DejaVu Sans" font-weight="bold" font-size="36" text-anchor="middle" fill="#ffd23f">{label}</text>'
    return o+'</g>'
def stopwatch(x,y,s,txt):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-30" y="-200" width="60" height="40" rx="8" fill="#ddd"/><circle cx="0" cy="0" r="170" fill="#fff" stroke="#e63946" stroke-width="24"/><text x="0" y="45" font-family="DejaVu Sans Mono" font-weight="bold" font-size="130" text-anchor="middle" fill="#e63946">{txt}</text></g>'
def tears_crowd(seed=3):
    random.seed(seed); o=[]
    for i in range(9):
        x=80+i*115+random.randint(-10,10)
        o.append(f'<g opacity=".55">{player(x,1500,0.45,skin=random.choice(["light","tan","brown","dark"]),hair=random.choice(["short","curly","buzz"]),shirt="#ffdf00",shorts="#1e5bc6",num="",face="sad",pose="sad")}</g>')
    return "".join(o)
def confetti(seed=5):
    random.seed(seed); c=["#ffd166","#ef476f","#06d6a0","#118ab2","#fff"]
    return "".join(f'<rect x="{random.randint(0,1080)}" y="{random.randint(0,1900)}" width="18" height="30" fill="{random.choice(c)}" transform="rotate({random.randint(0,90)} 540 960)" opacity=".85"/>' for _ in range(160))


# ---------------------------------------------------------------- generic people (GTA / everyday)
def person(x,y,s=1.0,skin="light",hair="short",haircol="#2b1d14",shirt="#3a86ff",pants="#22223b",shoes="#111",
           pose="stand",face="smile",flip=False,mouth=None,hands=None,tilt=0,glasses=False,cap=None):
    """Casual cartoon character: same rig as player(), with trousers and no number."""
    g=player(x,y,s,skin=skin,hair=hair,haircol=haircol,shirt=shirt,shorts=pants,num="",pose=pose,face=face,flip=flip,
             mouth=mouth,hands=hands,tilt=tilt,legs=pants,boots=shoes)
    extra=""
    if glasses: extra+='<g fill="#111"><rect x="-80" y="-118" width="64" height="40" rx="10"/><rect x="16" y="-118" width="64" height="40" rx="10"/><rect x="-16" y="-104" width="32" height="8"/></g>'
    if cap: extra+=f'<path d="M-118 -120 Q-110 -225 0 -222 Q110 -225 118 -120 Z" fill="{cap}"/><rect x="{-10 if not flip else -150}" y="-130" width="160" height="26" rx="12" fill="{cap}"/>'
    if extra:
        t=f'translate({x},{y}) rotate({tilt}) scale({-s if flip else s},{s})'
        g+=f'<g transform="{t}">{extra}</g>'
    return g

# ---------------------------------------------------------------- animals (kids channel)
ANIMALS={"oso":dict(body="#a0673f",belly="#e3b98a",ear="round"),
         "gato":dict(body="#f4a259",belly="#fff1dc",ear="point"),
         "conejo":dict(body="#f1f1f1",belly="#ffd6e0",ear="long"),
         "perro":dict(body="#c89f6a",belly="#f6e3c4",ear="flop"),
         "rana":dict(body="#5cb85c",belly="#c8f0b0",ear="none")}
def animal(x,y,s=1.0,kind="oso",face="smile",mouth=None,hands=None,tilt=0,flip=False,scarf=None,pose="stand"):
    """Chibi animal with animatable mouth/arms. kind: oso, gato, conejo, perro, rana."""
    a=ANIMALS[kind]; b,bl=a["body"],a["belly"]
    t=f'translate({x},{y}) rotate({tilt}) scale({-s if flip else s},{s})'
    o=[f'<g transform="{t}">']; shadow=f'<g transform="{t}"><ellipse cx="0" cy="330" rx="150" ry="26" fill="rgba(0,0,0,.22)"/></g>'
    o.append(f'<ellipse cx="-60" cy="300" rx="55" ry="40" fill="{b}"/><ellipse cx="60" cy="300" rx="55" ry="40" fill="{b}"/>')
    o.append(f'<ellipse cx="0" cy="160" rx="130" ry="150" fill="{b}"/><ellipse cx="0" cy="185" rx="85" ry="105" fill="{bl}"/>')
    hands=hands or {"celebrate":((-175,-60),(175,-60)),"sad":((-110,230),(110,230))}.get(pose,((-150,200),(150,200)))
    for sx,(hx,hy) in zip((-100,100),hands):
        o.append(f'<line x1="{sx}" y1="90" x2="{hx}" y2="{hy}" stroke="{b}" stroke-width="54" stroke-linecap="round"/><circle cx="{hx}" cy="{hy}" r="32" fill="{bl}"/>')
    if scarf: o.append(f'<path d="M-95 30 Q0 75 95 30 L95 60 Q0 105 -95 60Z" fill="{scarf}"/>')
    ear=a["ear"]
    if ear=="round": o.append(f'<circle cx="-105" cy="-185" r="52" fill="{b}"/><circle cx="105" cy="-185" r="52" fill="{b}"/><circle cx="-105" cy="-185" r="28" fill="{bl}"/><circle cx="105" cy="-185" r="28" fill="{bl}"/>')
    elif ear=="point": o.append(f'<path d="M-140 -130 L-110 -265 L-35 -190Z" fill="{b}"/><path d="M140 -130 L110 -265 L35 -190Z" fill="{b}"/><path d="M-120 -160 L-108 -235 L-62 -192Z" fill="#ffb3c1"/><path d="M120 -160 L108 -235 L62 -192Z" fill="#ffb3c1"/>')
    elif ear=="long": o.append(f'<ellipse cx="-60" cy="-300" rx="38" ry="120" fill="{b}" transform="rotate(-10 -60 -300)"/><ellipse cx="60" cy="-300" rx="38" ry="120" fill="{b}" transform="rotate(10 60 -300)"/><ellipse cx="-60" cy="-300" rx="18" ry="90" fill="#ffb3c1" transform="rotate(-10 -60 -300)"/><ellipse cx="60" cy="-300" rx="18" ry="90" fill="#ffb3c1" transform="rotate(10 60 -300)"/>')
    elif ear=="flop": o.append(f'<ellipse cx="-140" cy="-90" rx="42" ry="95" fill="#8a6a3f" transform="rotate(20 -140 -90)"/><ellipse cx="140" cy="-90" rx="42" ry="95" fill="#8a6a3f" transform="rotate(-20 140 -90)"/>')
    o.append(f'<circle cx="0" cy="-95" r="140" fill="{b}"/>')
    if kind=="rana": o.append(f'<circle cx="-60" cy="-215" r="50" fill="{b}"/><circle cx="60" cy="-215" r="50" fill="{b}"/>')
    o.append(f'<ellipse cx="0" cy="-45" rx="78" ry="58" fill="{bl}"/>')
    ey=-215 if kind=="rana" else -115
    if face=="joy": o.append(f'<path d="M-82 {ey} q22 -26 44 0 M38 {ey} q22 -26 44 0" stroke="#222" stroke-width="10" fill="none" stroke-linecap="round"/>')
    elif face=="sad": o.append(f'<ellipse cx="-60" cy="{ey}" rx="15" ry="18" fill="#222"/><ellipse cx="60" cy="{ey}" rx="15" ry="18" fill="#222"/><path d="M-90 {ey-35} l40 12 M90 {ey-35} l-40 12" stroke="#222" stroke-width="8" stroke-linecap="round"/>')
    elif face=="shock": o.append(f'<circle cx="-60" cy="{ey}" r="24" fill="#fff" stroke="#222" stroke-width="5"/><circle cx="60" cy="{ey}" r="24" fill="#fff" stroke="#222" stroke-width="5"/><circle cx="-60" cy="{ey}" r="10" fill="#222"/><circle cx="60" cy="{ey}" r="10" fill="#222"/>')
    else: o.append(f'<ellipse cx="-60" cy="{ey}" rx="17" ry="21" fill="#222"/><ellipse cx="60" cy="{ey}" rx="17" ry="21" fill="#222"/><circle cx="-54" cy="{ey-8}" r="6" fill="#fff"/><circle cx="66" cy="{ey-8}" r="6" fill="#fff"/>')
    if kind!="rana": o.append('<ellipse cx="0" cy="-68" rx="22" ry="15" fill="#3b2a20"/>')
    if kind=="gato": o.append('<path d="M-30 -55 h-90 M-30 -45 h-85 M30 -55 h90 M30 -45 h85" stroke="#3b2a20" stroke-width="4"/>')
    if mouth is not None:
        hgt=10+50*mouth; o.append(f'<ellipse cx="0" cy="{-25+hgt*0.2:.1f}" rx="{26+8*mouth:.1f}" ry="{hgt/2:.1f}" fill="#7a2a2a" stroke="#222" stroke-width="5"/>')
    elif face=="sad": o.append('<path d="M-30 -10 Q0 -35 30 -10" stroke="#222" stroke-width="8" fill="none" stroke-linecap="round"/>')
    elif face=="shock": o.append('<ellipse cx="0" cy="-15" rx="18" ry="24" fill="#7a2a2a"/>')
    else: o.append('<path d="M-32 -30 Q0 0 32 -30" stroke="#222" stroke-width="8" fill="none" stroke-linecap="round"/>')
    o.append('<ellipse cx="-95" cy="-55" rx="22" ry="12" fill="rgba(255,100,120,.4)"/><ellipse cx="95" cy="-55" rx="22" ry="12" fill="rgba(255,100,120,.4)"/>')
    o.append('</g>'); return shadow+toon("".join(o))

# ---------------------------------------------------------------- vehicles (GTA channel)
def car(x,y,s=1.0,color="#e63946",kind="sport",flip=False,wheel_rot=0,lights=False):
    """Side-view cartoon car. kind: sport, suv, police (generic, no real brand)."""
    t=f'translate({x},{y}) scale({-s if flip else s},{s})'
    o=[f'<g transform="{t}">']; shadow=f'<g transform="{t}"><ellipse cx="0" cy="95" rx="270" ry="20" fill="rgba(0,0,0,.3)"/></g>'
    if kind=="suv":
        o.append(f'<rect x="-250" y="-120" width="500" height="170" rx="40" fill="{color}"/><rect x="-190" y="-200" width="330" height="100" rx="30" fill="{color}"/>')
        o.append('<rect x="-170" y="-185" width="135" height="70" rx="12" fill="#a8dadc"/><rect x="-20" y="-185" width="140" height="70" rx="12" fill="#a8dadc"/>')
    else:
        o.append(f'<path d="M-260 30 Q-265 -40 -200 -55 L-110 -70 Q-40 -150 60 -145 Q150 -140 200 -70 L250 -55 Q275 -30 265 30 Z" fill="{color}"/>')
        o.append('<path d="M-90 -72 Q-35 -132 40 -130 L40 -72Z" fill="#a8dadc"/><path d="M60 -130 Q130 -125 175 -72 L60 -72Z" fill="#a8dadc"/>')
        if kind=="police":
            o.append('<rect x="-30" y="-170" width="90" height="28" rx="8" fill="#1d3557"/><rect x="-30" y="-170" width="45" height="28" rx="8" fill="#e63946"/>')
            o.append('<rect x="-200" y="-30" width="440" height="34" fill="#fff"/>')
    o.append('<rect x="240" y="-30" width="30" height="20" rx="6" fill="#ffe066"/>' + ('<path d="M270 -20 L520 -80 L520 40Z" fill="#fff6bf" opacity=".35"/>' if lights else ''))
    for wx in (-160,165):
        o.append(f'<g transform="rotate({wheel_rot} {wx} 50)"><circle cx="{wx}" cy="50" r="58" fill="#1b1b1b"/><circle cx="{wx}" cy="50" r="30" fill="#bfc5cc"/>'
                 f'<rect x="{wx-4}" y="22" width="8" height="56" fill="#6c757d"/><rect x="{wx-28}" y="46" width="56" height="8" fill="#6c757d"/></g>')
    o.append(f'<path d="M-200 -40 Q0 -60 230 -40" stroke="#fff" stroke-width="10" opacity=".35" fill="none" stroke-linecap="round"/>')
    o.append('</g>'); return shadow+toon("".join(o))

# ---------------------------------------------------------------- extra backgrounds
def bg_meadow(seed=1):
    random.seed(seed)
    o=['<defs><linearGradient id="skyk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd3ff"/><stop offset="1" stop-color="#d9f4ff"/></linearGradient></defs>',
       '<rect width="1080" height="1920" fill="url(#skyk)"/><circle cx="880" cy="230" r="110" fill="#ffd93d"/>']
    for k in range(12):
        a=k*30; import math
        o.append(f'<line x1="{880+130*math.cos(math.radians(a)):.0f}" y1="{230+130*math.sin(math.radians(a)):.0f}" x2="{880+175*math.cos(math.radians(a)):.0f}" y2="{230+175*math.sin(math.radians(a)):.0f}" stroke="#ffd93d" stroke-width="14" stroke-linecap="round"/>')
    for cx,cy in ((220,330),(560,180)):
        o.append(f'<g fill="#fff"><circle cx="{cx}" cy="{cy}" r="60"/><circle cx="{cx+60}" cy="{cy-25}" r="70"/><circle cx="{cx+130}" cy="{cy}" r="55"/><rect x="{cx}" y="{cy}" width="130" height="55"/></g>')
    o.append('<path d="M0 1150 Q300 1000 600 1130 T1080 1080 V1920 H0Z" fill="#8bd46e"/><path d="M0 1300 Q400 1180 1080 1290 V1920 H0Z" fill="#6cc24a"/>')
    cols=["#ff6b6b","#ffd93d","#ffffff","#c77dff","#ff9ff3"]
    for _ in range(60):
        fx=random.randint(20,1060); fy=random.randint(1320,1900); c=random.choice(cols)
        o.append(f'<g><circle cx="{fx-9}" cy="{fy}" r="9" fill="{c}"/><circle cx="{fx+9}" cy="{fy}" r="9" fill="{c}"/><circle cx="{fx}" cy="{fy-9}" r="9" fill="{c}"/><circle cx="{fx}" cy="{fy+9}" r="9" fill="{c}"/><circle cx="{fx}" cy="{fy}" r="7" fill="#ffd93d"/></g>')
    return "".join(o)
def bg_room(wall="#ffe5ec",floor="#e9c46a"):
    o=[f'<rect width="1080" height="1920" fill="{wall}"/>']
    for i in range(0,1080,90): o.append(f'<rect x="{i}" y="0" width="45" height="1300" fill="#fff" opacity=".35"/>')
    o.append('<rect x="640" y="380" width="340" height="300" rx="16" fill="#9be7ff" stroke="#fff" stroke-width="18"/><line x1="810" y1="380" x2="810" y2="680" stroke="#fff" stroke-width="14"/><line x1="640" y1="530" x2="980" y2="530" stroke="#fff" stroke-width="14"/>')
    o.append(f'<rect x="0" y="1300" width="1080" height="620" fill="{floor}"/>')
    for i in range(0,1080,140): o.append(f'<line x1="{i}" y1="1300" x2="{i-200}" y2="1920" stroke="#d4a373" stroke-width="6"/>')
    o.append('<ellipse cx="540" cy="1650" rx="420" ry="110" fill="#90e0ef" opacity=".8"/>')
    return "".join(o)
def bg_neon_city(seed=1):
    random.seed(seed)
    o=['<defs><linearGradient id="nc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0533"/><stop offset=".6" stop-color="#6a0d83"/><stop offset="1" stop-color="#ee5d6c"/></linearGradient></defs>',
       '<rect width="1080" height="1920" fill="url(#nc)"/><circle cx="540" cy="1050" r="260" fill="#ffb347" opacity=".85"/>']
    for k in range(6): o.append(f'<rect x="270" y="{1000+k*40}" width="540" height="14" fill="#6a0d83" opacity=".9"/>')
    x=0
    while x<1080:
        w=random.randint(90,170); h=random.randint(350,800); c=random.choice(["#2b0f4c","#21103d","#311459"])
        o.append(f'<rect x="{x}" y="{1300-h}" width="{w}" height="{h}" fill="{c}"/>')
        for wy in range(1300-h+30,1280,55):
            for wx in range(x+18,x+w-20,38):
                if random.random()<0.45: o.append(f'<rect x="{wx}" y="{wy}" width="18" height="26" fill="{random.choice(["#ff4fd8","#4df3ff","#ffe066"])}" opacity=".8"/>')
        x+=w+random.randint(4,20)
    for px in (90,990):
        o.append(f'<path d="M{px} 1700 Q{px+20} 1450 {px-10} 1240" stroke="#3b1f0e" stroke-width="34" fill="none"/>')
        for a in (-60,-25,10,45,80): o.append(f'<path d="M{px-10} 1240 q{a*1.6} -40 {a*3} 60" stroke="#1b4332" stroke-width="30" fill="none" stroke-linecap="round"/>')
    o.append('<rect x="0" y="1300" width="1080" height="620" fill="#1b1b2f"/><rect x="0" y="1300" width="1080" height="12" fill="#ff4fd8"/>')
    for i in range(0,1080,180): o.append(f'<rect x="{i+40}" y="1590" width="100" height="16" fill="#ffe066"/>')
    # calidad v4: wet-road reflections, sun glow, haze between planes
    o.append('<defs><radialGradient id="ncg"><stop offset="0" stop-color="#ffb347" stop-opacity=".55"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient>'
             '<linearGradient id="ncr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff4fd8" stop-opacity=".35"/><stop offset="1" stop-color="#4df3ff" stop-opacity="0"/></linearGradient>'
             '<linearGradient id="nch" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ee5d6c" stop-opacity="0"/><stop offset="1" stop-color="#ee5d6c" stop-opacity=".35"/></linearGradient></defs>')
    o.append('<circle cx="540" cy="1050" r="520" fill="url(#ncg)"/><rect x="0" y="900" width="1080" height="400" fill="url(#nch)"/>')
    o.append('<rect x="0" y="1312" width="1080" height="420" fill="url(#ncr)"/>')
    for k in range(14): o.append(f'<rect x="{random.randint(0,1000)}" y="{1330+k*28}" width="{random.randint(40,160)}" height="5" fill="{random.choice(["#ff4fd8","#4df3ff","#ffe066"])}" opacity="{0.35-k*0.02:.2f}"/>')
    return "".join(o)
def bg_beach_sunset():
    o=['<defs><linearGradient id="bs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7e5f"/><stop offset=".55" stop-color="#feb47b"/><stop offset="1" stop-color="#ffd194"/></linearGradient></defs>',
       '<rect width="1080" height="1920" fill="url(#bs)"/><circle cx="540" cy="980" r="210" fill="#fff3b0"/>',
       '<rect x="0" y="1000" width="1080" height="420" fill="#2a9d8f"/>']
    for k in range(8): o.append(f'<rect x="{300-k*10}" y="{1020+k*45}" width="{480+k*20}" height="10" fill="#fff3b0" opacity="{0.6-k*0.06:.2f}"/>')
    o.append('<path d="M0 1400 Q540 1330 1080 1400 V1920 H0Z" fill="#f4d58d"/>')
    for px,lean in ((120,1),(960,-1)):
        o.append(f'<path d="M{px} 1750 Q{px+40*lean} 1450 {px+90*lean} 1180" stroke="#6b4226" stroke-width="36" fill="none"/>')
        for a in (-70,-30,10,50,90): o.append(f'<path d="M{px+90*lean} 1180 q{a*1.5} -50 {a*3} 70" stroke="#264653" stroke-width="32" fill="none" stroke-linecap="round"/>')
    # calidad v4: sun glow, clouds, wave lines, wet sand shine
    o.append('<defs><radialGradient id="bsg"><stop offset="0" stop-color="#fff3b0" stop-opacity=".7"/><stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></radialGradient></defs>')
    o.append('<circle cx="540" cy="980" r="520" fill="url(#bsg)"/>')
    for cx,cy,w in ((200,420,260),(760,300,320),(520,620,220)):
        o.append(f'<g fill="#ffe1c4" opacity=".75"><ellipse cx="{cx}" cy="{cy}" rx="{w/2}" ry="26"/><ellipse cx="{cx+w*0.15}" cy="{cy-22}" rx="{w*0.28}" ry="30"/></g>')
    for k in range(6): o.append(f'<path d="M0 {1100+k*50} Q270 {1085+k*50} 540 {1100+k*50} T1080 {1100+k*50}" stroke="#ffffff" stroke-width="4" fill="none" opacity="{0.25-k*0.03:.2f}"/>')
    o.append('<path d="M0 1400 Q540 1330 1080 1400 L1080 1440 Q540 1372 0 1440Z" fill="#fff" opacity=".25"/>')
    return "".join(o)
