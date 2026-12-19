"""DATO LOCO #17 — Los ojos de los renos pasan de dorados (verano) a azules (invierno).

Ganchos candidatos (CRECIMIENTO.md):
  1. "Los renos cambian el color de sus ojos."            (contradicción suave)
  2. "¡Los renos tienen los ojos azules solo en invierno!" (esto no debería existir)  <- ELEGIDO
  3. "¿De qué color tiene Rudolf los ojos?"                (pregunta directa)
Bucle: la última frase acaba en "porque en Navidad…" y enlaza con la primera.
"""
import math, random
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #17"

LINES = [
    "¡Los renos tienen los ojos azules solo en invierno!",
    "En verano, el fondo de sus ojos brilla dorado.",
    "Pero en el Ártico el invierno es casi noche total, y sus pupilas pasan meses muy abiertas.",
    "Eso aprieta una capa del ojo que hace de espejo, y su reflejo cambia a azul.",
    "Así atrapan más luz y ven mucho mejor en la oscuridad.",
    "¿De qué color se los pintarías a Rúdolf? Comenta y sígueme, porque en Navidad…",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'
GOLD, BLUE = "#ffb703", "#3a86ff"


# ---------------------------------------------------------------- fondos
def bg_arctic(c1, c2, seed=1, stars=True, sun=False, aurora=False):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    if stars:
        for _ in range(60):
            x, y = random.randint(0, 1080), random.randint(280, 1300)
            o.append(f'<circle cx="{x}" cy="{y}" r="{random.choice((2, 3, 4))}" fill="#fff" opacity="{random.uniform(.4, .9):.2f}"/>')
    if aurora:
        o.append('<path d="M-50 700 Q250 450 540 650 T1130 560 L1130 760 Q820 860 540 820 T-50 900 Z" fill="#06d6a0" opacity=".28"/>'
                 '<path d="M-50 820 Q300 640 560 780 T1130 700 L1130 820 Q800 920 540 900 T-50 980 Z" fill="#80ffdb" opacity=".18"/>')
    if sun:
        o.append('<circle cx="840" cy="520" r="120" fill="#ffd166" opacity=".95"/>')
    o.append('<path d="M0 1500 Q270 1420 540 1480 T1080 1450 L1080 1920 L0 1920 Z" fill="#f1faee"/>'
             '<path d="M0 1600 Q300 1560 600 1610 T1080 1590 L1080 1920 L0 1920 Z" fill="#dbe9f4"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def reindeer(x, y, k=1.0, eye=GOLD, t=0.0, flip=False, glow=0.0):
    """Reno de perfil, estilo dibujo, con ojo de color y brillo opcional."""
    sx = -k if flip else k
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({sx:.2f},{k:.2f})" stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">']
    step = 18 * math.sin(t * 6)
    for lx, ph in ((-150, 1), (-90, -1), (110, -1), (170, 1)):
        o.append(f'<line x1="{lx}" y1="60" x2="{lx + ph * step * 0.5:.0f}" y2="260" stroke="#5e3b1f" stroke-width="30"/>')
    o.append('<ellipse cx="0" cy="20" rx="230" ry="120" fill="#8d5a2b"/>')
    o.append('<ellipse cx="20" cy="60" rx="150" ry="60" fill="#d9b38c" stroke="none"/>')
    o.append('<path d="M150 -30 L230 -230 L330 -190 L260 20 Z" fill="#8d5a2b"/>')      # cuello
    o.append('<ellipse cx="300" cy="-250" rx="110" ry="75" fill="#8d5a2b"/>')            # cabeza
    o.append('<ellipse cx="395" cy="-225" rx="46" ry="40" fill="#5e3b1f"/>')              # hocico
    o.append('<circle cx="420" cy="-238" r="16" fill="#111"/>')
    # cuernas
    o.append('<path d="M260 -310 Q220 -430 150 -470 M222 -398 L170 -380 M200 -440 L230 -500 '
             'M320 -315 Q330 -440 410 -490 M340 -410 L400 -400 M370 -460 L350 -520" fill="none" stroke="#c9a66b" stroke-width="18"/>')
    o.append('<path d="M240 -305 L215 -350 L270 -320 Z" fill="#5e3b1f"/>')                # oreja
    if glow > 0:
        o.append(f'<circle cx="320" cy="-265" r="{60 + 15 * math.sin(t * 6):.0f}" fill="{eye}" opacity="{0.35 * glow:.2f}" stroke="none"/>')
    o.append(f'<circle cx="320" cy="-265" r="26" fill="{eye}"/>')
    o.append('<circle cx="320" cy="-265" r="11" fill="#111" stroke="none"/><circle cx="328" cy="-273" r="5" fill="#fff" stroke="none"/>')
    o.append('<path d="M-225 -10 Q-275 -40 -260 20" fill="#d9b38c"/>')                   # cola
    return "".join(o) + '</g>'


def big_eye(x, y, k, col, pupil=0.35, t=0.0):
    """Ojo en primer plano: iris/reflejo de color y pupila que se abre."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="10">',
         '<path d="M-400 0 Q0 -300 400 0 Q0 300 -400 0 Z" fill="#fff"/>',
         f'<circle r="210" fill="{col}"/>',
         f'<circle r="{210 * pupil:.0f}" fill="#111" stroke="none"/>',
         f'<circle cx="-60" cy="-70" r="34" fill="#fff" stroke="none" opacity=".9"/>',
         '<path d="M-400 0 Q0 -300 400 0" fill="none" stroke-width="18"/>']
    return "".join(o) + '</g>'


def mirror_layer(x, y, k, squeeze, col):
    """Capa-espejo del fondo del ojo: fibras que se aprietan y cambian el color del reflejo."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="6">',
         '<rect x="-380" y="-200" width="760" height="400" rx="40" fill="#1b263b"/>']
    gap = 70 - 38 * squeeze
    n = int(700 / gap)
    for i in range(n):
        xx = -350 + i * gap
        o.append(f'<line x1="{xx:.0f}" y1="-170" x2="{xx:.0f}" y2="170" stroke="{col}" stroke-width="12"/>')
    for side in (-1, 1):  # flechas de presión
        ax = side * (470 - 40 * squeeze)
        o.append(f'<path d="M{ax:.0f} -40 L{ax - side * 70:.0f} 0 L{ax:.0f} 40 Z" fill="#e63946"/>')
    return "".join(o) + '</g>'


def light_rays(cx, cy, t, n=7):
    o = []
    for i in range(n):
        p = (t * 0.7 + i / n) % 1
        x0 = cx - 420 + i * 120
        o.append(f'<line x1="{x0:.0f}" y1="{cy - 600:.0f}" x2="{cx + (x0 - cx) * (1 - p) * 0.3:.0f}" y2="{cy - 600 + 600 * p:.0f}" '
                 f'stroke="#fff3b0" stroke-width="10" stroke-linecap="round" opacity="{0.9 - 0.6 * p:.2f}"/>')
    return "".join(o)


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def mix(c1, c2, p):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{int(a[j] + (b[j] - a[j]) * p):02x}" for j in range(3))


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: reno con ojos azules brillando + ojo grande
    ti = wt(W, "invierno", D * 0.7)
    out = big_eye(540, 1010, 0.85 + 0.03 * math.sin(t * 3), BLUE, 0.45)
    out += reindeer(470, 1480, 0.75, BLUE, t * 0.3, glow=1.0)
    if t >= ti:
        out += card(540, 1760, ease((t - ti) / 0.3), "¡SOLO EN INVIERNO!", "#3a86ff", "#fff", 62, 620)
    return out


def s1(t, a, W, D):  # verano: dorado
    td = wt(W, "dorado", D * 0.7)
    out = reindeer(440, 1330, 0.85, GOLD, t, glow=0.6)
    if t >= td:
        k = ease((t - td) / 0.35)
        out += big_eye(780, 760, 0.45 * k, GOLD, 0.2)
        out += card(540, 1750, k, "VERANO = DORADO", GOLD, "#111", 60, 600)
    return out


def s2(t, a, W, D):  # invierno: noche total, pupila que se abre
    tn, tp = wt(W, "noche", D * 0.3), wt(W, "pupilas", D * 0.6)
    pup = 0.2 + 0.55 * ease((t - tp) / 0.8) if t >= tp else 0.2
    out = big_eye(540, 850, 0.9, mix(GOLD, BLUE, 0.3), pup)
    if t >= tn:
        out += card(540, 1350, ease((t - tn) / 0.3), "ÁRTICO: CASI NOCHE TOTAL", "#fff", "#0b132b", 48, 820)
    if t >= tp:
        out += card(540, 1600, ease((t - tp) / 0.3), "PUPILAS ABIERTAS MESES", "#ffd166", "#111", 48, 820)
    return out


def s3(t, a, W, D):  # capa-espejo apretada: dorado -> azul
    ta, tz = wt(W, "aprieta", D * 0.3), wt(W, "azul", D * 0.8)
    sq = ease((t - ta) / 1.5) if t >= ta else 0.0
    col = mix(GOLD, BLUE, ease((t - tz) / 0.6)) if t >= tz else mix(GOLD, BLUE, 0.2 * sq)
    out = mirror_layer(540, 950, 1.0, sq, col)
    out += card(540, 620, ease(t / 0.4), "CAPA ESPEJO", "#fff", "#111", 60, 480)
    if t >= tz:
        out += big_eye(540, 1500, 0.45 * ease((t - tz) / 0.3), BLUE, 0.5)
    return out


def s4(t, a, W, D):  # ven en la oscuridad
    tl, to = wt(W, "luz", D * 0.3), wt(W, "oscuridad", D * 0.7)
    out = ""
    if t >= tl:
        out += light_rays(560, 1150, t)
    out += reindeer(470, 1380, 0.85, BLUE, t, glow=1.0)
    if t >= to:
        out += card(540, 1770, ease((t - to) / 0.3), "VISIÓN NOCTURNA", "#06d6a0", "#111", 60, 560)
    return out


def s5(t, a, W, D):  # CTA + nariz roja (Rudolf) con ojos azules, bucle
    tr = wt(W, "Rúdolf", D * 0.3)
    out = confetti_fall(t, 17, 60)
    out += reindeer(470, 1350 - abs(math.sin(t * 3)) * 40, 0.85, BLUE, t * 0.5, glow=1.0)
    if t >= tr:
        k = ease((t - tr) / 0.3)
        out += f'<circle cx="{470 + 0.85 * 420:.0f}" cy="{1350 - abs(math.sin(t * 3)) * 40 - 0.85 * 238:.0f}" r="{40 * k:.0f}" fill="#e63946" stroke="#111" stroke-width="6"/>'
        out += card(540, 1770, k, "¿AZULES O DORADOS?", "#fff", "#111", 56, 760)
    return out


SCENES = [
    dict(bg=bg_arctic("#0b132b", "#1c2541", 1, aurora=True), fn=s0, big="#17", h="Ojos AZULES", sub="solo en invierno"),
    dict(bg=bg_arctic("#8ecae6", "#bde0fe", 2, stars=False, sun=True), fn=s1, h="En verano", sub="sus ojos brillan dorados"),
    dict(bg=bg_arctic("#000814", "#001d3d", 3), fn=s2, h="Invierno en el Ártico", sub="meses casi sin luz"),
    dict(bg=bg_arctic("#3c096c", "#10002b", 4, stars=False), fn=s3, h="El espejo del ojo", sub="se aprieta y cambia de color"),
    dict(bg=bg_arctic("#03045e", "#023e8a", 5, aurora=True), fn=s4, h="Más luz", sub="ven mejor en la oscuridad"),
    dict(bg=bg_arctic("#9d0208", "#370617", 6), fn=s5, h="¿De qué color, Rudolf?", sub="Comenta y sígueme"),
]

META = dict(
    title="Los renos cambian el COLOR de sus ojos en invierno",
    thumb="DATO LOCO #17: ¡OJOS AZULES!",
    description="Renos: sus ojos pasan de dorados en verano a azules en invierno. En el Ártico el invierno es casi "
                "noche total; las pupilas se quedan dilatadas durante meses, sube la presión en el ojo y se aprietan "
                "las fibras del tapetum lucidum (la capa que hace de espejo detrás de la retina). Al apretarse, refleja "
                "luz azul en lugar de dorada y el ojo capta mucha más luz (Universidad de Tromsø y UCL, 2013). "
                "¿De qué color le pintarías los ojos a Rudolf? "
                "#shorts #curiosidades #navidad #renos #datoscuriosos",
    tags=["curiosidades", "renos", "ojos de reno", "navidad", "Rudolf", "Ártico", "tapetum lucidum", "animales",
          "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Dorados o azules: de qué color se los pintarías a Rudolf? 👀🦌 Esta noche, Dato loco #18: hay algo en la "
           "Tierra que supera a las estrellas de la galaxia. ¡Sígueme para no perdértelo!",
    related="Dato loco #16: La primera canción en el ESPACIO fue un VILLANCICO (0016-jingle-bells-espacio)",
)

facts = [
    ("El tapetum lucidum de los renos árticos refleja dorado/turquesa en verano y azul intenso en invierno",
     "Stokkan, Jeffery et al., 'Shifting mirrors: adaptive changes in retinal reflections to winter darkness in Arctic "
     "reindeer', Proc. R. Soc. B 2013 (PubMed 24174115); National Geographic (Ed Yong, 29/10/2013); UCL News 2022 — consultadas el 19/12/2026",
     "verificado"),
    ("Causa propuesta: dilatación prolongada de la pupila en la oscuridad invernal -> más presión intraocular -> "
     "fibras de colágeno del tapetum más juntas -> reflejo de longitud de onda más corta (azul)",
     "Proc. R. Soc. B 2013; Science News ('Reindeer eyes change color in winter darkness') — 19/12/2026",
     "verificado (mecanismo propuesto por los autores)"),
    ("El ojo de invierno es más sensible a la luz (ven mejor con poca luz), a costa de algo de nitidez",
     "Proc. R. Soc. B 2013; National Geographic 2013 — 19/12/2026",
     "matiz: algunos medios dicen 'mil veces más'; el guion no da cifra"),
    ("Lo que cambia de color es el reflejo del fondo del ojo (tapetum), no el iris",
     "National Geographic 2013; UCL News 2022 — 19/12/2026",
     "matiz: el guion dice 'el fondo de sus ojos' / 'capa que hace de espejo'"),
]
