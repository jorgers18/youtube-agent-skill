"""DATO LOCO #22 — El cuerpo humano emite luz visible (1000 veces más débil de lo que ve el ojo). Kobayashi et al., PLoS ONE 2009.

Ganchos candidatos (CRECIMIENTO.md):
  1. "Tu cuerpo brilla en la oscuridad. De verdad."       (esto no debería existir)   <- ELEGIDO
  2. "Ahora mismo estás brillando y no lo ves."           (contradicción)
  3. "¿Por qué una cámara te ve brillar a oscuras?"       (pregunta directa)
Bucle: la última frase acaba en "porque es verdad:" y enlaza con la primera.
"""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #22"

LINES = [
    "Tu cuerpo brilla en la oscuridad. De verdad.",
    "En dos mil nueve, unos científicos japoneses lo grabaron con cámaras ultrasensibles.",
    "Es una luz mil veces más débil de lo que puede ver tu ojo.",
    "Sale de reacciones químicas de tus células, y lo que más brilla es la cara.",
    "Y brillas más hacia las cuatro de la tarde que por la mañana.",
    "¿Ahora te da miedo apagar la luz? Comenta y sígueme, porque es verdad:",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos
def bg_sky(c1, c2, seed=1, dots=0, ground=None):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for _ in range(dots):
        x, y = random.randint(0, 1080), random.randint(250, 1900)
        o.append(f'<circle cx="{x}" cy="{y}" r="{random.choice((3, 4, 6))}" fill="#fff" opacity="{random.uniform(.1, .4):.2f}"/>')
    if ground:
        o.append(f'<path d="M0 1580 Q270 1520 540 1570 T1080 1540 L1080 1920 L0 1920 Z" fill="{ground}"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def glow(x, y, r, k, col="#9bf6ff", face_hot=False):
    """Halo de luz alrededor de una persona (aura que palpita)."""
    o = []
    for i in range(5, 0, -1):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r * 0.55 * (1 + 0.18 * i):.0f}" ry="{r * (1 + 0.12 * i):.0f}" fill="{col}" opacity="{0.07 * k:.2f}"/>')
    if face_hot:
        for i in range(4, 0, -1):
            o.append(f'<circle cx="{x}" cy="{y - r * 0.62:.0f}" r="{70 + 30 * i}" fill="#ffd60a" opacity="{0.12 * k:.2f}"/>')
    return "".join(o)


def camera(x, y, k, t, rec=True):
    blink = (t * 2) % 1 < 0.6
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8">'
            '<rect x="-170" y="-100" width="300" height="200" rx="24" fill="#495057"/>'
            '<path d="M130 -60 L220 -110 L220 110 L130 60 Z" fill="#343a40"/>'
            '<circle cx="-20" cy="0" r="70" fill="#212529"/><circle cx="-20" cy="0" r="40" fill="#4cc9f0"/>'
            '<rect x="-150" y="-150" width="110" height="50" rx="10" fill="#adb5bd"/>'
            + (f'<circle cx="-130" cy="-60" r="14" fill="#ef233c" stroke="none"/>' if rec and blink else '')
            + '</g>')


def eye(x, y, k, t):
    o = (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="10">'
         '<path d="M-260 0 Q0 -190 260 0 Q0 190 -260 0 Z" fill="#fff"/>'
         f'<circle cx="{20 * math.sin(t * 2):.0f}" cy="0" r="95" fill="#3a86ff"/><circle cx="{20 * math.sin(t * 2):.0f}" cy="0" r="45" fill="#111"/>'
         '<line x1="-300" y1="-230" x2="300" y2="230" stroke="#ef233c" stroke-width="30"/></g>')
    return o


def cell(x, y, r, t, i):
    p = 0.5 + 0.5 * math.sin(t * 5 + i)
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r * 1.5:.0f}" fill="#ffd60a" opacity="{0.25 * p:.2f}"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#c77dff" stroke="#111" stroke-width="6"/>'
            f'<circle cx="{x + r * 0.2:.0f}" cy="{y - r * 0.1:.0f}" r="{r * 0.35:.0f}" fill="#7b2cbf" stroke="#111" stroke-width="5"/>'
            f'<circle cx="{x - r * 0.45:.0f}" cy="{y + r * 0.35:.0f}" r="{6 + 6 * p:.0f}" fill="#fff"/>')


def clock(x, y, k, h, m):
    ah, am = math.radians(h * 30 + m * 0.5 - 90), math.radians(m * 6 - 90)
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="10" stroke-linecap="round">'
            '<circle r="170" fill="#fff"/>'
            + "".join(f'<line x1="{140 * math.cos(math.radians(i * 30)):.0f}" y1="{140 * math.sin(math.radians(i * 30)):.0f}" '
                      f'x2="{158 * math.cos(math.radians(i * 30)):.0f}" y2="{158 * math.sin(math.radians(i * 30)):.0f}"/>' for i in range(12))
            + f'<line x1="0" y1="0" x2="{80 * math.cos(ah):.0f}" y2="{80 * math.sin(ah):.0f}" stroke-width="16"/>'
            f'<line x1="0" y1="0" x2="{125 * math.cos(am):.0f}" y2="{125 * math.sin(am):.0f}"/><circle r="12" fill="#111"/></g>')


def dude(x, y, s, a=0.0, face="shock", shirt="#3a86ff"):
    return person(x, y, s, skin="tan", hair="short", haircol="#3d2b1f", shirt=shirt, pants="#22223b",
                  face=face, mouth=a if a > 0.05 else None)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: persona brillando a oscuras
    tv = wt(W, "verdad", D * 0.75)
    k = 0.7 + 0.3 * math.sin(t * 4)
    out = glow(540, 1150, 560, k) + dude(540, 1650, 1.0, a)
    out += card(540, 980, ease(t / 0.35), "TÚ BRILLAS", "#9bf6ff", "#111", 70, 520)
    if t >= tv:
        out += card(540, 1760, ease((t - tv) / 0.3), "¡DE VERDAD!", "#ffd60a", "#111", 60, 520)
    return out


def s1(t, a, W, D):  # Japón 2009: cámara ultrasensible
    tn, tc = wt(W, "nueve", D * 0.25), wt(W, "cámaras", D * 0.7)
    out = glow(330, 1250, 400, 0.4 + 0.3 * math.sin(t * 4)) + dude(330, 1600, 0.7, 0, "smile", "#ffffff")
    out += camera(800, 1120, 0.9, t)
    if t >= tn:
        out += card(540, 720, ease((t - tn) / 0.3), "JAPÓN · 2009", "#fff", "#d62828", 62, 520)
    if t >= tc:
        out += card(540, 1780, ease((t - tc) / 0.3), "CÁMARA ULTRASENSIBLE", "#ffd60a", "#111", 50, 800)
    return out


def s2(t, a, W, D):  # mil veces más débil que lo que ve el ojo
    tm = wt(W, "mil", D * 0.3)
    out = eye(540, 1120, 1.0 + 0.04 * math.sin(t * 3), t)
    if t >= tm:
        k = ease((t - tm) / 0.3)
        out += card(540, 720, k, "1.000 VECES", "#ffd60a", "#111", 76, 600)
        out += card(540, 1640, k, "MÁS DÉBIL DE LO QUE VES", "#fff", "#111", 48, 860)
    return out


def s3(t, a, W, D):  # células y cara
    tq, tc = wt(W, "químicas", D * 0.3), wt(W, "cara", D * 0.8)
    random.seed(4)
    out = ""
    if t < tc:
        for i in range(7):
            out += cell(random.randint(180, 900), random.randint(850, 1500), random.randint(60, 100), t, i)
    else:
        k = ease((t - tc) / 0.4)
        out += glow(540, 1250, 520, 0.6, face_hot=True) + dude(540, 1720, 1.0, a, "joy")
        out += card(540, 1800, k, "LA CARA, LO QUE MÁS", "#ffd60a", "#111", 52, 760)
    if t >= tq:
        out += card(540, 720, ease((t - tq) / 0.3), "REACCIONES QUÍMICAS", "#fff", "#7b2cbf", 52, 760)
    return out


def s4(t, a, W, D):  # máximo hacia las 16:00
    tc, tm = wt(W, "cuatro", D * 0.35), wt(W, "mañana", D * 0.8)
    p = ease(t / max(1, D * 0.45))
    h = 8 + 8 * p
    out = clock(300, 1100, 0.9, h, 0)
    for i, (lab, v) in enumerate((("10h", .35), ("13h", .65), ("16h", 1.0), ("19h", .7))):
        hh = 420 * v * p
        x = 640 + i * 110
        out += (f'<rect x="{x}" y="{1400 - hh:.0f}" width="80" height="{hh:.0f}" rx="12" fill="{"#ffd60a" if lab == "16h" else "#9bf6ff"}" stroke="#111" stroke-width="6"/>'
                f'<text x="{x + 40}" y="1460" {FONT} font-size="38" text-anchor="middle" fill="#fff">{lab}</text>')
    if t >= tc:
        out += card(540, 720, ease((t - tc) / 0.3), "MÁXIMO: 16:00", "#ffd60a", "#111", 62, 600)
    if t >= tm:
        out += card(540, 1700, ease((t - tm) / 0.3), "MÍNIMO: POR LA MAÑANA", "#fff", "#023047", 48, 820)
    return out


def s5(t, a, W, D):  # CTA + bucle (vuelve la persona brillando a oscuras)
    k = 0.7 + 0.3 * math.sin(t * 4)
    out = confetti_fall(t, 22, 40) + glow(540, 1250, 480, k) + dude(540, 1700, 0.85, a, "joy")
    out += card(540, 760, ease(t / 0.4), "¿MIEDO A APAGAR LA LUZ?", "#fff", "#111", 52, 900)
    return out


SCENES = [
    dict(bg=bg_sky("#000814", "#001d3d", 1, dots=40), fn=s0, big="#22", h="Brillas a oscuras", sub="y no lo ves"),
    dict(bg=bg_sky("#0b090a", "#161a1d", 2, dots=20), fn=s1, h="Japón, 2009", sub="lo grabaron"),
    dict(bg=bg_sky("#3a0ca3", "#7209b7", 3, dots=30), fn=s2, h="Invisible", sub="para tu ojo"),
    dict(bg=bg_sky("#240046", "#10002b", 4, dots=30), fn=s3, h="¿De dónde sale?", sub="de tus células"),
    dict(bg=bg_sky("#003566", "#001d3d", 5, dots=20), fn=s4, h="Hora punta", sub="las cuatro de la tarde"),
    dict(bg=bg_sky("#000814", "#14213d", 6, dots=40), fn=s5, h="¿Y tú?", sub="Comenta y sígueme"),
]

META = dict(
    title="Tu cuerpo BRILLA en la oscuridad y no lo ves",
    thumb="DATO LOCO #22: ¡BRILLAS!",
    description="Cuerpo humano que brilla: el cuerpo emite luz visible muy débil, unas mil veces por debajo de lo que "
                "detecta el ojo. Lo grabaron en 2009 investigadores japoneses (Kobayashi, Kikuchi y Okamura, PLoS ONE) "
                "con cámaras ultrasensibles: la cara es lo que más brilla y el máximo llega hacia las 16:00. "
                "¿Ahora te da miedo apagar la luz? "
                "#shorts #cuerpohumano #ciencia #curiosidades #datoscuriosos",
    tags=["cuerpo humano", "bioluminiscencia", "brillar en la oscuridad", "ciencia", "curiosidades del cuerpo",
          "luz", "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Qué otro ser vivo brilla en la oscuridad? 💡 El primero que lo acierte se lleva un corazón. "
           "Mañana, Dato loco #23. ¡Sígueme para no perdértelo!",
    related="Dato loco #3: Naciste con casi cien huesos más (0003-bebe-300-huesos)",
)

facts = [
    ("El cuerpo humano emite luz visible ultradébil, unas 1000 veces más débil que la sensibilidad del ojo humano",
     "Kobayashi, Kikuchi y Okamura, 'Imaging of Ultraweak Spontaneous Photon Emission from Human Body Displaying Diurnal Rhythm', "
     "PLoS ONE 4(7): e6256, 2009 (PMC2707605); Live Science ('Strange! Humans Glow in Visible Light'); National Geographic — consultadas el 21/12/2026",
     "verificado"),
    ("Investigadores japoneses (Tohoku Institute of Technology / Kyoto) con cámaras CCD criogénicas ultrasensibles, en 2009",
     "PLoS ONE 2009; PubMed 19606225 — 21/12/2026",
     "verificado"),
    ("Ligada al metabolismo (radicales libres / reacciones químicas); la cara emite más que el resto del cuerpo",
     "PLoS ONE 2009; Live Science; National Geographic — 21/12/2026",
     "verificado (mecanismo = interpretación de los autores)"),
    ("Mínimo por la mañana, máximo a última hora de la tarde (~16:00)",
     "PLoS ONE 2009 (abstract); Live Science — 21/12/2026",
     "verificado (estudio pequeño: 5 voluntarios)"),
    ("Gráfico de barras de la escena 4: valores ilustrativos, no datos medidos",
     "—", "ilustrativo"),
]
