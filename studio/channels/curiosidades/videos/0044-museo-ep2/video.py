"""EL MUSEO DEL DATO LOCO — Episodio 2: ¡abrimos la primera sala! (50/50)

Serie de comunidad (studio/COMUNIDAD.md; estado en channels/curiosidades/MUSEO.md). A 01/01/2027 el canal llega a 50
suscriptores (45 en el ep. 1): se abre la primera sala. Inauguración con cinta cortada y confeti. Pared de placas:
"Dato de @Racin131" destacada (oso polar, Short 0038), junto a @ManuelSánchez-f1d2b, @LuDevargas-t6v y
@MariselaSantiagoSilva. Nueva votación: tema de la sala 1 (A Cuerpo humano, B Animales, C Espacio, D Mapas raros).
Próxima meta: sala 2 a los 75. Nombre del museo: nadie lo ha propuesto, se queda "El Museo del Dato Loco".
Sin datos externos que verificar.

Estructura del ep. 1 (0034-museo-ep1). 5 frases, ~20-24 s.
Ganchos:
  1. "¡Somos cincuenta: abrimos la primera sala del museo!"   <- ELEGIDO (hito + acción visible: cinta cortada)
  2. "Esta sala existe gracias a cincuenta personas."         (emotivo, menos visual)
  3. "Lo conseguimos: el museo abre su primera puerta."        (bueno, sin la cifra)
Bucle: la última frase acaba en "...Suscríbete, porque" -> "¡Somos cincuenta...". La escena final es la imagen del
gancho; la barra 50/75 aparece al decir "Vota" y desaparece en los últimos 0,35 s.
"""
import math
from core import ease, wt, confetti_fall
import art

SUBS, GOAL = 50, 75  # suscriptores del canal (01/01/2027) / meta de la sala 2
SUBS_EP1 = 45
DESTACADA = "DATO DE @Racin131"
PLACAS = ["@ManuelSánchez-f1d2b", "@LuDevargas-t6v", "@MariselaSantiagoSilva"]
VOTOS = [("A", "CUERPO HUMANO", "#e63946"), ("B", "ANIMALES", "#80ed99"), ("C", "ESPACIO", "#4cc9f0"),
         ("D", "MAPAS RAROS", "#ffd60a")]

TAG = "EL MUSEO · EP. 2"

LINES = [
    "¡Somos cincuenta: abrimos la primera sala del museo!",
    "Primera placa: arroba Racin ciento treinta y uno, por su dato del oso polar.",
    "Y a su lado: Manuel Sánchez, Lu Devargas y Marisela Santiago Silva. ¡Gracias!",
    "¿De qué hacemos la sala? A, cuerpo. B, animales. C, espacio. O D, mapas raros.",
    "Vota en comentarios y sales en una placa. La sala dos, a los setenta y cinco. Suscríbete, porque",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
FLOOR = 1350


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


_UID = [0]


def uid():
    _UID[0] += 1
    return f"d44_{_UID[0]}"


# ------------------------------------------------------------------ fondo: sala del museo
def bg_museo(seed=0, wall=("#f4f1ea", "#e6e1d6")):
    o = (f'<defs><linearGradient id="w44_{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wall[0]}"/>'
         f'<stop offset="1" stop-color="{wall[1]}"/></linearGradient>'
         f'<radialGradient id="sp44_{seed}" cx="0.5" cy="0" r="1"><stop offset="0" stop-color="#fff8d6" stop-opacity=".8"/>'
         f'<stop offset="1" stop-color="#fff8d6" stop-opacity="0"/></radialGradient></defs>'
         f'<rect width="1080" height="1920" fill="url(#w44_{seed})"/>')
    # molduras del techo y columnas lejanas
    o += '<rect x="0" y="0" width="1080" height="60" fill="#d9d0bd"/><rect x="0" y="60" width="1080" height="14" fill="#c9b88a"/>'
    for x in (40, 1000):
        o += (f'<rect x="{x - 30}" y="74" width="60" height="{FLOOR - 114}" fill="#ece5d6"/>'
              + "".join(f'<line x1="{x - 18 + 12 * j}" y1="90" x2="{x - 18 + 12 * j}" y2="{FLOOR - 50}" stroke="#d6ccb6" '
                        'stroke-width="4"/>' for j in range(4)))
    o += f'<rect x="0" y="{FLOOR - 40}" width="1080" height="40" fill="#cfc6b3"/>'
    o += f'<rect x="0" y="{FLOOR}" width="1080" height="{1920 - FLOOR}" fill="#a47148"/>'
    for i in range(-6, 14):
        o += f'<line x1="{540 + i * 90}" y1="{FLOOR}" x2="{540 + i * 260}" y2="1920" stroke="#8b5e3c" stroke-width="5"/>'
    for yy in (FLOOR + 90, FLOOR + 230, FLOOR + 420):
        o += f'<line x1="0" y1="{yy}" x2="1080" y2="{yy}" stroke="#8b5e3c" stroke-width="4"/>'
    o += f'<path d="M540 760 L200 {FLOOR + 220} L880 {FLOOR + 220} Z" fill="url(#sp44_{seed})"/>'
    return o


def hook_sign():
    return (f'<text x="540" y="470" {FONT} font-size="140" fill="#ffd60a" stroke="#111" stroke-width="8" '
            f'paint-order="stroke">SALA 1</text>'
            f'<g transform="translate(540,610)"><rect x="-400" y="-75" width="800" height="130" rx="20" fill="#14161f" '
            f'stroke="#80ed99" stroke-width="10"/><text x="0" y="22" {FONT} font-size="66" fill="#80ed99">¡ABIERTA!</text></g>')


# ------------------------------------------------------------------ piezas
def puerta(x, y, k, t=0.0, corte=1.0):
    """Protagonista: gran arco de la sala 1 con puertas abiertas, cinta roja con lazo (se corta con corte 0-1)."""
    i, j, d = uid(), uid(), uid()
    c = ease(corte)
    arco = (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3b0"/>'
            f'<stop offset=".5" stop-color="#d4a017"/><stop offset="1" stop-color="#7a5a00"/></linearGradient>'
            f'<linearGradient id="{j}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8b4513"/>'
            f'<stop offset="1" stop-color="#5a2d0c"/></linearGradient>'
            f'<radialGradient id="{d}" cx=".5" cy=".6" r=".7"><stop offset="0" stop-color="#fffbe6"/>'
            f'<stop offset="1" stop-color="#ffd166"/></radialGradient></defs>'
            f'<path d="M-330 380 L-330 -180 Q-330 -460 0 -460 Q330 -460 330 -180 L330 380 Z" fill="url(#{i})"/>'
            f'<path d="M-260 380 L-260 -160 Q-260 -390 0 -390 Q260 -390 260 -160 L260 380 Z" fill="url(#{d})"/>'
            + "".join(f'<circle cx="{295 * math.cos(math.pi * (1 + a / 6)):.0f}" cy="{-180 + 250 * math.sin(math.pi * (1 + a / 6)):.0f}" '
                      'r="14" fill="#fff8d6" stroke="#7a5a00" stroke-width="4"/>' for a in range(7))
            + '<rect x="-160" y="-540" width="320" height="90" rx="16" fill="#14161f" stroke="#d4a017" stroke-width="8"/>')
    ang = 70 * c
    hojas = (f'<g transform="translate(-260,0) skewY({-ang * 0.15:.1f}) scale({1 - 0.55 * c:.2f},1)">'
             f'<rect x="0" y="-150" width="260" height="530" fill="url(#{j})"/>'
             '<rect x="30" y="-110" width="200" height="200" rx="10" fill="none" stroke="#3b1d06" stroke-width="8"/>'
             '<rect x="30" y="130" width="200" height="200" rx="10" fill="none" stroke="#3b1d06" stroke-width="8"/>'
             '<circle cx="230" cy="110" r="14" fill="#ffd60a"/></g>'
             f'<g transform="translate(260,0) skewY({ang * 0.15:.1f}) scale({-(1 - 0.55 * c):.2f},1)">'
             f'<rect x="0" y="-150" width="260" height="530" fill="url(#{j})"/>'
             '<rect x="30" y="-110" width="200" height="200" rx="10" fill="none" stroke="#3b1d06" stroke-width="8"/>'
             '<rect x="30" y="130" width="200" height="200" rx="10" fill="none" stroke="#3b1d06" stroke-width="8"/>'
             '<circle cx="230" cy="110" r="14" fill="#ffd60a"/></g>')
    # rayos de luz saliendo de la sala abierta
    rays = "".join(f'<path d="M0 100 L{-300 + 120 * r + 30 * math.sin(t * 2 + r):.0f} 380 L{-250 + 120 * r + 30 * math.sin(t * 2 + r):.0f} 380 Z" '
                   f'fill="#fff" opacity="{0.25 * c:.2f}"/>' for r in range(5))
    # cinta: entera o cortada (dos mitades caídas)
    if c < 0.5:
        cinta = ('<path d="M-360 150 Q0 200 360 150" fill="none" stroke="#d00000" stroke-width="30"/>'
                 '<path d="M0 170 l-80 -50 l0 100 Z M0 170 l80 -50 l0 100 Z" fill="#e63946" stroke="#7a0000" stroke-width="5"/>'
                 '<circle cx="0" cy="170" r="26" fill="#9d0208"/>')
    else:
        fall = 120 * ease((c - 0.5) * 2)
        cinta = (f'<path d="M-360 150 Q-200 {190 + fall:.0f} -40 {200 + fall * 1.6:.0f}" fill="none" stroke="#d00000" stroke-width="30"/>'
                 f'<path d="M360 150 Q200 {190 + fall:.0f} 40 {200 + fall * 1.6:.0f}" fill="none" stroke="#d00000" stroke-width="30"/>')
    label = f'<text x="0" y="-478" {FONT} font-size="56" fill="#ffd60a">SALA 1</text>'
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">'
            '<ellipse cx="0" cy="400" rx="380" ry="40" fill="#000" opacity=".25"/>'
            + art.toon(arco) + rays + art.toon(hojas, ow=3) + label + art.toon(cinta, ow=3) + '</g>')


def tijeras(x, y, k, t=0.0, open_=0.0):
    """Tijeras doradas gigantes de inauguración."""
    a = 18 * (1 - ease(open_)) + 4 * math.sin(t * 6)
    hoja = ('<path d="M0 0 L260 -18 L270 0 L260 14 Z" fill="#dee2e6"/>'
            '<path d="M0 0 L260 -18 L265 -6 Z" fill="#fff" opacity=".7"/>'
            '<ellipse cx="-90" cy="0" rx="70" ry="44" fill="none" stroke="#d4a017" stroke-width="22"/>')
    g = (f'<g transform="rotate({-a:.1f})">{hoja}</g><g transform="rotate({a:.1f}) scale(1,-1)">{hoja}</g>'
         '<circle r="16" fill="#7a5a00"/><circle r="6" fill="#fff3b0"/>')
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f}) rotate(-30)">{art.toon(g, ow=3)}</g>'


def placa_w(x, y, txt, k=1.0, w=900, fs=54, fill="#d4af37"):
    i = uid()
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#ffe680"/><stop offset="1" stop-color="{fill}"/></linearGradient></defs>'
            + art.toon(f'<rect x="{-w / 2}" y="-58" width="{w}" height="116" rx="14" fill="url(#{i})"/>', ow=3)
            + f'<rect x="{-w / 2 + 14}" y="-44" width="{w - 28}" height="88" rx="8" fill="none" stroke="#7a5c00" stroke-width="3"/>'
            + "".join(f'<circle cx="{sx}" cy="0" r="7" fill="#7a5c00"/>' for sx in (-w / 2 + 30, w / 2 - 30))
            + f'<text x="0" y="19" {FONT} font-size="{fs}" fill="#2b1d00">{txt}</text></g>')


def oso(x, y, k, t=0.0):
    """Mini oso polar en su vitrina (dato de @Racin131)."""
    g = ('<ellipse cx="0" cy="40" rx="120" ry="70" fill="#f8f9fa"/><circle cx="-100" cy="-10" r="56" fill="#f8f9fa"/>'
         '<circle cx="-130" cy="-55" r="18" fill="#f8f9fa"/><circle cx="-70" cy="-58" r="18" fill="#f8f9fa"/>'
         '<rect x="-80" y="80" width="40" height="50" rx="16" fill="#e9ecef"/><rect x="40" y="80" width="40" height="50" rx="16" fill="#e9ecef"/>'
         '<circle cx="-120" cy="-18" r="7" fill="#111"/><ellipse cx="-150" cy="4" rx="10" ry="8" fill="#111"/>')
    return f'<g transform="translate({x:.0f},{y + 5 * math.sin(t * 3):.0f}) scale({k:.2f})">{art.toon(g, ow=3)}</g>'


def vitrina_oso(x, y, k=1.0, t=0.0):
    i = uid()
    o = (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})"><defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="0">'
         f'<stop offset="0" stop-color="#3d405b"/><stop offset="1" stop-color="#1b1d2e"/></linearGradient></defs>'
         + art.toon(f'<rect x="-150" y="0" width="300" height="250" fill="url(#{i})"/>'
                    '<rect x="-170" y="-14" width="340" height="28" fill="#3d405b"/>', ow=3)
         + oso(0, -120, 0.8, t)
         + '<rect x="-140" y="-300" width="280" height="286" fill="#bde0fe" opacity=".3" stroke="#111" stroke-width="8"/>'
           '<path d="M-110 -270 l60 0 l-90 120 Z" fill="#fff" opacity=".6"/>'
           f'<rect x="-130" y="80" width="260" height="70" rx="8" fill="#c9a227" stroke="#111" stroke-width="5"/>'
           f'<text x="0" y="128" {FONT} font-size="30" fill="#111">@Racin131</text></g>')
    return o


def pared(t, t0=-1.0, solo_destacada=False, y0=800):
    """Pared de placas: destacada arriba (brilla) + las otras tres."""
    p = 0.5 + 0.5 * math.sin(t * 5)
    kd = 1.0 if t0 < 0 else ease((t - t0) / 0.35)
    o = ""
    if kd > 0:
        o += (f'<rect x="60" y="{y0 - 85}" width="960" height="170" rx="24" fill="#fff8d6" opacity="{0.3 + 0.4 * p:.2f}"/>'
              + placa_w(540, y0, "★ " + DESTACADA + " ★", kd, 920, 58, "#f4a261"))
    if not solo_destacada:
        for n, txt in enumerate(PLACAS):
            kk = 1.0 if t0 < 0 else ease((t - t0 - 0.3 * n) / 0.3)
            if kk > 0:
                o += placa_w(540, y0 + 150 + 130 * n, txt, kk, 820, 48)
    return o


def banner(t, k=1.0):
    p = 1 + 0.05 * math.sin(t * 6)
    return (f'<g transform="translate(540,1700) scale({k * p:.2f})"><rect x="-400" y="-80" width="800" height="150" rx="24" '
            f'fill="#14161f" stroke="#80ed99" stroke-width="10"/><text x="0" y="28" {FONT} font-size="90" fill="#80ed99">'
            '¡ABIERTA!</text></g>')


def hook_image(t):
    return (confetti_fall(t + 2, 44, 50) + puerta(540, 1050, 1.35, t, corte=1.0) + tijeras(880, 1500, 0.9, t, open_=1.0)
            + banner(t))


def museum_bar(t, t0, y=1000):
    """Cierre: barra 50/75 + '¡SALA 1 ABIERTA!' + vota y sales en una placa."""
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
            f'<text x="540" y="{y + 140}" {FONT} font-size="56" fill="#ffd60a">¡VOTA A, B, C O D</text>'
            f'<text x="540" y="{y + 220}" {FONT} font-size="56" fill="#ffd60a">Y SALES EN UNA PLACA!</text></g>')


# ------------------------------------------------------------------ escenas
def s0(t, a, W, D):  # gancho: cinta cortándose en la puerta de la sala 1
    tc = wa(W, ["abrimos"], D * 0.45)
    c = ease((t - tc) / 0.5) if t >= tc else 0.0
    o = ""
    if c > 0.3:
        o += confetti_fall(t - tc, 44, 60)
    o += puerta(540, 1050, 1.35, t, corte=c)
    o += tijeras(540 + 260 * (1 - c), 1240 - 40 * c, 0.9, t, open_=c)
    o += banner(t, 0.75 + 0.25 * c) if c > 0 else ""
    return o


def s1(t, a, W, D):  # placa destacada de @Racin131 + su vitrina con el oso polar
    tr = wa(W, ["Racin", "arroba"], D * 0.2)
    o = pared(t, t0=tr, solo_destacada=True, y0=700)
    o += vitrina_oso(540, 1420, 1.5, t)
    o += (f'<text x="540" y="900" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="8" paint-order="stroke">'
          'EL OSO POLAR NO ES BLANCO</text>')
    return o


def s2(t, a, W, D):  # las otras tres placas + gracias
    tm = wa(W, ["Manuel", "lado"], D * 0.15)
    tg = wa(W, ["Gracias!", "Gracias"], D * 0.85)
    o = pared(t, t0=tm, y0=720)
    if t >= tg:
        o += confetti_fall(t - tg, 35, 40)
        kk = ease((t - tg) / 0.3)
        o += (f'<g transform="translate(540,1430) scale({kk:.2f})"><rect x="-260" y="-80" width="520" height="150" rx="28" '
              f'fill="#14161f" stroke="#ffd60a" stroke-width="10"/><text y="25" {FONT} font-size="80" fill="#ffd60a">'
              '¡GRACIAS!</text></g>')
    else:
        o += tijeras(540, 1500, 0.8, t, open_=0.5)
    return o


def s3(t, a, W, D):  # votación del tema de la sala 1
    o = (f'<text x="540" y="700" {FONT} font-size="54" fill="#fff" stroke="#111" stroke-width="8" paint-order="stroke">'
         '¿DE QUÉ HACEMOS LA SALA 1?</text>')
    keys = [["A,", "cuerpo."], ["B,", "animales."], ["C,", "espacio."], ["D,", "mapas"]]
    for n, (letra, txt, col) in enumerate(VOTOS):
        tn = wa(W, keys[n], D * (0.2 + 0.18 * n))
        kk = ease((t - tn) / 0.3) if t >= tn else 0.0
        if kk <= 0:
            continue
        yy = 860 + 170 * n
        bob = 6 * math.sin(t * 4 + n)
        g = (f'<rect x="-430" y="-70" width="860" height="140" rx="30" fill="#14161f"/>'
             f'<circle cx="-340" cy="0" r="56" fill="{col}"/>')
        o += (f'<g transform="translate(540,{yy + bob:.0f}) scale({kk:.2f})">{art.toon(g, ow=3)}'
              f'<rect x="-430" y="-70" width="860" height="140" rx="30" fill="none" stroke="{col}" stroke-width="8"/>'
              f'<text x="-340" y="24" {FONT} font-size="70" fill="#111">{letra}</text>'
              f'<text x="60" y="22" {FONT} font-size="62" fill="#fff">{txt}</text></g>')
    return o


def s4(t, a, W, D):  # CTA + barra 50/75; bucle: termina en la imagen del gancho
    tc = wa(W, ["Vota", "vota"], 0.0)
    o = hook_image(t)
    if t < D - 0.35:
        o += museum_bar(t, tc, y=1000)
    return o


SCENES = [
    dict(bg=bg_museo(0), fn=s0),
    dict(bg=bg_museo(1, ("#e9f5fb", "#d3e8f2")), fn=s1, h="Placa de honor", sub="el primer dato del museo"),
    dict(bg=bg_museo(2), fn=s2, h="La pared de placas", sub="gracias por comentar"),
    dict(bg=bg_museo(3, ("#fbf1e4", "#efdcc3")), fn=s3, h="¡Votación!", sub="tema de la sala 1"),
    dict(bg=bg_museo(0), fn=s4),
]

META = dict(
    title="¡Abrimos la primera sala! (50/50)",
    thumb="¡LO CONSEGUIMOS!",
    description="EL MUSEO DEL DATO LOCO, episodio 2. ¡Somos 50 (45 en el episodio 1) y abrimos la primera sala! "
                "Cortamos la cinta y colgamos las primeras placas: la placa de honor \"Dato de @Racin131\", por el dato "
                "del oso polar, junto a @ManuelSánchez-f1d2b, @LuDevargas-t6v y @MariselaSantiagoSilva. ¡Gracias!\n\n"
                "VOTACIÓN: ¿de qué hacemos la sala 1?\nA) Cuerpo humano\nB) Animales\nC) Espacio\nD) Mapas raros\n"
                "Comenta tu letra y tu @ sale en una placa.\n\n"
                "Próxima meta: la sala 2, a los 75 suscriptores. El nombre sigue abierto: como nadie ha propuesto uno, "
                "de momento es \"El Museo del Dato Loco\".\n\nREGLAS:\n"
                "1) Cada suscriptor hace crecer el museo.\n"
                "2) Si comentas, tu @ sale en una placa de la pared (solo el @).\n"
                "3) Si propones un dato en los comentarios y es verdad, sale en un Short como \"Dato de @tú\" y tiene su "
                "vitrina en el museo.\n\n"
                "#shorts #curiosidades #datoscuriosos #museo #elmuseodeldatoloco",
    tags=["El Museo del Dato Loco", "museo suscriptores", "50 suscriptores", "primera sala", "votación", "dato loco",
          "datos curiosos", "comenta y sales", "curiosidades", "shorts"],
    pinned="¿De qué hacemos la sala 1? A Cuerpo, B Animales, C Espacio, D Mapas. Comenta y tu placa entra en el museo",
    related="Faltan 5 para abrir la primera sala (0034-museo-ep1)",
    made_for_kids=False,
)

facts = [
    ("'El Museo del Dato Loco' es una serie propia del canal; 50 suscriptores a 01/01/2027 (45 en el ep. 1); placas "
     "para @Racin131 (destacada, dato del oso polar, Short 0038), @ManuelSánchez-f1d2b, @LuDevargas-t6v y "
     "@MariselaSantiagoSilva; votación del tema de la sala 1; próxima meta 75; ningún nombre propuesto",
     "studio/COMUNIDAD.md y channels/curiosidades/MUSEO.md; recuento y comentarios dados por el estudio el 01/01/2027",
     "verificado"),
]
