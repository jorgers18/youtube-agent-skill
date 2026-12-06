"""CURIOSIDAD #2 — En Venus, un día dura más que un año (y el Sol sale por el oeste)."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #2"

LINES = [
    "¡En este planeta, un día dura más que un año entero!",
    "Hablamos de Venus, el segundo planeta más cercano al Sol.",
    "Tarda doscientos veinticinco días en dar una vuelta completa al Sol.",
    "Pero girar sobre sí mismo le cuesta doscientos cuarenta y tres días.",
    "Y como gira al revés, allí el Sol sale por el oeste.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]


# ---------------------------------------------------------------- dibujos propios
def bg_space(seed=1, top="#0b0c2a", bottom="#24124a", neb="#7b2cbf"):
    random.seed(seed)
    o = [f'<defs><linearGradient id="sp{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient>'
         f'<radialGradient id="nb{seed}"><stop offset="0" stop-color="{neb}" stop-opacity=".45"/>'
         f'<stop offset="1" stop-color="{neb}" stop-opacity="0"/></radialGradient></defs>'
         f'<rect width="1080" height="1920" fill="url(#sp{seed})"/>']
    for _ in range(3):
        o.append(f'<ellipse cx="{random.randint(0, 1080)}" cy="{random.randint(300, 1800)}" rx="{random.randint(300, 500)}" '
                 f'ry="{random.randint(200, 350)}" fill="url(#nb{seed})"/>')
    for _ in range(140):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 1920)}" r="{random.choice((2, 2, 3, 4))}" '
                 f'fill="#fff" opacity="{random.uniform(.3, .9):.2f}"/>')
    return "".join(o)


def bg_venus_ground():
    random.seed(7)
    o = ['<defs><linearGradient id="vsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4a12"/>'
         '<stop offset=".6" stop-color="#e09f3e"/><stop offset="1" stop-color="#f6d58e"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#vsky)"/>']
    for i in range(5):  # nubes ácidas
        y = 300 + i * 170
        o.append(f'<path d="M-50 {y} Q270 {y - 60} 540 {y} T1130 {y}" stroke="#fff3c4" stroke-width="40" fill="none" opacity=".18"/>')
    o.append('<path d="M0 1560 L150 1470 L300 1530 L470 1430 L640 1520 L820 1450 L1080 1540 V1920 H0Z" fill="#8c4a1c"/>'
             '<path d="M0 1660 Q540 1600 1080 1670 V1920 H0Z" fill="#b5651d"/>')
    for _ in range(14):
        x = random.randint(20, 1060); y = random.randint(1700, 1880)
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{random.randint(20, 50)}" ry="{random.randint(10, 22)}" fill="#7a3e14"/>')
    return "".join(o)


def twinkle(t, seed=2, n=18):
    random.seed(seed); o = []
    for _ in range(n):
        x = random.randint(40, 1040); y = random.randint(40, 1880); ph = random.uniform(0, 6)
        k = max(0, math.sin(t * 3 + ph))
        o.append(f'<path d="M{x} {y - 18 * k:.0f} L{x + 5} {y} L{x} {y + 18 * k:.0f} L{x - 5} {y}Z M{x - 18 * k:.0f} {y} L{x} {y + 5} '
                 f'L{x + 18 * k:.0f} {y} L{x} {y - 5}Z" fill="#fff" opacity="{0.4 + 0.6 * k:.2f}"/>')
    return "".join(o)


def venus(x, y, s=1.0, t=0.0, face="smile", mouth=None, spin=0.0, tilt=0):
    """Venus cartoon: bola amarilla con bandas de nubes que se desplazan con `spin` (grados)."""
    o = [f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})">',
         '<defs><clipPath id="vclip"><circle r="200"/></clipPath></defs>',
         '<circle r="230" fill="#ffd166" opacity=".18"/><circle r="200" fill="#f4b942" stroke="#8a5a00" stroke-width="10"/>',
         '<g clip-path="url(#vclip)">']
    off = (spin * 2.2) % 400
    for i, (yy, c, w) in enumerate(((-130, "#f7d488", 40), (-60, "#e09f3e", 30), (20, "#f7d488", 46), (110, "#d68c2a", 34), (170, "#f7d488", 30))):
        for k in (-1, 0, 1):
            dx = off * (1 if i % 2 == 0 else 0.7) + k * 400
            o.append(f'<path d="M{-300 + dx:.0f} {yy} q100 -25 200 0 t200 0" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity=".9"/>')
    o.append('</g><ellipse cx="-80" cy="-110" rx="50" ry="30" fill="#fff" opacity=".3"/>')
    if face == "shock":
        o.append('<circle cx="-65" cy="-10" r="34" fill="#fff" stroke="#222" stroke-width="5"/><circle cx="65" cy="-10" r="34" fill="#fff" stroke="#222" stroke-width="5"/>'
                 '<circle cx="-65" cy="-10" r="12" fill="#222"/><circle cx="65" cy="-10" r="12" fill="#222"/>')
    elif face == "joy":
        o.append('<path d="M-92 -5 q28 -32 56 0 M36 -5 q28 -32 56 0" stroke="#222" stroke-width="10" fill="none" stroke-linecap="round"/>')
    elif face == "tired":
        o.append('<path d="M-92 -10 h56 M36 -10 h56" stroke="#222" stroke-width="10" stroke-linecap="round"/>'
                 '<path d="M-92 8 q28 14 56 0 M36 8 q28 14 56 0" stroke="#222" stroke-width="6" fill="none"/>')
    else:
        o.append('<ellipse cx="-65" cy="-10" rx="22" ry="28" fill="#222"/><ellipse cx="65" cy="-10" rx="22" ry="28" fill="#222"/>'
                 '<circle cx="-57" cy="-20" r="8" fill="#fff"/><circle cx="73" cy="-20" r="8" fill="#fff"/>')
    if mouth is not None:
        h = 10 + 40 * mouth; o.append(f'<ellipse cx="0" cy="{60 + h * 0.2:.0f}" rx="{22 + 6 * mouth:.0f}" ry="{h / 2:.0f}" fill="#7a2a2a" stroke="#222" stroke-width="5"/>')
    elif face == "shock":
        o.append('<ellipse cx="0" cy="70" rx="18" ry="24" fill="#7a2a2a"/>')
    else:
        o.append('<path d="M-30 55 Q0 85 30 55" stroke="#222" stroke-width="8" fill="none" stroke-linecap="round"/>')
    o.append('<ellipse cx="-120" cy="40" rx="26" ry="13" fill="#ff8fa3" opacity=".6"/><ellipse cx="120" cy="40" rx="26" ry="13" fill="#ff8fa3" opacity=".6"/>')
    return "".join(o) + "</g>"


def sun(x, y, s=1.0, t=0.0, face=True):
    o = [f'<g transform="translate({x},{y}) scale({s})"><g transform="rotate({t * 20:.0f})">']
    for i in range(12):
        o.append(f'<path d="M-22 -150 L0 -215 L22 -150Z" fill="#ffb703" transform="rotate({i * 30})"/>')
    o.append('</g><circle r="140" fill="#ffd60a" stroke="#fb8500" stroke-width="10"/>')
    if face:
        o.append('<ellipse cx="-45" cy="-15" rx="14" ry="18" fill="#7a3e00"/><ellipse cx="45" cy="-15" rx="14" ry="18" fill="#7a3e00"/>'
                 '<path d="M-40 40 Q0 70 40 40" stroke="#7a3e00" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return "".join(o) + "</g>"


def earth(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="100" fill="#3a86ff" stroke="#023e8a" stroke-width="8"/>'
            '<path d="M-60 -50 q30 -30 60 -10 q20 30 -10 50 q-40 10 -50 -40Z M20 20 q40 -10 50 20 q-10 40 -50 30Z" fill="#52b788"/>'
            '<ellipse cx="-35" cy="-45" rx="20" ry="12" fill="#fff" opacity=".4"/></g>')


def counter(x, y, s, num, label, col="#ffd166"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-110" width="400" height="220" rx="30" fill="#111" stroke="{col}" stroke-width="10"/>'
            f'<text x="0" y="30" font-family="DejaVu Sans" font-weight="bold" font-size="120" text-anchor="middle" fill="{col}">{num}</text>'
            f'<text x="0" y="85" font-family="DejaVu Sans" font-weight="bold" font-size="36" text-anchor="middle" fill="#fff">{label}</text></g>')


def arrow_arc(cx, cy, r, a0, a1, col="#fff", w=12, rev=False):
    """Arco con punta de flecha de a0 a a1 (grados)."""
    p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    large = 1 if abs(a1 - a0) > 180 else 0; sweep = 0 if rev else 1
    tip = math.radians(a1); tx, ty = (-math.sin(tip), math.cos(tip)) if not rev else (math.sin(tip), -math.cos(tip))
    hx, hy = p1[0] + tx * 30, p1[1] + ty * 30; nx, ny = math.cos(tip) * 20, math.sin(tip) * 20
    return (f'<path d="M{p0[0]:.0f} {p0[1]:.0f} A{r} {r} 0 {large} {sweep} {p1[0]:.0f} {p1[1]:.0f}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{hx:.0f} {hy:.0f} L{p1[0] + nx:.0f} {p1[1] + ny:.0f} L{p1[0] - nx:.0f} {p1[1] - ny:.0f}Z" fill="{col}"/>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # reloj "1 DÍA" crece y supera a "1 AÑO" al decir "más"
    tdia, tmas, tano = wt(W, "día", D * 0.3), wt(W, "más", D * 0.45), wt(W, "año", D * 0.6)
    out = twinkle(t, 1) + venus(540, 1450 + 15 * math.sin(t * 2.5), 0.95, t, spin=t * 10,
                                face="shock" if t >= tano else "smile", mouth=a if a > 0.05 and t < tano else None)
    if t >= tdia:
        grow = 1 + (0.35 * ease((t - tmas) / 0.4) if t >= tmas else 0)
        out += counter(310, 1000, 0.62 * ease((t - tdia) / 0.3) * grow, "1", "DÍA", "#ffd166")
    if t >= tano:
        out += counter(780, 1000, 0.62 * ease((t - tano) / 0.3) * 0.8, "1", "AÑO", "#8ecae6")
        out += f'<text x="545" y="1020" font-family="DejaVu Sans" font-weight="bold" font-size="110" text-anchor="middle" fill="#fff">&gt;</text>'
    return out


def s1(t, a, W, D):  # sol a la izquierda, Mercurio pequeño, Venus entra al decir "Venus" y saluda; "segundo" -> chapa 2
    tv, ts = wt(W, "Venus", D * 0.2), wt(W, "segundo", D * 0.45)
    out = sun(-40, 1250, 1.3, t, face=False)
    out += '<circle cx="290" cy="1250" r="30" fill="#adb5bd" stroke="#495057" stroke-width="5"/>'
    out += '<ellipse cx="-40" cy="1250" rx="330" ry="90" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 14" opacity=".4"/>'
    out += '<ellipse cx="-40" cy="1250" rx="640" ry="180" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 14" opacity=".4"/>'
    x = 1400 - 800 * ease((t - tv) / 0.7) if t >= tv else 1400
    out += venus(x, 1250 + 18 * math.sin(t * 3), 0.85, t, spin=t * 10, face="joy" if t >= ts else "smile",
                 mouth=a if a > 0.05 else None)
    if t >= ts:
        k = ease((t - ts) / 0.3)
        out += (f'<g transform="translate(860,930) scale({k:.2f})"><circle r="90" fill="#ffd166" stroke="#111" stroke-width="8"/>'
                '<text y="45" font-family="DejaVu Sans" font-weight="bold" font-size="130" text-anchor="middle" fill="#111">2</text></g>')
    return out


def s2(t, a, W, D):  # Venus recorre su órbita alrededor del Sol; contador 225 al decir "doscientos"; "completa" -> check
    tn, tc = wt(W, "doscientos", D * 0.25), wt(W, "completa", D * 0.7)
    cx, cy, rx, ry = 540, 1300, 380, 300
    out = sun(cx, cy, 0.7, t)
    out += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#ffd166" stroke-width="5" stroke-dasharray="14 14" opacity=".7"/>'
    p = (t - tn) / max(0.5, D - tn) if t >= tn else 0
    ang = -math.pi / 2 + 2 * math.pi * min(1, p)
    out += venus(cx + rx * math.cos(ang), cy + ry * math.sin(ang), 0.36, t, spin=t * 4, mouth=a if a > 0.05 else None)
    if t >= tn:
        n = int(225 * min(1, p / 0.9))
        out += counter(540, 900, 0.85 * ease((t - tn) / 0.3), str(n), "DÍAS = 1 AÑO", "#8ecae6")
    if t >= tc:
        k = ease((t - tc) / 0.3)
        out += f'<path d="M{880 - 40 * k:.0f} 1700 l40 40 l80 -90" stroke="#06d6a0" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return out


def s3(t, a, W, D):  # Venus gira lentísimo, cansada; contador 243 supera al 225
    tg, tn = wt(W, "girar", D * 0.15), wt(W, "doscientos", D * 0.5)
    spin = (t - tg) * 3 if t >= tg else 0
    out = twinkle(t, 3) + venus(540, 1400, 0.95, t, spin=spin, face="tired", mouth=a if a > 0.05 else None)
    out += arrow_arc(540, 1400, 270, 200, 330, "#fff", 12, rev=False)
    out += counter(300, 1010, 0.62, "225", "1 AÑO", "#8ecae6")
    if t >= tn:
        p = min(1, (t - tn) / max(0.5, D - tn))
        out += counter(780, 1010, 0.62 * ease((t - tn) / 0.3) * (1 + 0.15 * p), str(int(243 * min(1, p / 0.8 + 0.6))), "1 DÍA", "#ffd166")
    return out


def s4(t, a, W, D):  # en la superficie: el Sol asoma por la derecha (OESTE); flecha de giro invertida
    tr, to = wt(W, "revés", D * 0.3), wt(W, "oeste", D * 0.85)
    rise = ease((t - tr) / 1.2) if t >= tr else 0
    out = sun(900, 1560 - 380 * rise, 0.75, t, face=True)
    out += '<path d="M0 1560 L150 1470 L300 1530 L470 1430 L640 1520 L820 1450 L1080 1540 V1920 H0Z" fill="#8c4a1c"/>'
    out += person(330, 1640, 0.5, face="shock" if t >= to else "smile", shirt="#e5e5e5", mouth=a if a > 0.05 and t < to else None,
                  hands=((-160, -130), (160, -130)) if t >= to else None)
    if t >= tr:
        out += arrow_arc(540, 1050, 150, 330, 30, "#ff006e", 14, rev=True)
        out += f'<g transform="translate(540,1050) rotate({-60 * (t - tr):.0f})"><circle r="40" fill="#f4b942" stroke="#8a5a00" stroke-width="6"/></g>'
    if t >= to:
        k = ease((t - to) / 0.3)
        out += (f'<g transform="translate(900,1180) scale({k:.2f})"><rect x="-120" y="-50" width="240" height="100" rx="20" fill="#ff006e"/>'
                '<text y="22" font-family="DejaVu Sans" font-weight="bold" font-size="56" text-anchor="middle" fill="#fff">OESTE</text></g>')
    return out


def s5(t, a, W, D):  # CTA: Venus baila feliz
    return (confetti_fall(t, 11, 80) + twinkle(t, 6)
            + venus(540, 1350 - abs(math.sin(t * 4)) * 120, 1.0, t, spin=t * 30, face="joy",
                    mouth=a if a > 0.05 else None, tilt=8 * math.sin(t * 4))
            + earth(860, 1700, 0.6))


SCENES = [
    dict(bg=bg_space(1), fn=s0, h="Un día", sub="más largo que un AÑO"),
    dict(bg=bg_space(2, "#03071e", "#370617", "#dc2f02"), fn=s1, h="Venus", sub="2.º planeta desde el Sol"),
    dict(bg=bg_space(3, "#001233", "#023e7d", "#0096c7"), fn=s2, big="225", h="días", sub="1 vuelta al Sol = su año"),
    dict(bg=bg_space(4, "#10002b", "#3c096c", "#c77dff"), fn=s3, big="243", h="días", sub="1 vuelta sobre sí misma"),
    dict(bg=bg_venus_ground(), fn=s4, h="Gira al revés", sub="el Sol sale por el oeste"),
    dict(bg=bg_space(9, "#3a0ca3", "#f72585", "#ffd166"), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El planeta donde un día dura más que un año",
    thumb="¡DÍA > AÑO!",
    description="En Venus, una vuelta completa sobre sí mismo tarda unos 243 días terrestres, mientras que una vuelta "
                "alrededor del Sol (su año) dura unos 225. Además gira al revés que casi todos los planetas, así que allí "
                "el Sol sale por el oeste y se pone por el este. ¿A que no lo sabías? "
                "#shorts #curiosidades #venus #espacio #astronomia #ciencia #sabiasque",
    tags=["curiosidades", "venus", "espacio", "astronomía", "planetas", "sistema solar", "día más largo que un año",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Venus es el segundo planeta desde el Sol",
     "NASA Science ('Venus: Facts', science.nasa.gov/venus/facts); Royal Museums Greenwich ('Interesting facts about Venus')",
     "pendiente verificador (fuentes consultadas 2026-12-06)"),
    ("Una órbita de Venus alrededor del Sol (su año) dura unos 225 días terrestres",
     "NASA Science ('Venus: Facts'); NASA Space Place ('All About Venus'); Royal Museums Greenwich",
     "pendiente verificador (fuentes consultadas 2026-12-06)"),
    ("Una rotación de Venus sobre su eje (día sideral) dura unos 243 días terrestres: más que su año",
     "NASA Science ('Venus: Facts'); NASA Space Place ('All About Venus'); Royal Museums Greenwich",
     "pendiente verificador (fuentes consultadas 2026-12-06)"),
    ("Venus gira en sentido retrógrado (de este a oeste), por lo que el Sol sale por el oeste y se pone por el este",
     "NASA Science ('Venus: Facts'); Royal Museums Greenwich ('Interesting facts about Venus')",
     "pendiente verificador (fuentes consultadas 2026-12-06)"),
]
# Nota para el verificador: el "día" del guion es la rotación sideral (243 d). El día solar (de amanecer a amanecer)
# dura unos 117 días terrestres; por eso el guion dice "girar sobre sí mismo" y no "de amanecer a amanecer".
