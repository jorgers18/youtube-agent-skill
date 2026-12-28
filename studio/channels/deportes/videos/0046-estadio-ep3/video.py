"""EL ESTADIO DE LA AFICIÓN — Episodio 3: ¡YA TIENE NOMBRE! (71/100).

Serie propia del canal (reglas en channels/deportes/ESTADIO.md). Datos del dueño (28/12/2026): 71 suscriptores
(eran 55 en el ep. 2). Siguiente meta: 100 = porterías y banquillos (faltan 29).
Grada: los 13 del ep. 2 + 6 nuevos (estrella "NUEVO") = 19 @ (en pantalla, legibles; en voz no se leen).
@neymarjunior-v9g8s pidió "ser jugador con la 19": aficionado dibujado con la camiseta 19 y su @.
Votación del nombre (un voto por persona): Santiago 3 · Joel 2 · Hugo 1 · Mayco 0 -> ¡GANA SANTIAGO! (propuesto por
@VanessaGòmez-b1f). Cartel provisional "ESTADIO SANTIAGO" sobre la entrada; el marcador definitivo, a los 1.000.
Nueva votación: color de la camiseta del equipo del estadio (A azul, B rojo, C verde, D negro).

CRECIMIENTO.md: cartel "ESTADIO SANTIAGO" grande desde el fotograma 0, 5 frases, ~18-22 s, primera frase = título en voz.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Mi estadio ya tiene nombre."                     <- ELEGIDO: corto, cumple el título y enseña el hito.
  2. "Habéis elegido el nombre de mi estadio."         (más personal, más largo)
  3. "¿Cómo se llama mi estadio?"                      (pregunta floja)
Bucle: la última frase acaba en "...porque..." y vuelve al gancho; la escena final es la imagen del gancho (cartel);
la barra 71/100 desaparece en los últimos 0,35 s.
Título + portada (title.py): "Mi estadio ya tiene nombre (71/100)" (35 car.) + "ESTADIO SANTIAGO".
"""
import math
from art import person, player
from core import ease, wt

TAG = "EL ESTADIO · EP. 3"
SUBS, PREV, GOAL = 71, 55, 100  # suscriptores ahora, en el ep. 2 y siguiente meta (porterías y banquillos)

LINES = [
    "Mi estadio ya tiene nombre.",
    "Ya somos setenta y uno, y hay diecinueve aficionados en la grada.",
    "Votación cerrada: ¡gana Santiago! Se llamará Estadio Santiago.",
    "Nueva votación: el color de la camiseta. ¿Azul, rojo, verde o negro?",
    "Comenta y sales en la grada del episodio cuatro, porque...",
]

OLD = ["@VanessaGòmez-b1f", "@TheAnnggelitto", "@ElJoelinton777", "@gabrielaherrera666", "@agustinlopez3402",
       "@sellamapereira", "@Joantube_hispanohablante12", "@Mateofisic", "@justoanamaria4099", "@Tiziano-h3t",
       "@HugoGarciaJiménez-q5p", "@Anouar-s6e5u", "@Lospinguinoslocos"]
NEW = ["@NeizanFuentes-y7z", "@JocelineVargas-m8d", "@yosoydario5974", "@Mateofandecristiano", "@Genacapo",
       "@neymarjunior-v9g8s"]
FANS = OLD + NEW  # 19
VOTES = [("SANTIAGO", 3, "#ff2d95"), ("JOEL", 2, "#ffd60a"), ("HUGO", 1, "#3a86ff"), ("MAYCO", 0, "#3ddc97")]
COLORS = [("A", "AZUL", "#1d4ed8"), ("B", "ROJO", "#d62828"), ("C", "VERDE", "#16a34a"), ("D", "NEGRO", "#111111")]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
GROUND = 1180

OB1 = dict(skin="tan", hair="short", haircol="#3a2a1a", shirt="#ff7a00", pants="#2b3a55", cap="#ffd60a")
OB2 = dict(skin="dark", hair="buzz", haircol="#111111", shirt="#ff7a00", pants="#2b3a55", cap="#ffd60a")
FAN19 = dict(skin="light", hair="short", haircol="#2b1d14", shirt="#ffd60a", shorts="#1d4ed8", num="19", numcol="#1d4ed8")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


# ------------------------------------------------------------------ fondos propios
def fence(x0, x1, y):
    o = ""
    for x in range(x0, x1, 120):
        o += (f'<rect x="{x}" y="{y - 110}" width="112" height="110" fill="#ffffff" stroke="#333" stroke-width="4"/>'
              f'<path d="M{x} {y - 110} l40 0 l-40 40 Z M{x + 40} {y - 110} l40 0 l-80 80 l0 -40 Z M{x + 112} {y - 70} '
              f'l0 40 l-72 72 l-40 0 Z" fill="#ff5a1f"/><rect x="{x + 10}" y="{y}" width="14" height="22" fill="#444"/>'
              f'<rect x="{x + 88}" y="{y}" width="14" height="22" fill="#444"/>')
    return o


def crane(x, y, h=900):
    o = f'<g stroke="#e0a800" stroke-width="10" fill="none">'
    o += f'<line x1="{x - 30}" y1="{y}" x2="{x - 30}" y2="{y - h}"/><line x1="{x + 30}" y1="{y}" x2="{x + 30}" y2="{y - h}"/>'
    for yy in range(y, y - h, -70):
        o += f'<line x1="{x - 30}" y1="{yy}" x2="{x + 30}" y2="{yy - 70}"/>'
    o += (f'<line x1="{x - 160}" y1="{y - h}" x2="{x + 560}" y2="{y - h}"/><line x1="{x - 160}" y1="{y - h + 50}" '
          f'x2="{x + 560}" y2="{y - h + 50}"/>')
    for xx in range(x - 160, x + 560, 60):
        o += f'<line x1="{xx}" y1="{y - h + 50}" x2="{xx + 60}" y2="{y - h}"/>'
    o += '</g>'
    o += f'<rect x="{x - 200}" y="{y - h - 10}" width="90" height="90" fill="#555"/>'
    o += f'<rect x="{x + 40}" y="{y - h + 50}" width="80" height="70" fill="#ffd60a" stroke="#333" stroke-width="5"/>'
    return o


def bg_solar(grass=False, seed=0, sky=("#7ec8f0", "#d6f0ff")):
    o = (f'<defs><linearGradient id="sk{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/>'
         f'<stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sk{seed})"/>')
    # ciudad lejana
    for i, (x, w, h) in enumerate(((0, 140, 260), (150, 110, 340), (270, 160, 220), (650, 120, 300), (780, 150, 380),
                                   (940, 140, 250))):
        o += f'<rect x="{x}" y="{GROUND - 110 - h}" width="{w}" height="{h}" fill="#a9c3d6"/>'
    o += crane(130, GROUND - 110, 560)
    o += fence(-20, 1100, GROUND)
    o += f'<rect x="0" y="{GROUND + 22}" width="1080" height="{1920 - GROUND}" fill="{"#2f8a3a" if grass else "#a0703f"}"/>'
    if grass:
        for i in range(0, 760, 110):
            o += f'<rect x="0" y="{GROUND + 22 + i}" width="1080" height="55" fill="#34983f"/>'
    else:
        for i in range(26):
            cx, cy = (i * 197) % 1060 + 10, GROUND + 60 + (i * 131) % 640
            o += f'<ellipse cx="{cx}" cy="{cy}" rx="{18 + i % 3 * 8}" ry="8" fill="#8a5d30"/>'
        o += f'<path d="M760 {GROUND + 330} q90 -110 180 0 Z" fill="#c08a4f"/>'  # montón de arena
    return o


# ------------------------------------------------------------------ piezas animadas
def stone(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-90" y="-70" width="180" height="110" rx="10" '
            f'fill="#b9b2a6" stroke="#5b5348" stroke-width="7"/><text x="0" y="8" {FONT} font-size="30" fill="#3b352d">'
            f'1.ª PIEDRA</text><text x="0" y="36" {FONT} font-size="22" fill="#3b352d">2026</text></g>')


def hook_rope(t, y_end):
    sw = 14 * math.sin(t * 2.2)
    return f'<line x1="420" y1="{GROUND - 620}" x2="{420 + sw:.0f}" y2="{y_end:.0f}" stroke="#333" stroke-width="5"/>', sw


def bar(x, y, w, val, total, k, label=True):
    fw = (w - 16) * (val / total) * k
    o = (f'<rect x="{x}" y="{y}" width="{w}" height="90" rx="45" fill="#0d0f16" stroke="#ffffff" stroke-width="8"/>'
         f'<rect x="{x + 8}" y="{y + 8}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>')
    if label:
        o += (f'<text x="{x + w / 2}" y="{y + 64}" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="3" '
              f'paint-order="stroke">{round(val * k)} / {total}</text>')
    return o


def ms_icon(kind, x, y, done=False):
    col = "#3ddc97" if done else "#ffffff"
    g = f'<g transform="translate({x},{y})" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round">'
    if kind == "cesped":
        g += ''.join(f'<path d="M{dx} 30 l-10 -50 M{dx} 30 l10 -45"/>' for dx in (-40, -10, 20, 50))
    elif kind == "porteria":
        g += '<path d="M-55 35 V-30 H55 V35"/><path d="M-55 -30 l20 20 h70 l20 -20" stroke-width="4"/>'
    elif kind == "grada":
        g += '<path d="M-60 35 h40 v-22 h40 v-22 h40 v-22"/>'
    elif kind == "focos":
        g += '<path d="M0 35 V-10"/><rect x="-35" y="-40" width="70" height="32" rx="6"/>'
    elif kind == "marcador":
        g += '<rect x="-55" y="-35" width="110" height="60" rx="8"/><path d="M0 25 v12"/>'
    return g + '</g>'


MILESTONES = [("50", "CÉSPED", "cesped"), ("100", "PORTERÍAS", "porteria"), ("250", "GRADA", "grada"),
              ("500", "FOCOS", "focos"), ("1.000", "MARCADOR", "marcador")]


def card(x, y, w, h, lines, s=1.0, col="#ffd60a"):
    o = (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="28" '
         f'fill="#0d0f16" stroke="{col}" stroke-width="10"/>')
    for txt, dy, fs, c in lines:
        o += f'<text x="0" y="{dy}" {FONT} font-size="{fs}" fill="{c}">{txt}</text>'
    return o + '</g>'


def workers(t, a, talk=0, wave=True):
    """Dos obreros abajo; `talk` indica cuál mueve la boca."""
    hy = -40 + 30 * math.sin(t * 6)
    o = person(270, 1560, 0.4, face="joy", mouth=m(a) if talk == 0 else None,
               hands=((-150, 240), (190, hy)) if wave else None, **OB1)
    o += person(810, 1560, 0.4, face="smile", flip=True, mouth=m(a) if talk == 1 else None, **OB2)
    return o


def entrance_sign(y=560, scale=1.0):
    """Entrada del estadio con el cartel provisional ESTADIO SANTIAGO (marcador definitivo a los 1.000)."""
    return (f'<g transform="translate(540,{y}) scale({scale:.2f})">'
            f'<rect x="-430" y="-60" width="40" height="560" fill="#8d99ae" stroke="#333" stroke-width="5"/>'
            f'<rect x="390" y="-60" width="40" height="560" fill="#8d99ae" stroke="#333" stroke-width="5"/>'
            f'<rect x="-480" y="-250" width="960" height="300" rx="20" fill="#f1e3c6" stroke="#6b4226" stroke-width="12"/>'
            f'<rect x="-480" y="-250" width="960" height="300" rx="20" fill="none" stroke="#c9a46b" stroke-width="4" '
            f'stroke-dasharray="14 10" transform="translate(0,0)"/>'
            f'<text x="0" y="-160" {FONT} font-size="52" fill="#6b4226">MI ESTADIO YA SE LLAMA</text>'
            f'<text x="0" y="-50" {FONT} font-size="118" fill="#d62828" stroke="#111" stroke-width="4" '
            f'paint-order="stroke">ESTADIO</text>'
            f'<text x="0" y="40" {FONT} font-size="118" fill="#d62828" stroke="#111" stroke-width="4" '
            f'paint-order="stroke">SANTIAGO</text>'
            f'<g transform="translate(330,-235) rotate(12)"><rect x="-120" y="-26" width="240" height="52" fill="#ffd60a" '
            f'stroke="#111" stroke-width="4"/><text x="0" y="12" {FONT} font-size="30" fill="#111">PROVISIONAL</text></g>'
            f'<text x="0" y="110" {FONT} font-size="44" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">'
            f'{SUBS} SUSCRIPTORES</text></g>')


# ------------------------------------------------------------------ césped que crece
def grass(t, k):
    """Césped que crece sobre la tierra: k=0 tierra, k=1 campo verde con franjas y briznas."""
    if k <= 0:
        return ""
    top = GROUND + 22
    o = f'<rect x="0" y="{top}" width="1080" height="{1920 - top}" fill="#2f8a3a" opacity="{min(1, k * 1.4):.2f}"/>'
    if k > 0.5:
        for i in range(0, 760, 110):
            o += f'<rect x="0" y="{top + i}" width="1080" height="55" fill="#34983f" opacity="{(k - 0.5) * 2:.2f}"/>'
    h = 46 * k
    for r in range(6):
        y = top + 30 + r * 120
        for j in range(18):
            x = j * 62 + (r % 2) * 31 + 6 * math.sin(t * 3 + j + r)
            o += (f'<path d="M{x:.0f} {y} l-8 {-h:.0f} M{x + 10:.0f} {y} l6 {-h * 0.9:.0f}" stroke="#56c46a" '
                  f'stroke-width="6" stroke-linecap="round"/>')
    return o


def grass_k(t, t0=0.0, dur=1.2):
    return 0.25 + 0.75 * ease((t - t0) / dur)


# ------------------------------------------------------------------ grada con los 19 @
# 9 filas de 2 + 1 fila sola (la arroba más larga). Los 6 nuevos: borde amarillo y "★".
ROW0, DY = 560, 92


def seat_pos():
    pos = []
    for r in range(10):
        y = ROW0 + r * DY
        if r == 3:
            pos.append((540, y, 760))
        else:
            pos += [(277, y, 520), (803, y, 520)]
    return pos[:19]


SEATS = seat_pos()
# el asiento 6 (fila sola) es FANS[6] = @Joantube_hispanohablante12, la más larga
LEGEND = f'<text x="540" y="{ROW0 - 70}" {FONT} font-size="34" fill="#ffd60a" stroke="#111" stroke-width="7" paint-order="stroke">★ = NUEVO EN LA GRADA</text>'


def grada(t, pop=None):
    o = f'<rect x="10" y="{ROW0 - 50}" width="1060" height="{10 * DY + 30}" rx="20" fill="#5c677d"/>'
    for r in range(10):
        o += f'<rect x="10" y="{ROW0 + r * DY + 26}" width="1060" height="16" fill="#d62828"/>'
    o += LEGEND
    for n, tag in enumerate(FANS):
        x, y, w = SEATS[n]
        new = n >= len(OLD)
        k = 1 if pop is None else ease((t - pop - n * 0.06) / 0.3)
        if k <= 0:
            continue
        star = "★ " if new else ""
        fs = 32 if len(tag) < 20 else 30
        bob = 3 * math.sin(t * 5 + n)
        o += (f'<g transform="translate({x},{y + bob:.0f}) scale({k:.2f})"><rect x="{-w / 2}" y="-36" width="{w}" '
              f'height="60" rx="12" fill="#ffffff" stroke="{"#ffd60a" if new else "#111"}" stroke-width="6"/>'
              f'<text x="0" y="8" {FONT} font-size="{fs}" fill="#111">{star}{tag}</text></g>')
    return o


def fan19(x, y, t, a=None, s=0.3):
    """@neymarjunior-v9g8s: aficionado con la camiseta del 19, como pidió."""
    o = player(x, y, s, face="joy", mouth=a, hands=((-150, -200), (150, -200 + 30 * math.sin(t * 6))), **FAN19)
    o += (f'<g transform="translate({x},{y - 560 * s / 0.3 * 0.62:.0f})"><rect x="-230" y="-40" width="460" height="62" rx="14" '
          f'fill="#ffd60a" stroke="#111" stroke-width="5"/><text x="0" y="5" {FONT} font-size="32" fill="#111">'
          f'★ @neymarjunior-v9g8s</text></g>')
    return o


def shirt(x, y, col, letter, label, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><path d="M-80 -90 l-70 40 l30 60 l40 -20 v120 h160 v-120 '
            f'l40 20 l30 -60 l-70 -40 q-40 30 -80 0 Z" fill="{col}" stroke="#ffffff" stroke-width="8"/>'
            f'<text x="0" y="40" {FONT} font-size="90" fill="#ffffff" stroke="#111" stroke-width="6" paint-order="stroke">'
            f'{letter}</text><text x="0" y="170" {FONT} font-size="46" fill="#ffffff" stroke="#111" stroke-width="8" '
            f'paint-order="stroke">{label}</text></g>')


def goal_frame(x, y, s=1.0, op=1.0, dash=False):
    d = ' stroke-dasharray="24 18"' if dash else ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})" opacity="{op:.2f}"><path d="M-260 0 V-200 H260 V0" '
            f'stroke="#ffffff" stroke-width="18" fill="none"{d}/><path d="M-260 -200 l60 50 h400 l60 -50 M-200 -150 V0 M200 '
            f'-150 V0" stroke="#ffffff" stroke-width="5" fill="none"{d}/></g>')


def bench(x, y, op=1.0):
    return (f'<g transform="translate({x},{y})" opacity="{op:.2f}"><path d="M-130 0 V-120 Q0 -170 130 -120 V0" '
            f'fill="#9fd0f0" fill-opacity=".5" stroke="#ffffff" stroke-width="8" stroke-dasharray="20 14"/>'
            f'<rect x="-110" y="-40" width="220" height="20" fill="#ffffff" opacity=".7"/></g>')


# ------------------------------------------------------------------ escenas
def s0(t, a, W, D):  # gancho: cartel ESTADIO SANTIAGO desde el fotograma 0
    o = grass(t, 1)
    o += person(540, 1730, 0.34, face="joy", mouth=m(a), hands=((-150, 240), (190, -40 + 30 * math.sin(t * 6))), **OB1)
    return o


def s1(t, a, W, D):  # 55 -> 71 y los 19 en la grada (+ el del 19)
    k = ease(t / 1.4)
    val = PREV + (SUBS - PREV) * k
    o = grass(t, 1)
    o += (f'<rect x="90" y="330" width="900" height="80" rx="40" fill="#0d0f16" stroke="#ffffff" stroke-width="7"/>'
          f'<rect x="97" y="337" width="{886 * val / GOAL:.0f}" height="66" rx="33" fill="#3ddc97"/>'
          f'<text x="540" y="390" {FONT} font-size="48" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
          f'{round(val)} / {GOAL}</text>')
    o += grada(t, pop=0.2)
    o += (f'<text x="330" y="1560" {FONT} font-size="60" fill="#ffd60a" stroke="#111" stroke-width="10" '
          f'paint-order="stroke">19 EN LA GRADA</text>')
    o += fan19(860, 1850, t)
    o += person(250, 1860, 0.22, face="joy", mouth=m(a), hands=((-150, 240), (190, -40 + 30 * math.sin(t * 6))), **OB2)
    return o


def s2(t, a, W, D):  # votación cerrada: ¡gana Santiago!
    o = grass(t, 1)
    o += card(540, 600, 900, 140, [("NOMBRE DEL ESTADIO", 22, 62, "#ffd60a")], 1)
    k = ease(t / 1.0)
    for i, (n, v, c) in enumerate(VOTES):
        y = 760 + i * 120
        o += (f'<text x="330" y="{y + 18}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="8" '
              f'paint-order="stroke" text-anchor="end" style="text-anchor:end">{n}</text>'
              f'<rect x="350" y="{y - 30}" width="{max(8, 180 * v * k):.0f}" height="64" rx="14" fill="{c}" stroke="#111" '
              f'stroke-width="4"/><text x="{380 + 180 * v * k:.0f}" y="{y + 18}" font-family="DejaVu Sans" '
              f'font-weight="bold" font-size="54" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">{v}</text>')
    tg = wa(W, ["gana"], D * 0.3)
    if t >= tg:
        kg = ease((t - tg) / 0.3)
        o += (f'<g transform="translate(540,1290) rotate(-6) scale({0.4 + 0.6 * kg:.2f})"><rect x="-380" y="-70" '
              f'width="760" height="140" rx="18" fill="#ffffff" stroke="#ff2d95" stroke-width="12"/><text x="0" y="32" {FONT} '
              f'font-size="86" fill="#ff2d95">¡GANA SANTIAGO!</text></g>')
        o += (f'<text x="540" y="1440" {FONT} font-size="40" fill="#ffffff" stroke="#111" stroke-width="8" '
              f'paint-order="stroke">GRACIAS A @VanessaGòmez-b1f</text>'
              f'<text x="540" y="1490" {FONT} font-size="32" fill="#ffffff" stroke="#111" stroke-width="7" '
              f'paint-order="stroke">QUE LO PROPUSO</text>')
    o += person(540, 1800, 0.28, face="joy", mouth=m(a), hands=((-150, 240), (-80, -150)), **OB1)
    return o


def s3(t, a, W, D):  # nueva votación: color de la camiseta
    o = grass(t, 1)
    o += card(540, 560, 960, 200, [("NUEVA VOTACIÓN", -20, 60, "#ffd60a"), ("COLOR DE LA CAMISETA", 60, 56, "#ffffff")])
    for i, (letter, label, col) in enumerate(COLORS):
        x = 160 + i * 253
        ti = wa(W, [label.lower()], D * (0.45 + 0.1 * i))
        kk = ease((t - min(ti, D * 0.4 + 0.15 * i)) / 0.3) if t >= min(ti, D * 0.4 + 0.15 * i) else 0
        if kk > 0:
            o += shirt(x, 900 + 8 * math.sin(t * 4 + i), col, letter, label, 0.45 + 0.4 * kk)
    o += (f'<text x="540" y="1250" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="9" '
          f'paint-order="stroke">VOTA EN COMENTARIOS: A, B, C o D</text>')
    o += workers(t, a, talk=1, wave=False)
    return o


def s4(t, a, W, D):  # cierre + bucle: imagen del gancho con la barra 71/100
    o = grass(t, 1)
    o += person(540, 1730, 0.34, face="joy", mouth=m(a), hands=((-150, 240), (190, -40 + 30 * math.sin(t * 6))), **OB1)
    if t < D - 0.35:
        k = ease(t / 0.3)
        o += (f'<g transform="translate(540,1000) scale({0.4 + 0.6 * k:.2f}) translate(-540,-1000)">'
              f'<rect x="60" y="880" width="960" height="260" rx="28" fill="#0d0f16" opacity=".94"/>'
              f'<text x="540" y="950" {FONT} font-size="42" fill="#ffd60a">¡COMENTA Y SALES EN EL EP. 4!</text>'
              + bar(120, 975, 840, SUBS, GOAL, 1) +
              f'<text x="540" y="1115" {FONT} font-size="38" fill="#ffffff">FALTAN {GOAL - SUBS} PARA LAS PORTERÍAS</text></g>')
    return o


HOOK_BG = bg_solar(grass=True, seed=0) + entrance_sign()

SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_solar(grass=True, seed=1, sky=("#3a6fb0", "#9fd0f0")), fn=s1, h="De 55 a 71"),
    dict(bg=bg_solar(grass=True, seed=2, sky=("#6a4c93", "#c9b6e4")), fn=s2, h="¿Cómo se llama el estadio?"),
    dict(bg=bg_solar(grass=True, seed=3, sky=("#f6a54a", "#ffe2b8")), fn=s3, h="Nueva votación"),
    dict(bg=HOOK_BG, fn=s4),
]

META = dict(
    title="Mi estadio ya tiene nombre (71/100)",
    thumb="ESTADIO SANTIAGO",
    description="EL ESTADIO DE LA AFICIÓN, episodio 3: ¡el estadio ya tiene nombre! Se llamará ESTADIO SANTIAGO "
                "(de momento, en un cartel provisional sobre la entrada; el marcador definitivo llega a los 1.000). "
                "Gracias a @VanessaGòmez-b1f, que lo propuso. Ya somos 71: faltan 29 para los 100 (porterías y "
                "banquillos).\n\n"
                "EN LA GRADA (19): @VanessaGòmez-b1f · @TheAnnggelitto · @ElJoelinton777 · @gabrielaherrera666 · "
                "@agustinlopez3402 · @sellamapereira · @Joantube_hispanohablante12 · @Mateofisic · @justoanamaria4099 · "
                "@Tiziano-h3t · @HugoGarciaJiménez-q5p · @Anouar-s6e5u · @Lospinguinoslocos · NUEVOS: "
                "@NeizanFuentes-y7z · @JocelineVargas-m8d · @yosoydario5974 · @Mateofandecristiano · @Genacapo · "
                "@neymarjunior-v9g8s (con la camiseta del 19, como pediste)\n\n"
                "RESULTADO DE LA VOTACIÓN DEL NOMBRE (un voto por persona): Santiago 3 · Joel 2 · Hugo 1 · Mayco 0. "
                "¡GANA SANTIAGO!\n\n"
                "NUEVA VOTACIÓN: color de las camisetas del equipo del estadio. A azul · B rojo · C verde · D negro. "
                "Vota en comentarios con la letra.\n\nREGLAS:\n"
                "1) Cada suscriptor hace crecer el estadio. Metas: 50 césped ✓ · 100 porterías y banquillos · 250 "
                "primera grada · 500 focos · 1.000 marcador con el nombre (ESTADIO SANTIAGO) · 2.500 segunda grada · "
                "5.000 techo · 10.000 estadio lleno y partido inaugural.\n"
                "2) Si comentas, sales en la grada del próximo episodio con tu @ (solo el @, nada de nombres reales).\n"
                "3) Un voto por persona; solo cuentan las opciones de la lista.\n\n"
                "#shorts #futbol #estadio #elestadiodelaaficion #curiosidadesfutbol",
    tags=["El Estadio de la Afición", "construir un estadio", "estadio suscriptores", "nombre del estadio",
          "Estadio Santiago", "fútbol en 30 segundos", "curiosidades fútbol", "comenta y sales", "shorts fútbol"],
    pinned="¡Gana Santiago! Ahora vota el color de la camiseta: A azul, B rojo, C verde, D negro. Comenta y sales en "
           "la grada del ep. 4",
    related="Mi estadio ya tiene césped (55/100)",
    made_for_kids=False,
)

facts = [
    ("El canal tiene 71 suscriptores (eran 55 en el episodio 2); siguiente meta 100 (faltan 29)",
     "dato del dueño (28/12/2026); channels/deportes/ESTADIO.md",
     "verificado"),
    ("Grada: 13 de antes + 6 nuevos (19 @); votos: Santiago 3, Joel 2, Hugo 1, Mayco 0 -> gana Santiago",
     "comentarios pasados por el dueño (27-28/12/2026); channels/deportes/ESTADIO.md",
     "verificado"),
]
