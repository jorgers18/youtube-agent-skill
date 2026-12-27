"""EL GARAJE DE LEONIDA — Episodio 1: el primer coche.

Serie de comunidad del canal (studio/COMUNIDAD.md; estado en channels/gta6/GARAJE.md). Arte y estructura copiados del
episodio 0 (videos/0038-garaje-ep0).
Datos reales (dueño, 27/12/2026): 32 suscriptores (en el ep. 0 eran 30); faltan 18 para la meta de 50 (portón y primer
coche). Primer comentario de la serie: @merysrourlachal, que propuso llamar al garaje "Liones" y pidió un Lamborghini
Huracán. Por la regla de la serie su coche aparca en este episodio con su @ en la matrícula.
El coche es un superdeportivo en cuña verde lima DE DISEÑO PROPIO: sin logotipo, sin nombre de marca, sin las formas
reconocibles de Lamborghini (nada de hexágonos, luces en Y ni toma lateral en triángulo); lleva alerón trasero alto y
una franja rosa del canal. En voz: "un superdeportivo, como pidió" (no se nombra la marca).
El @ no se lee en voz (el TTS lo destrozaría): va en grande en la matrícula y en pantalla.
No hay datos externos que verificar.

CRECIMIENTO.md (§11): cartel grande desde el fotograma 0, 5 frases, 18-25 s, primera frase = título.
Ganchos:
  1. "Ya hay un coche en mi garaje."                        <- ELEGIDO: es el título, se ve en el fotograma 0 (coche
     aparcado bajo el foco + "¡1.er COCHE!") y premia al que comentó.
  2. "El primer comentario ya tiene coche."                  (menos claro para quien no vio el ep. 0)
  3. "Comentó una vez... y ahora tiene un superdeportivo."    (bueno, pero largo)
Bucle: la última frase acaba en "...episodio dos, porque..." y vuelve al gancho; la escena final es la imagen del gancho
(mismo coche, mismo cartel); la barra del garaje desaparece en los últimos 0,35 s.
Título + portada: "Ya hay un coche en mi garaje (32/50)" (36 car.) + "¡1.er COCHE!".

Arte propio: nave de garaje, ciudad de neón inventada, superdeportivo genérico, escúter del ep. 0. Sin coches reales,
logotipos, lugares ni personajes de Rockstar.
"""
import math
from art import person
from core import ease, wt

TAG = "EL GARAJE · EP. 1"
SUBS, GOAL = 32, 50
PREV_SUBS = 30
HANDLE = "@merysrourlachal"
NAME_PROP = "LIONES"

LINES = [
    "Ya hay un coche en mi garaje.",
    "Es del primer comentario de la serie: un superdeportivo, como pidió, con su arroba en la matrícula.",
    "Ya somos treinta y dos: faltan dieciocho para el portón.",
    "Y propuso un nombre: Liones. ¿Liones u otro nombre? Proponed en comentarios.",
    "Comenta y tu coche aparca en el episodio dos, porque...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
CAR_COL = "#a7f432"  # verde lima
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


# ------------------------------------------------------------------ fondo propio (igual que el ep. 0)
def bg_garage(seed=0, sky=("#12002b", "#5a189a")):
    """Ciudad de neón inventada + nave de garaje con plazas pintadas, aún sin portón."""
    o = (f'<defs><linearGradient id="gs{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/>'
         f'<stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#gs{seed})"/>')
    for i, (x, w, h) in enumerate(((0, 130, 420), (140, 100, 560), (250, 150, 380), (700, 120, 520), (830, 110, 640),
                                   (950, 130, 460))):
        o += f'<rect x="{x}" y="{560 - h + 300}" width="{w}" height="{h}" fill="#240046"/>'
        for wy in range(560 - h + 330, 840, 60):
            for wx in range(x + 16, x + w - 20, 36):
                if (wx * 7 + wy * 3 + seed) % 5 < 2:
                    o += f'<rect x="{wx}" y="{wy}" width="16" height="24" fill="{(PINK, CYAN, GOLD)[(wx + wy) % 3]}" opacity=".7"/>'
    o += '<rect x="40" y="620" width="1000" height="580" fill="#2b2d42" stroke="#111" stroke-width="8"/>'
    o += '<rect x="40" y="620" width="1000" height="40" fill="#1b1b2f"/>'
    o += f'<rect x="90" y="690" width="900" height="{FLOOR - 690}" fill="#3d405b"/>'
    o += f'<path d="M90 690 h900" stroke="{CYAN}" stroke-width="8" stroke-dasharray="30 20"/>'
    o += f'<rect x="0" y="{FLOOR}" width="1080" height="{1920 - FLOOR}" fill="#1b1b2f"/>'
    o += f'<rect x="0" y="{FLOOR}" width="1080" height="10" fill="{PINK}"/>'
    for x in range(40, 1081, 250):
        o += f'<path d="M{x} {FLOOR + 40} L{x - 60} 1900" stroke="#f1f1f1" stroke-width="10" opacity=".75"/>'
    o += f'<ellipse cx="760" cy="{FLOOR + 520}" rx="90" ry="20" fill="#000" opacity=".35"/>'
    return o


def hook_sign():
    return (f'<g transform="translate(540,900)"><rect x="-420" y="-110" width="840" height="200" rx="30" fill="#0d0f16" '
            f'stroke="{CYAN}" stroke-width="10" opacity=".93"/>'
            f'<text x="0" y="-30" {FONT} font-size="54" fill="#ffffff">EL PRIMER COCHE</text>'
            f'<text x="0" y="60" {FONT} font-size="70" fill="{PINK}">YA ESTÁ AQUÍ</text></g>')


# ------------------------------------------------------------------ piezas animadas
def scooter(x, y, s=1.0, col=RED, t=0.0, flip=False):
    """Escúter genérico del ep. 0 (nuestro dibujo)."""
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


def plate(x, y, txt, s=1.0, col="#ffffff", fs=34):
    """Matrícula; se ensancha con el texto para que el @ se lea entero."""
    w = max(240, int(len(txt) * fs * 0.66) + 70)
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="{-w / 2}" y="-38" width="{w}" height="76" rx="10" '
            f'fill="{col}" stroke="#111" stroke-width="6"/><rect x="{-w / 2}" y="-38" width="30" height="76" rx="6" '
            f'fill="#3a86ff"/><text x="15" y="{fs // 3 + 2}" {FONT} font-size="{fs}" fill="#111">{txt}</text></g>')


def supercar(x, y, s=1.0, col=CAR_COL, t=0.0, lights=True):
    """Superdeportivo en cuña DE DISEÑO PROPIO (vista lateral, morro a la derecha): sin logos ni rasgos de marca."""
    glow = 0.5 + 0.5 * abs(math.sin(t * 3))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<ellipse cx="0" cy="80" rx="320" ry="22" fill="rgba(0,0,0,.4)"/>'
            f'<ellipse cx="0" cy="70" rx="300" ry="14" fill="{PINK}" opacity="{0.35 * glow:.2f}"/>'  # neón bajo el coche
            # carrocería en cuña: cola alta y recta, morro muy bajo
            f'<path d="M-300 40 L-300 -40 L-200 -60 L-60 -120 L60 -122 L300 -20 L310 30 L290 45 Z" fill="{col}" '
            f'stroke="#111" stroke-width="8" stroke-linejoin="round"/>'
            # cristal: una sola pieza oscura
            f'<path d="M-170 -62 L-55 -110 L55 -112 L170 -62 Z" fill="#1b263b" stroke="#111" stroke-width="5"/>'
            # franja rosa del canal y alerón trasero alto
            f'<path d="M-295 0 L300 0" stroke="{PINK}" stroke-width="14"/>'
            f'<rect x="-330" y="-118" width="120" height="16" rx="6" fill="#111"/>'
            f'<rect x="-285" y="-104" width="12" height="60" fill="#111"/>'
            # faro delantero (rectángulo simple) y piloto trasero
            f'<rect x="270" y="-24" width="34" height="12" rx="4" fill="#fff6bf" opacity="{0.7 + 0.3 * glow:.2f}"/>'
            + (f'<path d="M305 -18 L520 -70 L520 30Z" fill="#fff6bf" opacity=".2"/>' if lights else '')
            + f'<rect x="-306" y="-30" width="14" height="30" rx="4" fill="{RED}"/>'
            # ruedas grandes de radios simples
            + ''.join(f'<circle cx="{wx}" cy="45" r="58" fill="#111"/><circle cx="{wx}" cy="45" r="34" fill="#c0c7d0"/>'
                      f'<circle cx="{wx}" cy="45" r="10" fill="#111"/>' for wx in (-180, 185))
            + '</g>')


def bar(x, y, w, val, total, k):
    fw = (w - 16) * (val / total) * k
    return (f'<rect x="{x}" y="{y}" width="{w}" height="90" rx="45" fill="#0d0f16" stroke="#ffffff" stroke-width="8"/>'
            f'<rect x="{x + 8}" y="{y + 8}" width="{fw:.0f}" height="74" rx="37" fill="{PINK}"/>'
            f'<text x="{x + w / 2}" y="{y + 64}" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="3" '
            f'paint-order="stroke">{round(PREV_SUBS + (val - PREV_SUBS) * k)} / {total}</text>')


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
    """Cierre del canal: barra de El Garaje de Leonida + '¡Comenta y tu coche aparca en el episodio 2!'."""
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
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" fill="{GOLD}">APARCA EN EL EP. 2!</text></g>')


def hook_image(t, a, talk=True):
    """Superdeportivo aparcado bajo el foco, matrícula con el @, mecánico al lado, escúter al fondo."""
    o = f'<path d="M540 700 L230 1660 L850 1660Z" fill="#fff6bf" opacity=".16"/>'
    o += scooter(930, 1270, 0.45, RED, t)
    o += supercar(540, 1480, 1.25, CAR_COL, t)
    o += plate(540, 1665, HANDLE, 1.25, GOLD, fs=40)
    o += person(140, 1860, 0.36, face="joy", mouth=m(a) if talk else None,
                hands=((-150, 240), (190, -40 + 30 * math.sin(t * 6))), **MECH)
    return o


# ------------------------------------------------------------------ escenas
def s0(t, a, W, D):  # gancho: el coche ya está, desde el fotograma 0
    o = hook_image(t, a)
    for i in range(5):  # chispas de neón alrededor del coche
        k = (t * 1.2 + i * 0.2) % 1
        o += (f'<circle cx="{260 + i * 140}" cy="{1360 - k * 240:.0f}" r="10" fill="{(PINK, CYAN, GOLD, LIME, PINK)[i]}" '
              f'opacity="{1 - k:.2f}"/>')
    return o


def s1(t, a, W, D):  # de quién es: matrícula en grande con el @
    tp = wa(W, ["superdeportivo"], D * 0.35)
    tm = wa(W, ["matrícula", "matricula", "arroba"], D * 0.8)
    o = supercar(540, 1560, 1.05 + 0.04 * min(1, max(0, t - tp)), CAR_COL, t)
    o += scooter(170, 1790, 0.4, RED, t, flip=True)
    k = ease(t / 0.35)
    o += card(540, 900, 860, 200, [("1.er COMENTARIO", -12, 58, "#ffffff"), ("DE LA SERIE", 62, 46, CYAN)], 0.4 + 0.6 * k)
    if t >= tp:
        o += (f'<g transform="translate(540,1140) rotate(-3) scale({ease((t - tp) / 0.3):.2f})">'
              f'<rect x="-330" y="-56" width="660" height="112" rx="56" fill="{LIME}" stroke="#111" stroke-width="8"/>'
              f'<text y="20" {FONT} font-size="54" fill="#111">¡SUPERDEPORTIVO!</text></g>')
    s = 1.2 + (0.3 * ease((t - tm) / 0.4) if t >= tm else 0) + (0.04 * math.sin(t * 6) if t >= tm else 0)
    o += plate(540, 1745, HANDLE, s, GOLD, fs=40)
    return o


def s2(t, a, W, D):  # barra 30 -> 32 de 50; faltan 18 para el portón
    tp = wa(W, ["portón", "porton", "dieciocho"], D * 0.6)
    k = ease(t / 1.2)
    o = bar(90, 610, 900, SUBS, GOAL, k)
    o += (f'<text x="540" y="760" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">'
          f'¡FALTAN {GOAL - round(PREV_SUBS + (SUBS - PREV_SUBS) * k)} PARA EL PORTÓN!</text>')
    o += '<rect x="40" y="820" width="1000" height="250" rx="26" fill="#0d0f16" opacity=".88"/>'
    for i, (n, lab, kind) in enumerate(MILESTONES):
        x = 140 + i * 200
        lit = i == 0 and t >= tp
        pop = 1 + 0.25 * max(0, 1 - abs(t - tp) * 4) if i == 0 else 1
        o += f'<g transform="translate({x},945) scale({pop:.2f}) translate({-x},-945)">'
        o += ms_icon(kind, x, 900, lit)
        o += f'<text x="{x}" y="990" {FONT} font-size="46" fill="{LIME if lit else GOLD}">{n}</text>'
        o += f'<text x="{x}" y="1040" {FONT} font-size="26" fill="#ffffff">{lab}</text></g>'
    if t >= tp:  # avance del portón (persiana a medias)
        p = ease((t - tp) / 0.6)
        o += (f'<rect x="90" y="1090" width="900" height="{90 * p:.0f}" fill="#8d99ae" opacity=".85"/>'
              + ''.join(f'<rect x="90" y="{1090 + j * 22}" width="900" height="4" fill="#5c677d" opacity="{p:.2f}"/>'
                        for j in range(4)))
    o += supercar(560, 1560, 0.85, CAR_COL, t, lights=False)
    o += plate(560, 1690, HANDLE, 0.9, GOLD, fs=40)
    o += (f'<g transform="translate(540,1840)"><rect x="-200" y="-50" width="400" height="100" rx="20" fill="{PINK}" '
          f'stroke="#111" stroke-width="6"/><text y="22" {FONT} font-size="60" fill="#fff">+{SUBS - PREV_SUBS} SUBS</text></g>')
    return o


def s3(t, a, W, D):  # votación del nombre: primera propuesta LIONES
    tl = wa(W, ["Liones"], D * 0.3)
    to = wa(W, ["otro", "Proponed"], D * 0.6)
    k = ease(t / 0.3)
    o = card(540, 820, 900, 170, [("¿CÓMO SE LLAMA", -10, 56, "#ffffff"), ("EL GARAJE?", 58, 50, CYAN)], 0.4 + 0.6 * k)
    if t >= tl:  # cartel de neón provisional con la propuesta (parpadeo)
        q = ease((t - tl) / 0.35)
        fl = 0.75 + 0.25 * (1 if int(t * 7) % 5 else 0)
        o += (f'<g transform="translate(540,1080) scale({q:.2f})"><rect x="-420" y="-120" width="840" height="240" rx="30" '
              f'fill="#0d0f16" stroke="{PINK}" stroke-width="12"/>'
              f'<text y="-40" {FONT} font-size="40" fill="#ffffff">GARAJE</text>'
              f'<text y="80" {FONT} font-size="130" fill="{PINK}" opacity="{fl:.2f}" stroke="#fff" stroke-width="2">'
              f'{NAME_PROP}</text></g>')
        o += plate(540, 1260, "propuesto por " + HANDLE, 0.85 * q, "#ffffff", fs=34)
    if t >= to:
        r = ease((t - to) / 0.35)
        o += (f'<g transform="translate(540,1440) scale({r:.2f})"><rect x="-430" y="-60" width="400" height="120" rx="24" '
              f'fill="{LIME}" stroke="#111" stroke-width="8"/><text x="-230" y="20" {FONT} font-size="56" fill="#111">'
              f'{NAME_PROP}</text><rect x="30" y="-60" width="400" height="120" rx="24" fill="{GOLD}" stroke="#111" '
              f'stroke-width="8"/><text x="230" y="20" {FONT} font-size="56" fill="#111">¿OTRO?</text></g>')
    o += supercar(540, 1740, 0.7, CAR_COL, t, lights=False)
    return o


def s4(t, a, W, D):  # cierre del garaje; bucle: termina en la imagen del gancho
    o = hook_image(t, a)
    tb = max(wa(W, ["Comenta", "comenta"], D * 0.1), 0.0)
    if t < D - 0.35:
        o += garage_bar(t, tb, y=1050)
    return o


SCENES = [
    dict(bg=bg_garage(0) + hook_sign(), fn=s0, big="¡1.er COCHE!", h="Ya hay un coche en mi garaje"),
    dict(bg=bg_garage(1, ("#0b0028", "#3c096c")), fn=s1, h="Un superdeportivo", sub="como pidió · con su @"),
    dict(bg=bg_garage(2, ("#03045e", "#7209b7")), fn=s2, h="Somos 32", sub="faltan 18 para el portón"),
    dict(bg=bg_garage(3, ("#370617", "#9d0208")), fn=s3, h="¿Liones u otro nombre?", sub="proponed en comentarios"),
    dict(bg=bg_garage(0) + hook_sign(), fn=s4, big="¡1.er COCHE!", h="Ya hay un coche en mi garaje"),
]

META = dict(
    title="Ya hay un coche en mi garaje (32/50)",
    thumb="¡1.er COCHE!",
    description="Episodio 1 de EL GARAJE DE LEONIDA, el garaje de neón que construimos entre todos. Ya aparca el primer "
                "coche: un superdeportivo, como pidió @merysrourlachal, el primer comentario de la serie, con su @ en "
                "la matrícula. Somos 32 (en el episodio 0 éramos 30): faltan 18 para el portón.\n\nREGLAS:\n"
                "1) Cada suscriptor hace crecer el garaje. Metas: 50 portón y primer coche · 100 taller · 250 segunda "
                "planta · 500 helipuerto · 1.000 cartel de neón con el nombre que elijáis · 2.500 yate · 5.000 mansión · "
                "10.000 isla privada.\n"
                "2) Si comentas, tu coche aparece aparcado en el próximo episodio con tu @ en la matrícula (solo el @, "
                "nada de nombres reales).\n"
                "3) Votación abierta: ¿cómo se llama el garaje? Primera propuesta: LIONES (de @merysrourlachal). "
                "¿Liones u otro nombre? Proponed en comentarios.\n\n"
                "Arte propio: garaje, ciudad y coche inventados, sin marcas, logotipos ni personajes de ningún juego.\n"
                "#shorts #gta6 #garaje #elgarajedeleonida #gtavi",
    tags=["El Garaje de Leonida", "garaje suscriptores", "GTA 6", "GTA VI", "Leonida", "Vice City",
          "comenta y sale tu coche", "superdeportivo", "shorts GTA 6"],
    pinned="¿El garaje se llama Liones? Vota o propón otro. Y comenta: tu coche aparca en el episodio 2",
    related="Un garaje que crece con cada suscriptor (0038-garaje-ep0)",
    made_for_kids=False,
)

facts = [
    ("'El Garaje de Leonida' es una serie propia del canal; 32 suscriptores a 27/12/2026 (30 en el ep. 0); faltan 18 "
     "para la meta de 50",
     "recuento de suscriptores dado por el dueño (27/12/2026); channels/gta6/GARAJE.md", "verificado"),
    ("@merysrourlachal fue el primer comentario de la serie: propuso el nombre 'Liones' y pidió un superdeportivo "
     "(un Lamborghini Huracán; en el vídeo, diseño propio sin marca)",
     "comentarios pasados por el dueño (27/12/2026)", "verificado"),
]
