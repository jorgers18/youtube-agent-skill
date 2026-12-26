"""DATO LOCO #31 — El restaurante más antiguo del mundo es español: Sobrino de Botín (Madrid), abierto sin parar
desde 1725 (Guinness World Records). Abrió antes de que existiera Estados Unidos (1776).

Ganchos candidatos (CRECIMIENTO.md §11-12: España, imposible en 6 palabras):
  1. "El restaurante más viejo del mundo es español."      (récord mundial + España)       <- ELEGIDO
  2. "Este restaurante es más antiguo que Estados Unidos." (comparación, pero sin España)
  3. "En Madrid se come desde 1725 en el mismo sitio."     (cifra, menos chocante)
Bucle: la última frase acaba en "porque" -> "El restaurante más viejo del mundo...". La escena final vuelve a la imagen
del gancho y la barra del museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-22 s, 5 frases. Título 45 caracteres.
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 38, 50  # suscriptores del canal (26/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #31"

LINES = [
    "El restaurante más viejo del mundo es español.",
    "Es Botín, en Madrid, y abre sin parar desde mil setecientos veinticinco.",
    "Abrió antes de que existiera Estados Unidos.",
    "Y su horno de leña es el mismo desde hace casi trescientos años.",
    "Comenta un dato y sales en el museo. Sígueme, porque",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def bg_soft(c1, c2, seed=1):
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for i in range(14):
        x, y, r = (i * 293 + seed * 41) % 1080, (i * 211 + seed * 67) % 1920, 20 + (i * 13) % 40
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".18"/>')
    return "".join(o)


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" '
            f'fill="{fill}" stroke="#111" stroke-width="6"/><text y="18" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def museum_bar(t, t0, y=1000):
    """Cierre del canal: barra del museo SUBS/GOAL + '¡Comenta un dato y sales en el museo!'."""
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


# ---------------------------------------------------------------- dibujos propios
def restaurant(x, y, k, t=0.0, lights=1.0):
    """Fachada de taberna madrileña de madera con letrero BOTÍN y ventanas con luz."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         '<rect x="-380" y="-420" width="760" height="760" fill="#f1e3c6" stroke-width="10"/>',          # pared
         '<rect x="-340" y="-140" width="680" height="480" fill="#7f1d1d" stroke-width="10"/>',           # madera roja
         '<rect x="-300" y="-330" width="600" height="140" rx="16" fill="#5c3d1e" stroke-width="10"/>',   # letrero
         f'<text y="-232" {FONT} font-size="100" fill="#ffd60a" stroke="none">BOTÍN</text>']
    win = f'#ffd166" opacity="{0.6 + 0.4 * lights:.2f}'
    for wx in (-240, 160):
        o.append(f'<rect x="{wx}" y="-90" width="80" height="200" fill="{win}" stroke-width="8"/>')
    o.append('<rect x="-90" y="-60" width="180" height="400" fill="#3e2a14" stroke-width="10"/>')       # puerta
    o.append('<circle cx="60" cy="150" r="12" fill="#ffd60a"/>')
    # humo de la chimenea
    o.append('<rect x="220" y="-520" width="80" height="110" fill="#9c6644" stroke-width="8"/>')
    for j in range(3):
        ph = (t * 0.5 + j / 3) % 1
        o.append(f'<circle cx="{260 + 30 * math.sin(ph * 6):.0f}" cy="{-540 - ph * 220:.0f}" r="{24 + ph * 30:.0f}" '
                 f'fill="#e5e5e5" stroke="none" opacity="{0.8 * (1 - ph):.2f}"/>')
    o.append('</g>')
    return "".join(o)


def oven(x, y, k, t=0.0):
    """Horno de leña con fuego vivo."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         '<path d="M-330 260 L-330 -40 Q-330 -330 0 -330 Q330 -330 330 -40 L330 260 Z" fill="#b5651d" stroke-width="12"/>']
    for r in range(4):  # ladrillos
        yy = 200 - r * 90
        o.append(f'<path d="M-330 {yy} H330" stroke="#7f3f10" stroke-width="6"/>')
    o.append('<path d="M-170 260 L-170 40 Q-170 -120 0 -120 Q170 -120 170 40 L170 260 Z" fill="#1b1b1b" stroke-width="10"/>')
    for j in range(5):
        h = 130 + 50 * math.sin(t * 9 + j * 1.7)
        cx = -100 + j * 50
        o.append(f'<path d="M{cx - 40} 250 Q{cx} {250 - h:.0f} {cx + 40} 250 Z" fill="#ff7b00" stroke="none"/>')
        o.append(f'<path d="M{cx - 20} 250 Q{cx} {250 - h * 0.6:.0f} {cx + 20} 250 Z" fill="#ffd60a" stroke="none"/>')
    o.append('<rect x="-150" y="230" width="300" height="30" rx="10" fill="#6f4518" stroke-width="6"/>')
    o.append('</g>')
    return "".join(o)


def us_flag(x, y, k):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8">',
         '<rect x="-220" y="-140" width="440" height="280" fill="#fff"/>']
    for i in range(7):
        o.append(f'<rect x="-220" y="{-140 + i * 40}" width="440" height="20" fill="#d62828" stroke="none"/>')
    o.append('<rect x="-220" y="-140" width="190" height="150" fill="#1d3557" stroke="none"/>')
    o.append('<rect x="-220" y="-140" width="440" height="280" fill="none"/></g>')
    return "".join(o)


def hook_image(t):
    return restaurant(540, 1380, 0.95, t) + card(540, 1830, 1, "EL MÁS ANTIGUO", "#ffd60a", "#111", 58, 660)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: "1725" en grande (texto) + fachada desde t=0
    return hook_image(t)


def s1(t, a, W, D):  # Botín, Madrid, sin parar desde 1725
    out = restaurant(540, 1360, 0.9, t)
    out += card(540, 1820, ease(min(1, t / 0.3)), "MADRID · DESDE 1725", "#fff", "#111", 52, 740)
    return out


def s2(t, a, W, D):  # antes que Estados Unidos (1776)
    out = card(300, 900, ease(t / 0.3), "1725", "#ffd60a", "#111", 80, 320)
    out += us_flag(760, 1150, 0.9) + card(760, 900, ease((t - 0.3) / 0.3), "1776", "#fff", "#111", 80, 320)
    out += restaurant(300, 1420, 0.5, t)
    tb = wa(W, ["antes"], D * 0.3)
    if t >= tb:
        out += card(540, 1800, ease((t - tb) / 0.3), "51 AÑOS ANTES", "#e63946", "#fff", 62, 560)
    return out


def s3(t, a, W, D):  # el mismo horno de leña
    out = oven(540, 1320, 1.0, t)
    tc = wa(W, ["trescientos"], D * 0.6)
    if t >= tc:
        out += card(540, 1800, ease((t - tc) / 0.3), "CASI 300 AÑOS", "#ffd60a", "#111", 66, 560)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["comenta"], 0.0)
    out = confetti_fall(t, 31, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1000)
    return out


SCENES = [
    dict(bg=bg_soft("#9d0208", "#f48c06", 1), fn=s0, big="1725", h="El restaurante más viejo del mundo es español"),
    dict(bg=bg_soft("#6a040f", "#e85d04", 2), fn=s1, h="Botín, Madrid", sub="abierto sin parar"),
    dict(bg=bg_soft("#1d3557", "#a8dadc", 3), fn=s2, h="Más antiguo que", sub="Estados Unidos"),
    dict(bg=bg_soft("#370617", "#dc2f02", 4), fn=s3, h="El mismo horno", sub="de leña"),
    dict(bg=bg_soft("#9d0208", "#f48c06", 5), fn=s4, big="1725", h="El restaurante más viejo del mundo es español"),
]

META = dict(
    title="El restaurante más viejo del mundo es español",
    thumb="EL MÁS VIEJO DEL MUNDO: 1725",
    description="Sobrino de Botín, en Madrid, abre sin interrupción desde 1725 y Guinness World Records lo reconoce "
                "como el restaurante más antiguo del mundo. Abrió 51 años antes de que existiera Estados Unidos, y su "
                "horno de leña sigue siendo el de entonces.\n\n"
                "Comenta un dato y sales en EL MUSEO DEL DATO LOCO con tu @.\n"
                "#shorts #españa #madrid #curiosidades #datoscuriosos #botin",
    tags=["restaurante más antiguo del mundo", "Botín", "Sobrino de Botín", "Madrid", "España", "Guinness",
          "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Habías comido allí? 🍽️ Esta noche, Dato loco #32. Y comenta un dato: puede salir en el museo",
    related="El Museo del Dato Loco, episodio 0 (0030-museo-ep0)",
)

facts = [
    ("Sobrino de Botín (Madrid, fundado en 1725) es el restaurante más antiguo del mundo en funcionamiento continuo "
     "según Guinness World Records",
     "Smithsonian Magazine 'The oldest restaurant in the world just turned 300 years old' (2025); esMadrid.com, "
     "ficha 'Botín' (Ayuntamiento de Madrid) — consultadas el 26/12/2026",
     "verificado"),
    ("Abrió antes que la independencia de Estados Unidos (4/7/1776): 51 años antes",
     "Cálculo con las fechas anteriores; Declaración de Independencia, 1776 (National Archives)",
     "verificado"),
    ("Su horno de leña es el original de 1725 y sigue en uso",
     "Mental Floss 'Botín, the world's oldest restaurant' (2025); Smithsonian Magazine (2025) — 26/12/2026",
     "verificado en prensa (lo afirma el restaurante; no es dato de Guinness). No se dice que nunca se haya apagado"),
]
