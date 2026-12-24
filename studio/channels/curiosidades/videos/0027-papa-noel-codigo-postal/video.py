"""DATO LOCO #27 — Papá Noel tiene código postal de verdad: H0H 0H0 (Correos de Canadá, desde 1982).

Ganchos candidatos (CRECIMIENTO.md §11-12: Nochebuena, imposible en 6 palabras):
  1. "Papá Noel tiene código postal: H0H 0H0."              (situación imposible + cifra)  <- ELEGIDO
  2. "Si escribes a Papá Noel, te contestan. De verdad."    (promesa)
  3. "¿Cuál es la dirección de Papá Noel? Existe."          (pregunta directa)
Bucle: la última frase acaba en "porque Papá Noel" y enlaza con la primera.
Duración objetivo: 19-23 s, 5 frases. Actualidad: 24/12, Nochebuena.
"""
import math
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #27"

LINES = [
    "Papá Noel tiene código postal: hache, cero, hache, cero, hache, cero.",
    "Es real: lo usa Correos de Canadá para las cartas al Polo Norte.",
    "Desde mil novecientos ochenta y dos, miles de carteros voluntarios las contestan.",
    "Ya han respondido más de treinta millones de cartas.",
    "¿Le escribirías esta Nochebuena? Comenta y sígueme, porque Papá Noel",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos
def bg_snow(c1, c2, seed=1):
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>',
         '<path d="M0 1700 Q270 1640 540 1700 T1080 1690 L1080 1920 L0 1920 Z" fill="#fff"/>']
    for i in range(40):
        x, y, r = (i * 271 + seed * 37) % 1080, (i * 197 + seed * 53) % 1650, 4 + (i * 7) % 8
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".8"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def envelope_card(x, y, k, rot=0.0, code=True):
    """Sobre con la dirección de Papá Noel."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f}) rotate({rot:.1f})" stroke="#111" stroke-width="8" stroke-linejoin="round">',
         '<rect x="-330" y="-210" width="660" height="420" rx="20" fill="#fefae0"/>',
         '<path d="M-330 -210 L0 30 L330 -210" fill="none"/>',
         '<rect x="190" y="-180" width="110" height="130" fill="#e63946"/><circle cx="245" cy="-115" r="30" fill="#fff" stroke-width="5"/>']
    o.append(f'<text x="-280" y="80" {FONT} font-size="46" fill="#111" stroke="none">SANTA CLAUS</text>'
             f'<text x="-280" y="135" {FONT} font-size="40" fill="#111" stroke="none">NORTH POLE · CANADA</text>')
    if code:
        o.append(f'<rect x="-290" y="150" width="380" height="54" rx="10" fill="#ffd60a" stroke-width="5"/>'
                 f'<text x="-100" y="195" {FONT} font-size="48" text-anchor="middle" fill="#c1121f" stroke="none">H0H 0H0</text>')
    o.append('</g>')
    return "".join(o)


def santa(x, y, k, t=0.0):
    """Papá Noel sencillo (cabeza y hombros)."""
    b = 6 * math.sin(t * 4)
    return (f'<g transform="translate({x:.0f},{y + b:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8" stroke-linejoin="round">'
            '<path d="M-220 260 Q-200 60 0 60 Q200 60 220 260 Z" fill="#d62828"/>'
            '<circle cx="0" cy="-40" r="130" fill="#ffd7ba"/>'
            '<path d="M-130 -10 Q-150 200 0 230 Q150 200 130 -10 Q60 40 0 30 Q-60 40 -130 -10 Z" fill="#fff"/>'
            '<path d="M-60 40 Q0 70 60 40" fill="none" stroke="#111"/>'
            '<circle cx="-45" cy="-60" r="14" fill="#111"/><circle cx="45" cy="-60" r="14" fill="#111"/>'
            '<circle cx="0" cy="-20" r="24" fill="#f4978e"/>'
            '<path d="M-140 -110 Q0 -330 170 -210 L130 -110 Z" fill="#d62828"/>'
            '<rect x="-150" y="-135" width="300" height="50" rx="25" fill="#fff"/>'
            '<circle cx="185" cy="-215" r="38" fill="#fff"/></g>')


def mailbox(x, y, k, t=0.0):
    flag_a = -40 + 40 * (0.5 + 0.5 * math.sin(t * 3))
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8" stroke-linejoin="round">'
            '<rect x="-20" y="0" width="40" height="300" fill="#6c584c"/>'
            '<path d="M-170 0 L-170 -160 Q-170 -260 0 -260 Q170 -260 170 -160 L170 0 Z" fill="#d62828"/>'
            '<rect x="-110" y="-140" width="220" height="30" rx="10" fill="#111"/>'
            f'<g transform="translate(170,-140) rotate({flag_a:.0f})"><rect x="0" y="-10" width="16" height="120" fill="#ffd60a"/>'
            '<rect x="0" y="-10" width="80" height="50" fill="#ffd60a"/></g></g>')


def letters_pile(t, n):
    o = []
    for i in range(n):
        x = 180 + (i * 137) % 720
        y = 1640 - (i // 6) * 70
        o.append(f'<g transform="translate({x},{y}) rotate({(i * 23) % 30 - 15})" stroke="#111" stroke-width="5">'
                 '<rect x="-70" y="-45" width="140" height="90" rx="8" fill="#fefae0"/><path d="M-70 -45 L0 10 L70 -45" fill="none"/></g>')
    return "".join(o)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: sobre con H0H 0H0 visible desde t=0
    return envelope_card(540, 1320, 1.15, 3 * math.sin(t * 2))


def s1(t, a, W, D):  # Correos de Canadá -> Polo Norte
    tp = wt(W, "Polo", D * 0.6)
    out = mailbox(300, 1450, 1.0, t)
    fly = ease(min(1, t / 1.2))
    out += envelope_card(300 + 420 * fly, 1150 - 120 * fly, 0.45, -10 + 20 * fly)
    if t >= tp:
        out += card(760, 1700, ease((t - tp) / 0.3), "POLO NORTE", "#fff", "#1d3557", 58, 440)
    return out


def s2(t, a, W, D):  # 1982, carteros voluntarios
    out = santa(540, 1350, ease(t / 0.4) * 1.0, t)
    tv = wt(W, "voluntarios", D * 0.7)
    if t >= tv:
        out += card(540, 1780, ease((t - tv) / 0.3), "MILES DE ELFOS", "#2a9d8f", "#fff", 58, 540)
    return out


def s3(t, a, W, D):  # +30 millones de cartas
    n = min(30, int(t * 14) + 1)
    return letters_pile(t, n)


def s4(t, a, W, D):  # CTA + bucle
    out = confetti_fall(t, 27, 40) + envelope_card(540, 1300, 0.9, 3 * math.sin(t * 2))
    out += card(540, 1760, ease(t / 0.4), "¿LE ESCRIBIRÍAS?", "#fff", "#c1121f", 58, 600)
    return out


SCENES = [
    dict(bg=bg_snow("#1d3557", "#457b9d", 1), fn=s0, big="H0H 0H0", h="El código postal de Papá Noel"),
    dict(bg=bg_snow("#457b9d", "#a8dadc", 2), fn=s1, h="Correos de Canadá", sub="Santa Claus · North Pole"),
    dict(bg=bg_snow("#9d0208", "#e63946", 3), fn=s2, big="1982", h="Le contestan", sub="carteros voluntarios"),
    dict(bg=bg_snow("#1b4332", "#40916c", 4), fn=s3, big="+30 M", h="cartas respondidas"),
    dict(bg=bg_snow("#1d3557", "#457b9d", 5), fn=s4, big="H0H 0H0", h="Feliz Nochebuena", sub="Comenta y sígueme"),
]

META = dict(
    title="Papá Noel tiene código postal: H0H 0H0",
    thumb="H0H 0H0",
    description="Es real: Correos de Canadá (Canada Post) tiene una dirección oficial para Papá Noel: SANTA CLAUS, "
                "NORTH POLE H0H 0H0, CANADA. Desde 1982, miles de empleados voluntarios ('elfos postales') "
                "contestan las cartas, y ya llevan más de 30 millones. ¿Le escribirías esta Nochebuena? "
                "#shorts #navidad #nochebuena #papanoel #curiosidades #datoscuriosos",
    tags=["papá noel", "código postal papá noel", "H0H 0H0", "carta a papá noel", "Nochebuena", "Navidad",
          "Canada Post", "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Qué le pedirías a Papá Noel si te contestara de verdad? 🎅 Esta noche, Dato loco #28. "
           "¡Sígueme para no perdértelo!",
    related="Dato loco #16: La primera canción que sonó en el espacio fue un villancico (0016-jingle-bells-espacio)",
)

facts = [
    ("Canada Post publica una dirección oficial para Papá Noel con el código postal H0H 0H0 "
     "(SANTA CLAUS, NORTH POLE H0H 0H0, CANADA) y contesta las cartas",
     "Canada Post, 'Write a letter to Santa' (canadapost-postescanada.ca/holiday); Gobierno de Canadá, nota de "
     "prensa 2012 'A message from the most famous post office in the world' (canada.ca); CTV News 2026 — "
     "consultadas el 24/12/2026",
     "verificado"),
    ("El programa existe desde 1982 y lo llevan miles de empleados voluntarios ('postal elves': 9.000-11.000 "
     "según el año)",
     "Canada Post, nota de prensa 2013 ('Postal elves ready...'); canada.ca, notas 2010 y 2011 — 24/12/2026",
     "verificado"),
    ("Más de 30 millones de cartas respondidas desde 1982",
     "Canada Post, nota de prensa 2/12/2020 ('more than 30 million letters'); CP24/CTV 2026 cita más de 46 "
     "millones — 24/12/2026",
     "verificado (se usa la cifra prudente de 30 M; la de 46 M es de un portavoz en 2026)"),
]
