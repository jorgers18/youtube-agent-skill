"""DATO LOCO #23 — La Navidad estuvo prohibida en Inglaterra de 1647 a 1660 (Parlamento puritano).

Ganchos candidatos (CRECIMIENTO.md):
  1. "Durante trece años, la Navidad fue ilegal en Inglaterra."   (número imposible + contradicción)  <- ELEGIDO
  2. "Hubo un país donde celebrar la Navidad estaba prohibido."    (esto no debería existir)
  3. "¿Te imaginas que la policía te cancelara la Navidad?"        (pregunta directa)
Bucle: la última frase acaba en "porque es verdad:" y enlaza con la primera.
"""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #23"

LINES = [
    "Durante trece años, la Navidad fue ilegal en Inglaterra.",
    "En mil seiscientos cuarenta y siete, el Parlamento la prohibió por ley.",
    "Los puritanos decían que era una fiesta de excesos, sin base en la Biblia.",
    "Mandaban soldados a cortar misas y fiestas, y hubo disturbios en varias ciudades.",
    "Hasta que en mil seiscientos sesenta volvió el rey Carlos Segundo, y con él, la Navidad.",
    "¿Tú te habrías saltado la ley? Comenta y sígueme, porque es verdad:",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos
def bg_sky(c1, c2, seed=1, snow=0, ground=None):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for _ in range(snow):
        x, y = random.randint(0, 1080), random.randint(250, 1900)
        o.append(f'<circle cx="{x}" cy="{y}" r="{random.choice((4, 6, 8))}" fill="#fff" opacity="{random.uniform(.25, .7):.2f}"/>')
    if ground:
        o.append(f'<path d="M0 1600 Q270 1550 540 1590 T1080 1560 L1080 1920 L0 1920 Z" fill="{ground}"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def tree(x, y, k, lights_t=None):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8" stroke-linejoin="round">',
         '<rect x="-40" y="0" width="80" height="90" fill="#7f5539"/>',
         '<path d="M-260 20 L0 -230 L260 20 Z" fill="#2d6a4f"/>',
         '<path d="M-210 -150 L0 -380 L210 -150 Z" fill="#40916c"/>',
         '<path d="M-150 -290 L0 -500 L150 -290 Z" fill="#52b788"/>',
         '<path d="M0 -560 l22 45 l50 6 l-37 34 l10 50 l-45 -25 l-45 25 l10 -50 l-37 -34 l50 -6 Z" fill="#ffd60a"/>']
    if lights_t is not None:
        for i, (lx, ly) in enumerate(((-150, -20), (90, -60), (-60, -200), (120, -180), (-40, -340), (60, -400), (180, 0))):
            on = (lights_t * 3 + i) % 2 < 1.2
            o.append(f'<circle cx="{lx}" cy="{ly}" r="20" fill="{("#ef233c", "#ffd60a", "#4cc9f0")[i % 3] if on else "#555"}"/>')
    o.append('</g>')
    return "".join(o)


def ban(x, y, k):
    """Señal de prohibido encima de lo que sea."""
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" opacity="0.92">'
            '<circle r="330" fill="none" stroke="#d62828" stroke-width="56"/>'
            '<line x1="-230" y1="-230" x2="230" y2="230" stroke="#d62828" stroke-width="56"/></g>')


def scroll(x, y, k, t):
    lines = "".join(f'<rect x="-170" y="{-150 + i * 55}" width="{340 - (i % 3) * 60}" height="18" rx="9" fill="#7f5539" opacity=".55"/>' for i in range(6))
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f}) rotate({3 * math.sin(t * 2):.1f})" stroke="#111" stroke-width="8">'
            '<rect x="-230" y="-260" width="460" height="520" fill="#fdf0d5"/>'
            '<rect x="-260" y="-300" width="520" height="60" rx="30" fill="#e9c46a"/>'
            '<rect x="-260" y="240" width="520" height="60" rx="30" fill="#e9c46a"/>'
            f'<g stroke="none">{lines}</g>'
            '<circle cx="120" cy="190" r="55" fill="#c1121f"/></g>')


def stamp(x, y, k, txt="LEY 1647"):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f}) rotate(-12)">'
            '<rect x="-230" y="-70" width="460" height="130" rx="16" fill="none" stroke="#d62828" stroke-width="14"/>'
            f'<text y="28" {FONT} font-size="80" text-anchor="middle" fill="#d62828">{txt}</text></g>')


def soldier(x, y, s, a=0.0, flip=False):
    """Soldado: persona con casco metálico y pica."""
    out = person(x, y, s, skin="light", hair="buzz", shirt="#9d0208", pants="#3d405b", face="smile" if a < .05 else "shock",
                 mouth=a if a > 0.05 else None, flip=flip)
    sg = -1 if flip else 1
    out += (f'<g transform="translate({x},{y}) scale({sg * s},{s})">'
            '<path d="M-130 -150 Q-120 -260 0 -262 Q120 -260 130 -150 Z" fill="#adb5bd" stroke="#111" stroke-width="8"/>'
            '<path d="M-175 -150 L175 -150 L150 -125 L-150 -125 Z" fill="#6c757d" stroke="#111" stroke-width="8"/>'
            '<line x1="190" y1="-520" x2="190" y2="330" stroke="#7f5539" stroke-width="20"/>'
            '<path d="M190 -600 L220 -510 L160 -510 Z" fill="#adb5bd" stroke="#111" stroke-width="6"/></g>')
    return out


def crown(x, y, k, t):
    return (f'<g transform="translate({x:.0f},{y + 15 * math.sin(t * 3):.0f}) scale({k:.2f})" stroke="#111" stroke-width="10" stroke-linejoin="round">'
            '<path d="M-200 80 L-220 -120 L-110 -20 L0 -160 L110 -20 L220 -120 L200 80 Z" fill="#ffd60a"/>'
            '<rect x="-205" y="70" width="410" height="60" rx="14" fill="#f4a261"/>'
            '<circle cx="0" cy="100" r="20" fill="#d62828"/><circle cx="-120" cy="100" r="16" fill="#3a86ff"/><circle cx="120" cy="100" r="16" fill="#3a86ff"/></g>')


def bubble(x, y, k, txt, w=420):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><path d="M{-w / 2} -70 h{w} v120 h-{w / 2 - 40} l-50 50 l0 -50 h-{w / 2 - 10} Z" fill="#fff" stroke="#111" stroke-width="6"/>'
            f'<text y="12" {FONT} font-size="52" text-anchor="middle" fill="#111">{txt}</text></g>')


def dude(x, y, s, a=0.0, face="shock", shirt="#2a9d8f", flip=False):
    return person(x, y, s, skin="tan", hair="curly", haircol="#3d2b1f", shirt=shirt, pants="#22223b",
                  face=face, mouth=a if a > 0.05 else None, flip=flip)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: árbol de Navidad con señal de prohibido
    ti = wt(W, "ilegal", D * 0.55)
    out = tree(540, 1540, 1.0, t)
    out += card(540, 900, ease(t / 0.3), "13 AÑOS", "#ffd60a", "#111", 84, 460)
    if t >= ti:
        k = ease((t - ti) / 0.25)
        out += ban(540, 1310, 1.0 * k)
        out += card(540, 1760, k, "NAVIDAD ILEGAL", "#d62828", "#fff", 62, 640)
    return out


def s1(t, a, W, D):  # 1647, el Parlamento la prohíbe por ley
    tp, tl = wt(W, "Parlamento", D * 0.55), wt(W, "ley", D * 0.85)
    out = scroll(540, 1150, 1.0, t)
    out += card(540, 720, ease(t / 0.3), "AÑO 1647", "#fff", "#d62828", 70, 480)
    if t >= tp:
        out += card(540, 1640, ease((t - tp) / 0.3), "EL PARLAMENTO", "#ffd60a", "#111", 58, 640)
    if t >= tl:
        out += stamp(540, 1060, ease((t - tl) / 0.2) * 1.1)
    return out


def s2(t, a, W, D):  # los puritanos: fiesta de excesos, sin base en la Biblia
    te, tb = wt(W, "excesos", D * 0.45), wt(W, "Biblia", D * 0.85)
    out = person(540, 1500, 1.0, skin="light", hair="slick", haircol="#111", shirt="#212529", pants="#212529",
                 face="sad", mouth=a if a > 0.05 else None, cap="#111")
    if t >= te:
        out += bubble(540, 760, ease((t - te) / 0.3), "¡DEMASIADA FIESTA!", 700)
    if t >= tb:
        out += card(540, 1800, ease((t - tb) / 0.3), "NI RASTRO EN LA BIBLIA", "#fff", "#111", 48, 820)
    return out


def s3(t, a, W, D):  # soldados cortando fiestas y disturbios
    ts, td = wt(W, "soldados", D * 0.2), wt(W, "disturbios", D * 0.7)
    x = 1250 - 500 * ease(min(1, max(0, (t - ts) / 0.8)))
    out = tree(260, 1500, 0.7, t if t < td else None) + dude(330, 1600, 0.65, 0, "shock")
    out += soldier(x, 1600, 0.75, a, flip=True)
    if t >= ts:
        out += card(540, 720, ease((t - ts) / 0.3), "SOLDADOS EN LA CALLE", "#fff", "#9d0208", 50, 780)
    if t >= td:
        random.seed(3)
        for i in range(8):
            px, py = random.randint(120, 960), random.randint(900, 1300)
            sh = 12 * math.sin(t * 20 + i)
            out += f'<text x="{px + sh:.0f}" y="{py}" {FONT} font-size="{random.choice((60, 80, 100))}" fill="#ffd60a" stroke="#111" stroke-width="4">{"¡!" if i % 2 else "¡NO!"}</text>'
        out += card(540, 1800, ease((t - td) / 0.3), "¡DISTURBIOS!", "#d62828", "#fff", 62, 560)
    return out


def s4(t, a, W, D):  # 1660, vuelve el rey y vuelve la Navidad
    tr, tn = wt(W, "Carlos", D * 0.5), wt(W, "Navidad", D * 0.9)
    out = card(540, 720, ease(t / 0.3), "AÑO 1660", "#fff", "#1d3557", 70, 480)
    if t < tn:
        out += crown(540, 1150, ease(max(0, t - D * 0.1) / 0.5), t)
    if t >= tr:
        out += card(540, 1450, ease((t - tr) / 0.3), "VUELVE EL REY", "#ffd60a", "#111", 58, 560)
    if t >= tn:
        k = ease((t - tn) / 0.4)
        out = confetti_fall(t, 7, 60) + card(540, 720, 1, "AÑO 1660", "#fff", "#1d3557", 70, 480)
        out += tree(540, 1500, 1.0 * k, t) + card(540, 1780, k, "¡VUELVE LA NAVIDAD!", "#2d6a4f", "#fff", 56, 760)
    return out


def s5(t, a, W, D):  # CTA + bucle (vuelve el árbol prohibido)
    out = tree(540, 1500, 0.95, t) + ban(540, 1280, 0.95 * (0.95 + 0.05 * math.sin(t * 4)))
    out += card(540, 760, ease(t / 0.4), "¿TE LA SALTARÍAS?", "#fff", "#111", 60, 760)
    return out


SCENES = [
    dict(bg=bg_sky("#03071e", "#370617", 1, snow=50, ground="#e9ecef"), fn=s0, big="#23", h="Navidad prohibida", sub="durante trece años"),
    dict(bg=bg_sky("#3d2b1f", "#7f5539", 2, snow=10), fn=s1, h="Inglaterra, 1647", sub="prohibida por ley"),
    dict(bg=bg_sky("#495057", "#212529", 3, snow=10), fn=s2, h="Los puritanos", sub="no les gustaba nada"),
    dict(bg=bg_sky("#14213d", "#000000", 4, snow=40, ground="#ced4da"), fn=s3, h="Ni misas ni fiestas", sub="soldados en la calle"),
    dict(bg=bg_sky("#1d3557", "#457b9d", 5, snow=30), fn=s4, h="1660", sub="vuelve el rey"),
    dict(bg=bg_sky("#03071e", "#370617", 6, snow=50, ground="#e9ecef"), fn=s5, h="¿Y tú?", sub="Comenta y sígueme"),
]

META = dict(
    title="La Navidad estuvo PROHIBIDA durante 13 años",
    thumb="DATO LOCO #23: ¡SIN FIESTA!",
    description="Navidad prohibida: en 1647 el Parlamento de Inglaterra, dominado por los puritanos, abolió por ley la "
                "Navidad (junto a Pascua y Pentecostés). Hubo soldados disolviendo misas y fiestas y disturbios en varias "
                "ciudades, hasta que con la vuelta del rey Carlos II en 1660 se recuperó. ¿Tú te habrías saltado la ley? "
                "#shorts #navidad #historia #curiosidades #datoscuriosos",
    tags=["navidad", "navidad prohibida", "historia", "inglaterra", "puritanos", "cromwell", "curiosidades de navidad",
          "dato loco", "datos curiosos", "shorts"],
    made_for_kids=False,
    pinned="¿Tú habrías celebrado la Navidad a escondidas? 🎄 Te leo en comentarios. "
           "Esta noche, Dato loco #24. ¡Sígueme para no perdértelo!",
    related="Dato loco #19: Un año hubo dos Gordos de Navidad (0019-dos-gordos-navidad)",
)

facts = [
    ("En junio de 1647 el Parlamento inglés (puritano) abolió por ordenanza las fiestas de Navidad, Pascua y Pentecostés",
     "National Army Museum (nam.ac.uk, 'Christmas during the British Civil Wars'); History Today ('Christmas under the Puritans'); "
     "Historic UK ('A Puritan Christmas under Cromwell') — consultadas el 22/12/2026",
     "verificado"),
    ("Motivo: la veían como fiesta de excesos y sin base bíblica (y de raíz católica)",
     "History Today; Historic UK; Univ. de Southampton (2011) — 22/12/2026",
     "verificado"),
    ("Soldados disolvían servicios religiosos y celebraciones; hubo disturbios pro-Navidad (p. ej. Canterbury 1647)",
     "National Army Museum; Historic UK — 22/12/2026",
     "verificado"),
    ("La prohibición duró hasta la Restauración de Carlos II en 1660 (1647-1660 = 13 años)",
     "National Geographic ('Christmas ban England Puritans Cromwell'); Historic UK; Loughborough University (2019) — 22/12/2026",
     "verificado (algunas fuentes redondean a 'unos 15 años'; el cómputo 1647-1660 da 13)"),
    ("No se atribuye a Cromwell en persona: fue el Parlamento (el vídeo no lo nombra en LINES)",
     "Country Life ('Did Oliver Cromwell really cancel Christmas?'); NAM — 22/12/2026", "precisión"),
]
