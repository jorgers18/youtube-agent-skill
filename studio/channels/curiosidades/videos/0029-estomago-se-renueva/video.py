"""DATO LOCO #29 — Tu estómago se renueva cada cuatro días: su capa interior (células de la superficie) se gasta con
el ácido y se sustituye cada 3-5 días.

Ganchos candidatos (CRECIMIENTO.md §11-12: "tu cuerpo", imposible en 6 palabras):
  1. "Tu estómago se renueva cada cuatro días."               (cifra + "tú")              <- ELEGIDO
  2. "Tu estómago se comería a sí mismo."                     (imposible, pero sin cifra)
  3. "Tu estómago de hoy no existía la semana pasada."        (largo, se entiende peor sin imagen)
Navidad: "la cena de Nochebuena la digiere un forro que hace una semana no existía".
Bucle: la última frase acaba en "porque" -> "Tu estómago se renueva...". La escena final vuelve a la imagen del gancho
y la barra del museo (24/50) desaparece en los últimos 0,35 s.
Duración objetivo: 19-23 s, 5 frases. Título 34 caracteres.
"""
import math
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #29"

LINES = [
    "Tu estómago se renueva por dentro cada cuatro días.",
    "Su ácido es tan fuerte que podría comerse su propia pared.",
    "Por eso la capa de dentro se gasta, y fabrica una nueva cada tres a cinco días.",
    "La cena de Nochebuena la digiere un estómago que hace una semana no existía.",
    "Comenta un dato y sales en el museo. Sígueme, porque",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
SUBS, GOAL = 24, 50


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


# ---------------------------------------------------------------- fondos
def bg_soft(c1, c2, seed=1):
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for i in range(14):
        x, y, r = (i * 293 + seed * 41) % 1080, (i * 211 + seed * 67) % 1920, 20 + (i * 13) % 40
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".18"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" '
            f'fill="{fill}" stroke="#111" stroke-width="6"/><text y="18" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


STOMACH = ("M-120 -330 Q-140 -200 -80 -140 Q-260 -60 -250 120 Q-230 330 0 340 Q220 340 300 180 Q360 40 250 -60 "
           "Q160 -130 60 -80 Q-10 -140 -40 -330 Z")


def stomach(x, y, k, t=0.0, lining=1.0, acid=False, newglow=0.0, face="smile"):
    """Estómago con su forro interior. lining: 0..1 cuánto forro queda (se 'gasta'); newglow: brillo de forro nuevo."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke-linejoin="round">',
         f'<path d="{STOMACH}" fill="#ff8fab" stroke="#111" stroke-width="12"/>']
    # forro interior (capa rosa clara), discontinua cuando se gasta
    dash = f'stroke-dasharray="{60 * lining + 1:.0f} {60 * (1 - lining) + 1:.0f}"'
    col = "#fff3b0" if newglow > 0 else "#ffc8dd"
    o.append(f'<path d="{STOMACH}" transform="scale(.82) translate(20,10)" fill="none" stroke="{col}" stroke-width="34" {dash}/>')
    if newglow > 0:
        o.append(f'<path d="{STOMACH}" transform="scale(.82) translate(20,10)" fill="none" stroke="#fff" stroke-width="56" '
                 f'opacity="{0.35 * newglow:.2f}"/>')
    if acid:  # charco de ácido con burbujas
        o.append('<path d="M-200 180 Q0 230 260 150 Q230 300 0 300 Q-200 300 -200 180 Z" fill="#b5e48c" opacity=".9"/>')
        for j in range(6):
            ph = (t * 0.9 + j / 6) % 1
            o.append(f'<circle cx="{-150 + j * 70}" cy="{260 - ph * 120:.0f}" r="{10 + j % 3 * 5}" fill="#d9ed92" '
                     f'stroke="#111" stroke-width="4" opacity="{1 - ph:.2f}"/>')
    # carita
    ey = -10 + 4 * math.sin(t * 3)
    o.append(f'<circle cx="-40" cy="{ey:.0f}" r="18" fill="#111"/><circle cx="60" cy="{ey:.0f}" r="18" fill="#111"/>')
    if face == "smile":
        o.append('<path d="M-30 60 Q10 110 60 60" fill="none" stroke="#111" stroke-width="10" stroke-linecap="round"/>')
    else:
        o.append('<ellipse cx="15" cy="80" rx="30" ry="36" fill="#6d2e46" stroke="#111" stroke-width="8"/>')
    o.append('</g>')
    return "".join(o)


def calendar(x, y, k, day):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})"><rect x="-120" y="-110" width="240" height="230" rx="20" '
            f'fill="#fff" stroke="#111" stroke-width="8"/><rect x="-120" y="-110" width="240" height="70" rx="20" fill="#e63946" '
            f'stroke="#111" stroke-width="8"/><text y="-58" {FONT} font-size="36" fill="#fff">DÍA</text>'
            f'<text y="90" {FONT} font-size="130" fill="#111">{day}</text></g>')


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
    return stomach(540, 1320, 1.05, t, newglow=0.6 + 0.4 * math.sin(t * 4)) + card(540, 1780, 1, "¡NUEVO!", "#ffd60a", "#111", 66, 360)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: "4 DÍAS" en grande (texto) + estómago brillando desde t=0
    return hook_image(t)


def s1(t, a, W, D):  # ácido que podría comerse la pared
    tp = wa(W, ["pared"], D * 0.75)
    out = stomach(540, 1300, 1.0, t, acid=True, face="smile" if t < tp else "oh")
    out += card(540, 1780, ease(min(1, t / 0.3)), "pH 1-2", "#b5e48c", "#111", 66, 320)
    return out


def s2(t, a, W, D):  # el forro se gasta y se fabrica nuevo (3-5 días)
    tn = wa(W, ["nueva"], D * 0.45)
    if t < tn:
        lin, glow = 1 - 0.8 * ease(t / max(0.3, tn)), 0
    else:
        lin, glow = 0.2 + 0.8 * ease((t - tn) / 0.8), 1.0
    day = min(5, 1 + int(t / max(0.1, D) * 5))
    return stomach(460, 1330, 0.9, t, lining=lin, newglow=glow) + calendar(860, 900, 0.9, day)


def s3(t, a, W, D):  # Nochebuena: turrón y cena para un estómago "recién estrenado"
    out = stomach(540, 1380, 0.95, t, newglow=0.5)
    for i, (dx, col) in enumerate(((-300, "#f4a261"), (0, "#e9c46a"), (300, "#e76f51"))):
        k = ease((t - i * 0.35) / 0.4)
        if k > 0:
            yy = 860 + 40 * math.sin(t * 3 + i)
            out += (f'<g transform="translate({540 + dx},{yy:.0f}) scale({k:.2f})"><rect x="-90" y="-40" width="180" height="80" '
                    f'rx="14" fill="{col}" stroke="#111" stroke-width="7"/><path d="M-90 0 h180" stroke="#fff" stroke-width="6"/></g>')
    tw = wa(W, ["semana"], D * 0.7)
    if t >= tw:
        out += card(540, 1800, ease((t - tw) / 0.3), "HACE 7 DÍAS: NO EXISTÍA", "#fff", "#111", 46, 700)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["comenta"], 0.0)
    out = confetti_fall(t, 29, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1000)
    return out


SCENES = [
    dict(bg=bg_soft("#ff4d6d", "#ffb3c1", 1), fn=s0, big="4 DÍAS", h="Tu estómago se renueva por dentro cada"),
    dict(bg=bg_soft("#2d6a4f", "#95d5b2", 2), fn=s1, h="Ácido muy fuerte", sub="se comería su pared"),
    dict(bg=bg_soft("#7209b7", "#c77dff", 3), fn=s2, h="Capa nueva", sub="cada 3-5 días"),
    dict(bg=bg_soft("#9d0208", "#f48c06", 4), fn=s3, h="Cena de Nochebuena", sub="estómago recién estrenado"),
    dict(bg=bg_soft("#ff4d6d", "#ffb3c1", 5), fn=s4, big="4 DÍAS", h="Tu estómago se renueva por dentro cada"),
]

META = dict(
    title="Tu estómago se renueva por dentro cada 4 días",
    thumb="ESTÓMAGO NUEVO CADA 4 DÍAS",
    description="El ácido de tu estómago es tan fuerte que podría atacar su propia pared. Por eso la capa interior que "
                "lo protege se gasta y se sustituye por células nuevas cada 3-5 días. La cena de Nochebuena la digiere "
                "un forro que hace una semana no existía.\n\n"
                "Y esta noche abre EL MUSEO DEL DATO LOCO: comenta un dato y sales en el museo con tu @.\n"
                "#shorts #tucuerpo #curiosidades #datoscuriosos #estomago #navidad",
    tags=["estómago", "estómago se renueva", "cuerpo humano", "tu cuerpo", "ácido del estómago", "dato loco",
          "datos curiosos", "sabías que", "Navidad", "shorts"],
    made_for_kids=False,
    pinned="¿Lo sabías? 🍽️ Esta noche abre el Museo del Dato Loco: tu nombre puede estar en la pared",
    related="Dato loco #28: Tu nariz respira por turnos, ahora mismo (0028-nariz-respira-por-turnos)",
)

facts = [
    ("Las células de la superficie del estómago (mucosas de superficie y de las fositas) se renuevan en unos 3 días; "
     "las del cuello, en torno a una semana",
     "World J Gastroenterol 2010, editorial sobre renovación de la mucosa gástrica (PMC2816264) — consultada el 25/12/2026",
     "verificado"),
    ("El epitelio de superficie del estómago se sustituye cada 3-6 días (4-5 días según Aberdeen, 4-6 según Leeds)",
     "Univ. de Aberdeen, 'A short review of histology' (abdn.ac.uk); Univ. de Leeds, Histology Guide 'Stomach' "
     "(histology.leeds.ac.uk) — 25/12/2026",
     "verificado ('cada 3-5 días'; el '4 días' del título es la cifra media)"),
    ("El ácido gástrico (HCl, pH ~1-2) dañaría la pared si no fuera por la capa de moco y la renovación continua",
     "Alaska Science Forum 'Why doesn't the stomach digest itself' (gi.alaska.edu); PMC2816264 — 25/12/2026",
     "verificado"),
]
