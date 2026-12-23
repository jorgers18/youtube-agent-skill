"""EL ESTADIO DE LA AFICIÓN — Episodio 1: los primeros 4 en la grada.

Serie propia del canal (reglas en channels/deportes/ESTADIO.md). Datos de una captura del dueño (23/12/2026):
44 suscriptores (eran 32 en el ep. 0; meta de 50 = césped, aún no cruzada) y 4 comentarios del ep. 0, cada uno con
un nombre para el estadio: @VanessaGòmez-b1f "Santiago", @TheAnnggelitto "Hugo", @ElJoelinton777 "Joel",
@gabrielaherrera666 "Mayco". En voz no se leen los @.

CRECIMIENTO.md: cartel grande desde el fotograma 0, 5 frases, ~20-23 s, primera frase = promesa del título.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Ya tenemos a los cuatro primeros aficionados en la grada."   <- ELEGIDO: lo propone el dueño, cumple el título
     y enseña la recompensa (salir en la grada) en el primer segundo.
  2. "Cuatro de vosotros ya estáis sentados en mi estadio."        (más personal, pero se entiende peor sin imagen)
  3. "¿Quién ha conseguido el primer asiento del estadio?"         (pregunta débil)
Bucle: la última frase acaba en "...porque..." y vuelve al gancho; la escena final es la imagen del gancho (misma grada
con los 4 @); la barra 44/50 desaparece en los últimos 0,35 s.
Título + portada (title.py): "Ya hay 4 aficionados en mi estadio" (34 car.) + "44/50".
"""
import math
from art import person
from core import ease, wt

TAG = "EL ESTADIO · EP. 1"

LINES = [
    "Ya tenemos a los cuatro primeros aficionados en la grada.",
    "Del treinta y dos hemos pasado al cuarenta y cuatro: faltan seis para el césped.",
    "Y toca votar el nombre del estadio: ¿Santiago, Hugo, Joel o Mayco?",
    "Votad en comentarios: el ganador saldrá en el marcador de los mil.",
    "Comenta y sales en la grada del episodio dos, porque...",
]

FANS = [("@VanessaGòmez-b1f", "Santiago"), ("@TheAnnggelitto", "Hugo"),
        ("@ElJoelinton777", "Joel"), ("@gabrielaherrera666", "Mayco")]
NAMES = [n for _, n in FANS]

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
    return (f'<g transform="translate(540,540)"><rect x="-470" y="-230" width="940" height="430" rx="34" fill="#0d0f16" '
            f'stroke="#ffd60a" stroke-width="12"/><rect x="-470" y="-230" width="940" height="40" fill="#ffd60a"/>'
            f'<path d="M-470 -190 h940" stroke="#111" stroke-width="40" stroke-dasharray="50 50"/>'
            f'<text x="0" y="-80" {FONT} font-size="74" fill="#ffffff">YA HAY</text>'
            f'<text x="0" y="60" {FONT} font-size="100" fill="#ffd60a">4 EN LA GRADA</text>'
            f'<text x="0" y="150" {FONT} font-size="54" fill="#ffffff">LOS PRIMEROS AFICIONADOS</text></g>')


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


# ------------------------------------------------------------------ grada provisional con los 4 @
SEATS = [(270, 1000), (810, 1000), (270, 1330), (810, 1330)]


def grada_bg():
    o = ""
    for r in range(3):
        y = 900 + r * 170
        o += f'<rect x="40" y="{y}" width="1000" height="170" fill="{("#7d8597", "#979dac", "#b5bac7")[r]}"/>'
        o += f'<rect x="40" y="{y}" width="1000" height="18" fill="#5c677d"/>'
    return o


def fans(t, pop=None):
    o = ""
    looks = [dict(skin="light", hair="curly", haircol="#5a3a1a", shirt="#ff2d95"),
             dict(skin="tan", hair="curly", haircol="#1a1a1a", shirt="#3a86ff"),
             dict(skin="brown", hair="buzz", haircol="#111111", shirt="#ffd60a"),
             dict(skin="light", hair="slick", haircol="#2b1d14", shirt="#3ddc97")]
    for i, ((x, y), (tag, _)) in enumerate(zip(SEATS, FANS)):
        k = 1 if pop is None else ease((t - pop - i * 0.25) / 0.35)
        if k <= 0:
            continue
        bob = 6 * math.sin(t * 5 + i)
        o += f'<g transform="translate({x},{y}) scale({k:.2f}) translate({-x},{-y})">'
        o += f'<rect x="{x - 110}" y="{y + 40}" width="220" height="40" rx="10" fill="#d62828" stroke="#111" stroke-width="4"/>'
        o += person(x, y + bob, 0.3, face="joy", pose="celebrate" if (int(t * 2) + i) % 3 == 0 else "stand", **looks[i])
        o += (f'<g transform="translate({x},{y - 120 + bob:.0f})"><rect x="-245" y="-38" width="490" height="66" rx="12" '
              f'fill="#ffffff" stroke="#111" stroke-width="5"/><text x="0" y="10" {FONT} font-size="38" fill="#111">{tag}'
              f'</text></g></g>')
    return o


# ------------------------------------------------------------------ escenas
def s0(t, a, W, D):  # gancho: cartel + grada con los 4 @ desde el fotograma 0
    return fans(t) + person(540, 1730, 0.32, face="joy", mouth=m(a), hands=((-150, 240), (190, -40 + 30 * math.sin(t * 6))), **OB1)


def s1(t, a, W, D):  # 32 -> 44, faltan 6 para el césped
    tc = wa(W, ["césped", "cesped"], D * 0.75)
    k = ease(t / 1.6)
    val = 32 + 12 * k
    o = (f'<rect x="90" y="620" width="900" height="90" rx="45" fill="#0d0f16" stroke="#ffffff" stroke-width="8"/>'
         f'<rect x="98" y="628" width="{884 * val / 50:.0f}" height="74" rx="37" fill="#3ddc97"/>'
         f'<line x1="{98 + 884 * 32 / 50:.0f}" y1="600" x2="{98 + 884 * 32 / 50:.0f}" y2="730" stroke="#ffd60a" stroke-width="6"/>'
         f'<text x="{98 + 884 * 32 / 50:.0f}" y="590" {FONT} font-size="34" fill="#ffffff" stroke="#111" stroke-width="6" '
         f'paint-order="stroke">EP. 0: 32</text>'
         f'<text x="540" y="684" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
         f'{round(val)} / 50</text>')
    o += card(540, 880, 640, 260, [("FALTAN", -30, 64, "#ffffff"), (f"{50 - round(val)}", 90, 150, "#ffd60a")])
    o += (f'<text x="540" y="1100" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">'
          f'PARA EL CÉSPED</text>')
    if t >= tc:  # avance del césped: una franja "fantasma" que parpadea
        p = 0.35 + 0.25 * math.sin(t * 8)
        o += f'<rect x="0" y="{GROUND + 22}" width="1080" height="{1920 - GROUND}" fill="#2f8a3a" opacity="{p:.2f}"/>'
    o += stone(540, 1420, 1.0) + workers(t, a, talk=1, wave=False)
    return o


def s2(t, a, W, D):  # votación: 4 opciones
    o = card(540, 640, 900, 140, [("VOTA EL NOMBRE", 22, 66, "#ffd60a")], 1)
    cols = ["#ff2d95", "#3a86ff", "#ffd60a", "#3ddc97"]
    keys = [["santiago"], ["hugo"], ["joel"], ["mayco"]]
    for i, n in enumerate(NAMES):
        x, y = (290 if i % 2 == 0 else 790), (880 if i < 2 else 1110)
        ti = wa(W, keys[i], D * (0.15 + 0.1 * i))
        k = ease((t - ti + 0.15) / 0.3) if t >= ti - 0.15 else 0
        if k <= 0:
            continue
        o += card(x, y, 460, 200, [(f"{'ABCD'[i]}", -30, 44, cols[i]), (n.upper(), 52, 74, "#ffffff")], 0.4 + 0.6 * k, cols[i])
    o += person(540, 1560, 0.4, face="joy", mouth=m(a), hands=((-150, 240), (-80, -150)), **OB2)
    return o


def s3(t, a, W, D):  # marcador de la meta de 1.000 con el nombre ganador (aún por decidir)
    tc = wa(W, ["comentarios"], D * 0.3)
    tm = wa(W, ["marcador"], D * 0.6)
    o = (f'<rect x="510" y="1000" width="60" height="{GROUND - 1000}" fill="#555"/>'
         f'<rect x="90" y="560" width="900" height="460" rx="30" fill="#111" stroke="#ffd60a" stroke-width="12"/>'
         f'<text x="540" y="650" {FONT} font-size="44" fill="#ffd60a">META 1.000 · MARCADOR</text>'
         f'<text x="540" y="740" {FONT} font-size="62" fill="#ffffff">ESTADIO</text>')
    name = NAMES[int(t * 4) % 4] if t >= tm else "????"
    o += (f'<rect x="150" y="790" width="780" height="170" rx="16" fill="#000"/>'
          f'<text x="540" y="910" {FONT} font-size="110" fill="#ff7a00">{name.upper()}</text>')
    if t >= tc:
        o += card(540, 1150, 820, 140, [("VOTAD EN COMENTARIOS", 20, 56, "#ffffff")],
                  0.4 + 0.6 * ease((t - tc) / 0.3), "#3ddc97")
    o += workers(t, a, talk=0, wave=True)
    return o


def s4(t, a, W, D):  # cierre + bucle: misma imagen que el gancho, con la barra 44/50
    o = fans(t) + person(540, 1730, 0.32, face="joy", mouth=m(a), hands=((-150, 240), (190, -40 + 30 * math.sin(t * 6))), **OB1)
    if t < D - 0.35:
        k = ease(t / 0.3)
        o += (f'<g transform="translate(540,1520) scale({0.4 + 0.6 * k:.2f}) translate(-540,-1520)">'
              f'<rect x="60" y="1440" width="960" height="170" rx="28" fill="#0d0f16" opacity=".92"/>'
              f'<text x="540" y="1500" {FONT} font-size="40" fill="#ffd60a">¡COMENTA Y SALES EN EL EP. 2!</text>'
              + bar(120, 1510, 840, 44, 50, 1) + '</g>')
    return o


SCENES = [
    dict(bg=bg_solar(seed=0) + grada_bg() + hook_sign(), fn=s0),
    dict(bg=bg_solar(seed=1, sky=("#3a6fb0", "#9fd0f0")), fn=s1, h="De 32 a 44 en un episodio"),
    dict(bg=bg_solar(seed=2, sky=("#6a4c93", "#c9b6e4")), fn=s2, h="¿Cómo se llama el estadio?"),
    dict(bg=bg_solar(seed=3, sky=("#f6a54a", "#ffe2b8")), fn=s3, h="El ganador irá aquí", sub="meta: 1.000 suscriptores"),
    dict(bg=bg_solar(seed=0) + grada_bg() + hook_sign(), fn=s4),
]

META = dict(
    title="Ya hay 4 aficionados en mi estadio",
    thumb="44/50",
    description="EL ESTADIO DE LA AFICIÓN, episodio 1: ya hay 4 aficionados en la grada y somos 44. Faltan 6 para el "
                "césped.\n\nEN LA GRADA: @VanessaGòmez-b1f · @TheAnnggelitto · @ElJoelinton777 · @gabrielaherrera666\n\n"
                "VOTACIÓN ABIERTA: ¿cómo se llama el estadio? Santiago, Hugo, Joel o Mayco. Votad en comentarios; el "
                "ganador saldrá en el marcador de la meta de 1.000.\n\nREGLAS:\n"
                "1) Cada suscriptor hace crecer el estadio. Metas: 50 césped · 100 porterías y banquillos · 250 primera "
                "grada · 500 focos · 1.000 marcador con el nombre que elijáis · 2.500 segunda grada · 5.000 techo · 10.000 "
                "estadio lleno y partido inaugural.\n"
                "2) Si comentas, sales sentado en la grada del próximo episodio con tu @ (solo el @, nada de nombres reales).\n"
                "3) Votación en curso: el nombre del estadio.\n\n"
                "#shorts #futbol #estadio #elestadiodelaaficion #curiosidadesfutbol",
    tags=["El Estadio de la Afición", "construir un estadio", "estadio suscriptores", "estadio de fútbol",
          "fútbol en 30 segundos", "curiosidades fútbol", "comenta y sales", "shorts fútbol"],
    pinned="Vota el nombre del estadio: Santiago, Hugo, Joel o Mayco. Y comenta: sales en la grada del episodio 2",
    related="Un estadio que crece con cada suscriptor",
    made_for_kids=False,
)

facts = [
    ("El canal tiene 44 suscriptores (eran 32 en el episodio 0); meta de 50 = césped, aún no cruzada",
     "captura del dueño (23/12/2026); channels/deportes/ESTADIO.md",
     "verificado"),
    ("Comentarios del episodio 0: @VanessaGòmez-b1f (Santiago), @TheAnnggelitto (Hugo), @ElJoelinton777 (Joel), "
     "@gabrielaherrera666 (Mayco)",
     "captura del dueño de los comentarios del episodio 0 (23/12/2026)",
     "verificado"),
]
