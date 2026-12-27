"""DATO LOCO #33 — Llívia (Girona) es un pueblo español rodeado por completo de territorio francés. En el Tratado de
los Pirineos (1659) España cedió a Francia los "pueblos" del norte de la Cerdaña; Llívia era una "villa" (antigua
capital de la Cerdaña) y por esa palabra se quedó en España (confirmado en el Tratado de Llívia, 1660).

Ganchos candidatos (CRECIMIENTO.md §11-12: España, imposible en 6 palabras):
  1. "Este pueblo español está dentro de Francia."        (imposible + España)              <- ELEGIDO
  2. "Se quedó en España por una sola palabra."           (intriga, pero sin imagen clara)
  3. "Para salir de este pueblo español, cruzas Francia." (largo)
Bucle: la última frase acaba en "porque" -> "Este pueblo español...". La escena final vuelve a la imagen del gancho y la
barra del museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-23 s, 5 frases. Título 42 caracteres.
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 45, 50  # suscriptores del canal (27/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #33"

LINES = [
    "Este pueblo español está dentro de Francia.",
    "Se llama Llívia, y está rodeado de territorio francés por todas partes.",
    "En mil seiscientos cincuenta y nueve, España entregó a Francia los pueblos de esa zona.",
    "Pero Llívia no era un pueblo: era una villa. Y por esa palabra, se quedó en España.",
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
def mapa(x, y, k, t=0.0, pulse=True, frontera=True):
    """Mapa simplificado: España abajo (amarillo), Francia arriba (azul) e isla española (Llívia) dentro de Francia."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         '<rect x="-420" y="-380" width="840" height="760" rx="30" fill="#4895ef" stroke-width="10"/>',
         '<text x="0" y="-300" ' + FONT + ' font-size="64" fill="#fff" stroke="none">FRANCIA</text>',
         '<path d="M-420 180 Q-300 120 -180 170 T60 150 T260 175 T420 140 L420 350 Q420 380 390 380 L-390 380 '
         'Q-420 380 -420 350 Z" fill="#ffd60a" stroke-width="10"/>',
         '<text x="0" y="320" ' + FONT + ' font-size="64" fill="#c1121f" stroke="none">ESPAÑA</text>']
    if frontera:
        o.append('<path d="M-420 180 Q-300 120 -180 170 T60 150 T260 175 T420 140" fill="none" stroke="#c1121f" '
                 'stroke-width="8" stroke-dasharray="20 14"/>')
    s = 1 + (0.08 * math.sin(t * 6) if pulse else 0)
    o.append(f'<g transform="translate(40,-60) scale({s:.2f})"><path d="M-110 -20 Q-90 -90 -10 -80 Q80 -95 105 -20 '
             'Q120 60 30 80 Q-60 95 -100 50 Z" fill="#ffd60a" stroke="#c1121f" stroke-width="10"/>'
             '<rect x="-40" y="-30" width="80" height="30" fill="#c1121f" stroke="none"/>'
             '<rect x="-40" y="0" width="80" height="20" fill="#ffd60a" stroke="none"/>'
             '<rect x="-40" y="20" width="80" height="30" fill="#c1121f" stroke="none"/>'
             f'<text x="0" y="140" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">'
             'LLÍVIA</text></g>')
    o.append('</g>')
    return "".join(o)


def pergamino(x, y, k, t=0.0, villa=False):
    """Tratado de 1659: lista de pueblos que pasan a Francia; con villa=True aparece VILLA tachando 'PUEBLO'."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         '<rect x="-330" y="-380" width="660" height="760" fill="#f5e6c4" stroke-width="10"/>',
         '<rect x="-360" y="-420" width="720" height="60" rx="30" fill="#d4a373" stroke-width="8"/>',
         '<rect x="-360" y="360" width="720" height="60" rx="30" fill="#d4a373" stroke-width="8"/>',
         f'<text x="0" y="-280" {FONT} font-size="54" fill="#5c3d1e" stroke="none">TRATADO · 1659</text>']
    for i in range(4):
        yy = -180 + i * 90
        o.append(f'<text x="-40" y="{yy}" {FONT} font-size="44" fill="#333" stroke="none">PUEBLO {i + 1}</text>')
        o.append(f'<text x="200" y="{yy}" {FONT} font-size="44" fill="#4895ef" stroke="none">→ FR</text>')
    yy = 200
    if not villa:
        o.append(f'<text x="0" y="{yy}" {FONT} font-size="56" fill="#111" stroke="none">LLÍVIA ¿?</text>')
    else:
        o.append(f'<text x="0" y="{yy}" {FONT} font-size="56" fill="#111" stroke="none">LLÍVIA =</text>')
        s = 1 + 0.06 * math.sin(t * 8)
        o.append(f'<g transform="translate(0,300) scale({s:.2f})"><rect x="-200" y="-60" width="400" height="100" rx="20" '
                 f'fill="#c1121f" stroke-width="8"/><text y="18" {FONT} font-size="66" fill="#ffd60a" stroke="none">VILLA</text></g>')
    o.append('</g>')
    return "".join(o)


def hook_image(t):
    return mapa(540, 1380, 1.0, t) + card(540, 1830, 1, "PERO ES ESPAÑA", "#ffd60a", "#111", 60, 620)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: "DENTRO DE FRANCIA" en grande (texto) + mapa desde t=0
    return hook_image(t)


def s1(t, a, W, D):  # Llívia, rodeada por todas partes
    out = mapa(540, 1360, 1.0, t)
    tr = wa(W, ["rodeado"], D * 0.45)
    if t >= tr:  # flechas francesas cerrando el cerco
        kk = ease((t - tr) / 0.4)
        for ang in range(0, 360, 45):
            r = 330 - 110 * kk
            ax = 580 + r * math.cos(math.radians(ang))
            ay = 1300 + r * math.sin(math.radians(ang))
            out += f'<circle cx="{ax:.0f}" cy="{ay:.0f}" r="22" fill="#fff" stroke="#4895ef" stroke-width="8"/>'
    out += card(540, 1830, ease(min(1, t / 0.3)), "LLÍVIA · GIRONA", "#fff", "#111", 56, 620)
    return out


def s2(t, a, W, D):  # 1659: los pueblos pasan a Francia
    out = pergamino(540, 1330, 0.95, t, villa=False)
    out += card(540, 1830, ease(min(1, t / 0.3)), "PUEBLOS → FRANCIA", "#4895ef", "#fff", 56, 700)
    return out


def s3(t, a, W, D):  # era una villa: se queda en España
    tv = wa(W, ["villa"], D * 0.35)
    te = wa(W, ["España"], D * 0.85)
    out = pergamino(540, 1330, 0.95, t, villa=t >= tv)
    if t >= te:
        out += card(540, 1830, ease((t - te) / 0.3), "¡SE QUEDA EN ESPAÑA!", "#c1121f", "#ffd60a", 56, 760)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["comenta"], 0.0)
    out = confetti_fall(t, 33, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1180)
    return out


SCENES = [
    dict(bg=bg_soft("#c1121f", "#ffd60a", 1), fn=s0, big="EN FRANCIA", h="Este pueblo español está dentro de Francia"),
    dict(bg=bg_soft("#023e8a", "#90e0ef", 2), fn=s1, h="Llívia", sub="rodeado de Francia por todas partes"),
    dict(bg=bg_soft("#6f4518", "#ddb892", 3), fn=s2, h="Año 1659", sub="los pueblos pasan a Francia"),
    dict(bg=bg_soft("#9d0208", "#f48c06", 4), fn=s3, h="No era un pueblo", sub="era una villa"),
    dict(bg=bg_soft("#c1121f", "#ffd60a", 5), fn=s4, big="EN FRANCIA", h="Este pueblo español está dentro de Francia"),
]

META = dict(
    title="Este pueblo español está dentro de Francia",
    thumb="ESPAÑA... DENTRO DE FRANCIA",
    description="Llívia (Girona) es un trozo de España rodeado por completo de Francia. En el Tratado de los Pirineos "
                "(1659) España cedió a Francia los pueblos del norte de la Cerdaña, pero Llívia era una villa, no un "
                "pueblo, y por esa palabra se quedó en España. El Tratado de Llívia lo confirmó en 1660.\n\n"
                "Comenta un dato y sales en EL MUSEO DEL DATO LOCO con tu @.\n"
                "#shorts #españa #llivia #curiosidades #datoscuriosos #francia",
    tags=["Llívia", "enclave español en Francia", "pueblo español en Francia", "Tratado de los Pirineos", "España",
          "Cerdaña", "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Sabías que existía? 🇪🇸 Esta noche, episodio 1 del Museo: las primeras placas",
    related="Dato loco #32: Pierdes 100 pelos al día y ni te enteras (0032-pierdes-100-pelos-al-dia)",
)

facts = [
    ("Llívia es un enclave (exclave) español rodeado por completo de territorio francés (Pirineos Orientales)",
     "CNN Travel 'Llívia: The Spanish town that's completely surrounded by France'; Wikipedia 'Llívia' — "
     "consultadas el 27/12/2026",
     "verificado"),
    ("El Tratado de los Pirineos (1659) cedió a Francia los pueblos ('villages') de la Cerdaña norte; Llívia, por ser "
     "villa (antigua capital de la Cerdaña), quedó fuera y siguió siendo española; lo confirmó el Tratado de Llívia (1660)",
     "Wikipedia 'Llívia'; Xataka 'Hay una ciudad que se quedó en España por una palabra'; WorldAtlas "
     "'Is Llívia in Spain or France?' — 27/12/2026",
     "verificado"),
]
