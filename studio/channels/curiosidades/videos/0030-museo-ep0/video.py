"""EL MUSEO DEL DATO LOCO — Episodio 0: abre el museo (vacío).

Serie de comunidad del canal (studio/COMUNIDAD.md; estado en channels/curiosidades/MUSEO.md). Un museo animado que
crece con los suscriptores; cada comentarista sale en una placa con su @; si propone un dato y es verdad, sale en un
Short como "Dato de @usuario" y tiene vitrina. A 25/12/2026 el canal tiene 24 suscriptores: museo vacío, paredes en
blanco y una sola vitrina. Metas: 50 primera sala (cuerpo humano) · 100 animales · 250 espacio · 500 España ·
1.000 cartel con el nombre votado · 2.500 planetario · 5.000 esqueleto de dinosaurio · 10.000 museo lleno.
No hay datos externos que verificar.

Estructura copiada del ep. 0 del estadio (deportes/0034). Cartel grande desde el fotograma 0, 5 frases, ~20-24 s.
Ganchos:
  1. "Un museo que crece con cada suscriptor."            <- ELEGIDO (fórmula del estadio, que subió 32 -> 44)
  2. "Tu nombre puede estar en la pared de este museo."   (bueno, pero sin la mecánica)
  3. "Este museo está vacío... y lo vamos a llenar."      (sin el "tú")
Bucle: la última frase acaba en "...suscríbete, porque..." -> "Un museo que crece...". La escena final es la imagen del
gancho; la barra 24/50 aparece al decir "comenta" y desaparece en los últimos 0,35 s.
"""
import math
from core import ease, wt

TAG = "EL MUSEO · EP. 0"

LINES = [
    "Un museo que crece con cada suscriptor.",
    "Ahora mismo está vacío: paredes en blanco, una sola vitrina... y somos veinticuatro.",
    "A los cincuenta abrimos la primera sala, la del cuerpo humano; a los cien, la de animales.",
    "Si comentas, tu arroba sale en una placa. Y si propones un dato y es verdad, tendrá su Short y su vitrina.",
    "¿Cómo se llama el museo? Comenta un dato y suscríbete, porque...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
SUBS, GOAL = 24, 50
FLOOR = 1350


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


# ------------------------------------------------------------------ fondo: sala de museo vacía
def frame_empty(x, y, w, h):
    return (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="#fbfaf6" stroke="#c9b88a" stroke-width="12"/>'
            f'<rect x="{x - w / 2 + 22}" y="{y - h / 2 + 22}" width="{w - 44}" height="{h - 44}" fill="none" stroke="#d9d4c7" '
            f'stroke-width="5" stroke-dasharray="18 12"/>')


def bg_museo(seed=0, wall=("#f4f1ea", "#e6e1d6")):
    o = (f'<defs><linearGradient id="w{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wall[0]}"/>'
         f'<stop offset="1" stop-color="{wall[1]}"/></linearGradient>'
         f'<radialGradient id="sp{seed}" cx="0.5" cy="0" r="1"><stop offset="0" stop-color="#fff8d6" stop-opacity=".8"/>'
         f'<stop offset="1" stop-color="#fff8d6" stop-opacity="0"/></radialGradient></defs>'
         f'<rect width="1080" height="1920" fill="url(#w{seed})"/>')
    o += f'<rect x="0" y="{FLOOR - 40}" width="1080" height="40" fill="#cfc6b3"/>'  # zócalo
    # suelo de madera en perspectiva
    o += f'<rect x="0" y="{FLOOR}" width="1080" height="{1920 - FLOOR}" fill="#a47148"/>'
    for i in range(-6, 14):
        o += f'<line x1="{540 + i * 90}" y1="{FLOOR}" x2="{540 + i * 260}" y2="1920" stroke="#8b5e3c" stroke-width="5"/>'
    for yy in (FLOOR + 90, FLOOR + 230, FLOOR + 420):
        o += f'<line x1="0" y1="{yy}" x2="1080" y2="{yy}" stroke="#8b5e3c" stroke-width="4"/>'
    # paredes en blanco: marcos vacíos
    o += frame_empty(170, 1050, 220, 280) + frame_empty(910, 1050, 220, 280)
    # cordón de museo
    for x in (60, 1020):
        o += f'<rect x="{x - 10}" y="{FLOOR + 60}" width="20" height="150" fill="#c9a227"/><circle cx="{x}" cy="{FLOOR + 55}" r="18" fill="#c9a227"/>'
    o += (f'<path d="M60 {FLOOR + 80} Q300 {FLOOR + 190} 540 {FLOOR + 110}" fill="none" stroke="#b5172f" stroke-width="16"/>'
          f'<path d="M540 {FLOOR + 110} Q780 {FLOOR + 190} 1020 {FLOOR + 80}" fill="none" stroke="#b5172f" stroke-width="16"/>')
    o += f'<path d="M540 760 L280 {FLOOR + 200} L800 {FLOOR + 200} Z" fill="url(#sp{seed})"/>'  # foco sobre la vitrina
    o += '<rect x="500" y="740" width="80" height="30" rx="8" fill="#333"/>'
    return o


def hook_sign():
    """Título del gancho dibujado en el fondo (visible desde el fotograma 0, en una sola línea)."""
    return (f'<text x="540" y="560" {FONT} font-size="170" fill="#4cc9f0" stroke="#111" stroke-width="8" '
            f'paint-order="stroke">UN MUSEO</text>'
            f'<g transform="translate(540,760)"><rect x="-460" y="-120" width="920" height="200" rx="20" fill="#14161f" '
            f'stroke="#4cc9f0" stroke-width="10"/><text x="0" y="-38" {FONT} font-size="60" fill="#ffffff">QUE CRECE CON CADA</text>'
            f'<text x="0" y="50" {FONT} font-size="80" fill="#4cc9f0">SUSCRIPTOR</text></g>')


# ------------------------------------------------------------------ piezas
def vitrina(x, y, k=1.0, t=0.0, label=None, content=None):
    """Vitrina de cristal sobre peana. content: None (vacía) o 'q' (signo de interrogación flotando)."""
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">'
    o += ('<rect x="-150" y="0" width="300" height="250" fill="#2b2d42" stroke="#111" stroke-width="8"/>'
          '<rect x="-170" y="-14" width="340" height="28" fill="#3d405b" stroke="#111" stroke-width="6"/>'
          '<rect x="-140" y="-300" width="280" height="286" fill="#bde0fe" opacity=".35" stroke="#111" stroke-width="8"/>'
          '<path d="M-110 -270 l60 0 l-90 120 Z" fill="#fff" opacity=".6"/>')
    if content == "q":
        yy = -150 + 14 * math.sin(t * 3)
        o += f'<text x="0" y="{yy + 50:.0f}" {FONT} font-size="170" fill="#ffd60a" stroke="#111" stroke-width="6" paint-order="stroke">?</text>'
    if label:
        o += (f'<rect x="-130" y="80" width="260" height="70" rx="8" fill="#c9a227" stroke="#111" stroke-width="5"/>'
              f'<text x="0" y="128" {FONT} font-size="30" fill="#111">{label}</text>')
    return o + '</g>'


def placa(x, y, txt, k=1.0):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="-120" y="-40" width="240" height="80" rx="10" '
            f'fill="#d4af37" stroke="#7a5c00" stroke-width="6"/><rect x="-108" y="-28" width="216" height="56" rx="6" fill="none" '
            f'stroke="#7a5c00" stroke-width="3"/><text x="0" y="12" {FONT} font-size="32" fill="#2b1d00">{txt}</text></g>')


def card(x, y, w, h, lines, s=1.0, col="#4cc9f0"):
    o = (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="28" '
         f'fill="#14161f" stroke="{col}" stroke-width="10"/>')
    for txt, dy, fs, c in lines:
        o += f'<text x="0" y="{dy}" {FONT} font-size="{fs}" fill="{c}">{txt}</text>'
    return o + '</g>'


def ms_icon(kind, x, y, done=False):
    col = "#4cc9f0" if done else "#ffffff"
    g = f'<g transform="translate({x},{y})" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round">'
    if kind == "cuerpo":  # corazón
        g += '<path d="M0 30 C-50 -5 -35 -40 0 -18 C35 -40 50 -5 0 30Z"/>'
    elif kind == "animales":  # huella
        g += '<ellipse cx="0" cy="15" rx="22" ry="18"/>' + ''.join(f'<circle cx="{dx}" cy="-22" r="9"/>' for dx in (-28, 0, 28))
    elif kind == "espacio":  # planeta
        g += '<circle r="24"/><ellipse rx="48" ry="12" transform="rotate(-20)"/>'
    elif kind == "espana":  # bandera
        g += '<path d="M-30 35 V-35"/><rect x="-30" y="-35" width="64" height="40"/>'
    elif kind == "cartel":
        g += '<rect x="-50" y="-30" width="100" height="50" rx="8"/><path d="M-30 20 v15 M30 20 v15"/>'
    return g + '</g>'


MILESTONES = [("50", "CUERPO", "cuerpo"), ("100", "ANIMALES", "animales"), ("250", "ESPACIO", "espacio"),
              ("500", "ESPAÑA", "espana"), ("1.000", "CARTEL", "cartel")]


def bar(x, y, w, val, total, k):
    fw = (w - 16) * (val / total) * k
    return (f'<rect x="{x}" y="{y}" width="{w}" height="90" rx="45" fill="#14161f" stroke="#ffffff" stroke-width="8"/>'
            f'<rect x="{x + 8}" y="{y + 8}" width="{fw:.0f}" height="74" rx="37" fill="#4cc9f0"/>'
            f'<text x="{x + w / 2}" y="{y + 64}" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="3" '
            f'paint-order="stroke">{round(val * k)} / {total}</text>')


def museum_bar(t, t0, y=1000):
    """Cierre del canal: barra del museo 24/50 + '¡Comenta un dato y sales en el museo!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#14161f" stroke="#4cc9f0" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">EL MUSEO DEL DATO LOCO</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#262a3b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#4cc9f0"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL} · 1.ª SALA</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="58" fill="#ffd60a">¡COMENTA UN DATO</text>'
            f'<text x="540" y="{y + 222}" {FONT} font-size="58" fill="#ffd60a">Y SALES EN EL MUSEO!</text></g>')


def hook_image(t):
    return vitrina(540, 1420, 1.15, t, content="q")


# ------------------------------------------------------------------ escenas
def s0(t, a, W, D):  # gancho: "UN MUSEO" grande (texto) + cartel + vitrina desde el fotograma 0
    return hook_image(t)


def s1(t, a, W, D):  # vacío; "24" en grande
    tn = wa(W, ["veinticuatro"], D * 0.75)
    tw = wa(W, ["blanco"], D * 0.35)
    o = vitrina(540, 1420, 1.0, t)
    if t >= tw:  # parpadeo en los marcos vacíos
        p = 0.5 + 0.5 * math.sin(t * 7)
        for x in (170, 910):
            o += (f'<text x="{x}" y="1080" {FONT} font-size="90" fill="#c9b88a" opacity="{0.4 + 0.6 * p:.2f}">?</text>')
    if t >= tn:
        s = 0.3 + 0.7 * ease((t - tn) / 0.3)
        o += card(540, 1000, 560, 300, [("SOMOS", -40, 60, "#ffffff"), ("24", 110, 170, "#4cc9f0")], s)
    return o


def s2(t, a, W, D):  # barra 24/50 + metas (salas)
    tc = wa(W, ["cuerpo"], D * 0.45)
    tp = wa(W, ["animales"], D * 0.8)
    k = ease(t / 1.2)
    o = bar(90, 720, 900, SUBS, GOAL, k)
    o += (f'<text x="540" y="870" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">'
          f'¡FALTAN {GOAL - round(SUBS * k)} PARA LA 1.ª SALA!</text>')
    o += '<rect x="40" y="920" width="1000" height="250" rx="26" fill="#14161f" opacity=".9"/>'
    for i, (n, lab, kind) in enumerate(MILESTONES):
        x = 140 + i * 200
        lit = (i == 0 and t >= tc) or (i == 1 and t >= tp)
        pop = 1 + 0.25 * max(0, 1 - abs(t - (tc if i == 0 else tp)) * 4) if i < 2 else 1
        o += f'<g transform="translate({x},1045) scale({pop:.2f}) translate({-x},-1045)">'
        o += ms_icon(kind, x, 1000, lit)
        o += f'<text x="{x}" y="1090" {FONT} font-size="46" fill="{"#4cc9f0" if lit else "#ffd60a"}">{n}</text>'
        o += f'<text x="{x}" y="1140" {FONT} font-size="27" fill="#ffffff">{lab}</text></g>'
    o += vitrina(540, 1600, 0.7, t)
    return o


def s3(t, a, W, D):  # placas con @ y vitrina "Dato de @tú"
    tp = wa(W, ["placa"], D * 0.3)
    tv = wa(W, ["vitrina", "verdad"], D * 0.75)
    o = ""
    tags = ("@tú", "@ana_09", "@datazo", "@tu_nombre")
    pos = ((300, 820), (780, 820), (300, 940), (780, 940))
    if t >= tp:
        for i, ((x, y), tg) in enumerate(zip(pos, tags)):
            kk = ease((t - tp - i * 0.15) / 0.3)
            if kk > 0:
                o += placa(x, y, tg, kk)
    else:
        p = 0.5 + 0.5 * math.sin(t * 8)
        o += (f'<g transform="translate(540,880)" opacity="{0.6 + 0.4 * p:.2f}"><rect x="-130" y="-45" width="260" height="90" '
              f'rx="12" fill="#ffd60a" stroke="#111" stroke-width="6"/><text x="0" y="16" {FONT} font-size="44" fill="#111">¿TÚ?</text></g>')
    if t >= tv:
        kk = ease((t - tv) / 0.35)
        o += vitrina(540, 1460, 0.6 + 0.4 * kk, t, label="DATO DE @TÚ", content="q")
    else:
        o += vitrina(540, 1460, 0.6, t)
    return o


def s4(t, a, W, D):  # votación del nombre; al decir "comenta", barra del museo; bucle: termina en el gancho
    tc = wa(W, ["comenta"], D * 0.45)
    o = hook_image(t)
    if t < tc:
        cur = "_" if int(t * 3) % 2 else " "
        o += card(540, 1000, 860, 280, [("¿CÓMO SE LLAMA", -60, 60, "#ffffff"), ("EL MUSEO?", 15, 60, "#ffffff"),
                                        (f"MUSEO {cur}______", 100, 50, "#ffd60a")], 0.4 + 0.6 * ease(t / 0.3))
    elif t < D - 0.35:
        o += museum_bar(t, tc, y=1000)
    return o


SCENES = [
    dict(bg=bg_museo(0) + hook_sign(), fn=s0),
    dict(bg=bg_museo(1), fn=s1, h="Hoy: un museo vacío", sub="paredes en blanco y una vitrina"),
    dict(bg=bg_museo(2, ("#e9f5fb", "#d3e8f2")), fn=s2, h="Cada suscriptor = +museo"),
    dict(bg=bg_museo(3, ("#fbf1e4", "#efdcc3")), fn=s3, h="¿Comentas? Tu placa", sub="¿dato verdadero? Tu vitrina"),
    dict(bg=bg_museo(0) + hook_sign(), fn=s4),
]

META = dict(
    title="Un museo que crece con cada suscriptor",
    thumb="24/50",
    description="Abre EL MUSEO DEL DATO LOCO: un museo que llenamos entre todos. Hoy está vacío, con las paredes en "
                "blanco y una sola vitrina, y somos 24.\n\nREGLAS:\n"
                "1) Cada suscriptor hace crecer el museo. Metas: 50 primera sala (cuerpo humano) · 100 sala de animales · "
                "250 sala del espacio · 500 sala de España · 1.000 cartel con el nombre que elijáis · 2.500 planetario · "
                "5.000 esqueleto de dinosaurio · 10.000 museo lleno.\n"
                "2) Si comentas, tu @ sale en una placa de la pared en el próximo episodio (solo el @, nada de nombres reales).\n"
                "3) Si propones un dato en los comentarios y es verdad, sale en un Short como \"Dato de @tú\" y tiene su "
                "vitrina en el museo.\n"
                "4) Primera votación: ¿cómo se llama el museo? Deja tu nombre en los comentarios.\n\n"
                "#shorts #curiosidades #datoscuriosos #museo #elmuseodeldatoloco",
    tags=["El Museo del Dato Loco", "museo suscriptores", "museo que crece", "dato loco", "datos curiosos",
          "comenta y sales", "curiosidades", "shorts"],
    pinned="Comenta un dato loco y cómo llamarías al museo. Los que comentéis tendréis vuestra placa en el episodio 1",
    related="Dato loco #29: Tu estómago se renueva cada 4 días (0029-estomago-se-renueva)",
    made_for_kids=False,
)

facts = [
    ("'El Museo del Dato Loco' es una serie propia del canal: un museo animado que crece con los suscriptores; "
     "24 suscriptores a 25/12/2026 (episodio 0)",
     "studio/COMUNIDAD.md y channels/curiosidades/MUSEO.md (reglas); recuento dado por el estudio el 25/12/2026",
     "no aplica (serie propia, sin datos externos)"),
]
