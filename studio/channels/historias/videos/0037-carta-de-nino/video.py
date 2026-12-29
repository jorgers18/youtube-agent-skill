"""DATO LOCO #37 — Baarle-Hertog (Bélgica) / Baarle-Nassau (Países Bajos): el término belga está partido en 22 enclaves
dentro de los Países Bajos, y dentro de algunos de ellos hay 7 contraenclaves neerlandeses. La frontera atraviesa calles,
cafés y casas; cada casa es del país donde cae su puerta principal (Loveren 2: la raya pasa por mitad de la puerta).

Ganchos candidatos (CRECIMIENTO.md §11-13: geografía visual, mapa grande desde el fotograma 0, imposible en 6 palabras):
  1. "En este pueblo la frontera cruza las casas."   (imposible visual, 42 caracteres)   <- ELEGIDO
  2. "Este pueblo tiene 30 trozos de dos países."     (cifra, menos imagen)
  3. "Duermes en Bélgica y cenas en Holanda."         (bueno, pero no se entiende sin contexto)
Bucle: la última frase acaba en "porque" -> "En este pueblo...". La escena final vuelve a la imagen del gancho y la barra del
museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases.
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 48, 50  # suscriptores del canal (29/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #37"

LINES = [
    "En este pueblo la frontera cruza las casas.",
    "Es Bárle: un trozo de Bélgica partido en veintidós islas dentro de los Países Bajos.",
    "Y dentro de algunas islas belgas hay otras islas holandesas, como una muñeca rusa.",
    "La raya pasa por cafés y salones, y tu casa es del país donde cae tu puerta.",
    "Faltan dos para abrir el museo: comenta un dato. Sígueme, porque",
]

# ---------------------------------------------------------------- helpers (barra del edificio copiada de 0032)
def text_pop(txt, x, y, k, size=120, fill=PINK):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    """Static big sign (no fade): readable from frame 0."""
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def edificio_bar(t, D, subs=None, goal=50):
    """Closing card of the community series (last ~2 s): building bar SUBS/50 + comment CTA (copied from 0029)."""
    subs = SUBS if subs is None else subs
    k = ease((t - (D - 2.2)) / 0.35)
    if k <= 0:
        return ""
    fw = 780 * subs / goal * min(1.0, k * 1.3)
    o = [f'<g opacity="{k:.2f}"><rect x="0" y="0" width="1080" height="1920" fill="#0b0b1a" opacity=".82"/>'
         # tiny building icon
         '<g transform="translate(540,640)"><rect x="-150" y="-60" width="300" height="200" fill="#4a4e69" stroke="#fff" stroke-width="6"/>'
         '<rect x="-40" y="40" width="80" height="100" fill="#ffd166"/>'
         + "".join(f'<rect x="{-130 + i * 55}" y="-40" width="40" height="30" fill="#b08968"/>' for i in range(5))
         + '<rect x="-60" y="-330" width="120" height="90" fill="none" stroke="#ffd166" stroke-width="5" stroke-dasharray="12 10"/>'
         '<text x="0" y="-270" ' + FONT + ' font-size="44" fill="#ffd166" text-anchor="middle">13</text></g>'
         f'<text x="540" y="920" {FONT} font-size="54" fill="#fff" text-anchor="middle">EL EDIFICIO DE LOS MISTERIOS</text>'
         '<rect x="140" y="990" width="800" height="100" rx="50" fill="#0d0f16" stroke="#fff" stroke-width="8"/>'
         f'<rect x="150" y="1000" width="{fw:.0f}" height="80" rx="40" fill="{PINK}"/>'
         f'<text x="540" y="1062" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="3" paint-order="stroke" '
         f'text-anchor="middle">{subs} / {goal}</text>'
         f'<text x="540" y="1240" {FONT} font-size="64" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
         'text-anchor="middle">¡Comenta y tu nombre</text>'
         f'<text x="540" y="1330" {FONT} font-size="64" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
         'text-anchor="middle">sale en un buzón!</text></g>']
    return "".join(o)


def phone_call(x, y, s, name="Papá"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-150" y="-280" width="300" height="560" rx="40" fill="#111" stroke="#adb5bd" stroke-width="6"/>'
            '<rect x="-130" y="-240" width="260" height="480" rx="14" fill="#264653"/>'
            f'<text x="0" y="-120" {FONT} font-size="52" fill="#fff" text-anchor="middle">{name}</text>'
            f'<text x="0" y="-60" {FONT} font-size="30" fill="{GREEN}" text-anchor="middle">en llamada</text>'
            '<circle cx="0" cy="150" r="45" fill="#e63946"/></g>')


def note(x, y, s, k, lines=("Me llevó un año.", "Papá")):
    k = max(0.0, min(1.0, k))
    o = [f'<g transform="translate({x},{y}) rotate(-4) scale({s * (0.6 + 0.4 * k):.2f})" opacity="{k:.2f}">'
         '<rect x="-280" y="-120" width="560" height="240" fill="#fff8e1" stroke="#111" stroke-width="5"/>']
    for i, ln in enumerate(lines):
        o.append(f'<text x="0" y="{-15 + i * 85}" {HAND} font-size="62" fill="#1d3557" text-anchor="middle">{ln}</text>')
    o.append('</g>')
    return "".join(o)


def bubble(x, y, txt, k, size=54):
    k = max(0.0, min(1.0, k))
    w = len(txt) * size * 0.55 + 80
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="{-w / 2:.0f}" y="-60" width="{w:.0f}" height="110" rx="40" fill="#fff" stroke="#111" stroke-width="6"/>'
            f'<path d="M-20 48 L-50 110 L20 48 Z" fill="#fff" stroke="#111" stroke-width="6"/>'
            f'<rect x="-40" y="40" width="80" height="14" fill="#fff"/>'
            f'<text x="0" y="14" {HAND} font-size="{size}" fill="#111" text-anchor="middle">{txt}</text></g>')


def bg_night():
    return ('<rect width="1080" height="1920" fill="#1b1b3a"/>'
            '<circle cx="540" cy="1150" r="650" fill="#ffd166" opacity=".07"/>')




# ---------------------------------------------------------------- dibujos propios
NL, BE = "#f77f00", "#ffd60a"


def blob(cx, cy, r, seed, fill, sw=8):
    """Mancha irregular (enclave) de radio aproximado r."""
    pts = []
    for i in range(12):
        a = math.radians(i * 30)
        rr = r * (0.75 + 0.25 * math.sin(seed * 3.1 + i * 1.7))
        pts.append(f"{cx + rr * math.cos(a):.0f},{cy + rr * math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="#111" stroke-width="{sw}" stroke-linejoin="round"/>'


ENCL = [(-250, -200, 95, 1), (-40, -260, 70, 2), (180, -170, 110, 3), (-280, 60, 80, 4), (10, 0, 150, 5),
        (260, 90, 75, 6), (-150, 240, 90, 7), (150, 260, 70, 8), (-10, 330, 45, 9), (330, -300, 40, 10)]


def mapa(x, y, k, t=0.0, contra=0.0, flags=True):
    """Mapa del pueblo: fondo neerlandés (naranja) con islas belgas (amarillas) y, con contra>0, islas
    neerlandesas dentro de las belgas."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         f'<rect x="-430" y="-430" width="860" height="860" rx="36" fill="{NL}" stroke="#111" stroke-width="12"/>']
    for i in range(7):  # calles
        o.append(f'<path d="M-430 {-360 + i * 120} L430 {-330 + i * 115}" stroke="#fff" stroke-width="10" opacity=".35"/>')
    for (cx, cy, r, s) in ENCL:
        o.append(blob(cx, cy, r, s, BE))
    if contra > 0:
        kk = ease(min(1, contra))
        for (cx, cy, r) in [(10, 0, 55), (180, -170, 38), (-250, -200, 30)]:
            o.append(f'<g transform="translate({cx},{cy}) scale({kk:.2f})">{blob(0, 0, r, cx % 7, NL, 6)}</g>')
    if flags:
        o.append(f'<text x="-330" y="-360" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="7" '
                 'paint-order="stroke">NL</text>'
                 f'<text x="10" y="20" {FONT} font-size="60" fill="#111">B</text>')
    o.append('</g>')
    return "".join(o)


def casa(x, y, k, t=0.0, puerta=False):
    """Casa partida por la frontera: mitad belga, mitad neerlandesa, raya blanca con cruces B / NL."""
    p = 0.5 + 0.5 * math.sin(t * 6)
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         '<path d="M-330 -60 L0 -330 L0 300 L-330 300 Z" fill="#ffe8a3" stroke-width="10"/>',
         '<path d="M330 -60 L0 -330 L0 300 L330 300 Z" fill="#ffc285" stroke-width="10"/>',
         '<path d="M-380 -40 L0 -360 L380 -40" fill="none" stroke="#9d0208" stroke-width="34"/>',
         '<rect x="-250" y="-10" width="120" height="110" fill="#90e0ef" stroke-width="8"/>',
         '<rect x="130" y="-10" width="120" height="110" fill="#90e0ef" stroke-width="8"/>',
         '<rect x="-75" y="120" width="150" height="180" rx="10" fill="#6d4c41" stroke-width="8"/>',
         '<circle cx="45" cy="215" r="10" fill="#ffd60a" stroke-width="4"/>']
    o.append(f'<path d="M0 -420 L0 420" stroke="#fff" stroke-width="16" stroke-dasharray="40 22" opacity="{0.6 + 0.4 * p:.2f}"/>')
    o.append(f'<text x="-170" y="400" {FONT} font-size="70" fill="{BE}" stroke="#111" stroke-width="8" paint-order="stroke">B</text>'
             f'<text x="170" y="400" {FONT} font-size="70" fill="{NL}" stroke="#111" stroke-width="8" paint-order="stroke">NL</text>')
    if puerta:
        s = 1 + 0.08 * math.sin(t * 7)
        o.append(f'<g transform="translate(0,210) scale({s:.2f})"><rect x="-110" y="-120" width="220" height="240" rx="20" '
                 'fill="none" stroke="#e63946" stroke-width="12" stroke-dasharray="22 12"/></g>')
    o.append('</g>')
    return "".join(o)


def hook_image(t):
    return mapa(540, 1300, 0.92, t) + casa(800, 1560, 0.42, t) + card(540, 1840, 1, "¡B | NL!", "#ffd60a", "#111", 60, 420)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: mapa grande + casa partida desde el fotograma 0
    return hook_image(t)


def s1(t, a, W, D):  # 22 islas belgas
    out = mapa(540, 1300, 0.95, t)
    out += card(540, 1840, ease(min(1, t / 0.3)), "22 ISLAS BELGAS", BE, "#111", 58, 640)
    return out


def s2(t, a, W, D):  # islas holandesas dentro de las belgas
    tm = wa(W, ["holandesas", "islas"], D * 0.3)
    out = mapa(540, 1300, 0.95, t, contra=max(0.0, (t - tm) / 0.6))
    lab = "ISLAS DENTRO DE ISLAS" if t >= tm else "Y DENTRO..."
    out += card(540, 1840, 1, lab, NL, "#fff", 54, 760)
    return out


def s3(t, a, W, D):  # la raya cruza la casa; manda la puerta
    tp = wa(W, ["puerta"], D * 0.6)
    out = casa(540, 1300, 1.05, t, puerta=t >= tp)
    lab = "LA RAYA CRUZA EL SALÓN" if t < tp else "MANDA LA PUERTA"
    out += card(540, 1840, 1, lab, "#fff" if t < tp else "#e63946", "#111" if t < tp else "#fff", 52, 800)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Faltan", "faltan"], 0.0)
    out = confetti_fall(t, 37, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1180)
    return out


SCENES = [
    dict(bg=bg_soft("#003049", "#0077b6", 1), fn=s0, big="LA FRONTERA", h="cruza las casas"),
    dict(bg=bg_soft("#6a040f", "#f48c06", 2), fn=s1, h="Baarle", sub="Bélgica dentro de Países Bajos"),
    dict(bg=bg_soft("#3c096c", "#c77dff", 3), fn=s2, h="Islas dentro", sub="de islas"),
    dict(bg=bg_soft("#1b4332", "#95d5b2", 4), fn=s3, h="¿De qué país es?", sub="manda la puerta"),
    dict(bg=bg_soft("#003049", "#0077b6", 5), fn=s4, big="LA FRONTERA", h="cruza las casas"),
]

META = dict(
    title="En este pueblo la frontera cruza las casas",
    thumb="LA FRONTERA CRUZA TU CASA",
    description="Baarle es un pueblo partido entre Bélgica (Baarle-Hertog) y los Países Bajos (Baarle-Nassau): la parte "
                "belga son 22 islas dentro de territorio neerlandés, y dentro de algunas hay 7 islas neerlandesas. La "
                "frontera cruza calles, cafés y casas, y cada casa pertenece al país donde está su puerta principal.\n\n"
                "Comenta un dato y sales en EL MUSEO DEL DATO LOCO con tu @. ¡Faltan 2 para abrir la primera sala!\n"
                "#shorts #geografia #mapas #fronteras #curiosidades #datoscuriosos",
    tags=["Baarle", "Baarle-Hertog", "Baarle-Nassau", "enclaves", "frontera", "Bélgica", "Países Bajos", "mapas",
          "geografía", "dato loco", "datos curiosos", "shorts"],
    made_for_kids=False,
    pinned="¿Lo sabías? 🗺️ Esta noche, el dato de un seguidor. Faltan 2 para abrir la primera sala",
    related="Dato loco #35: Esta frontera española mide solo 85 metros (0035-frontera-85-metros)",
)

facts = [
    ("Baarle-Hertog (Bélgica) está formado por 22 enclaves dentro de los Países Bajos; dentro de ellos hay 7 "
     "contraenclaves de Baarle-Nassau (Países Bajos); 30 enclaves en total contando el neerlandés en Bélgica",
     "Wikipedia EN 'Baarle-Hertog'; DutchNews.nl 'Dutch destinations: untangle the history of Baarle' (2021); "
     "Euronews (21/03/2018) — consultadas el 29/12/2026",
     "verificado"),
    ("La frontera atraviesa casas, tiendas y cafés; la nacionalidad de cada casa la decide dónde está su puerta "
     "principal (Loveren 2: la raya cruza la puerta y tiene dos números)",
     "Brussels Times 'Hidden Belgium: the house with a border running through the front door'; Atlas Obscura "
     "'House with two numbers'; Wikipedia EN 'Baarle-Hertog' — 29/12/2026",
     "verificado"),
]
