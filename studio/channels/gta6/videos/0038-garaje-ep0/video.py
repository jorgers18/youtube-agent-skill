"""EL GARAJE DE LEONIDA — Episodio 0: un garaje vacío.

Serie de comunidad del canal (studio/COMUNIDAD.md, desde el 25/12/2026; estado en channels/gta6/GARAJE.md). Un garaje
animado en una ciudad de neón inventada que crece con los suscriptores del canal; quien comenta aparece como un coche
aparcado con su @ en la matrícula en el episodio siguiente. Estructura copiada del episodio 0 del estadio
(channels/deportes/videos/0034-estadio-ep0), arte nuevo.
A 25/12/2026 el canal tiene 30 suscriptores: garaje vacío con un escúter solitario (guiño al meme "Scooter Bros" del #36).
Metas: 50 portón + primer coche · 100 taller · 250 segunda planta · 500 helipuerto · 1.000 cartel de neón con el nombre
votado · 2.500 yate · 5.000 mansión · 10.000 isla privada. Primera votación: nombre del garaje.
No hay datos externos que verificar.

CRECIMIENTO.md (§11): cartel grande desde el fotograma 0, 5 frases, 18-25 s, primera frase = título.
Ganchos:
  1. "Un garaje que crece con cada suscriptor."           <- ELEGIDO: es el título; se entiende sin saber nada y
     la imagen (garaje vacío + escúter) lo explica en un vistazo.
  2. "Vamos a llenar este garaje... con vosotros."         (calco del estadio; menos claro sin imagen)
  3. "Tu coche puede salir en este garaje."                (promete algo que solo llega si comentas)
Bucle: la última frase acaba en "...suscríbete, porque..." y vuelve al gancho; la escena final es la imagen del gancho
(mismo garaje, mismo cartel); la barra del garaje (cierre del canal, ~2 s) desaparece en los últimos 0,35 s.
Título + portada: "Un garaje que crece con cada suscriptor" (39 car.) + "30/50".

Arte propio: fachada y plazas de garaje dibujadas por nosotros, ciudad de neón inventada, escúter genérico de
dibujos. Sin coches, logotipos, lugares ni personajes de Rockstar.
"""
import math
from art import person
from core import ease, wt

TAG = "EL GARAJE · EP. 0"
SUBS, GOAL = 30, 50

LINES = [
    "Un garaje que crece con cada suscriptor.",
    "Ahora mismo está vacío: solo hay un escúter solitario... y somos treinta.",
    "A los cincuenta ponemos el portón y aparcamos el primer coche; a los cien, el taller.",
    "Y si comentas, tu coche sale en el próximo episodio, con tu arroba en la matrícula.",
    "¿Cómo se llama el garaje? Comenta tu nombre y suscríbete, porque...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
FLOOR = 1180
MECH = dict(skin="tan", hair="short", haircol="#3a2a1a", shirt="#3a86ff", pants="#22223b", cap="#ff4fd8")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


# ------------------------------------------------------------------ fondo propio
def bg_garage(seed=0, sky=("#12002b", "#5a189a")):
    """Ciudad de neón inventada + nave de garaje vacía con plazas pintadas, sin portón."""
    o = (f'<defs><linearGradient id="gs{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/>'
         f'<stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#gs{seed})"/>')
    # rascacielos lejanos con ventanas de neón
    for i, (x, w, h) in enumerate(((0, 130, 420), (140, 100, 560), (250, 150, 380), (700, 120, 520), (830, 110, 640),
                                   (950, 130, 460))):
        o += f'<rect x="{x}" y="{560 - h + 300}" width="{w}" height="{h}" fill="#240046"/>'
        for wy in range(560 - h + 330, 840, 60):
            for wx in range(x + 16, x + w - 20, 36):
                if (wx * 7 + wy * 3 + seed) % 5 < 2:
                    o += f'<rect x="{wx}" y="{wy}" width="16" height="24" fill="{(PINK, CYAN, GOLD)[(wx + wy) % 3]}" opacity=".7"/>'
    # nave del garaje
    o += '<rect x="40" y="620" width="1000" height="580" fill="#2b2d42" stroke="#111" stroke-width="8"/>'
    o += '<rect x="40" y="620" width="1000" height="40" fill="#1b1b2f"/>'
    o += f'<rect x="90" y="690" width="900" height="{FLOOR - 690}" fill="#3d405b"/>'  # hueco sin portón
    o += f'<path d="M90 690 h900" stroke="{CYAN}" stroke-width="8" stroke-dasharray="30 20"/>'  # guía donde irá el portón
    # cartel de neón vacío (el nombre se vota)
    o += (f'<rect x="290" y="545" width="500" height="110" rx="20" fill="#0d0f16" stroke="{PINK}" stroke-width="8" '
          f'opacity=".95"/><text x="540" y="620" {FONT} font-size="50" fill="{PINK}" opacity=".55">GARAJE ????</text>')
    # suelo con plazas pintadas
    o += f'<rect x="0" y="{FLOOR}" width="1080" height="{1920 - FLOOR}" fill="#1b1b2f"/>'
    o += f'<rect x="0" y="{FLOOR}" width="1080" height="10" fill="{PINK}"/>'
    for x in range(40, 1081, 250):
        o += f'<path d="M{x} {FLOOR + 40} L{x - 60} 1900" stroke="#f1f1f1" stroke-width="10" opacity=".75"/>'
    # charco de aceite y luz de neón reflejada
    o += f'<ellipse cx="760" cy="{FLOOR + 520}" rx="90" ry="20" fill="#000" opacity=".35"/>'
    return o


def hook_sign():
    return (f'<g transform="translate(540,1000)"><rect x="-450" y="-170" width="900" height="300" rx="30" fill="#0d0f16" '
            f'stroke="{CYAN}" stroke-width="10" opacity=".93"/>'
            f'<text x="0" y="-60" {FONT} font-size="62" fill="#ffffff">UN GARAJE QUE CRECE</text>'
            f'<text x="0" y="70" {FONT} font-size="96" fill="{PINK}">CONTIGO</text></g>')


# ------------------------------------------------------------------ piezas animadas
def scooter(x, y, s=1.0, col=RED, t=0.0, flip=False):
    """Escúter genérico de dibujos (nuestro dibujo), aparcado y solo."""
    sx = -s if flip else s
    return (f'<g transform="translate({x},{y}) scale({sx:.2f},{s:.2f})">'
            f'<ellipse cx="0" cy="95" rx="190" ry="16" fill="rgba(0,0,0,.35)"/>'
            f'<circle cx="-120" cy="60" r="38" fill="#111"/><circle cx="-120" cy="60" r="14" fill="#aaa"/>'
            f'<circle cx="120" cy="60" r="38" fill="#111"/><circle cx="120" cy="60" r="14" fill="#aaa"/>'
            f'<path d="M-170 40 Q-170 -40 -60 -30 L60 -30 L90 40Z" fill="{col}" stroke="#111" stroke-width="7"/>'
            f'<rect x="-120" y="-55" width="110" height="28" rx="12" fill="#111"/>'
            f'<path d="M80 40 L120 -110" stroke="#111" stroke-width="14" stroke-linecap="round"/>'
            f'<rect x="95" y="-128" width="70" height="18" rx="8" fill="#111"/>'
            f'<circle cx="150" cy="-90" r="14" fill="{GOLD}" stroke="#111" stroke-width="4" '
            f'opacity="{0.6 + 0.4 * abs(math.sin(t * 3)):.2f}"/></g>')


def plate(x, y, txt, s=1.0, col="#ffffff"):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-120" y="-38" width="240" height="76" rx="10" '
            f'fill="{col}" stroke="#111" stroke-width="6"/><rect x="-120" y="-38" width="30" height="76" rx="6" fill="#3a86ff"/>'
            f'<text x="15" y="14" {FONT} font-size="34" fill="#111">{txt}</text></g>')


def ghost_car(x, y, s=0.55, op=0.5, label=None):
    """Silueta punteada de un coche que aún no está (plaza libre)."""
    o = (f'<g transform="translate({x},{y}) scale({s:.2f})" opacity="{op:.2f}" fill="none" stroke="#ffffff" '
         f'stroke-width="9" stroke-dasharray="26 16"><path d="M-260 30 Q-265 -40 -200 -55 L-110 -70 Q-40 -150 60 -145 '
         f'Q150 -140 200 -70 L250 -55 Q275 -30 265 30 Z"/><circle cx="-160" cy="50" r="55"/><circle cx="165" cy="50" r="55"/></g>')
    if label:
        o += plate(x, y + 70, label, 0.8)
    return o


def bar(x, y, w, val, total, k):
    fw = (w - 16) * (val / total) * k
    return (f'<rect x="{x}" y="{y}" width="{w}" height="90" rx="45" fill="#0d0f16" stroke="#ffffff" stroke-width="8"/>'
            f'<rect x="{x + 8}" y="{y + 8}" width="{fw:.0f}" height="74" rx="37" fill="{PINK}"/>'
            f'<text x="{x + w / 2}" y="{y + 64}" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="3" '
            f'paint-order="stroke">{round(val * k)} / {total}</text>')


def ms_icon(kind, x, y, done=False):
    col = LIME if done else "#ffffff"
    g = f'<g transform="translate({x},{y})" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round">'
    if kind == "porton":
        g += '<rect x="-55" y="-35" width="110" height="70" rx="6"/>' + ''.join(
            f'<path d="M-55 {dy} h110"/>' for dy in (-12, 12))
    elif kind == "taller":
        g += '<path d="M-40 30 L25 -35"/><circle cx="35" cy="-40" r="16"/><path d="M-40 30 l-12 6 l6 -12"/>'
    elif kind == "planta":
        g += '<rect x="-50" y="-5" width="100" height="40"/><rect x="-50" y="-45" width="100" height="40"/>'
    elif kind == "heli":
        g += '<circle r="36"/><path d="M-14 -18 v36 M14 -18 v36 M-14 0 h28"/>'
    elif kind == "neon":
        g += '<rect x="-60" y="-30" width="120" height="56" rx="10"/><path d="M-35 0 h70" stroke-dasharray="10 8"/>'
    return g + '</g>'


MILESTONES = [("50", "PORTÓN", "porton"), ("100", "TALLER", "taller"), ("250", "2.ª PLANTA", "planta"),
              ("500", "HELIPUERTO", "heli"), ("1.000", "NEÓN", "neon")]


def card(x, y, w, h, lines, s=1.0, col=GOLD):
    o = (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="28" '
         f'fill="#0d0f16" stroke="{col}" stroke-width="10"/>')
    for txt, dy, fs, c in lines:
        o += f'<text x="0" y="{dy}" {FONT} font-size="{fs}" fill="{c}">{txt}</text>'
    return o + '</g>'


def garage_bar(t, t0, y=1350):
    """Cierre del canal: barra de El Garaje de Leonida + '¡Comenta y tu coche entra en el garaje!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="{PINK}" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">EL GARAJE DE LEONIDA</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="{PINK}"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" '
            f'paint-order="stroke">{SUBS} / {GOAL} · PORTÓN</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="58" fill="{GOLD}">¡COMENTA Y TU COCHE</text>'
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" fill="{GOLD}">ENTRA EN EL GARAJE!</text></g>')


def hook_image(t, a, talk=True):
    o = scooter(540, 1500, 1.15, RED, t)
    o += person(170, 1780, 0.4, face="joy", mouth=m(a) if talk else None,
                hands=((-150, 240), (190, -40 + 30 * math.sin(t * 6))), **MECH)
    return o


# ------------------------------------------------------------------ escenas
def s0(t, a, W, D):  # gancho: cartel y escúter solitario desde el fotograma 0
    o = hook_image(t, a)
    for i in range(4):  # chispas de neón alrededor del escúter
        k = (t * 1.2 + i * 0.25) % 1
        o += (f'<circle cx="{380 + i * 110}" cy="{1380 - k * 220:.0f}" r="10" fill="{(PINK, CYAN, GOLD, LIME)[i]}" '
              f'opacity="{1 - k:.2f}"/>')
    return o


def s1(t, a, W, D):  # garaje vacío, el escúter solo; "30" en grande
    ts = wa(W, ["solitario", "escúter"], D * 0.45)
    tn = wa(W, ["treinta", "30"], D * 0.8)
    o = ghost_car(250, 1700, 0.5, 0.35) + ghost_car(830, 1700, 0.5, 0.35)
    k = ease((t - ts) / 0.4) if t >= ts else 0
    o += scooter(540, 1500, 0.9 + 0.15 * k, RED, t)
    if t >= ts:  # foco que ilumina el escúter
        o += f'<path d="M540 700 L380 1600 L700 1600Z" fill="#fff6bf" opacity="{0.18 * k:.2f}"/>'
    if t >= tn:
        s = 0.3 + 0.7 * ease((t - tn) / 0.3)
        o += card(540, 1000, 560, 300, [("SOMOS", -40, 60, "#ffffff"), ("30", 110, 170, PINK)], s)
    return o


def s2(t, a, W, D):  # barra 30/50 -> portón + primer coche; metas siguientes
    tp = wa(W, ["portón", "porton", "cincuenta"], D * 0.4)
    tt = wa(W, ["taller", "cien"], D * 0.8)
    k = ease(t / 1.2)
    o = bar(90, 610, 900, SUBS, GOAL, k)
    o += (f'<text x="540" y="760" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">'
          f'¡FALTAN {GOAL - round(SUBS * k)} PARA EL PORTÓN!</text>')
    o += '<rect x="40" y="820" width="1000" height="250" rx="26" fill="#0d0f16" opacity=".88"/>'
    for i, (n, lab, kind) in enumerate(MILESTONES):
        x = 140 + i * 200
        lit = (i == 0 and t >= tp) or (i == 1 and t >= tt)
        pop = 1 + 0.25 * max(0, 1 - abs(t - (tp if i == 0 else tt)) * 4) if i < 2 else 1
        o += f'<g transform="translate({x},945) scale({pop:.2f}) translate({-x},-945)">'
        o += ms_icon(kind, x, 900, lit)
        o += f'<text x="{x}" y="990" {FONT} font-size="46" fill="{LIME if lit else GOLD}">{n}</text>'
        o += f'<text x="{x}" y="1040" {FONT} font-size="26" fill="#ffffff">{lab}</text></g>'
    if t >= tp:  # el portón baja (persiana) a medias como avance, y aparece la silueta del primer coche
        p = ease((t - tp) / 0.6)
        o += (f'<rect x="90" y="1090" width="900" height="{90 * p:.0f}" fill="#8d99ae" opacity=".85"/>'
              + ''.join(f'<rect x="90" y="{1090 + j * 22}" width="900" height="4" fill="#5c677d" opacity="{p:.2f}"/>'
                        for j in range(4)))
        o += ghost_car(800, 1650, 0.55, 0.7 * p, "1.º COCHE")
    if t >= tt:
        q = ease((t - tt) / 0.4)
        o += (f'<g transform="translate(250,1560) scale({q:.2f})"><rect x="-130" y="-60" width="260" height="120" rx="16" '
              f'fill="#0d0f16" stroke="{LIME}" stroke-width="6"/><text x="0" y="16" {FONT} font-size="44" fill="{LIME}">'
              f'TALLER</text></g>')
    o += scooter(480, 1750, 0.6, RED, t)
    return o


def s3(t, a, W, D):  # coches del próximo episodio con @ en la matrícula
    tc = wa(W, ["coche"], D * 0.3)
    tm = wa(W, ["matrícula", "matricula", "arroba"], D * 0.8)
    slots = [(270, 1400), (810, 1400), (270, 1750), (810, 1750)]
    tags = ("@tú", "@vice_22", "@tu_nombre", "@neon_99")
    o = ""
    for i, (x, y) in enumerate(slots):
        if t >= tc + i * 0.2:
            k = ease((t - tc - i * 0.2) / 0.4)
            o += ghost_car(x, y, 0.5, 0.35 + 0.45 * k, tags[i] if t >= tm else "????")
    if t < tm:  # plaza libre parpadeando
        p = 0.5 + 0.5 * math.sin(t * 8)
        o += (f'<g transform="translate(540,1580)"><rect x="-90" y="-44" width="180" height="88" rx="14" fill="{GOLD}" '
              f'opacity="{0.6 + 0.4 * p:.2f}" stroke="#111" stroke-width="6"/><text x="0" y="18" {FONT} font-size="44" '
              f'fill="#111">¿TÚ?</text></g>')
    else:
        o += plate(540, 1580, "@tú", 1.3 + 0.08 * math.sin(t * 6), GOLD)
    return o


def s4(t, a, W, D):  # votación + cierre del garaje; bucle: termina en la imagen del gancho
    o = hook_image(t, a)
    tb = max(wa(W, ["suscríbete", "suscribete"], D * 0.6), D - 2.2)
    tc = wa(W, ["Comenta", "comenta"], D * 0.45)
    if t < tb:
        k = ease(t / 0.3)
        cur = "_" if int(t * 3) % 2 else " "
        lines = [("¿CÓMO SE LLAMA", -70, 56, "#ffffff"), ("EL GARAJE?", 0, 56, "#ffffff")]
        if t >= tc:
            lines += [(f"GARAJE {cur}______", 88, 50, GOLD)]
        o += card(540, 1300, 860, 250, lines, 0.4 + 0.6 * k)
    elif t < D - 0.35:
        o += garage_bar(t, tb, y=1350)
    return o


SCENES = [
    dict(bg=bg_garage(0) + hook_sign(), fn=s0, big="30/50", h="Un garaje que crece contigo"),
    dict(bg=bg_garage(1, ("#0b0028", "#3c096c")), fn=s1, h="Hoy: un garaje vacío", sub="y un escúter solitario"),
    dict(bg=bg_garage(2, ("#03045e", "#7209b7")), fn=s2, h="Cada suscriptor = +garaje"),
    dict(bg=bg_garage(3, ("#370617", "#9d0208")), fn=s3, h="¿Comentas? Tu coche entra", sub="con tu @ · episodio 1"),
    dict(bg=bg_garage(0) + hook_sign(), fn=s4, big="30/50", h="Un garaje que crece contigo"),
]

META = dict(
    title="Un garaje que crece con cada suscriptor",
    thumb="30/50",
    description="Empieza EL GARAJE DE LEONIDA: un garaje de neón que construimos entre todos. Hoy está vacío, solo hay "
                "un escúter solitario, y somos 30.\n\nREGLAS:\n"
                "1) Cada suscriptor hace crecer el garaje. Metas: 50 portón y primer coche · 100 taller · 250 segunda "
                "planta · 500 helipuerto · 1.000 cartel de neón con el nombre que elijáis · 2.500 yate · 5.000 mansión · "
                "10.000 isla privada.\n"
                "2) Si comentas, tu coche aparece aparcado en el próximo episodio con tu @ en la matrícula (solo el @, "
                "nada de nombres reales).\n"
                "3) Primera votación: ¿cómo se llama el garaje? Deja tu nombre en los comentarios.\n\n"
                "Arte propio: garaje y ciudad inventados, sin coches, logotipos ni personajes de ningún juego.\n"
                "#shorts #gta6 #garaje #elgarajedeleonida #gtavi",
    tags=["El Garaje de Leonida", "garaje suscriptores", "GTA 6", "GTA VI", "Leonida", "Vice City",
          "comenta y sale tu coche", "shorts GTA 6"],
    pinned="Comenta cómo llamarías al garaje. Los que comentéis tendréis vuestro coche con vuestro @ en el episodio 1",
    related="Easter egg #37: GTA 6 esconde a Messi en un cromo (0037-cromo-de-messi)",
    made_for_kids=False,
)

facts = [
    ("'El Garaje de Leonida' es una serie propia del canal: un garaje animado que crece con los suscriptores; "
     "30 suscriptores a 25/12/2026 (episodio 0)",
     "studio/COMUNIDAD.md (reglas y metas); channels/gta6/GARAJE.md; recuento de suscriptores dado por el dueño "
     "(25/12/2026)",
     "no aplica (serie propia, sin datos externos)"),
]
