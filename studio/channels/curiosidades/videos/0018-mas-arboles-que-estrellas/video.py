"""DATO LOCO #18 — En la Tierra hay más árboles (~3 billones) que estrellas en la Vía Láctea (100.000-400.000 millones).

Ganchos candidatos (CRECIMIENTO.md):
  1. "¡Hay más árboles que estrellas en la Vía Láctea!"   (número imposible / contradicción)  <- ELEGIDO
  2. "En la Tierra hay tres billones de árboles."          (número imposible)
  3. "¿Qué hay más: árboles o estrellas?"                  (pregunta directa)
Bucle: la última frase acaba en "porque todavía…" y enlaza con la primera.
"""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #18"

LINES = [
    "¡Hay más árboles que estrellas en la Vía Láctea!",
    "En dos mil quince, unos científicos contaron los árboles del planeta con satélites y casi medio millón de mediciones.",
    "Salieron unos tres billones: siete veces más de lo que se creía.",
    "Y en nuestra galaxia hay entre cien mil y cuatrocientos mil millones de estrellas.",
    "O sea, hasta treinta árboles por cada estrella.",
    "¿Cuántos has plantado tú? Comenta y sígueme, porque todavía…",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos
def bg_split(seed=1):
    """Mitad de arriba: cielo estrellado; mitad de abajo: bosque."""
    random.seed(seed)
    o = ['<defs><linearGradient id="gs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03045e"/>'
         '<stop offset="1" stop-color="#240046"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#gs)"/>']
    for _ in range(90):
        x, y = random.randint(0, 1080), random.randint(250, 1150)
        o.append(f'<circle cx="{x}" cy="{y}" r="{random.choice((2, 3, 4))}" fill="#fff" opacity="{random.uniform(.4, .95):.2f}"/>')
    o.append('<rect y="1500" width="1080" height="420" fill="#1b4332"/>')
    return "".join(o)


def bg_sky(c1, c2, seed=1, stars=0, ground=None):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for _ in range(stars):
        x, y = random.randint(0, 1080), random.randint(250, 1900)
        o.append(f'<circle cx="{x}" cy="{y}" r="{random.choice((2, 3, 4, 5))}" fill="#fff" opacity="{random.uniform(.3, .95):.2f}"/>')
    if ground:
        o.append(f'<path d="M0 1560 Q270 1500 540 1550 T1080 1520 L1080 1920 L0 1920 Z" fill="{ground}"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def tree(x, y, k=1.0, col="#2d6a4f", sway=0.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({sway:.1f}) scale({k:.2f})" stroke="#111" stroke-width="7" stroke-linejoin="round">'
            '<rect x="-22" y="-40" width="44" height="120" fill="#7f5539"/>'
            f'<path d="M0 -330 L150 -110 L80 -110 L180 40 L-180 40 L-80 -110 L-150 -110 Z" fill="{col}"/></g>')


def forest(t, y0, rows=3, n=7, k=0.55, seed=3, grow=1.0):
    random.seed(seed)
    o = []
    for r in range(rows):
        for i in range(n):
            x = 70 + i * (940 / (n - 1)) + (r % 2) * 60 + random.randint(-20, 20)
            yy = y0 + r * 110
            col = random.choice(("#2d6a4f", "#40916c", "#1b4332", "#52b788"))
            o.append(tree(x, yy, k * (0.8 + 0.1 * r) * grow, col, 3 * math.sin(t * 2 + i + r)))
    return "".join(o)


def star(x, y, k=1.0, rot=0, col="#ffd60a"):
    pts = []
    for i in range(10):
        r = 60 if i % 2 == 0 else 25
        ang = math.pi / 5 * i - math.pi / 2
        pts.append(f"{r * math.cos(ang):.1f},{r * math.sin(ang):.1f}")
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({k:.2f})">'
            f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="#111" stroke-width="5"/></g>')


def satellite(x, y, k=1.0, rot=0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({k:.2f})" stroke="#111" stroke-width="7">'
            '<rect x="-60" y="-50" width="120" height="100" rx="12" fill="#adb5bd"/>'
            '<rect x="-250" y="-35" width="170" height="70" fill="#4361ee"/><rect x="80" y="-35" width="170" height="70" fill="#4361ee"/>'
            '<line x1="-80" y1="0" x2="-60" y2="0"/><line x1="60" y1="0" x2="80" y2="0"/>'
            '<circle cx="0" cy="70" r="22" fill="#e63946"/></g>')


def scan_beam(x, y, t):
    op = 0.25 + 0.15 * math.sin(t * 6)
    return f'<path d="M{x - 20} {y} L{x - 260} {y + 650} L{x + 260} {y + 650} L{x + 20} {y} Z" fill="#06d6a0" opacity="{op:.2f}"/>'


def galaxy(cx, cy, k, t):
    o = [f'<g transform="translate({cx},{cy}) rotate({t * 12:.1f}) scale({k:.2f})">']
    random.seed(7)
    for arm in range(2):
        for i in range(90):
            a = i * 0.11 + arm * math.pi
            r = 20 + i * 4.4
            x, y = r * math.cos(a), r * math.sin(a) * 0.55
            o.append(f'<circle cx="{x + random.uniform(-14, 14):.0f}" cy="{y + random.uniform(-10, 10):.0f}" r="{random.choice((3, 4, 5))}" fill="#fff" opacity="{random.uniform(.5, 1):.2f}"/>')
    o.append('<ellipse rx="70" ry="40" fill="#ffd166" opacity=".9"/>')
    return "".join(o) + '</g>'


def scale_bal(cx, cy, tilt, t):
    """Balanza: árboles (pesa más) vs estrellas."""
    o = [f'<g transform="translate({cx},{cy})" stroke="#111" stroke-width="8" stroke-linejoin="round">',
         '<path d="M-90 360 L90 360 L30 300 L-30 300 Z" fill="#6c757d"/><rect x="-14" y="-20" width="28" height="320" fill="#adb5bd"/>',
         f'<g transform="rotate({tilt:.1f})"><rect x="-420" y="-34" width="840" height="28" rx="12" fill="#ced4da"/>']
    for side in (-1, 1):
        px = side * 380
        o.append(f'<line x1="{px}" y1="-20" x2="{px - 110}" y2="170"/><line x1="{px}" y1="-20" x2="{px + 110}" y2="170"/>')
        o.append(f'<g transform="rotate({-tilt:.1f} {px} 170)"><path d="M{px - 150} 170 L{px + 150} 170 Q{px} 260 {px - 150} 170 Z" fill="#e9ecef"/>')
        if side < 0:
            for j in range(3):
                o.append(tree(px - 90 + j * 90, 150, 0.38, "#40916c"))
        else:
            o.append(star(px, 120, 0.9, t * 30))
        o.append('</g>')
    o.append('</g>')
    return "".join(o) + '</g>'


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: balanza árboles > estrellas
    tv = wt(W, "Láctea", D * 0.7)
    tilt = -12 * ease(t / 0.8) + 1.5 * math.sin(t * 3)
    out = '<g transform="translate(540,1050) scale(0.82) translate(-540,-1000)">' + scale_bal(540, 1000, tilt, t) + '</g>'
    if t >= tv:
        out += card(540, 1700, ease((t - tv) / 0.3), "ÁRBOLES &gt; ESTRELLAS", "#ffd60a", "#111", 58, 760)
    return out


def s1(t, a, W, D):  # 2015: satélites + medición en el suelo
    ts, tm = wt(W, "satélites", D * 0.5), wt(W, "mediciones", D * 0.8)
    out = forest(t, 1480, rows=3, n=7, k=0.5)
    if t >= ts:
        k = ease((t - ts) / 0.4)
        sx = 300 + 500 * ((t - ts) / max(1, D - ts))
        out += scan_beam(sx, 760, t) + satellite(sx, 700, 0.8 * k, 8 * math.sin(t))
    if t >= tm:
        out += card(540, 1180, ease((t - tm) / 0.3), "~430.000 MEDICIONES", "#fff", "#1b4332", 52, 640)
    out += card(540, 760, ease(t / 0.4), "2015", "#ffd60a", "#111", 66, 260)
    return out


def s2(t, a, W, D):  # 3 billones, x7
    tb, ts = wt(W, "billones", D * 0.3), wt(W, "siete", D * 0.7)
    g = ease(t / 1.2)
    out = forest(t, 1250, rows=5, n=8, k=0.45, seed=9, grow=g)
    if t >= tb:
        out += card(540, 700, ease((t - tb) / 0.3), "3 BILLONES", "#2d6a4f", "#fff", 80, 620)
    if t >= ts:
        k = ease((t - ts) / 0.3)
        out += f'<g transform="translate(860,900) rotate(-10) scale({k:.2f})"><circle r="120" fill="#e63946" stroke="#111" stroke-width="8"/><text y="30" {FONT} font-size="96" text-anchor="middle" fill="#fff">x7</text></g>'
    return out


def s3(t, a, W, D):  # la galaxia
    tc = wt(W, "cuatrocientos", D * 0.6)
    out = galaxy(540, 1000, 1.0 + 0.04 * math.sin(t * 2), t)
    if t >= tc:
        out += card(540, 1650, ease((t - tc) / 0.3), "100.000 - 400.000 MILLONES", "#fff", "#240046", 46, 900)
    return out


def s4(t, a, W, D):  # 30 árboles por estrella
    tt = wt(W, "treinta", D * 0.4)
    out = star(540, 650, 1.6, t * 20)
    n = 30
    for i in range(n):
        if t < tt + i * 0.04:
            break
        r, c = divmod(i, 6)
        out += tree(160 + c * 152, 1000 + r * 150, 0.32 * ease((t - tt - i * 0.04) / 0.2), "#40916c", 4 * math.sin(t * 3 + i))
    if t >= tt:
        out += card(540, 1800, ease((t - tt) / 0.3), "HASTA 30 POR ESTRELLA", "#ffd60a", "#111", 52, 820)
    return out


def s5(t, a, W, D):  # CTA + bucle (vuelve la balanza)
    out = confetti_fall(t, 18, 60)
    out += tree(300, 1400, 0.9, "#95d5b2", 4 * math.sin(t * 2))
    out += person(740, 1580 - abs(math.sin(t * 4)) * 50, 0.8, skin="tan", hair="short", haircol="#3d2b1f",
                  shirt="#2d6a4f", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    out += card(540, 760, ease(t / 0.4), "¿CUÁNTOS HAS PLANTADO?", "#fff", "#1b4332", 50, 900)
    return out


SCENES = [
    dict(bg=bg_split(1), fn=s0, big="#18", h="Más árboles", sub="que estrellas en la galaxia"),
    dict(bg=bg_sky("#8ecae6", "#caf0f8", 2, ground="#95d5b2"), fn=s1, h="Los contaron", sub="con satélites"),
    dict(bg=bg_sky("#d8f3dc", "#95d5b2", 3), fn=s2, h="Tres billones", sub="7 veces más de lo que se creía"),
    dict(bg=bg_sky("#10002b", "#000814", 4, stars=80), fn=s3, h="La Vía Láctea", sub="cientos de miles de millones de estrellas"),
    dict(bg=bg_sky("#03045e", "#1b4332", 5, stars=30), fn=s4, h="Por cada estrella", sub="hasta 30 árboles"),
    dict(bg=bg_sky("#52b788", "#1b4332", 6, ground="#2d6a4f"), fn=s5, h="¿Plantas uno?", sub="Comenta y sígueme"),
]

META = dict(
    title="Hay MÁS árboles en la Tierra que estrellas en el cielo",
    thumb="DATO LOCO #18: ¡3 BILLONES!",
    description="Árboles vs estrellas: en la Tierra hay unos 3 billones de árboles (3,04 billones según un estudio "
                "publicado en Nature en 2015 con satélites y casi 430.000 mediciones sobre el terreno), siete veces "
                "más de lo que se calculaba. En la Vía Láctea hay entre 100.000 y 400.000 millones de estrellas "
                "(NASA). Es decir, entre 7 y 30 árboles por cada estrella. ¿Cuántos has plantado tú? "
                "#shorts #curiosidades #arboles #espacio #datoscuriosos",
    tags=["curiosidades", "árboles", "estrellas", "Vía Láctea", "galaxia", "naturaleza", "espacio", "planeta Tierra",
          "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Cuántos árboles has plantado tú en tu vida? 🌳 Cada año se talan unos 15.000 millones… "
           "Mañana, Dato loco #19. ¡Sígueme para no perdértelo!",
    related="Dato loco #11: Los tiburones son más antiguos que los árboles (0011-tiburones-mas-antiguos-que-arboles)",
)

facts = [
    ("En la Tierra hay unos 3,04 billones (3,04 x 10^12) de árboles; estimación anterior ~400.000 millones (unas 7 veces menos)",
     "Crowther et al., 'Mapping tree density at a global scale', Nature 525:201-205 (2015) (PubMed 26331545); "
     "Yale School of the Environment ('Yale study reveals there are 3 trillion trees on Earth') — consultadas el 19/12/2026",
     "verificado"),
    ("El estudio usó 429.775 mediciones de densidad sobre el terreno + imágenes de satélite y modelos",
     "Nature 2015; PBS NewsHour ('How many trees are on Earth?') — 19/12/2026",
     "verificado"),
    ("La Vía Láctea tiene entre 100.000 y 400.000 millones de estrellas (estimación)",
     "NASA (Science / Universe: 'Milky Way' — 100-400 mil millones); editorial de Nature 525:170 (2015) que compara árboles y estrellas — 19/12/2026",
     "verificado (estimación con margen amplio)"),
    ("Proporción: 3,04 billones / 100.000-400.000 millones = entre ~7,6 y ~30 árboles por estrella; el guion dice 'hasta treinta'",
     "cálculo propio con las cifras anteriores — 19/12/2026",
     "matiz"),
    ("Se talan más de 15.000 millones de árboles al año (comentario fijado)",
     "Nature 2015; Yale 2015 — 19/12/2026",
     "verificado"),
]
