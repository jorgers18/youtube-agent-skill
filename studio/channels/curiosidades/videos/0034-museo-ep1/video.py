"""EL MUSEO DEL DATO LOCO — Episodio 1: las dos primeras placas.

Serie de comunidad (studio/COMUNIDAD.md; estado en channels/curiosidades/MUSEO.md). A 27/12/2026 el canal tiene 45
suscriptores (24 en el ep. 0): faltan 5 para la meta de 50 (primera sala, cuerpo humano). Primeras placas en la pared:
@LuDevargas-t6v y @MariselaSantiagoSilva (comentaristas). Nadie ha propuesto todavía un dato ni un nombre para el museo.
Sin datos externos que verificar.

Estilo del ep. 0 (0030-museo-ep0). Cartel grande + placas con los @ visibles desde el fotograma 0, 5 frases, ~20-24 s.
Ganchos:
  1. "Mi museo ya tiene sus dos primeras placas."        <- ELEGIDO (novedad visible + nombres reales en pantalla)
  2. "Faltan solo cinco para abrir la primera sala."     (cifra, pero sin el "tú puedes salir")
  3. "Estos dos ya tienen su nombre en un museo."        (bueno, menos claro sin contexto)
Bucle: la última frase acaba en "...suscríbete, porque..." -> "Mi museo ya tiene...". La escena final es la imagen del
gancho; la barra 45/50 aparece al decir "comenta" y desaparece en los últimos 0,35 s.
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 45, 50  # suscriptores del canal (27/12/2026) / meta de la 1.ª sala
SUBS_EP0 = 24
PLACAS = ["@LuDevargas-t6v", "@MariselaSantiagoSilva"]

TAG = "EL MUSEO · EP. 1"

LINES = [
    "Mi museo ya tiene sus dos primeras placas.",
    "Son para arroba Lu Devargas y arroba Marisela Santiago Silva. ¡Gracias!",
    "Ya somos cuarenta y cinco: faltan solo cinco para abrir la primera sala, la del cuerpo humano.",
    "Y nadie ha propuesto aún un dato: el primero que proponga uno que sea verdad tendrá su vitrina y su Short.",
    "Comenta un dato y sales en el episodio dos. Suscríbete, porque...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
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


def hook_sign():
    """Gancho dibujado en el fondo (visible desde el fotograma 0)."""
    return (f'<text x="540" y="470" {FONT} font-size="150" fill="#ffd60a" stroke="#111" stroke-width="8" '
            f'paint-order="stroke">2 PLACAS</text>'
            f'<g transform="translate(540,620)"><rect x="-440" y="-80" width="880" height="140" rx="20" fill="#14161f" '
            f'stroke="#ffd60a" stroke-width="10"/><text x="0" y="22" {FONT} font-size="60" fill="#ffffff">EN MI MUSEO</text></g>')


def placa_w(x, y, txt, k=1.0, w=900, fs=54):
    """Placa dorada ancha para que el @ completo se lea."""
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-58" width="{w}" height="116" rx="14" '
            f'fill="#d4af37" stroke="#7a5c00" stroke-width="7"/><rect x="{-w / 2 + 14}" y="-44" width="{w - 28}" height="88" '
            f'rx="8" fill="none" stroke="#7a5c00" stroke-width="3"/><text x="0" y="19" {FONT} font-size="{fs}" '
            f'fill="#2b1d00">{txt}</text></g>')


def placas_pared(t, t0=-1.0, glow=False):
    o = ""
    for i, (txt, yy) in enumerate(zip(PLACAS, (850, 1000))):
        kk = 1.0 if t0 < 0 else ease((t - t0 - i * 0.25) / 0.3)
        if kk > 0:
            if glow:
                p = 0.5 + 0.5 * math.sin(t * 5 + i)
                o += (f'<rect x="80" y="{yy - 70}" width="920" height="140" rx="20" fill="#fff8d6" '
                      f'opacity="{0.25 + 0.35 * p:.2f}"/>')
            o += placa_w(540, yy, txt, kk)
    return o


def hook_image(t):
    return placas_pared(t, glow=True) + vitrina(540, 1520, 0.75, t, content="q")


def museum_bar(t, t0, y=1000):
    """Cierre: barra del museo 45/50 + '¡FALTAN 5!' + 'Comenta un dato y sales en el episodio 2'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 230}" width="960" height="500" rx="34" fill="#14161f" stroke="#4cc9f0" stroke-width="10"/>'
            f'<text x="540" y="{y - 150}" {FONT} font-size="76" fill="#e63946">¡FALTAN {GOAL - SUBS}!</text>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="40" fill="#ffffff">EL MUSEO DEL DATO LOCO</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#262a3b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#4cc9f0"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL} · 1.ª SALA</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="56" fill="#ffd60a">¡COMENTA UN DATO</text>'
            f'<text x="540" y="{y + 220}" {FONT} font-size="56" fill="#ffd60a">Y SALES EN EL EP. 2!</text></g>')


# ------------------------------------------------------------------ escenas
def s0(t, a, W, D):  # gancho: "2 PLACAS" (fondo) + placas con los @ desde el fotograma 0
    return hook_image(t)


def s1(t, a, W, D):  # las placas se colocan una a una, con gracias
    tl = wa(W, ["Lu", "Devargas"], D * 0.2)
    tg = wa(W, ["Gracias"], D * 0.85)
    o = placas_pared(t, t0=tl)
    if t >= tg:
        o += confetti_fall(t - tg, 34, 40)
        o += card(540, 1220, 420, 130, [("¡GRACIAS!", 25, 72, "#ffd60a")], ease((t - tg) / 0.3), "#ffd60a")
    o += vitrina(540, 1560, 0.6, t)
    return o


def s2(t, a, W, D):  # 24 -> 45; faltan 5 para la sala del cuerpo humano
    tc = wa(W, ["cuerpo"], D * 0.75)
    k = ease(t / 1.2)
    val = SUBS_EP0 + (SUBS - SUBS_EP0) * k
    o = (f'<text x="540" y="640" {FONT} font-size="60" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">'
         f'EP. 0: {SUBS_EP0}  →  HOY: {round(val)}</text>')
    fw = 884 * (val / GOAL)
    o += (f'<rect x="90" y="700" width="900" height="100" rx="50" fill="#14161f" stroke="#ffffff" stroke-width="8"/>'
          f'<rect x="98" y="708" width="{fw:.0f}" height="84" rx="42" fill="#4cc9f0"/>'
          f'<text x="540" y="772" {FONT} font-size="58" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
          f'{round(val)} / {GOAL}</text>')
    pop = 1 + 0.1 * math.sin(t * 8)
    o += (f'<g transform="translate(540,960) scale({pop:.2f})"><text x="0" y="40" {FONT} font-size="150" fill="#e63946" '
          f'stroke="#111" stroke-width="8" paint-order="stroke">¡FALTAN {GOAL - round(val)}!</text></g>')
    if t >= tc:  # puerta de la sala del cuerpo humano, aún cerrada
        kk = ease((t - tc) / 0.35)
        o += (f'<g transform="translate(540,1230) scale({0.5 + 0.5 * kk:.2f})"><rect x="-260" y="-110" width="520" height="220" '
              f'rx="20" fill="#14161f" stroke="#4cc9f0" stroke-width="10"/>')
        o += ms_icon("cuerpo", -170, 0, True)
        o += (f'<text x="60" y="-15" {FONT} font-size="44" fill="#ffffff">SALA 1</text>'
              f'<text x="60" y="50" {FONT} font-size="40" fill="#4cc9f0">CUERPO HUMANO</text></g>')
    else:
        o += vitrina(540, 1560, 0.6, t)
    return o


def s3(t, a, W, D):  # vitrina vacía esperando el primer dato
    tv = wa(W, ["vitrina"], D * 0.7)
    o = card(540, 820, 900, 230, [("DATOS PROPUESTOS:", -20, 56, "#ffffff"), ("0", 80, 90, "#e63946")], 1.0, "#e63946")
    if t >= tv:
        kk = ease((t - tv) / 0.35)
        o += vitrina(540, 1480, 0.7 + 0.3 * kk, t, label="DATO DE @TÚ", content="q")
        o += (f'<text x="540" y="1100" {FONT} font-size="60" fill="#ffd60a" stroke="#111" stroke-width="8" paint-order="stroke" '
              f'opacity="{kk:.2f}">¡VITRINA + SHORT!</text>')
    else:
        o += vitrina(540, 1480, 0.7, t, content="q")
    return o


def s4(t, a, W, D):  # CTA + barra 45/50; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], 0.0)
    o = hook_image(t)
    if t < D - 0.35:
        o += museum_bar(t, tc, y=1050)
    return o


SCENES = [
    dict(bg=bg_museo(0) + hook_sign(), fn=s0),
    dict(bg=bg_museo(1), fn=s1, h="Las primeras placas", sub="gracias por comentar"),
    dict(bg=bg_museo(2, ("#e9f5fb", "#d3e8f2")), fn=s2, h="De 24 a 45"),
    dict(bg=bg_museo(3, ("#fbf1e4", "#efdcc3")), fn=s3, h="Vitrina libre", sub="¿el primer dato será el tuyo?"),
    dict(bg=bg_museo(0) + hook_sign(), fn=s4),
]

META = dict(
    title="Faltan 5 para abrir la primera sala (45/50)",
    thumb="¡FALTAN 5!",
    description="EL MUSEO DEL DATO LOCO, episodio 1. Ya tenemos las dos primeras placas en la pared: gracias a "
                "@LuDevargas-t6v y @MariselaSantiagoSilva por comentar. Somos 45 (en el episodio 0 éramos 24): faltan "
                "solo 5 para abrir la primera sala, la del cuerpo humano.\n\n"
                "Todavía nadie ha propuesto un dato ni un nombre para el museo: el primero que proponga un dato que sea "
                "verdad tendrá su vitrina y su Short.\n\nREGLAS:\n"
                "1) Cada suscriptor hace crecer el museo. Metas: 50 primera sala (cuerpo humano) · 100 sala de animales · "
                "250 sala del espacio · 500 sala de España · 1.000 cartel con el nombre que elijáis · 2.500 planetario · "
                "5.000 esqueleto de dinosaurio · 10.000 museo lleno.\n"
                "2) Si comentas, tu @ sale en una placa de la pared en el próximo episodio (solo el @).\n"
                "3) Si propones un dato en los comentarios y es verdad, sale en un Short como \"Dato de @tú\" y tiene su "
                "vitrina en el museo.\n"
                "4) Votación abierta: ¿cómo se llama el museo? Deja tu nombre en los comentarios.\n\n"
                "#shorts #curiosidades #datoscuriosos #museo #elmuseodeldatoloco",
    tags=["El Museo del Dato Loco", "museo suscriptores", "museo que crece", "dato loco", "datos curiosos",
          "comenta y sales", "curiosidades", "shorts"],
    pinned="Faltan 5 para la sala del cuerpo humano. Comenta un dato loco: si es verdad, tendrá vitrina y Short",
    related="Un museo que crece con cada suscriptor (0030-museo-ep0)",
    made_for_kids=False,
)

facts = [
    ("'El Museo del Dato Loco' es una serie propia del canal; 45 suscriptores a 27/12/2026 (24 en el ep. 0); placas "
     "para los comentaristas @LuDevargas-t6v y @MariselaSantiagoSilva; ningún dato ni nombre propuesto todavía",
     "studio/COMUNIDAD.md y channels/curiosidades/MUSEO.md; recuento y comentarios dados por el estudio el 27/12/2026",
     "verificado"),
]
