"""EL ESTADIO DE LA AFICIÓN — Episodio 4: ¡MI EQUIPO YA TIENE CAMISETA! (74/100).

Serie propia del canal (reglas en channels/deportes/ESTADIO.md). Datos del dueño (30/12/2026): 74 suscriptores
(eran 71 en el ep. 3). Siguiente meta: 100 = porterías y banquillos (faltan 26).
Grada: los 19 del ep. 3 + 3 nuevos (estrella "NUEVO") = 22 @ (en pantalla, legibles; en voz no se leen).
@neymarjunior-v9g8s sigue con la camiseta 19; @Maloka-e3y pidió "el número veinte y camisa negra": dibujado con la
camiseta negra con el 20 y su @.
Votación de la camiseta (un voto por persona): B rojo 2 · D negro 1 · A azul 0 · C verde 0 -> ¡GANA EL ROJO!
@vanessafernandezgonzalez2805 votó "B o D o C": voto múltiple, no cuenta (sí sale en la grada).
El equipo del Estadio Santiago sale ya con camiseta roja y "SANTIAGO" en el pecho.
Nueva votación: el escudo del estadio (A león, B águila, C estrella, D balón con corona).

CRECIMIENTO.md: "¡GANA EL ROJO!" grande y el equipo de rojo desde el fotograma 0, 5 frases, ~18-22 s, primera frase =
título en voz.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Mi equipo ya tiene camiseta."                   <- ELEGIDO: corto, cumple el título y enseña el hito.
  2. "Habéis elegido el color de mi equipo."         (más personal, más largo)
  3. "¿De qué color juega mi equipo?"                (pregunta floja)
Bucle: la última frase acaba en "...porque..." y vuelve al gancho; la escena final es la imagen del gancho;
la barra 74/100 desaparece en los últimos 0,35 s.
Título + portada (title.py): "Mi equipo ya tiene camiseta (74/100)" (36 car.) + "¡GANA EL ROJO!".
"""
import math
from art import person, player, ball_svg
from core import ease, wt

TAG = "EL ESTADIO · EP. 4"
SUBS, PREV, GOAL = 74, 71, 100  # suscriptores ahora, en el ep. 3 y siguiente meta (porterías y banquillos)

LINES = [
    "Mi equipo ya tiene camiseta.",
    "Ya somos setenta y cuatro, y hay veintidós aficionados en la grada.",
    "Votación cerrada: ¡gana el rojo! El Santiago jugará de rojo.",
    "Nueva votación: el escudo. ¿León, águila, estrella o balón con corona?",
    "Comenta y sales en la grada del episodio cinco, porque...",
]

OLD = ["@VanessaGòmez-b1f", "@TheAnnggelitto", "@ElJoelinton777", "@gabrielaherrera666", "@agustinlopez3402",
       "@sellamapereira", "@Joantube_hispanohablante12", "@Mateofisic", "@justoanamaria4099", "@Tiziano-h3t",
       "@HugoGarciaJiménez-q5p", "@Anouar-s6e5u", "@Lospinguinoslocos", "@NeizanFuentes-y7z", "@JocelineVargas-m8d",
       "@yosoydario5974", "@Mateofandecristiano", "@Genacapo", "@neymarjunior-v9g8s"]
NEW = ["@Maloka-e3y", "@EliasEnriqueCassagneRondon", "@vanessafernandezgonzalez2805"]
FANS = OLD + NEW  # 22
VOTES = [("ROJO", 2, "#d62828"), ("NEGRO", 1, "#111111"), ("AZUL", 0, "#1d4ed8"), ("VERDE", 0, "#16a34a")]
CRESTS = [("A", "LEÓN"), ("B", "ÁGUILA"), ("C", "ESTRELLA"), ("D", "BALÓN+CORONA")]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
GROUND = 1180
RED = "#d62828"

OB1 = dict(skin="tan", hair="short", haircol="#3a2a1a", shirt="#ff7a00", pants="#2b3a55", cap="#ffd60a")
OB2 = dict(skin="dark", hair="buzz", haircol="#111111", shirt="#ff7a00", pants="#2b3a55", cap="#ffd60a")
FAN19 = dict(skin="light", hair="short", haircol="#2b1d14", shirt="#ffd60a", shorts="#1d4ed8", num="19", numcol="#1d4ed8")
FAN20 = dict(skin="tan", hair="curly", haircol="#111111", shirt="#111111", shorts="#111111", num="20", numcol="#ffffff")
# Equipo del Estadio Santiago: camiseta roja (votada) con "SANTIAGO" en el pecho, sin escudo (se vota ahora).
TEAM = [dict(skin="light", hair="short", haircol="#2b1d14", num="7"),
        dict(skin="dark", hair="buzz", haircol="#111111", num="10"),
        dict(skin="tan", hair="curly", haircol="#3a2a1a", num="9")]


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


def entrance_sign(y=640, scale=1.0):
    """Entrada del estadio con el cartel provisional ESTADIO SANTIAGO (marcador definitivo a los 1.000)."""
    return (f'<g transform="translate(540,{y}) scale({scale:.2f})">'
            f'<rect x="-430" y="-60" width="40" height="560" fill="#8d99ae" stroke="#333" stroke-width="5"/>'
            f'<rect x="390" y="-60" width="40" height="560" fill="#8d99ae" stroke="#333" stroke-width="5"/>'
            f'<rect x="-480" y="-250" width="960" height="330" rx="20" fill="#f1e3c6" stroke="#6b4226" stroke-width="12"/>'
            f'<rect x="-480" y="-250" width="960" height="330" rx="20" fill="none" stroke="#c9a46b" stroke-width="4" '
            f'stroke-dasharray="14 10" transform="translate(0,0)"/>'
            f'<text x="0" y="-175" {FONT} font-size="52" fill="#6b4226">MI ESTADIO YA SE LLAMA</text>'
            f'<text x="0" y="-70" {FONT} font-size="100" fill="#d62828" stroke="#111" stroke-width="4" '
            f'paint-order="stroke">ESTADIO</text>'
            f'<text x="0" y="50" {FONT} font-size="100" fill="#d62828" stroke="#111" stroke-width="4" '
            f'paint-order="stroke">SANTIAGO</text>'
            f'<g transform="translate(360,-262) rotate(10)"><rect x="-120" y="-26" width="240" height="52" fill="#ffd60a" '
            f'stroke="#111" stroke-width="4"/><text x="0" y="12" {FONT} font-size="30" fill="#111">PROVISIONAL</text></g>'
            f'<text x="0" y="140" {FONT} font-size="44" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">'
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




# ------------------------------------------------------------------ equipo de rojo con "SANTIAGO"
def santi(x, y, s, t, a=None, i=0, face="joy", hands=None, flip=False):
    kw = TEAM[i % len(TEAM)]
    o = player(x, y, s, face=face, mouth=a, shirt=RED, shirt2="#ffffff", shorts="#ffffff", numcol="#ffffff",
               hands=hands, flip=flip, **kw)
    o += (f'<g transform="translate({x},{y}) scale({s:.2f})"><text x="0" y="96" {FONT} font-size="32" fill="#ffffff" '
          f'stroke="#111" stroke-width="3" paint-order="stroke">SANTIAGO</text></g>')
    return o


def team(t, a=None, y=1700, s=0.38):
    o = ""
    for i, x in enumerate((220, 540, 860)):
        hy = -150 + 30 * math.sin(t * 6 + i)
        o += santi(x, y + 4 * math.sin(t * 5 + i), s, t, a if i == 1 else None, i, hands=((-170, hy), (170, hy)))
    return o


# ------------------------------------------------------------------ grada con los 22 @
# Parejas; las 3 arrobas más largas van solas en su fila. Los 3 nuevos: borde amarillo y "★".
ROW0, DY = 590, 74


def seat_pos():
    rows, pend = [], []
    for n, tag in enumerate(FANS):
        if len(tag) >= 24:
            rows.append([n])
        else:
            pend.append(n)
            if len(pend) == 2:
                rows.append(pend)
                pend = []
    if pend:
        rows.append(pend)
    pos = {}
    for r, row in enumerate(rows):
        y = ROW0 + r * DY
        if len(row) == 1:
            pos[row[0]] = (540, y, 760)
        else:
            pos[row[0]], pos[row[1]] = (277, y, 520), (803, y, 520)
    return pos, len(rows)


SEATS, NROWS = seat_pos()
LEGEND = (f'<text x="540" y="{ROW0 - 62}" {FONT} font-size="34" fill="#ffd60a" stroke="#111" stroke-width="7" '
          f'paint-order="stroke">★ = NUEVO EN LA GRADA</text>')


def grada(t, pop=None):
    o = f'<rect x="10" y="{ROW0 - 45}" width="1060" height="{NROWS * DY + 20}" rx="20" fill="#5c677d"/>'
    for r in range(NROWS):
        o += f'<rect x="10" y="{ROW0 + r * DY + 24}" width="1060" height="12" fill="{RED}"/>'
    o += LEGEND
    for n, tag in enumerate(FANS):
        x, y, w = SEATS[n]
        new = n >= len(OLD)
        k = 1 if pop is None else ease((t - pop - n * 0.05) / 0.3)
        if k <= 0:
            continue
        star = "★ " if new else ""
        bob = 3 * math.sin(t * 5 + n)
        o += (f'<g transform="translate({x},{y + bob:.0f}) scale({k:.2f})"><rect x="{-w / 2}" y="-32" width="{w}" '
              f'height="56" rx="12" fill="#ffffff" stroke="{"#ffd60a" if new else "#111"}" stroke-width="6"/>'
              f'<text x="0" y="8" {FONT} font-size="30" fill="#111">{star}{tag}</text></g>')
    return o


def fan_num(x, y, t, kit, tag, a=None, s=0.26, new=False):
    """Aficionados con su número pedido: @neymarjunior-v9g8s (19) y @Maloka-e3y (20, camiseta negra)."""
    o = player(x, y, s, face="joy", mouth=a, hands=((-150, -200), (150, -200 + 30 * math.sin(t * 6))), **kit)
    o += (f'<g transform="translate({x},1650)"><rect x="-235" y="-38" width="470" height="58" rx="14" '
          f'fill="#ffd60a" stroke="#111" stroke-width="5"/><text x="0" y="5" {FONT} font-size="30" fill="#111">'
          f'{"★ " if new else ""}{tag}</text></g>')
    return o


# ------------------------------------------------------------------ escudos (votación)
def crest(x, y, kind, s=1.0):
    o = (f'<g transform="translate({x},{y}) scale({s:.2f})"><path d="M-95 -110 H95 V10 Q95 90 0 130 Q-95 90 -95 10 Z" '
         f'fill="{RED}" stroke="#ffffff" stroke-width="9"/>')
    if kind == "LEÓN":
        o += ''.join(f'<circle cx="{38 * math.cos(i * math.pi / 5):.0f}" cy="{5 + 38 * math.sin(i * math.pi / 5):.0f}" '
                     f'r="24" fill="#e09a2b"/>' for i in range(10))
        o += ('<circle cx="0" cy="5" r="38" fill="#f4c26b"/><circle cx="-13" cy="-3" r="5" fill="#111"/>'
              '<circle cx="13" cy="-3" r="5" fill="#111"/><path d="M-8 14 h16 l-8 9 Z" fill="#111"/>')
    elif kind == "ÁGUILA":
        o += ('<path d="M0 -30 Q-40 -60 -80 -40 Q-50 -20 -40 0 Q-20 10 0 40 Q20 10 40 0 Q50 -20 80 -40 Q40 -60 0 -30 Z" '
              'fill="#ffd60a" stroke="#111" stroke-width="4"/><circle cx="0" cy="-40" r="16" fill="#ffffff" '
              'stroke="#111" stroke-width="4"/><path d="M10 -42 l14 6 l-14 4 Z" fill="#ff9f1c"/>')
    elif kind == "ESTRELLA":
        pts = " ".join(f'{(60 if i % 2 == 0 else 25) * math.sin(i * math.pi / 5):.0f},'
                       f'{5 - (60 if i % 2 == 0 else 25) * math.cos(i * math.pi / 5):.0f}' for i in range(10))
        o += f'<polygon points="{pts}" fill="#ffd60a" stroke="#111" stroke-width="4"/>'
    else:
        o += ball_svg(0, 25, 44)
        o += ('<path d="M-46 -30 L-46 -75 L-23 -52 L0 -85 L23 -52 L46 -75 L46 -30 Z" fill="#ffd60a" stroke="#111" '
              'stroke-width="4"/>')
    return o + '</g>'


# ------------------------------------------------------------------ escenas
def s0(t, a, W, D):  # gancho: el equipo de rojo con "SANTIAGO" + "¡GANA EL ROJO!" desde el fotograma 0
    return team(t, m(a))


def s1(t, a, W, D):  # 71 -> 74 y los 22 en la grada (+ el 19 y el 20)
    k = ease(t / 1.2)
    val = PREV + (SUBS - PREV) * k
    o = grass(t, 1)
    o += (f'<rect x="90" y="400" width="900" height="80" rx="40" fill="#0d0f16" stroke="#ffffff" stroke-width="7"/>'
          f'<rect x="97" y="407" width="{886 * val / GOAL:.0f}" height="66" rx="33" fill="#3ddc97"/>'
          f'<text x="540" y="460" {FONT} font-size="48" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
          f'{round(val)} / {GOAL}</text>')
    o += grada(t, pop=0.2)
    o += (f'<text x="540" y="1572" {FONT} font-size="52" fill="#ffd60a" stroke="#111" stroke-width="10" '
          f'paint-order="stroke">22 EN LA GRADA</text>')
    o += fan_num(270, 1760, t, FAN19, "@neymarjunior-v9g8s", m(a))
    o += fan_num(810, 1760, t, FAN20, "@Maloka-e3y", new=True)
    return o


def s2(t, a, W, D):  # votación cerrada: ¡gana el rojo!
    o = grass(t, 1)
    o += card(540, 560, 900, 140, [("COLOR DE LA CAMISETA", 22, 58, "#ffd60a")], 1)
    k = ease(t / 1.0)
    for i, (n, v, c) in enumerate(VOTES):
        y = 720 + i * 110
        o += (f'<text x="330" y="{y + 18}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="8" '
              f'paint-order="stroke" text-anchor="end" style="text-anchor:end">{n}</text>'
              f'<rect x="350" y="{y - 30}" width="{max(8, 240 * v * k):.0f}" height="64" rx="14" fill="{c}" stroke="#fff" '
              f'stroke-width="4"/><text x="{380 + 240 * v * k:.0f}" y="{y + 18}" font-family="DejaVu Sans" '
              f'font-weight="bold" font-size="54" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">{v}</text>')
    o += (f'<text x="540" y="1190" {FONT} font-size="30" fill="#ffffff" stroke="#111" stroke-width="6" '
          f'paint-order="stroke">UN VOTO POR PERSONA</text>')
    tg = wa(W, ["gana"], D * 0.3)
    if t >= tg:
        kg = ease((t - tg) / 0.3)
        o += (f'<g transform="translate(540,1300) rotate(-6) scale({0.4 + 0.6 * kg:.2f})"><rect x="-420" y="-70" '
              f'width="840" height="140" rx="18" fill="#ffffff" stroke="{RED}" stroke-width="12"/><text x="0" y="32" {FONT} '
              f'font-size="88" fill="{RED}">¡GANA EL ROJO!</text></g>')
        o += santi(540, 1690, 0.3, t, m(a), 1, hands=((-170, -150), (170, -150)))
    else:
        o += person(540, 1730, 0.3, face="smile", mouth=m(a), **OB1)
    return o


def s3(t, a, W, D):  # nueva votación: el escudo
    o = grass(t, 1)
    o += card(540, 560, 960, 200, [("NUEVA VOTACIÓN", -20, 60, "#ffd60a"), ("EL ESCUDO DEL ESTADIO", 60, 54, "#ffffff")])
    keys = [["león"], ["águila"], ["estrella"], ["balón", "corona"]]
    for i, (letter, label) in enumerate(CRESTS):
        x = 150 + i * 260
        ti = min(wa(W, keys[i], D * (0.45 + 0.1 * i)), D * 0.4 + 0.15 * i)
        kk = ease((t - ti) / 0.3) if t >= ti else 0
        if kk > 0:
            o += crest(x, 880 + 8 * math.sin(t * 4 + i), label, 0.5 + 0.45 * kk)
            o += (f'<text x="{x}" y="1060" {FONT} font-size="64" fill="#ffd60a" stroke="#111" stroke-width="8" '
                  f'paint-order="stroke">{letter}</text>')
            for j, part in enumerate(label.split("+")):
                txt = part if j == 0 else "CON CORONA"
                o += (f'<text x="{x}" y="{1110 + j * 40}" {FONT} font-size="32" fill="#ffffff" stroke="#111" '
                      f'stroke-width="6" paint-order="stroke">{txt}</text>')
    o += (f'<text x="540" y="1250" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="9" '
          f'paint-order="stroke">VOTA EN COMENTARIOS: A, B, C o D</text>')
    o += workers(t, a, talk=1, wave=False)
    return o


def s4(t, a, W, D):  # cierre + bucle: imagen del gancho con la barra 74/100
    o = team(t, m(a))
    if t < D - 0.35:
        k = ease(t / 0.3)
        o += (f'<g transform="translate(0,260)"><g transform="translate(540,1000) scale({0.4 + 0.6 * k:.2f}) translate(-540,-1000)">'
              f'<rect x="60" y="880" width="960" height="260" rx="28" fill="#0d0f16" opacity=".94"/>'
              f'<text x="540" y="950" {FONT} font-size="42" fill="#ffd60a">¡COMENTA Y SALES EN EL EP. 5!</text>'
              + bar(120, 975, 840, SUBS, GOAL, 1) +
              f'<text x="540" y="1115" {FONT} font-size="38" fill="#ffffff">FALTAN {GOAL - SUBS} PARA LAS PORTERÍAS</text></g></g>')
    return o


HOOK_TXT = (f'<text x="540" y="560" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="10" '
            f'paint-order="stroke">MI EQUIPO YA TIENE CAMISETA</text>'
            f'<text x="540" y="760" {FONT} font-size="170" fill="{RED}" stroke="#ffffff" stroke-width="14" '
            f'paint-order="stroke">¡GANA</text><text x="540" y="940" {FONT} font-size="170" fill="{RED}" '
            f'stroke="#ffffff" stroke-width="14" paint-order="stroke">EL ROJO!</text>')
HOOK_BG = bg_solar(grass=True, seed=0) + HOOK_TXT

SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_solar(grass=True, seed=1, sky=("#3a6fb0", "#9fd0f0")), fn=s1, h="De 71 a 74"),
    dict(bg=bg_solar(grass=True, seed=2, sky=("#6a4c93", "#c9b6e4")), fn=s2, h="Votación cerrada"),
    dict(bg=bg_solar(grass=True, seed=3, sky=("#f6a54a", "#ffe2b8")), fn=s3, h="Nueva votación"),
    dict(bg=HOOK_BG, fn=s4),
]

META = dict(
    title="Mi equipo ya tiene camiseta (74/100)",
    thumb="¡GANA EL ROJO!",
    description="EL ESTADIO DE LA AFICIÓN, episodio 4: ¡el equipo del ESTADIO SANTIAGO ya tiene camiseta! Jugará de "
                "ROJO. Ya somos 74: faltan 26 para los 100 (porterías y banquillos).\n\n"
                "EN LA GRADA (22): @VanessaGòmez-b1f · @TheAnnggelitto · @ElJoelinton777 · @gabrielaherrera666 · "
                "@agustinlopez3402 · @sellamapereira · @Joantube_hispanohablante12 · @Mateofisic · @justoanamaria4099 · "
                "@Tiziano-h3t · @HugoGarciaJiménez-q5p · @Anouar-s6e5u · @Lospinguinoslocos · @NeizanFuentes-y7z · "
                "@JocelineVargas-m8d · @yosoydario5974 · @Mateofandecristiano · @Genacapo · @neymarjunior-v9g8s "
                "(con la 19) · NUEVOS: @Maloka-e3y (con la camiseta negra del 20, como pediste) · "
                "@EliasEnriqueCassagneRondon · @vanessafernandezgonzalez2805\n\n"
                "RESULTADO DE LA VOTACIÓN DE LA CAMISETA (un voto por persona): B rojo 2 · D negro 1 · A azul 0 · "
                "C verde 0. ¡GANA EL ROJO! (Los votos con varias opciones a la vez no cuentan.)\n\n"
                "NUEVA VOTACIÓN: el escudo del estadio. A león · B águila · C estrella · D balón con corona. "
                "Vota en comentarios con UNA letra.\n\nREGLAS:\n"
                "1) Cada suscriptor hace crecer el estadio. Metas: 50 césped ✓ · 100 porterías y banquillos · 250 "
                "primera grada · 500 focos · 1.000 marcador con el nombre (ESTADIO SANTIAGO) · 2.500 segunda grada · "
                "5.000 techo · 10.000 estadio lleno y partido inaugural.\n"
                "2) Si comentas, sales en la grada del próximo episodio con tu @ (solo el @, nada de nombres reales).\n"
                "3) Un voto por persona; solo cuentan las opciones de la lista.\n\n"
                "#shorts #futbol #estadio #elestadiodelaaficion #curiosidadesfutbol",
    tags=["El Estadio de la Afición", "construir un estadio", "estadio suscriptores", "camiseta del equipo",
          "Estadio Santiago", "fútbol en 30 segundos", "curiosidades fútbol", "comenta y sales", "shorts fútbol"],
    pinned="¡Gana el rojo! Ahora vota el escudo: A león, B águila, C estrella, D balón con corona. Comenta y sales en "
           "la grada del ep. 5",
    related="Mi estadio ya tiene nombre (71/100)",
    made_for_kids=False,
)

facts = [
    ("El canal tiene 74 suscriptores (eran 71 en el episodio 3); siguiente meta 100 (faltan 26)",
     "dato del dueño (30/12/2026); channels/deportes/ESTADIO.md",
     "verificado"),
    ("Grada: 19 de antes + 3 nuevos (22 @); votos camiseta: rojo 2, negro 1, azul 0, verde 0 -> gana el rojo; "
     "voto múltiple de @vanessafernandezgonzalez2805 no cuenta",
     "comentarios pasados por el dueño (29-30/12/2026); channels/deportes/ESTADIO.md",
     "verificado"),
]
