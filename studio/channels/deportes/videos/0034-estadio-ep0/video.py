"""EL ESTADIO DE LA AFICIÓN — Episodio 0: empieza la obra.

Serie propia del canal (idea del dueño, 22/12/2026; reglas en channels/deportes/ESTADIO.md). Un estadio animado que
crece con los suscriptores del canal; quien comenta sale con su @ en la grada del episodio siguiente.
A 22/12/2026 el canal tiene 32 suscriptores: solar vacío + primera piedra. Metas: 50 césped · 100 porterías y
banquillos · 250 primera grada · 500 focos · 1.000 marcador con el nombre votado (...10.000 estadio lleno).
No hay datos históricos que verificar.

CRECIMIENTO.md (sección 11): cartel grande desde el fotograma 0, 5 frases, ~20-23 s, primera frase = promesa del título.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Vamos a construir un estadio... con vosotros."        31  <- ELEGIDO: lo pidió el dueño; el "con vosotros"
     mete al espectador dentro desde la primera palabra, y el bucle cierra con "...porque" -> "Vamos a construir...".
  2. "Cada suscriptor pone un ladrillo de este estadio."     32  (más largo, se entiende peor sin imagen)
  3. "¿Y si construimos un estadio entre todos?"             33  (pregunta débil, sin compromiso)
Bucle: la última frase acaba en "...suscríbete, porque..." y vuelve al gancho; la escena final es la imagen del gancho
(mismo solar con el mismo cartel); la tarjeta de votación desaparece en los últimos 0,35 s.
Título + portada (title.py): "Un estadio que crece con cada suscriptor" (40 car., 90/100) + "32/50".
"""
import math
from art import person
from core import ease, wt

TAG = "EL ESTADIO · EP. 0"

LINES = [
    "Vamos a construir un estadio... con vosotros.",
    "Ahora mismo hay un solar vacío, una primera piedra... y somos treinta y dos.",
    "Cada suscriptor lo hace crecer: a los cincuenta ponemos el césped; a los cien, las porterías.",
    "Y si comentas, sales sentado en la grada del próximo episodio, con tu arroba.",
    "¿Cómo se llama el estadio? Comenta tu nombre y suscríbete, porque...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
GROUND = 1180

# Obreros genéricos con casco (cap) y chaleco naranja.
OB1 = dict(skin="tan", hair="short", haircol="#3a2a1a", shirt="#ff7a00", pants="#2b3a55", cap="#ffd60a")
OB2 = dict(skin="dark", hair="buzz", haircol="#111111", shirt="#ff7a00", pants="#2b3a55", cap="#ffd60a")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


# ------------------------------------------------------------------ fondos propios
def fence(x0, x1, y):
    o = ""
    for x in range(x0, x1, 120):
        o += (f'<rect x="{x}" y="{y - 110}" width="112" height="110" fill="#ffffff" stroke="#333" stroke-width="4"/>'
              f'<path d="M{x} {y - 110} l40 0 l-40 40 Z M{x + 40} {y - 110} l40 0 l-80 80 l0 -40 Z M{x + 112} {y - 70} '
              f'l0 40 l-72 72 l-40 0 Z" fill="#ff5a1f"/><rect x="{x + 10}" y="{y}" width="14" height="22" fill="#444"/>'
              f'<rect x="{x + 88}" y="{y}" width="14" height="22" fill="#444"/>')
    return o


def crane(x, y, h=900):
    o = f'<g stroke="#e0a800" stroke-width="10" fill="none">'
    o += f'<line x1="{x - 30}" y1="{y}" x2="{x - 30}" y2="{y - h}"/><line x1="{x + 30}" y1="{y}" x2="{x + 30}" y2="{y - h}"/>'
    for yy in range(y, y - h, -70):
        o += f'<line x1="{x - 30}" y1="{yy}" x2="{x + 30}" y2="{yy - 70}"/>'
    o += (f'<line x1="{x - 160}" y1="{y - h}" x2="{x + 560}" y2="{y - h}"/><line x1="{x - 160}" y1="{y - h + 50}" '
          f'x2="{x + 560}" y2="{y - h + 50}"/>')
    for xx in range(x - 160, x + 560, 60):
        o += f'<line x1="{xx}" y1="{y - h + 50}" x2="{xx + 60}" y2="{y - h}"/>'
    o += '</g>'
    o += f'<rect x="{x - 200}" y="{y - h - 10}" width="90" height="90" fill="#555"/>'
    o += f'<rect x="{x + 40}" y="{y - h + 50}" width="80" height="70" fill="#ffd60a" stroke="#333" stroke-width="5"/>'
    return o


def bg_solar(grass=False, seed=0, sky=("#7ec8f0", "#d6f0ff")):
    o = (f'<defs><linearGradient id="sk{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/>'
         f'<stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sk{seed})"/>')
    # ciudad lejana
    for i, (x, w, h) in enumerate(((0, 140, 260), (150, 110, 340), (270, 160, 220), (650, 120, 300), (780, 150, 380),
                                   (940, 140, 250))):
        o += f'<rect x="{x}" y="{GROUND - 110 - h}" width="{w}" height="{h}" fill="#a9c3d6"/>'
    o += crane(130, GROUND - 110, 560)
    o += fence(-20, 1100, GROUND)
    o += f'<rect x="0" y="{GROUND + 22}" width="1080" height="{1920 - GROUND}" fill="{"#2f8a3a" if grass else "#a0703f"}"/>'
    if grass:
        for i in range(0, 760, 110):
            o += f'<rect x="0" y="{GROUND + 22 + i}" width="1080" height="55" fill="#34983f"/>'
    else:
        for i in range(26):
            cx, cy = (i * 197) % 1060 + 10, GROUND + 60 + (i * 131) % 640
            o += f'<ellipse cx="{cx}" cy="{cy}" rx="{18 + i % 3 * 8}" ry="8" fill="#8a5d30"/>'
        o += f'<path d="M760 {GROUND + 330} q90 -110 180 0 Z" fill="#c08a4f"/>'  # montón de arena
    return o


def hook_sign():
    return (f'<g transform="translate(540,560)"><rect x="-470" y="-260" width="940" height="470" rx="34" fill="#0d0f16" '
            f'stroke="#ffd60a" stroke-width="12"/><rect x="-470" y="-260" width="940" height="40" fill="#ffd60a"/>'
            f'<path d="M-470 -220 h940" stroke="#111" stroke-width="40" stroke-dasharray="50 50"/>'
            f'<text x="0" y="-110" {FONT} font-size="70" fill="#ffffff">VAMOS A CONSTRUIR</text>'
            f'<text x="0" y="40" {FONT} font-size="128" fill="#ffd60a">UN ESTADIO</text>'
            f'<text x="0" y="160" {FONT} font-size="86" fill="#ffffff">…CON VOSOTROS</text></g>'
            f'<line x1="300" y1="770" x2="300" y2="{GROUND - 100}" stroke="#555" stroke-width="18"/>'
            f'<line x1="780" y1="770" x2="780" y2="{GROUND - 100}" stroke="#555" stroke-width="18"/>')


# ------------------------------------------------------------------ piezas animadas
def stone(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-90" y="-70" width="180" height="110" rx="10" '
            f'fill="#b9b2a6" stroke="#5b5348" stroke-width="7"/><text x="0" y="8" {FONT} font-size="30" fill="#3b352d">'
            f'1.ª PIEDRA</text><text x="0" y="36" {FONT} font-size="22" fill="#3b352d">2026</text></g>')


def hook_rope(t, y_end):
    sw = 14 * math.sin(t * 2.2)
    return f'<line x1="420" y1="{GROUND - 620}" x2="{420 + sw:.0f}" y2="{y_end:.0f}" stroke="#333" stroke-width="5"/>', sw


def bar(x, y, w, val, total, k, label=True):
    fw = (w - 16) * (val / total) * k
    o = (f'<rect x="{x}" y="{y}" width="{w}" height="90" rx="45" fill="#0d0f16" stroke="#ffffff" stroke-width="8"/>'
         f'<rect x="{x + 8}" y="{y + 8}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>')
    if label:
        o += (f'<text x="{x + w / 2}" y="{y + 64}" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="3" '
              f'paint-order="stroke">{round(val * k)} / {total}</text>')
    return o


def ms_icon(kind, x, y, done=False):
    col = "#3ddc97" if done else "#ffffff"
    g = f'<g transform="translate({x},{y})" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round">'
    if kind == "cesped":
        g += ''.join(f'<path d="M{dx} 30 l-10 -50 M{dx} 30 l10 -45"/>' for dx in (-40, -10, 20, 50))
    elif kind == "porteria":
        g += '<path d="M-55 35 V-30 H55 V35"/><path d="M-55 -30 l20 20 h70 l20 -20" stroke-width="4"/>'
    elif kind == "grada":
        g += '<path d="M-60 35 h40 v-22 h40 v-22 h40 v-22"/>'
    elif kind == "focos":
        g += '<path d="M0 35 V-10"/><rect x="-35" y="-40" width="70" height="32" rx="6"/>'
    elif kind == "marcador":
        g += '<rect x="-55" y="-35" width="110" height="60" rx="8"/><path d="M0 25 v12"/>'
    return g + '</g>'


MILESTONES = [("50", "CÉSPED", "cesped"), ("100", "PORTERÍAS", "porteria"), ("250", "GRADA", "grada"),
              ("500", "FOCOS", "focos"), ("1.000", "MARCADOR", "marcador")]


def card(x, y, w, h, lines, s=1.0, col="#ffd60a"):
    o = (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="28" '
         f'fill="#0d0f16" stroke="{col}" stroke-width="10"/>')
    for txt, dy, fs, c in lines:
        o += f'<text x="0" y="{dy}" {FONT} font-size="{fs}" fill="{c}">{txt}</text>'
    return o + '</g>'


def workers(t, a, talk=0, wave=True):
    """Dos obreros abajo; `talk` indica cuál mueve la boca."""
    hy = -40 + 30 * math.sin(t * 6)
    o = person(270, 1560, 0.4, face="joy", mouth=m(a) if talk == 0 else None,
               hands=((-150, 240), (190, hy)) if wave else None, **OB1)
    o += person(810, 1560, 0.4, face="smile", flip=True, mouth=m(a) if talk == 1 else None, **OB2)
    return o


# ------------------------------------------------------------------ escenas
def s0(t, a, W, D):  # gancho: el cartel está en el fondo desde el fotograma 0
    o = stone(540, 1400, 1.1) + workers(t, a)
    tv = wa(W, ["vosotros"], D * 0.6)
    if t >= tv:  # corazones que suben al decir "vosotros"
        for i in range(5):
            k = (t - tv) * 1.4 - i * 0.18
            if 0 < k < 1.6:
                yy = 1400 - k * 400
                o += (f'<path transform="translate({200 + i * 170},{yy:.0f}) scale(1.6)" d="M0 10 C-20 -10 -10 -25 0 -12 '
                      f'C10 -25 20 -10 0 10Z" fill="#ff2d55" opacity="{max(0, 1 - k / 1.6):.2f}"/>')
    return o


def s1(t, a, W, D):  # solar vacío, la piedra baja y se posa; "32" en grande
    tp = wa(W, ["piedra"], D * 0.45)
    tn = wa(W, ["treinta", "32"], D * 0.75)
    k = ease((t - tp) / 0.6) if t >= tp else 0
    sy = 640 + k * 760
    line, sw = hook_rope(t, sy - 80)
    o = (line if k < 1 else "") + stone(420 + sw * (1 - k), sy, 1.1)
    if k >= 1:
        o += ''.join(f'<circle cx="{420 + dx}" cy="{1440 - 20 * ((t - tp) % 0.8)}" r="{10 + abs(dx) // 20}" '
                     f'fill="#c08a4f" opacity=".6"/>' for dx in (-90, -40, 50, 100))
    o += person(820, 1580, 0.4, face="joy", flip=True, mouth=m(a), pose="celebrate" if t >= tn else "stand", **OB2)
    if t >= tn:
        s = 0.3 + 0.7 * ease((t - tn) / 0.3)
        o += card(540, 820, 560, 300, [("SOMOS", -40, 60, "#ffffff"), ("32", 110, 170, "#ffd60a")], s)
    return o


def s2(t, a, W, D):  # barra 32/50 -> césped; metas siguientes
    tc = wa(W, ["césped", "cesped"], D * 0.45)
    tp = wa(W, ["porterías", "porterias", "cien"], D * 0.75)
    k = ease(t / 1.2)
    o = bar(90, 610, 900, 32, 50, k)
    o += (f'<text x="540" y="760" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">'
          f'¡FALTAN {50 - round(32 * k)} PARA EL CÉSPED!</text>')
    # tira de metas
    o += '<rect x="40" y="820" width="1000" height="250" rx="26" fill="#0d0f16" opacity=".85"/>'
    for i, (n, lab, kind) in enumerate(MILESTONES):
        x = 140 + i * 200
        lit = (i == 0 and t >= tc) or (i == 1 and t >= tp)
        pop = 1 + 0.25 * max(0, 1 - abs(t - (tc if i == 0 else tp)) * 4) if i < 2 else 1
        o += f'<g transform="translate({x},945) scale({pop:.2f}) translate({-x},-945)">'
        o += ms_icon(kind, x, 900, lit)
        o += f'<text x="{x}" y="990" {FONT} font-size="46" fill="{"#3ddc97" if lit else "#ffd60a"}">{n}</text>'
        o += f'<text x="{x}" y="1040" {FONT} font-size="27" fill="#ffffff">{lab}</text></g>'
    # el césped se extiende sobre el solar
    if t >= tc:
        g = ease((t - tc) / 0.8)
        o += f'<rect x="{540 - 540 * g:.0f}" y="{GROUND + 22}" width="{1080 * g:.0f}" height="{1920 - GROUND}" fill="#2f8a3a"/>'
        for i in range(0, 760, 110):
            o += f'<rect x="{540 - 540 * g:.0f}" y="{GROUND + 22 + i}" width="{1080 * g:.0f}" height="55" fill="#34983f"/>'
    if t >= tp:  # porterías de prueba (silueta)
        p = ease((t - tp) / 0.4)
        o += (f'<g opacity="{0.9 * p:.2f}" stroke="#ffffff" stroke-width="12" fill="none" stroke-dasharray="26 14">'
              f'<path d="M420 1330 V1230 H660 V1330"/></g>')
    o += stone(540, 1420, 1.0)
    o += workers(t, a, talk=0, wave=False)
    return o


def stands_people(t, seats):
    o = ""
    for i, (x, y, tag) in enumerate(seats):
        bob = 6 * math.sin(t * 5 + i)
        o += person(x, y + bob, 0.3, face="joy" if i % 2 else "smile",
                    skin=("light", "tan", "brown", "dark")[i % 4], hair=("short", "curly", "buzz", "slick")[i % 4],
                    shirt=("#d62828", "#3a86ff", "#ffd60a", "#3ddc97", "#ff2d95", "#ffffff")[i % 6],
                    pose="celebrate" if i % 3 == 0 else "stand")
        if tag:
            ty = y - 135 if y < 1100 else y + 140
            o += (f'<g transform="translate({x},{ty + bob:.0f})"><rect x="-105" y="-34" width="210" height="56" rx="10" '
                  f'fill="#ffffff" stroke="#111" stroke-width="5"/><text x="0" y="8" {FONT} font-size="28" fill="#111">{tag}'
                  f'</text></g>')
    return o


def s3(t, a, W, D):  # grada del próximo episodio con @
    tg = wa(W, ["grada"], D * 0.4)
    ta = wa(W, ["arroba"], D * 0.8)
    o = ""
    # grada de obra (escalones) en el fondo del solar
    for r in range(3):
        y = 1060 + r * 150
        o += f'<rect x="60" y="{y}" width="960" height="150" fill="{("#7d8597", "#979dac", "#b5bac7")[r]}"/>'
        o += f'<rect x="60" y="{y}" width="960" height="18" fill="#5c677d"/>'
    o += fence(-20, 1100, 1530)
    n = 3 if t < tg else 6
    seats = [(200, 990, None), (420, 990, None), (660, 990, None), (880, 990, None),
             (300, 1170, None), (780, 1170, None)][:n + (0 if t < tg else 0)]
    if t >= ta:
        seats = [(s[0], s[1], tag) for s, tag in zip(seats, ("@tú", "@ana_09", "@tu_nombre", "@golazo", "@crack_10", "@pepe"))]
    o += stands_people(t, seats)
    # el espectador: asiento vacío marcado
    if t >= tg and t < ta:
        p = 0.5 + 0.5 * math.sin(t * 8)
        o += (f'<g transform="translate(540,1300)"><rect x="-80" y="-40" width="160" height="80" rx="14" fill="#ffd60a" '
              f'opacity="{0.6 + 0.4 * p:.2f}" stroke="#111" stroke-width="6"/><text x="0" y="16" {FONT} font-size="40" '
              f'fill="#111">¿TÚ?</text></g>')
    o += person(540, 1680, 0.36, face="joy", mouth=m(a), hands=((-150, 240), (-80, -150)), **OB1)
    return o


def s4(t, a, W, D):  # votación + bucle: termina en la imagen del gancho
    o = stone(540, 1400, 1.1) + workers(t, a)  # misma imagen que el gancho (cartel en el fondo)
    tc = wa(W, ["comenta"], D * 0.45)
    if t < D - 0.35:
        k = ease(t / 0.3)
        cur = "_" if int(t * 3) % 2 else " "
        lines = [("¿CÓMO SE LLAMA", -70, 56, "#ffffff"), ("EL ESTADIO?", 0, 56, "#ffffff")]
        if t >= tc:
            lines += [(f"ESTADIO {cur * 1}______", 88, 50, "#ffd60a")]
        o += card(540, 965, 860, 250, lines, 0.4 + 0.6 * k)
    return o


SCENES = [
    dict(bg=bg_solar(seed=0) + hook_sign(), fn=s0),
    dict(bg=bg_solar(seed=1, sky=("#5fb0e6", "#cfeaff")), fn=s1, h="Hoy: un solar vacío", sub="y una primera piedra"),
    dict(bg=bg_solar(seed=2, sky=("#3a6fb0", "#9fd0f0")), fn=s2, h="Cada suscriptor = +estadio"),
    dict(bg=bg_solar(seed=3, sky=("#f6a54a", "#ffe2b8")), fn=s3, h="¿Comentas? Sales en la grada", sub="con tu @ · episodio 1"),
    dict(bg=bg_solar(seed=0) + hook_sign(), fn=s4),
]

META = dict(
    title="Un estadio que crece con cada suscriptor",
    thumb="32/50",
    description="Empieza EL ESTADIO DE LA AFICIÓN: un estadio que construimos entre todos. Hoy es un solar con la primera "
                "piedra y somos 32.\n\nREGLAS:\n"
                "1) Cada suscriptor hace crecer el estadio. Metas: 50 césped · 100 porterías y banquillos · 250 primera "
                "grada · 500 focos · 1.000 marcador con el nombre que elijáis · 2.500 segunda grada · 5.000 techo · 10.000 "
                "estadio lleno y partido inaugural.\n"
                "2) Si comentas, sales sentado en la grada del próximo episodio con tu @ (solo el @, nada de nombres reales).\n"
                "3) Primera votación: ¿cómo se llama el estadio? Deja tu nombre en los comentarios.\n\n"
                "#shorts #futbol #estadio #elestadiodelaaficion #curiosidadesfutbol",
    tags=["El Estadio de la Afición", "construir un estadio", "estadio suscriptores", "estadio de fútbol",
          "fútbol en 30 segundos", "curiosidades fútbol", "comenta y sales", "shorts fútbol"],
    pinned="Comenta cómo llamarías al estadio. Los que comentéis saldréis en la grada del episodio 1",
    related="Perdieron 149-0 a propósito",
    made_for_kids=False,
)

facts = [
    ("'El Estadio de la Afición' es una serie propia del canal: un estadio animado que crece con los suscriptores; "
     "32 suscriptores a 22/12/2026 (episodio 0)",
     "channels/deportes/ESTADIO.md (reglas de la serie); recuento de suscriptores del canal (curl, 22/12/2026)",
     "no aplica (serie propia, sin datos externos)"),
]
