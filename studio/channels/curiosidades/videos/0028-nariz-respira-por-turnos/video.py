"""DATO LOCO #28 — Tu nariz respira por turnos: el ciclo nasal alterna el agujero dominante cada pocas horas.

Ganchos candidatos (CRECIMIENTO.md §11-12: "tu cuerpo", imposible en 6 palabras):
  1. "Tu nariz respira por turnos, ahora mismo."            (situación imposible + "tú")  <- ELEGIDO
  2. "Ahora mismo respiras más por un agujero."             (comprobable al momento)
  3. "¿Por qué agujero de la nariz respiras ahora?"         (pregunta directa)
Bucle: la última frase acaba en "porque" y enlaza con la primera ("Tu nariz respira por turnos").
Duración objetivo: 19-23 s, 5 frases. Nota: no se dice "solo por uno" (es predominio, no exclusividad).
"""
import math
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #28"

LINES = [
    "Tu nariz respira por turnos, ahora mismo.",
    "Casi todo el aire entra por un agujero, mientras el otro se hincha un poco y descansa.",
    "Cada pocas horas se cambian, y tú ni te enteras. Se llama ciclo nasal.",
    "Solo lo notas resfriado: se te tapa un lado... y luego el otro.",
    "Tápate uno y prueba. ¿Cuál te toca? Comenta y sígueme, porque",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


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
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def nose(x, y, k, t=0.0, side=0, blocked=None):
    """Nariz grande vista de frente. side: -1 izq / 1 der = agujero activo (flujo de aire).
    blocked: lado tapado (mocos) o None."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="10" stroke-linejoin="round">',
         '<path d="M-60 -420 Q-80 -120 -200 60 Q-260 160 -170 200 Q-90 230 0 190 Q90 230 170 200 Q260 160 200 60 Q80 -120 60 -420 Z" fill="#ffcdb2"/>']
    for s in (-1, 1):
        active = s == side
        rx, ry = (52, 34) if active else (36, 18)
        o.append(f'<ellipse cx="{s * 95}" cy="150" rx="{rx}" ry="{ry}" fill="#6d2e46"/>')
        if blocked == s:
            o.append(f'<ellipse cx="{s * 95}" cy="150" rx="{rx}" ry="{ry}" fill="#95d5b2"/>')
        if active and blocked != s:
            for j in range(3):
                ph = (t * 1.6 + j / 3) % 1
                yy = 300 - ph * 140
                o.append(f'<path d="M{s * 95 - 60 + j * 60} {yy + 60:.0f} q15 -30 0 -60" fill="none" stroke="#48cae4" '
                         f'stroke-width="12" stroke-linecap="round" opacity="{1 - ph:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def clock(x, y, k, t):
    ang = t * 120
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8">'
            '<circle r="120" fill="#fff"/>'
            f'<line x1="0" y1="0" x2="0" y2="-80" transform="rotate({ang:.0f})" stroke-linecap="round"/>'
            f'<line x1="0" y1="0" x2="0" y2="-55" transform="rotate({ang / 12:.0f})" stroke-width="12" stroke-linecap="round"/>'
            '<circle r="10" fill="#111"/></g>')


def finger(x, y, k):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8" stroke-linejoin="round">'
            '<rect x="-40" y="-60" width="80" height="260" rx="40" fill="#ffcdb2"/>'
            '<rect x="-26" y="-48" width="52" height="50" rx="20" fill="#fff"/></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: nariz con flujo en un lado, visible desde t=0
    side = -1 if (t % 2.4) < 1.2 else 1
    return nose(540, 1380, 1.1, t, side)


def s1(t, a, W, D):  # un agujero trabaja, el otro descansa
    td = wt(W, "descansa", D * 0.85)
    out = nose(540, 1300, 1.0, t, -1)
    out += card(300, 1720, ease(min(1, t / 0.3)), "TRABAJA", "#48cae4", "#111", 54, 340)
    if t >= td:
        out += card(780, 1720, ease((t - td) / 0.3), "DESCANSA", "#ffd166", "#111", 54, 360)
    return out


def s2(t, a, W, D):  # cada pocas horas se cambian
    side = -1 if t < D * 0.45 else 1
    return nose(540, 1400, 0.9, t, side) + clock(840, 900, 0.9, t)


def s3(t, a, W, D):  # resfriado: se tapa un lado y luego el otro
    tl = wt(W, "otro", D * 0.75)
    b = 1 if t < tl else -1
    return nose(540, 1380, 1.0, t, -b, blocked=b)


def s4(t, a, W, D):  # CTA + bucle: tápate uno y prueba
    out = confetti_fall(t, 28, 30) + nose(540, 1320, 0.95, t, 1) + finger(445, 1640, ease(t / 0.4))
    out += card(540, 1800, ease(t / 0.4), "¿CUÁL TE TOCA?", "#fff", "#111", 60, 560)
    return out


SCENES = [
    dict(bg=bg_soft("#4361ee", "#4cc9f0", 1), fn=s0, big="POR TURNOS", h="Tu nariz, ahora mismo"),
    dict(bg=bg_soft("#7209b7", "#b5179e", 2), fn=s1, h="Un agujero trabaja", sub="el otro descansa"),
    dict(bg=bg_soft("#f77f00", "#fcbf49", 3), fn=s2, h="Ciclo nasal", sub="cambia cada pocas horas"),
    dict(bg=bg_soft("#2d6a4f", "#74c69d", 4), fn=s3, h="Resfriado", sub="primero un lado, luego el otro"),
    dict(bg=bg_soft("#4361ee", "#4cc9f0", 5), fn=s4, h="Pruébalo ya", sub="Comenta y sígueme"),
]

META = dict(
    title="Tu nariz respira por turnos, ahora mismo",
    thumb="TU NARIZ VA POR TURNOS",
    description="Ahora mismo casi todo el aire entra por un solo agujero de tu nariz: el otro tiene el tejido un "
                "poco hinchado y descansa. Cada pocas horas se intercambian. Se llama ciclo nasal y casi nadie lo "
                "nota, salvo cuando está resfriado. Tápate uno y prueba: ¿cuál te toca? "
                "#shorts #tucuerpo #curiosidades #datoscuriosos #nariz #cienciafacil",
    tags=["ciclo nasal", "nariz", "respirar por un agujero", "tu cuerpo", "cuerpo humano", "dato loco",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="Hazlo ahora: ¿por qué agujero respiras más, derecho o izquierdo? 👃 Mañana, Dato loco #29. "
           "¡Sígueme para no perdértelo!",
    related="Dato loco #25: Por la mañana mides un centímetro más que por la noche (0025-manana-mides-1cm-mas)",
)

facts = [
    ("El ciclo nasal: la congestión de los cornetes alterna entre las dos fosas nasales, de modo que el flujo de "
     "aire es mayor por una que por otra y se intercambian periódicamente; la mayoría no lo nota salvo con "
     "obstrucción (resfriado)",
     "Hasegawa & Kern, 'The human nasal cycle', Mayo Clin Proc 1977 (PubMed 609283); Kahana-Zweig et al., "
     "PLOS ONE 2016 (PMC5053491); Live Science 'Why do we breathe through one nostril at a time' — "
     "consultadas el 24/12/2026",
     "verificado"),
    ("Periodo: PLOS ONE 2016 (33 personas sanas, todas con alternancia) midió ~2 h despierto y ~4,5 h dormido; "
     "otras fuentes citan 2-6 h",
     "PMC5053491; Wikipedia 'Nasal cycle' — 24/12/2026",
     "verificado ('cada pocas horas')"),
]
