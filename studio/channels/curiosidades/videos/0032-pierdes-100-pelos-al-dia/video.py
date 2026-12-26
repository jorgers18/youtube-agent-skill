"""DATO LOCO #32 — Pierdes entre 50 y 100 pelos al día y es normal (Academia Americana de Dermatología): tienes unos
100.000 en la cabeza, cada pelo crece entre 2 y 7 años, se cae y el folículo fabrica otro.

Ganchos candidatos (CRECIMIENTO.md §11-12: "tu cuerpo", cifra, imposible en 6 palabras):
  1. "Pierdes cien pelos al día y ni te enteras."     (cifra + "tú")                  <- ELEGIDO
  2. "Este año perderás treinta mil pelos."           (cifra enorme, suena a calvicie)
  3. "Tu pelo se cae a diario. Y es buena señal."     (sin cifra)
Bucle: la última frase acaba en "porque" -> "Pierdes cien pelos...". La escena final vuelve a la imagen del gancho y la
barra del museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-23 s, 5 frases. Título 40 caracteres.
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 38, 50  # suscriptores del canal (26/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #32"

LINES = [
    "Pierdes hasta cien pelos al día, y ni te enteras.",
    "Tienes unos cien mil en la cabeza: es uno de cada mil.",
    "Cada pelo crece entre dos y siete años, se cae, y su raíz fabrica uno nuevo.",
    "En un año pueden ser hasta treinta mil… y vuelven a salir.",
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
def head(x, y, k, t=0.0, falling=0, face="smile", count=None):
    """Cabeza con pelo; 'falling' pelos sueltos cayendo en bucle."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round" stroke-linecap="round">',
         '<ellipse cx="0" cy="40" rx="230" ry="270" fill="#f4c7a1" stroke-width="12"/>',
         '<path d="M-240 20 Q-260 -260 0 -270 Q260 -260 240 20 Q200 -120 120 -150 Q0 -90 -120 -150 Q-200 -120 -240 20 Z" '
         'fill="#6f4518" stroke-width="12"/>']
    for j in range(9):  # mechones
        hx = -180 + j * 45
        o.append(f'<path d="M{hx} -170 q15 -60 30 -10" fill="none" stroke="#3e2a14" stroke-width="6"/>')
    o.append('<circle cx="-80" cy="40" r="20" fill="#111"/><circle cx="80" cy="40" r="20" fill="#111"/>')
    if face == "smile":
        o.append('<path d="M-70 140 Q0 200 70 140" fill="none" stroke-width="12"/>')
    else:
        o.append('<ellipse cx="0" cy="160" rx="34" ry="40" fill="#6d2e46" stroke-width="8"/>')
    for j in range(falling):
        ph = (t * 0.55 + j / max(1, falling)) % 1
        fx = -260 + (j * 137) % 520 + 40 * math.sin(ph * 7 + j)
        fy = -150 + ph * 650
        rot = 40 * math.sin(ph * 5 + j)
        o.append(f'<path d="M{fx:.0f} {fy:.0f} q20 -30 40 0 t40 0" transform="rotate({rot:.0f} {fx:.0f} {fy:.0f})" '
                 f'fill="none" stroke="#3e2a14" stroke-width="7" opacity="{1 - ph * 0.6:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def hair_cycle(x, y, k, p):
    """Raíz (folículo) con un pelo que crece (p 0..0.6), se cae (0.6..0.8) y nace otro (0.8..1)."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linecap="round">',
         '<rect x="-300" y="0" width="600" height="260" fill="#f4c7a1" stroke-width="10"/>',
         '<path d="M-40 260 Q-40 120 0 120 Q40 120 40 260" fill="#e5989b" stroke-width="8"/>',
         '<circle cx="0" cy="210" r="40" fill="#b5838d" stroke-width="8"/>']
    if p < 0.6:
        L = 80 + 420 * (p / 0.6)
        o.append(f'<path d="M0 170 L0 {170 - L:.0f}" stroke="#3e2a14" stroke-width="16"/>')
    elif p < 0.8:
        q = (p - 0.6) / 0.2
        o.append(f'<path d="M{60 * q:.0f} {170 - 40 * q:.0f} l{80 * q:.0f} -500" stroke="#3e2a14" stroke-width="16" '
                 f'opacity="{1 - q:.2f}"/>')
    else:
        L = 120 * (p - 0.8) / 0.2
        o.append(f'<path d="M0 170 L0 {170 - L:.0f}" stroke="#3e2a14" stroke-width="16"/>')
        o.append(f'<text x="160" y="-40" {FONT} font-size="60" fill="#2d6a4f" stroke="none">¡NUEVO!</text>')
    o.append('</g>')
    return "".join(o)


def hook_image(t):
    return head(540, 1360, 1.0, t, falling=10) + card(540, 1820, 1, "AL DÍA", "#ffd60a", "#111", 66, 340)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: "100 PELOS" en grande (texto) + pelos cayendo desde t=0
    return hook_image(t)


def s1(t, a, W, D):  # 100.000 en la cabeza: 1 de cada 1000
    out = head(540, 1330, 0.95, t, falling=3)
    out += card(540, 1800, ease(min(1, t / 0.3)), "100.000 → 1 DE CADA 1.000", "#fff", "#111", 50, 840)
    return out


def s2(t, a, W, D):  # ciclo: crece 2-7 años, se cae, sale otro
    p = min(0.999, t / max(0.5, D))
    out = hair_cycle(540, 1300, 1.0, p)
    out += card(540, 1800, 1, "CRECE 2-7 AÑOS", "#ffd60a", "#111", 60, 560)
    return out


def s3(t, a, W, D):  # en un año, más de 30.000
    tv = wa(W, ["vuelven"], D * 0.6)
    out = head(540, 1330, 0.95, t, falling=16 if t < tv else 4, face="oh" if t < tv else "smile")
    n = int(36500 * ease(min(1, t / max(0.3, tv))))
    out += card(540, 1800, 1, f"{n:,}".replace(",", ".") + " PELOS/AÑO", "#e63946", "#fff", 54, 680)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["comenta"], 0.0)
    out = confetti_fall(t, 32, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1000)
    return out


SCENES = [
    dict(bg=bg_soft("#4361ee", "#a0c4ff", 1), fn=s0, big="100 PELOS", h="Pierdes al día y ni te enteras"),
    dict(bg=bg_soft("#3a0ca3", "#b8c0ff", 2), fn=s1, h="Tienes unos 100.000", sub="es uno de cada mil"),
    dict(bg=bg_soft("#2d6a4f", "#95d5b2", 3), fn=s2, h="Se cae y sale otro", sub="la raíz fabrica uno nuevo"),
    dict(bg=bg_soft("#9d0208", "#f48c06", 4), fn=s3, h="Hasta 36.500 al año", sub="y vuelven a salir"),
    dict(bg=bg_soft("#4361ee", "#a0c4ff", 5), fn=s4, big="100 PELOS", h="Pierdes al día y ni te enteras"),
]

META = dict(
    title="Pierdes 100 pelos al día y ni te enteras",
    thumb="PIERDES 100 PELOS AL DÍA",
    description="Según la Academia Americana de Dermatología, es normal perder entre 50 y 100 pelos al día. Tienes unos "
                "100.000 en la cabeza, así que es solo uno de cada mil. Cada pelo crece durante años, se cae y su "
                "folículo fabrica otro nuevo.\n\n"
                "Comenta un dato y sales en EL MUSEO DEL DATO LOCO con tu @.\n"
                "#shorts #tucuerpo #curiosidades #datoscuriosos #pelo #cuerpohumano",
    tags=["pelo", "caída del pelo", "cuántos pelos se caen al día", "cuerpo humano", "tu cuerpo", "dato loco",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Cuántos crees que se te han caído viendo esto? 💇 Mañana, episodio 1 del Museo: tu placa puede estar en la pared",
    related="Dato loco #31: El restaurante más viejo del mundo es español (0031-restaurante-mas-antiguo-madrid)",
)

facts = [
    ("Es normal perder entre 50 y 100 pelos al día",
     "American Academy of Dermatology (aad.org, 'Do you have hair loss or hair shedding?'); Cleveland Clinic "
     "'How much hair loss is normal' (50-150) — consultadas el 26/12/2026",
     "verificado ('hasta cien' es el tope del rango de la AAD)"),
    ("En el cuero cabelludo hay unos 100.000 pelos (80.000-150.000 según la fuente)",
     "Cleveland Clinic; DermNet NZ 'Hair shedding'; Harvard BioNumbers (≈150.000) — 26/12/2026",
     "verificado (cifra media)"),
    ("La fase de crecimiento (anágena) dura de 2 a 7 años; después el pelo se cae y el folículo produce uno nuevo",
     "NCBI StatPearls 'Physiology, Hair' (NBK513312: 2-6 años); Cleveland Clinic (2-8 años) — 26/12/2026",
     "verificado (el rango varía por fuente; 2-7 es el más citado)"),
    ("En un año se pierden más de 30.000 pelos (50-100 al día × 365 = 18.000-36.500)",
     "Cálculo con la cifra de la AAD",
     "verificado como máximo (el guion dice 'pueden ser')"),
]
