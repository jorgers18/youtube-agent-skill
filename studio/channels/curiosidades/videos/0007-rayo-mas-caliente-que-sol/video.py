"""CURIOSIDAD #7 — Un rayo calienta el aire unas cinco veces más que la superficie del Sol (y eso es el trueno)."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #7"

LINES = [
    "¡Un rayo está unas cinco veces más caliente que la superficie del Sol!",
    "El aire del rayo llega a unos treinta mil grados; el Sol, a unos cinco mil quinientos.",
    "Ese calor es tan brutal que el aire se expande de golpe, como una explosión.",
    "Y esa explosión de aire es justo el trueno que oyes después del relámpago.",
    "Truco: cuenta los segundos hasta el trueno y divide entre tres: son los kilómetros.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos propios
def bg_storm(seed=1, top="#0d1b2a", bottom="#415a77", ground="#2d3a2e", rain=True):
    """Cielo de tormenta con nubes, lluvia y suelo."""
    random.seed(seed)
    o = [f'<defs><linearGradient id="s{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#s{seed})"/>']
    for _ in range(7):
        cx, cy = random.randint(0, 1080), random.randint(380, 760)
        for dx, r in ((-90, 90), (0, 120), (100, 95)):
            o.append(f'<circle cx="{cx + dx}" cy="{cy}" r="{r}" fill="#1b263b" opacity=".75"/>')
    if rain:
        for _ in range(90):
            x, y = random.randint(0, 1080), random.randint(700, 1900)
            o.append(f'<path d="M{x} {y} l-12 40" stroke="#a9d6e5" stroke-width="3" opacity=".45"/>')
    o.append(f'<path d="M0 1620 Q300 1580 600 1610 T1080 1600 V1920 H0Z" fill="{ground}"/>')
    return "".join(o)


def bg_hot(seed=2):
    """Fondo de calor: degradado naranja-rojo con rayos de luz."""
    o = [f'<defs><linearGradient id="h{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a0ca3"/>'
         f'<stop offset="1" stop-color="#f72585"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#h{seed})"/>']
    for i in range(14):
        ang = i * 360 / 14
        o.append(f'<path d="M540 1300 L{540 + 1600 * math.cos(math.radians(ang)):.0f} {1300 + 1600 * math.sin(math.radians(ang)):.0f} '
                 f'L{540 + 1600 * math.cos(math.radians(ang + 9)):.0f} {1300 + 1600 * math.sin(math.radians(ang + 9)):.0f}Z" fill="#fff" opacity=".05"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def bolt(x, y, s=1.0, op=1.0, col="#fff3b0"):
    """Rayo en zigzag (punta abajo), con halo."""
    d = "M0 0 L-60 220 L10 220 L-50 470 L110 170 L35 170 L90 0Z"
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})" opacity="{op:.2f}">'
            f'<path d="{d}" fill="#ffd60a" opacity=".35" transform="scale(1.15) translate(-5,-10)"/>'
            f'<path d="{d}" fill="{col}" stroke="#ffd60a" stroke-width="10" stroke-linejoin="round"/></g>')


def sun(x, y, r=120, t=0.0, face=True):
    o = [f'<g transform="translate({x:.0f},{y:.0f})">']
    for i in range(12):
        a = math.radians(i * 30 + t * 30)
        o.append(f'<path d="M{(r + 15) * math.cos(a):.0f} {(r + 15) * math.sin(a):.0f} L{(r + 70) * math.cos(a):.0f} {(r + 70) * math.sin(a):.0f}" '
                 'stroke="#ffb703" stroke-width="18" stroke-linecap="round"/>')
    o.append(f'<circle r="{r}" fill="#ffd60a" stroke="#fb8500" stroke-width="10"/>')
    if face:
        o.append(f'<circle cx="{-r * .3:.0f}" cy="{-r * .15:.0f}" r="{r * .1:.0f}" fill="#111"/><circle cx="{r * .3:.0f}" cy="{-r * .15:.0f}" r="{r * .1:.0f}" fill="#111"/>'
                 f'<path d="M{-r * .3:.0f} {r * .3:.0f} Q0 {r * .5:.0f} {r * .3:.0f} {r * .3:.0f}" stroke="#111" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return "".join(o) + "</g>"


def thermo(x, y, k, col, label, value):
    """Termómetro: tubo de 700 px de alto, se llena hasta k (0..1)."""
    h = 560
    o = [f'<rect x="{x - 50}" y="{y - h}" width="100" height="{h}" rx="50" fill="#fff" stroke="#111" stroke-width="8"/>',
         f'<rect x="{x - 32}" y="{y - h * k + 10:.0f}" width="64" height="{h * k:.0f}" rx="32" fill="{col}"/>',
         f'<circle cx="{x}" cy="{y + 40}" r="80" fill="{col}" stroke="#111" stroke-width="8"/>',
         f'<text x="{x}" y="{y + 190}" {FONT} font-size="54" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="3">{label}</text>']
    if k > 0.05:
        o.append(f'<text x="{x}" y="{y - h * k - 20:.0f}" {FONT} font-size="62" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="4">{value}</text>')
    return "".join(o)


def rings(cx, cy, p, n=4, col="#fff"):
    """Ondas de choque que se expanden (p = fase 0..1)."""
    o = []
    for i in range(n):
        q = (p + i / n) % 1
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{40 + 460 * q:.0f}" fill="none" stroke="{col}" stroke-width="{14 * (1 - q) + 2:.0f}" opacity="{1 - q:.2f}"/>')
    return "".join(o)


def boom(x, y, k, txt="¡BUM!"):
    pts = " ".join(f"{(200 if i % 2 == 0 else 120) * math.cos(math.radians(i * 22.5)):.0f},{(150 if i % 2 == 0 else 90) * math.sin(math.radians(i * 22.5)):.0f}" for i in range(16))
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><polygon points="{pts}" fill="#ffd60a" stroke="#111" stroke-width="8"/>'
            f'<text y="22" {FONT} font-size="80" text-anchor="middle" fill="#e63946" stroke="#111" stroke-width="3">{txt}</text></g>')


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # con "rayo" cae el rayo; con "Sol" sale el sol (más pequeño y tranquilo)
    tr, ts = wt(W, "rayo", 0.4), wt(W, "sol", D * 0.8)
    out = ""
    if t >= tr:
        k = ease((t - tr) / 0.25)
        flick = 1.0 if (t - tr) > 0.5 else (0.4 + 0.6 * (int((t - tr) * 20) % 2))
        out += bolt(330, 720, 1.6 * k, flick)
    if t >= ts:
        out += sun(830, 1050, 95 * ease((t - ts) / 0.4) + 1, t)
    out += person(540, 1500, 0.85, skin="tan", hair="short", haircol="#2b1d14", shirt="#ffd60a", pants="#22223b",
                  face="shock" if t >= tr else "smile", mouth=a if a > 0.05 else None,
                  hands=((-150, -60), (150, -60)) if t >= tr else None)
    return out


def s1(t, a, W, D):  # dos termómetros: el del rayo sube con "treinta", el del Sol con "cinco"
    t30, t5 = wt(W, "treinta", D * 0.35), wt(W, "cinco", D * 0.75)
    k1 = 0 if t < t30 else ease((t - t30) / 0.7)
    k2 = 0 if t < t5 else ease((t - t5) / 0.6) * 0.19
    out = thermo(330, 1640, k1, "#e63946", "RAYO", "30 000 °C") + thermo(750, 1640, k2, "#ffb703", "SOL", "5500 °C")
    if t >= t30:
        out += bolt(150, 1560, 0.35)
    if t >= t5:
        out += sun(950, 1690, 45, t, face=False)
    return out


def s2(t, a, W, D):  # rayo en el centro; con "expande" salen ondas; con "explosión" el ¡BUM!
    te, tx = wt(W, "expande", D * 0.5), wt(W, "explosi", D * 0.8)
    out = bolt(540, 820, 1.8, 0.95)
    if t >= te:
        out += rings(560, 1200, (t - te) * 0.9, 5, "#ffd60a")
    if t >= tx:
        out += boom(540, 1550, ease((t - tx) / 0.3) * (1 + 0.05 * math.sin(t * 20)))
    return out


def s3(t, a, W, D):  # persona se tapa los oídos con "trueno"; primero se ve el relámpago y luego llega el sonido
    tt, tl = wt(W, "trueno", D * 0.5), wt(W, "relámpago", D * 0.8)
    out = ""
    if (t * 3) % 2 < 0.25 or t >= tl:
        out += bolt(820, 560, 0.9, 0.9)
    covering = t >= tt
    out += person(380, 1450, 0.85, skin="light", hair="long", haircol="#6d4c41", shirt="#4361ee", pants="#22223b",
                  face="shock" if covering else "smile", mouth=a if a > 0.05 else None,
                  hands=((-95, -150), (95, -150)) if covering else None)
    if covering:
        out += rings(900, 900, (t - tt) * 0.8, 4, "#fff")
        out += boom(780, 1180, ease((t - tt) / 0.3), "¡BRRUM!")
    return out


def s4(t, a, W, D):  # cuenta 1, 2, 3 con "cuenta"; con "divide" aparece "÷ 3"; con "kilómetros" "= 1 km"
    tc, td, tk = wt(W, "cuenta", D * 0.15), wt(W, "divide", D * 0.6), wt(W, "kil", D * 0.85)
    out = bolt(160, 480, 0.6, 0.9)
    out += person(330, 1500, 0.75, skin="tan", hair="curly", haircol="#111", shirt="#06d6a0", pants="#22223b",
                  face="joy" if t >= tk else "smile", mouth=a if a > 0.05 else None,
                  hands=((-140, 60), (150, -170)))
    if t >= tc:
        n = min(3, 1 + int((t - tc) / 0.45))
        for i in range(n):
            out += card(780, 900 + i * 140, ease((t - tc - i * 0.45) / 0.25), f"{i + 1} s", "#fff", "#111", 64, 220)
    if t >= td:
        out += card(780, 1360, ease((t - td) / 0.3), "÷ 3", "#ffd60a", "#111", 70, 220)
    if t >= tk:
        out += card(780, 1520, ease((t - tk) / 0.3), "= 1 km", "#e63946", "#fff", 66, 300)
    return out


def s5(t, a, W, D):  # CTA: persona bota entre confeti, rayitos a los lados
    out = confetti_fall(t, 23, 80)
    for i, cx in enumerate((140, 900)):
        out += bolt(cx, 1150 - abs(math.sin(t * 4 + i)) * 50, 0.6)
    out += person(540, 1460 - abs(math.sin(t * 4)) * 70, 0.85, skin="tan", hair="short", haircol="#2b1d14",
                  shirt="#ffd60a", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    return out


SCENES = [
    dict(bg=bg_storm(1), fn=s0, h="¿Más caliente que el SOL?", sub="un rayo, sí"),
    dict(bg=bg_hot(2), fn=s1, big="x5", h="Rayo vs. Sol", sub="grados, más o menos"),
    dict(bg=bg_storm(3, "#240046", "#7b2cbf", "#3c096c", rain=False), fn=s2, h="El aire explota", sub="se expande de golpe"),
    dict(bg=bg_storm(4, "#03045e", "#0077b6", "#344e41"), fn=s3, h="¡Eso es el trueno!", sub="llega después del relámpago"),
    dict(bg=bg_storm(5, "#1b4332", "#52b788", "#2d6a4f", rain=False), fn=s4, h="Truco de tormenta", sub="segundos ÷ 3 = kilómetros"),
    dict(bg=bg_hot(6) + '<rect width="1080" height="1920" fill="#48cae4" opacity=".35"/>', fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Un rayo está 5 veces más caliente que el Sol",
    thumb="¿MÁS QUE EL SOL?",
    description="El aire del canal de un rayo puede alcanzar unos 30 000 °C, unas cinco veces la temperatura de la "
                "superficie del Sol (unos 5500 °C). Ese calentamiento es tan rápido que el aire se expande de forma "
                "explosiva y crea una onda de choque: el trueno. Truco: cuenta los segundos entre el relámpago y el "
                "trueno y divide entre tres para saber a cuántos kilómetros está la tormenta. ¿A que no lo sabías? "
                "#shorts #curiosidades #ciencia #rayos #tormenta #sol #sabiasque",
    tags=["curiosidades", "rayo", "rayos", "trueno", "tormenta", "sol", "ciencia", "datos curiosos",
          "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("El aire del canal de un rayo puede llegar a unos 50 000 °F (~28 000-30 000 °C), unas cinco veces la superficie del Sol",
     "NOAA / National Weather Service (weather.gov/safety/lightning-temperature; weather.gov/mlb/what_is_lightning: 'hasta 50 000 °F, cinco veces la superficie del Sol'); NOAA NSSL Severe Weather 101 (Lightning); Britannica ('What on Earth is hotter than the Sun?')",
     "verificado 2026-12-09"),
    ("La superficie visible del Sol (fotosfera) está a unos 5500 °C (~5800 K)",
     "NASA (Sun facts / Solar System Exploration); Britannica ('Sun', fotosfera ~5800 K)",
     "verificado 2026-12-09"),
    ("El calentamiento tan rápido hace que el aire se expanda de forma explosiva y forme una onda de choque que oímos como trueno",
     "National Weather Service (weather.gov/safety/lightning-science-thunder); NOAA NESDIS ('What causes lightning and thunder'); UCAR Center for Science Education ('Thunder and Lightning')",
     "verificado 2026-12-09"),
    ("El sonido recorre ~1 km en ~3 s (≈343 m/s): segundos entre relámpago y trueno ÷ 3 = distancia en km (aprox.)",
     "AEMET (consejos ante tormentas / regla de los segundos); National Weather Service (5 s por milla, mismo principio)",
     "verificado 2026-12-09"),
]
