"""DATO LOCO #46 — Mapa raro: Lesoto es un país entero dentro de otro. Está rodeado por completo de Sudáfrica. Solo hay
tres países enclavados en otro: Lesoto, San Marino y el Vaticano (los dos últimos dentro de Italia). Además es el único
país independiente que está entero por encima de los 1.000 m: su punto más bajo (confluencia de los ríos Orange/Senqu y
Makhaleng) está a unos 1.400 m, el punto más bajo más alto de todos los países.

Ganchos candidatos (CRECIMIENTO.md §11 y §13: MAPA RARO, 2-3 por semana):
  1. "Este país está entero dentro de otro"           (imposible visual, 36 caracteres)   <- ELEGIDO
  2. "Su punto más bajo está a 1.400 metros"          (cifra, pero menos visual)
  3. "Para salir de este país, siempre Sudáfrica"     (flojo)
Bucle: la última frase acaba en "porque" -> "Este país...". La escena final vuelve al mapa del gancho; la barra del museo
(50/75, ¡SALA 1 ABIERTA!) desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases.
"""
import math
from core import ease, wt, confetti_fall
import art

SUBS, GOAL = 50, 75  # suscriptores del canal (02/01/2027) / meta de la sala 2

TAG = "DATO LOCO #46"

LINES = [
    "Este país está entero dentro de otro.",
    "Es Lesoto, y está rodeado por completo de Sudáfrica.",
    "Solo hay tres así en el mundo: los otros dos, San Marino y el Vaticano, están dentro de Italia.",
    "Y es el único país entero por encima de los mil metros: su punto más bajo está a mil cuatrocientos.",
    "Vota la sala uno en el episodio dos: cuerpo, animales, espacio o mapas. Sígueme, porque",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def bg_soft(c1, c2, seed=1):
    o = [f'<defs><linearGradient id="g46_{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g46_{seed})"/>']
    for i in range(14):
        x, y, r = (i * 293 + seed * 41) % 1080, (i * 211 + seed * 67) % 1920, 20 + (i * 13) % 40
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".18"/>')
    return "".join(o)


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" '
            f'fill="{fill}" stroke="#111" stroke-width="6"/><text y="18" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def museum_bar(t, t0, y=1000):
    """Cierre: barra del museo 50/75 + '¡SALA 1 ABIERTA!' (copia de 0043)."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 230}" width="960" height="500" rx="34" fill="#14161f" stroke="#4cc9f0" stroke-width="10"/>'
            f'<text x="540" y="{y - 150}" {FONT} font-size="72" fill="#80ed99">¡SALA 1 ABIERTA!</text>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="40" fill="#ffffff">EL MUSEO DEL DATO LOCO</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#262a3b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#4cc9f0"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL} · SALA 2</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="56" fill="#ffd60a">¡COMENTA UN DATO</text>'
            f'<text x="540" y="{y + 220}" {FONT} font-size="56" fill="#ffd60a">Y SALES EN EL MUSEO!</text></g>')


# ---------------------------------------------------------------- dibujos propios
_UID = [0]


def uid():
    _UID[0] += 1
    return f"d46_{_UID[0]}"


SA = [(16.5, -28.6), (17.3, -30.0), (17.9, -31.6), (18.4, -33.9), (18.5, -34.4), (20.0, -34.8), (22.0, -34.0),
      (25.6, -34.0), (27.0, -33.5), (28.5, -32.5), (30.3, -31.0), (31.5, -29.2), (32.4, -28.5), (32.9, -26.9),
      (32.0, -26.8), (31.9, -25.5), (32.0, -24.0), (31.3, -22.4), (29.4, -22.1), (28.0, -22.6), (27.0, -23.6),
      (26.0, -24.7), (25.0, -25.7), (24.0, -25.6), (22.8, -25.3), (21.0, -26.9), (20.0, -24.8), (20.0, -28.4),
      (18.0, -28.9)]
LS = [(27.0, -29.6), (27.7, -28.9), (28.3, -28.6), (29.0, -28.9), (29.4, -29.4), (29.3, -29.9), (28.5, -30.5),
      (28.0, -30.6), (27.4, -30.3), (27.0, -29.9)]


def _pts(poly, s):
    return " ".join(f"{(lo - 24.7) * s:.0f},{-(la + 28.4) * s:.0f}" for lo, la in poly)


def mar(t, seed=0):
    """Plano lejano: olas suaves del océano."""
    o = ['<g opacity=".28">']
    for r in range(9):
        y = 300 + r * 190
        dx = 60 * math.sin(t * 1.2 + r)
        o.append(f'<path d="M{-100 + dx:.0f} {y} q60 -26 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 '
                 f't120 0" fill="none" stroke="#fff" stroke-width="6"/>')
    return "".join(o) + '</g>'


def nubes(t):
    """Primer plano: nubes que cruzan delante."""
    o = []
    for i, (y, sp) in enumerate(((1700, 30), (420, 22))):
        x = (t * sp + i * 500) % 1500 - 250
        o.append(f'<g transform="translate({x:.0f},{y})" opacity=".85">' + art.toon(
            '<ellipse cx="0" cy="0" rx="120" ry="50" fill="#fff"/><ellipse cx="-70" cy="10" rx="70" ry="40" fill="#f1f5f9"/>'
            '<ellipse cx="60" cy="-25" rx="80" ry="55" fill="#fff"/>', ow=3) + '</g>')
    return "".join(o)


def sombrero(x, y, k, t=0.0):
    """Mokorotlo: el sombrero cónico de paja de Lesoto (sale en su bandera), con remate y trenzado."""
    i = uid()
    g = (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f4d58d"/>'
         f'<stop offset=".6" stop-color="#d4a017"/><stop offset="1" stop-color="#8a6a00"/></linearGradient></defs>'
         f'<path d="M0 -170 L150 80 Q0 120 -150 80 Z" fill="url(#{i})"/>'
         '<path d="M-118 30 Q0 62 118 30 M-80 -30 Q0 -8 80 -30 M-44 -90 Q0 -76 44 -90" fill="none" stroke="#7a5200" stroke-width="8"/>'
         '<path d="M0 -170 L0 -230 M-24 -205 L24 -205" stroke="#7a5200" stroke-width="12" stroke-linecap="round"/>'
         '<circle cx="0" cy="-238" r="18" fill="#d4a017" stroke="#7a5200" stroke-width="5"/>')
    return (f'<g transform="translate({x:.0f},{y + 6 * math.sin(t * 3):.0f}) scale({k:.2f}) rotate({4 * math.sin(t * 2):.1f})">'
            f'{art.toon(g)}</g>')


def mapa(x, y, s, t=0.0, brillo=1.0, etiquetas=True, gorro=True):
    """Sudáfrica con Lesoto dentro (hueco verde que late)."""
    i, j = uid(), uid()
    p = 0.5 + 0.5 * math.sin(t * 5)
    g = (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffb703"/>'
         f'<stop offset="1" stop-color="#e76f51"/></linearGradient>'
         f'<radialGradient id="{j}" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#b7efc5"/>'
         f'<stop offset="1" stop-color="#1a7431"/></radialGradient></defs>'
         f'<polygon points="{_pts(SA, s)}" fill="url(#{i})"/>'
         + "".join(f'<circle cx="{(lo - 24.7) * s:.0f}" cy="{-(la + 28.4) * s:.0f}" r="{s * 0.12:.0f}" fill="#9c4221" opacity=".35"/>'
                   for lo, la in ((19.5, -32.5), (22.5, -31.5), (25.0, -27.5), (30.5, -26.0), (23.0, -29.0)))
         + f'<path d="M{(17.0 - 24.7) * s:.0f},{-(-28.8 + 28.4) * s:.0f} Q{(21 - 24.7) * s:.0f},{-(-29.5 + 28.4) * s:.0f} '
           f'{(27.2 - 24.7) * s:.0f},{-(-30.2 + 28.4) * s:.0f}" fill="none" stroke="#4cc9f0" stroke-width="{s * 0.08:.0f}"/>')
    ls = f'<polygon points="{_pts(LS, s)}" fill="url(#{j})" stroke="#ffd60a" stroke-width="{4 + 6 * p * brillo:.0f}"/>'
    o = [f'<g transform="translate({x:.0f},{y:.0f})">', art.toon(g, ow=5), art.toon(ls, ow=4)]
    cx, cy = (28.2 - 24.7) * s, -(-29.6 + 28.4) * s
    o.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{s * (1.6 + 0.5 * p):.0f}" fill="none" stroke="#ffd60a" '
             f'stroke-width="8" opacity="{0.9 - 0.6 * p:.2f}"/>')
    if gorro:
        o.append(sombrero(cx + s * 2.2, cy - s * 1.9, max(0.4, s / 150), t))
    if etiquetas:
        o.append(f'<text x="{-s * 1.5:.0f}" y="{-s * 1.5:.0f}" {FONT} font-size="{max(56, s * 0.9):.0f}" fill="#fff" stroke="#111" '
                 f'stroke-width="7" paint-order="stroke">SUDÁFRICA</text>'
                 f'<text x="{cx:.0f}" y="{cy + s * 1.6 + 40:.0f}" {FONT} font-size="{max(50, s * 0.5):.0f}" fill="#80ed99" stroke="#111" '
                 f'stroke-width="7" paint-order="stroke">LESOTO</text>')
    o.append('</g>')
    return "".join(o)


def italia(x, y, k, t=0.0, a=1.0):
    """Bota de Italia con San Marino y el Vaticano marcados (puntos que laten)."""
    i = uid()
    p = 0.5 + 0.5 * math.sin(t * 6)
    g = (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a8dadc"/>'
         f'<stop offset="1" stop-color="#457b9d"/></linearGradient></defs>'
         f'<path d="M-160 -330 Q-60 -370 60 -330 L40 -270 Q0 -240 -20 -190 Q30 -100 110 -20 Q170 40 220 60 Q260 90 230 120 '
         f'Q200 110 190 140 Q200 200 170 250 Q140 220 150 170 Q120 120 60 90 Q-20 30 -80 -60 Q-130 -140 -150 -230 Z" '
         f'fill="url(#{i})"/>'
         '<path d="M130 290 L200 280 L180 330 Z" fill="url(#%s)"/>'
         '<ellipse cx="-180" cy="80" rx="40" ry="80" fill="url(#%s)"/>' % (i, i))
    sm = f'<circle cx="-10" cy="-190" r="{16 + 6 * p:.0f}" fill="#ffd60a" stroke="#111" stroke-width="5"/>'
    va = f'<circle cx="-30" cy="-60" r="{16 + 6 * p:.0f}" fill="#ffd60a" stroke="#111" stroke-width="5"/>'
    lab = (f'<text x="150" y="-200" {FONT} font-size="44" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">SAN MARINO</text>'
           f'<text x="-190" y="-70" {FONT} font-size="44" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">VATICANO</text>'
           f'<text x="60" y="-380" {FONT} font-size="56" fill="#ffd60a" stroke="#111" stroke-width="6" paint-order="stroke">ITALIA</text>')
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" opacity="{a:.2f}">{art.toon(g)}{sm}{va}'
            f'{lab if a > 0.5 else ""}</g>')


def montana(x, y, k, t=0.0, linea=1.0):
    """Perfil de Lesoto: montañas nevadas que nunca bajan de la línea de 1.000 m (punto más bajo 1.400 m)."""
    i, j = uid(), uid()
    L = ease(linea)
    g = (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#95d5b2"/>'
         f'<stop offset="1" stop-color="#1b4332"/></linearGradient>'
         f'<linearGradient id="{j}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8d6e63"/>'
         f'<stop offset="1" stop-color="#4e342e"/></linearGradient></defs>'
         f'<rect x="-440" y="-60" width="880" height="420" fill="url(#{j})"/>'
         + "".join(f'<path d="M{-440 + 90 * n} {60 + 40 * (n % 3)} h60" stroke="#3e2723" stroke-width="8"/>' for n in range(10))
         + f'<path d="M-440 -60 L-440 -160 L-330 -330 L-240 -200 L-120 -520 L20 -260 L130 -400 L260 -180 L360 -300 '
           f'L440 -170 L440 -60 Z" fill="url(#{i})"/>'
           '<path d="M-165 -400 L-120 -520 L-75 -410 L-100 -430 L-120 -400 L-140 -425 Z" fill="#fff"/>'
           '<path d="M100 -330 L130 -400 L160 -330 L140 -345 Z" fill="#fff"/>')
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">', art.toon(g)]
    o.append(f'<line x1="-470" y1="-60" x2="{-470 + 940 * L:.0f}" y2="-60" stroke="#ffd60a" stroke-width="10" stroke-dasharray="30 18"/>')
    if L > 0.5:
        o.append(f'<text x="-300" y="-10" {FONT} font-size="48" fill="#ffd60a" stroke="#111" stroke-width="6" '
                 'paint-order="stroke">1.000 m</text>'
                 f'<text x="-120" y="-560" {FONT} font-size="48" fill="#fff" stroke="#111" stroke-width="6" '
                 'paint-order="stroke">3.482 m</text>'
                 f'<circle cx="-440" cy="-160" r="18" fill="#e63946" stroke="#111" stroke-width="5"/>'
                 f'<text x="-170" y="-180" {FONT} font-size="48" fill="#e63946" stroke="#111" stroke-width="6" '
                 'paint-order="stroke">MÍNIMO 1.400 m</text>')
    o.append('</g>')
    return "".join(o)


def hook_image(t):
    return (mar(t) + mapa(520, 1060, 55 + 2 * math.sin(t * 2), t) + nubes(t)
            + card(540, 1620, 1, "¡UN PAÍS DENTRO!", "#e63946", "#fff", 60, 640))


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: mapa de Sudáfrica con Lesoto dentro latiendo
    return hook_image(t)


def s1(t, a, W, D):  # zoom a Lesoto, rodeado por completo
    e = ease(t / 1.6)
    z = 55 + 75 * e
    tr = wa(W, ["rodeado"], D * 0.45)
    ox, oy = 520 + (540 - 3.5 * z - 520) * e, 1060 + (1050 - 1.2 * z - 1060) * e
    out = mar(t, 2) + mapa(ox, oy, z, t) + nubes(t)
    out += card(540, 1700, 1, "RODEADO POR COMPLETO" if t >= tr else "ES LESOTO", "#ffd60a", "#111", 56, 780)
    return out


def s2(t, a, W, D):  # solo tres: Lesoto + San Marino + Vaticano
    ti = wa(W, ["Marino"], D * 0.45)
    k = ease((t - ti + 0.3) / 0.5) if t >= ti - 0.3 else 0.0
    out = mar(t, 3) + mapa(520 - 250 * k, 1060 - 300 * k, 55 - 20 * k, t, etiquetas=k < 0.5, gorro=k < 0.5)
    if k > 0:
        out += italia(660, 1280, 1.05 * k, t, a=k)
    out += nubes(t) + card(540, 1720, 1, "SOLO HAY 3", "#80ed99", "#111", 64, 520)
    return out


def s3(t, a, W, D):  # entero por encima de los 1.000 m
    tm = wa(W, ["mil"], D * 0.3)
    out = mar(t, 4) + montana(540, 1250, 1.05, t, linea=(t - tm) / 0.8 if t >= tm else 0.0) + nubes(t)
    out += card(540, 1760, 1, "NUNCA BAJA DE 1.000 m", "#ffd60a", "#111", 54, 800)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en el mapa del gancho
    tc = wa(W, ["Vota"], 0.0)
    out = confetti_fall(t, 46, 40) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1000)
    return out


SCENES = [
    dict(bg=bg_soft("#023e8a", "#00b4d8", 1), fn=s0, big="LESOTO", h="dentro de otro"),
    dict(bg=bg_soft("#03045e", "#0077b6", 2), fn=s1, h="Rodeado", sub="por Sudáfrica"),
    dict(bg=bg_soft("#1d3557", "#457b9d", 3), fn=s2, h="Solo hay tres", sub="en el mundo"),
    dict(bg=bg_soft("#2d6a4f", "#95d5b2", 4), fn=s3, h="Todo en alto", sub="el único país así"),
    dict(bg=bg_soft("#023e8a", "#00b4d8", 5), fn=s4, big="LESOTO", h="dentro de otro"),
]

META = dict(
    title="Este país está entero dentro de otro",
    thumb="PAÍS ATRAPADO",
    description="Lesoto es un país entero dentro de otro: está rodeado por completo de Sudáfrica. Solo hay tres países "
                "así en el mundo (enclavados en un único país): Lesoto, San Marino y el Vaticano, estos dos dentro de "
                "Italia. Y Lesoto tiene otro récord: es el único país independiente que está entero por encima de los "
                "1.000 metros. Su punto más bajo, donde se juntan los ríos Orange (Senqu) y Makhaleng, está a unos 1.400 "
                "m, el punto más bajo más alto de cualquier país. Su pico, el Thabana Ntlenyana, llega a 3.482 m.\n\n"
                "¡Somos 50 y la sala 1 de EL MUSEO DEL DATO LOCO está abierta! Vota su tema en el episodio 2.\n"
                "#shorts #mapas #lesoto #geografia #curiosidades #datoscuriosos",
    tags=["Lesoto", "país dentro de otro", "enclave", "Sudáfrica", "San Marino", "Vaticano", "mapas", "geografía",
          "dato loco", "datos curiosos", "shorts"],
    made_for_kids=False,
    pinned="¿Lo sabías? 🗺️ Vota la sala 1 en el episodio 2: A Cuerpo, B Animales, C Espacio, D Mapas",
    related="¡Abrimos la primera sala! (50/50)",
)

facts = [
    ("Lesoto está completamente rodeado por Sudáfrica; es uno de los tres únicos países enclavados en otro (con San "
     "Marino y el Vaticano, ambos dentro de Italia)",
     "CIA World Factbook, 'Lesotho' (Geography: 'surrounded by South Africa'); Encyclopaedia Britannica, 'Lesotho'; "
     "Wikipedia 'Geography of Lesotho' / 'Enclave and exclave' — consultadas el 02/01/2027",
     "verificado"),
    ("Único país independiente entero por encima de 1.000 m; punto más bajo: confluencia de los ríos Orange y "
     "Makhaleng, 1.400 m (el punto más bajo más alto de todos los países); punto más alto Thabana Ntlenyana 3.482 m",
     "CIA World Factbook (ediciones 2021-2022, 'Elevation': lowest point 1,400 m; nota geográfica 'the only "
     "independent state in the world that lies entirely above 1,000 m'); Wikipedia 'Geography of Lesotho' (highest low "
     "point of any country) — 02/01/2027. Matiz: algunas fuentes dan 1.388 m para el punto más bajo",
     "verificado"),
]
