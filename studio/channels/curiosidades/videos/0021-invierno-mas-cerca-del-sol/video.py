"""DATO LOCO #21 — En invierno (hemisferio norte) la Tierra está MÁS CERCA del Sol: perihelio el 3/1/2027.

Ganchos candidatos (CRECIMIENTO.md):
  1. "¡En invierno estamos más cerca del Sol!"                      (contradicción)          <- ELEGIDO
  2. "Hace frío porque estamos lejos del Sol. Falso."               (mito roto)
  3. "¿Por qué hace frío si el Sol está más cerca que nunca?"       (pregunta con conflicto)
Tema del día: 21/12/2026, solsticio de invierno.
Bucle: la última frase acaba en "porque es verdad:" y enlaza con la primera.
"""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #21"

LINES = [
    "¡En invierno estamos más cerca del Sol!",
    "Hoy es el solsticio: el día más corto del año en España.",
    "Y aun así, el tres de enero la Tierra pasa por su punto más cercano al Sol.",
    "Unos cinco millones de kilómetros más cerca que en julio.",
    "El frío lo da la inclinación de la Tierra: el Sol nos llega de lado y menos horas.",
    "¿Tú habrías dicho lo contrario? Comenta y sígueme, porque es verdad:",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos
def bg_sky(c1, c2, seed=1, dots=0, ground=None):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for _ in range(dots):
        x, y = random.randint(0, 1080), random.randint(250, 1900)
        o.append(f'<circle cx="{x}" cy="{y}" r="{random.choice((3, 4, 6))}" fill="#fff" opacity="{random.uniform(.2, .7):.2f}"/>')
    if ground:
        o.append(f'<path d="M0 1580 Q270 1520 540 1570 T1080 1540 L1080 1920 L0 1920 Z" fill="{ground}"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def sun(x, y, r, t, face=True):
    o = [f'<g transform="translate({x:.0f},{y:.0f})">']
    for i in range(12):
        a = i * 30 + t * 20
        o.append(f'<g transform="rotate({a:.1f})"><path d="M{r * 1.08:.0f} -18 L{r * 1.45:.0f} 0 L{r * 1.08:.0f} 18 Z" fill="#ffb703" stroke="#111" stroke-width="6"/></g>')
    o.append(f'<circle r="{r}" fill="#ffd60a" stroke="#111" stroke-width="8"/>')
    if face:
        e = r * 0.28
        o.append(f'<circle cx="{-e:.0f}" cy="{-e * 0.4:.0f}" r="{r * 0.08:.0f}" fill="#111"/><circle cx="{e:.0f}" cy="{-e * 0.4:.0f}" r="{r * 0.08:.0f}" fill="#111"/>'
                 f'<path d="M{-e:.0f} {e * 0.9:.0f} Q0 {e * 1.8:.0f} {e:.0f} {e * 0.9:.0f}" fill="none" stroke="#111" stroke-width="7"/>')
    return "".join(o) + '</g>'


def earth(x, y, r, tilt=23.4, snow=False, spin=0.0):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) rotate({tilt:.1f})">',
         f'<line x1="0" y1="{-r * 1.35:.0f}" x2="0" y2="{r * 1.35:.0f}" stroke="#111" stroke-width="7" stroke-dasharray="14 10"/>',
         f'<clipPath id="ce{int(x)}{int(y)}"><circle r="{r}"/></clipPath>',
         f'<circle r="{r}" fill="#3a86ff" stroke="#111" stroke-width="8"/>',
         f'<g clip-path="url(#ce{int(x)}{int(y)})">']
    for i in range(3):
        cx = ((i * 0.75 + spin) % 2.4 - 1.2) * r
        o.append(f'<ellipse cx="{cx:.0f}" cy="{(-0.25 + i * 0.3) * r:.0f}" rx="{r * 0.35:.0f}" ry="{r * 0.22:.0f}" fill="#52b788"/>')
    if snow:
        o.append(f'<rect x="{-r}" y="{-r}" width="{2 * r}" height="{r * 0.35:.0f}" fill="#fff"/>')
    o.append('</g></g>')
    return "".join(o)


def calendar(x, y, k, top, num, col="#d62828"):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})" stroke="#111" stroke-width="7">'
            '<rect x="-150" y="-150" width="300" height="300" rx="24" fill="#fff"/>'
            f'<path d="M-150 -60 L-150 -126 Q-150 -150 -126 -150 L126 -150 Q150 -150 150 -126 L150 -60 Z" fill="{col}"/>'
            f'<text y="-82" {FONT} font-size="44" text-anchor="middle" fill="#fff" stroke="none">{top}</text>'
            f'<text y="105" {FONT} font-size="150" text-anchor="middle" fill="#111" stroke="none">{num}</text></g>')


def snowflakes(t, n=40, seed=7):
    random.seed(seed)
    o = []
    for _ in range(n):
        x0, sp, r = random.uniform(0, 1080), random.uniform(60, 160), random.choice((5, 7, 9))
        y = (random.uniform(0, 1920) + sp * t) % 1920
        o.append(f'<circle cx="{x0 + 20 * math.sin(t + x0):.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity=".85"/>')
    return "".join(o)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: Tierra nevada pegada al Sol
    tc = wt(W, "cerca", D * 0.6)
    p = ease(t / 1.0)
    out = sun(330, 980, 230, t) + earth(870 - 120 * p, 1000, 150, snow=True, spin=t * 0.3)
    out += snowflakes(t, 30, 1)
    out += card(540, 1450, ease(t / 0.35), "INVIERNO", "#caf0f8", "#023047", 66, 460)
    if t >= tc:
        out += card(540, 1700, ease((t - tc) / 0.3), "¡MÁS CERCA DEL SOL!", "#ffd60a", "#111", 60, 820)
    return out


def s1(t, a, W, D):  # solsticio: el día más corto
    tc = wt(W, "corto", D * 0.6)
    out = calendar(540, 820, ease(t / 0.4), "DICIEMBRE", "21")
    out += sun(540 + 380 * math.cos(math.pi * (0.15 + 0.7 * min(1, t / D))), 1500 - 260 * math.sin(math.pi * (0.15 + 0.7 * min(1, t / D))), 70, t, False)
    out += person(840, 1600, 0.6, skin="light", hair="curly", haircol="#6b4f3a", shirt="#d62828", pants="#22223b",
                  face="sad", mouth=a if a > 0.05 else None)
    if t >= tc:
        out += card(380, 1240, ease((t - tc) / 0.3), "EL DÍA MÁS CORTO", "#fff", "#023047", 54, 640)
    return out


def s2(t, a, W, D):  # órbita: perihelio el 3 de enero
    te, tp = wt(W, "enero", D * 0.4), wt(W, "cercano", D * 0.75)
    ang = math.pi * (1 - 0.9 * ease(t / max(1, D)))
    ex, ey = 540 + 400 * math.cos(ang), 1050 + 260 * math.sin(ang)
    out = (f'<ellipse cx="540" cy="1050" rx="400" ry="260" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="18 14" opacity=".8"/>'
           + sun(400, 1050, 110, t) + earth(ex, ey, 70, spin=t * 0.5))
    if t >= te:
        out += calendar(800, 1420, 0.6 * ease((t - te) / 0.3), "ENERO", "3", "#3a86ff")
    if t >= tp:
        out += card(540, 1700, ease((t - tp) / 0.3), "PUNTO MÁS CERCANO", "#ffd60a", "#111", 56, 760)
    return out


def s3(t, a, W, D):  # 5 millones de km
    tm = wt(W, "millones", D * 0.4)
    out = sun(140, 1000, 260, t, False)
    out += earth(560, 800, 80, spin=t * 0.4) + earth(900, 1260, 80, spin=t * 0.4)
    out += card(560, 660, 0.9, "ENERO", "#3a86ff", "#fff", 50, 260) + card(900, 1110, 0.9, "JULIO", "#d62828", "#fff", 50, 260)
    if t >= tm:
        k = ease((t - tm) / 0.3)
        out += card(540, 1640, k, "-5.000.000 KM", "#ffd60a", "#111", 70, 680)
        out += f'<text x="540" y="1520" {FONT} font-size="44" text-anchor="middle" fill="#fff" opacity="{k:.2f}">147 vs 152 millones de km</text>'
    return out


def s4(t, a, W, D):  # inclinación: el Sol llega de lado
    ti, tl = wt(W, "inclinación", D * 0.3), wt(W, "lado", D * 0.65)
    out = earth(700, 1050, 230, tilt=23.4 * ease(t / 0.8), snow=True, spin=t * 0.2)
    for i in range(5):
        y = 820 + i * 110
        out += f'<line x1="40" y1="{y}" x2="{380 + 40 * math.sin(t * 4 + i):.0f}" y2="{y + 60}" stroke="#ffd60a" stroke-width="12" stroke-linecap="round"/>'
    if t >= ti:
        out += card(540, 680, ease((t - ti) / 0.3), "INCLINADA 23,4°", "#fff", "#023047", 58, 620)
    if t >= tl:
        out += card(540, 1640, ease((t - tl) / 0.3), "SOL DE LADO + MENOS HORAS", "#ffd60a", "#111", 46, 900)
    return out


def s5(t, a, W, D):  # CTA + bucle (vuelve la Tierra nevada junto al Sol)
    out = snowflakes(t, 40, 3) + confetti_fall(t, 21, 50)
    out += sun(320, 1250, 180, t) + earth(800, 1250, 130, snow=True, spin=t * 0.3)
    out += card(540, 760, ease(t / 0.4), "¿TÚ HABRÍAS DICHO LO CONTRARIO?", "#fff", "#023047", 44, 960)
    return out


SCENES = [
    dict(bg=bg_sky("#023047", "#219ebc", 1, dots=60), fn=s0, big="#21", h="Más cerca del Sol", sub="en pleno invierno"),
    dict(bg=bg_sky("#8ecae6", "#caf0f8", 2, ground="#ffffff"), fn=s1, h="Solsticio", sub="21 de diciembre"),
    dict(bg=bg_sky("#03045e", "#0077b6", 3, dots=80), fn=s2, h="Perihelio", sub="3 de enero"),
    dict(bg=bg_sky("#10002b", "#3c096c", 4, dots=70), fn=s3, h="5 millones de km", sub="más cerca que en julio"),
    dict(bg=bg_sky("#001d3d", "#003566", 5, dots=50), fn=s4, h="La culpa", sub="es la inclinación"),
    dict(bg=bg_sky("#023047", "#8ecae6", 6, ground="#ffffff"), fn=s5, h="¿Y tú?", sub="Comenta y sígueme"),
]

META = dict(
    title="Solsticio: en invierno estamos MÁS cerca del Sol",
    thumb="DATO LOCO #21: ¿FRÍO Y CERCA?",
    description="Solsticio de invierno: hoy es el día más corto del año y, aun así, la Tierra está más cerca del Sol "
                "en invierno. El 3 de enero de 2027 pasa por el perihelio, a unos 147 millones de km, frente a unos "
                "152 millones en julio. El frío lo da la inclinación del eje (23,4°): el Sol llega más bajo y menos "
                "horas. ¿Tú habrías dicho lo contrario? "
                "#shorts #solsticio #invierno #curiosidades #datoscuriosos",
    tags=["solsticio de invierno", "solsticio", "invierno", "perihelio", "Sol", "Tierra", "astronomía",
          "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Por qué crees que en Australia ahora es verano? ☀️ Te leo en comentarios. "
           "Esta noche, Dato loco #22. ¡Sígueme para no perdértelo!",
    related="Dato loco #2: En Venus un día dura más que un año (0002-venus-dia-ano)",
)

facts = [
    ("21/12/2026 es el solsticio de diciembre: el día más corto del año en el hemisferio norte (España)",
     "timeanddate.com (December solstice 2026); EarthSky ('December solstice') — consultadas el 21/12/2026",
     "verificado"),
    ("Perihelio de 2027: 3 de enero a las 02:33 UTC (03:33 en Madrid), a unos 147,1 millones de km",
     "EarthSky ('Earth comes closest to sun every year in early January'); timeanddate.com (perihelion/aphelion); "
     "NASA APOD 4/1/2025 (perihelio en enero) — 21/12/2026",
     "verificado"),
    ("Afelio en julio, a unos 152 millones de km: diferencia de unos 5 millones de km",
     "NASA / National Geographic ('What is perihelion'); timeanddate.com — 21/12/2026",
     "verificado"),
    ("Las estaciones se deben a la inclinación del eje (~23,4°), no a la distancia: en invierno el Sol llega más bajo y hay menos horas de luz",
     "NASA Space Place ('What causes the seasons?'); National Geographic — 21/12/2026",
     "verificado"),
    ("Comentario fijado: en el hemisferio sur (Australia) ahora es verano por esa inclinación",
     "NASA Space Place — 21/12/2026",
     "verificado"),
]
