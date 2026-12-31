"""LOCURAS DEL FÚTBOL #52 — 11 puntos: el peor equipo de la historia de la Premier (Derby County 2007-08).

Derby County 2007-08: 11 puntos en 38 partidos (1 victoria, 8 empates, 29 derrotas), el mínimo de la historia de la
Premier League. El 29-3-2008 (2-2 con el Fulham y victoria del Birmingham) quedó descendido: el primer equipo de la
Premier en bajar en marzo. Sigue siendo el récord tras la temporada 2025-26 (Wolves acabó con 20).
Evitado en voz: "el descenso más temprano" (Southampton 2025 bajó con más jornadas por jugar, aunque en abril), el
rival de la única victoria (Newcastle, 1-0, sep. 2007: solo en descripción si se verifica).

CRECIMIENTO.md §11/§15/§16: "11 PUNTOS" enorme desde el fotograma 0, 5 frases, ~55 palabras, 18-23 s, primera
frase = título en voz. Protagonista grande (~45 % del ancho), dibujos propios con art.toon. Tema nuevo (ni San
Marino, ni Curazao, ni Samoa Americana).
Ganchos (hookscore.py, calibrado en inglés: se decide a mano):
  1. "Once puntos: el peor equipo de la historia de la Premier."   <- ELEGIDO: cifra en la 1.ª palabra; bucle "...hizo..."
  2. "Ganaron un partido en toda la temporada."                     (cifra menos clara)
  3. "¿Cuál es el peor equipo de la Premier?"                        (pregunta, cifra escondida)
Título + portada (title.py): "11 puntos: el peor equipo de la Premier" (39 car.) + "¡UNA SOLA VICTORIA!".
Cierre del canal (ESTADIO.md): barra 77/100, "FALTAN 23" con "¡Comenta y sales en la grada!".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_trophyroom, trophy, toon
from core import ease, wt

SUBS, GOAL = 77, 100
TAG = "LOCURAS DEL FÚTBOL #52"

LINES = [
    "Once puntos: el peor equipo de la historia de la Premier.",
    "El Derby County de 2007 ganó un solo partido... de treinta y ocho.",
    "El veintinueve de marzo ya estaba descendido: el primero de la Premier en bajar en marzo.",
    "Dieciocho años después, nadie ha hecho menos puntos.",
    "¿Cuál es el peor equipo que has visto? Comenta y sales en la grada... porque hizo...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
DER = dict(skin="light", hair="short", haircol="#7a4a1e", shirt="#f5f5f5", shorts="#111111", num="4", numcol="#111111")
RIV = dict(skin="brown", hair="buzz", haircol="#111111", shirt="#d62828", shorts="#ffffff", num="9", numcol="#ffffff")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


def board(x, y, txt, s=1.0, col="#ffd60a", w=700, fs=124):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-{w // 2}" y="-100" width="{w}" height="180" rx="26" '
            f'fill="#0d0f16" stroke="{col}" stroke-width="10"/><text x="0" y="45" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def stadium_bar(t, t0, y=800):
    """Cierre del canal: barra del estadio 77/100 + 'faltan 23' + '¡Comenta y sales en la grada!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="470" rx="34" fill="#0d0f16" stroke="#3ddc97" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">ESTADIO SANTIAGO</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL}</text>'
            f'<text x="540" y="{y + 110}" {FONT} font-size="40" fill="#ffffff">FALTAN {GOAL - SUBS} PARA LAS PORTERÍAS</text>'
            f'<text x="540" y="{y + 200}" {FONT} font-size="64" fill="#ffd60a">¡COMENTA Y SALES</text>'
            f'<text x="540" y="{y + 282}" {FONT} font-size="64" fill="#ffd60a">EN LA GRADA!</text></g>')


def big_ball(x, y, r, t):
    sh = f'<ellipse cx="{x}" cy="{y + r + 30}" rx="{r * 0.9:.0f}" ry="{r * 0.18:.0f}" fill="#000" opacity=".35"/>'
    return sh + toon(ball_svg(x, y, r, rot=t * 90))




def rain(t, n=60):
    """Lluvia continua (movimiento en cada fotograma)."""
    o = []
    for i in range(n):
        x = (i * 137) % 1080
        y = ((i * 311) + t * 1400) % 2000 - 80
        o.append(f'<line x1="{x}" y1="{y:.0f}" x2="{x - 10}" y2="{y + 46:.0f}" stroke="#bcd4ff" stroke-width="4" opacity=".55"/>')
    return ''.join(o)


def sheet(x, y, s, mon, day, t):
    """Hoja de calendario con anillas, degradado y brillo (art.toon)."""
    sw = 3 * math.sin(t * 3)
    g = (f'<defs><linearGradient id="cal52" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/>'
         f'<stop offset="1" stop-color="#d9dde8"/></linearGradient><linearGradient id="calr52" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="#5b6b8c"/><stop offset="1" stop-color="#2b3550"/></linearGradient></defs>'
         f'<rect x="-190" y="-200" width="380" height="420" rx="30" fill="url(#cal52)"/>'
         f'<rect x="-190" y="-200" width="380" height="120" rx="30" fill="url(#calr52)"/>'
         f'<rect x="-190" y="-110" width="380" height="30" fill="#2b3550"/>'
         f'<text x="0" y="-115" {FONT} font-size="64" fill="#ffffff">{mon}</text>'
         f'<text x="0" y="140" {FONT} font-size="210" fill="#1a1420">{day}</text>'
         f'<rect x="-120" y="-230" width="26" height="70" rx="13" fill="#9aa3c0"/><rect x="94" y="-230" width="26" '
         f'height="70" rx="13" fill="#9aa3c0"/><path d="M-170 190 h340" stroke="#c3c8d6" stroke-width="6"/>'
         f'<ellipse cx="-110" cy="-150" rx="50" ry="14" fill="#fff" opacity=".35"/>')
    return f'<g transform="translate({x},{y}) rotate({sw:.1f}) scale({s})">{toon(g)}</g>'


def table(x, y, s, t, hl):
    """Clasificación final: el último, en rojo y parpadeando."""
    rows = [("17", "...", "36"), ("18", "...", "36"), ("19", "...", "35"), ("20", "DERBY", "11")]
    g = (f'<defs><linearGradient id="tb52" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22283a"/>'
         f'<stop offset="1" stop-color="#10131d"/></linearGradient></defs>'
         f'<rect x="-300" y="-230" width="600" height="460" rx="28" fill="url(#tb52)"/>'
         f'<text x="0" y="-160" {FONT} font-size="46" fill="#9aa3c0">CLASIFICACIÓN 07-08</text>')
    for i, (p, n, pt) in enumerate(rows):
        yy = -90 + i * 90
        last = i == 3
        fill = "#d62828" if last and hl and int(t * 4) % 2 == 0 else ("#7a1d1d" if last else "#2c3350")
        g += (f'<rect x="-270" y="{yy - 38}" width="540" height="76" rx="14" fill="{fill}"/>'
              f'<text x="-220" y="{yy + 18}" {FONT} font-size="44" fill="#fff">{p}</text>'
              f'<text x="-20" y="{yy + 18}" {FONT} font-size="44" fill="#fff">{n}</text>'
              f'<text x="200" y="{yy + 18}" {FONT} font-size="44" fill="#ffd60a">{pt}</text>')
    g += '<ellipse cx="-160" cy="-205" rx="90" ry="12" fill="#fff" opacity=".15"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{toon(g)}</g>'


def down_sign(x, y, s, t):
    """Cartel 'DESCENDIDO' con flecha hacia abajo que se balancea."""
    sw = 4 * math.sin(t * 4)
    g = (f'<defs><linearGradient id="ds52" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff4d5e"/>'
         f'<stop offset="1" stop-color="#9b1020"/></linearGradient></defs>'
         f'<line x1="0" y1="-260" x2="0" y2="-150" stroke="#555" stroke-width="10"/><circle cx="0" cy="-262" r="12" fill="#999"/>'
         f'<rect x="-260" y="-150" width="520" height="150" rx="22" fill="url(#ds52)"/>'
         f'<text x="0" y="-50" {FONT} font-size="74" fill="#fff">DESCENDIDO</text>'
         f'<circle cx="-235" cy="-125" r="8" fill="#ffd1d6"/><circle cx="235" cy="-125" r="8" fill="#ffd1d6"/>'
         f'<path d="M-40 30 h80 v70 h50 l-90 90 l-90 -90 h50z" fill="url(#ds52)"/>')
    return f'<g transform="translate({x},{y}) rotate({sw:.1f}) scale({s})">{toon(g)}</g>'


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="560" {FONT} font-size="320" fill="#ff4d5e" stroke="#111" stroke-width="16" '
            f'paint-order="stroke">11</text><text x="540" y="700" {FONT} font-size="130" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">PUNTOS</text>')
HOOK_BG = bg_stadium(night=True, seed=52) + HOOK_TXT


def hook_image(t, a):
    o = rain(t, 40)
    o += player(540, 1335 + 5 * math.sin(t * 3), 1.15, face="sad", mouth=m(a), pose="sad", **DER)
    return o


def s0(t, a, W, D):  # gancho: "11 PUNTOS" desde el fotograma 0
    o = hook_image(t, a)
    tm = wa(W, ["peor"], D * 0.4)
    if t >= tm:
        o += board(540, 880, "¡EL PEOR!", 0.3 + 0.6 * ease((t - tm) / 0.3), col="#ff4d5e", w=760, fs=130)
    return o


def s1(t, a, W, D):  # 1 victoria de 38
    o = table(540, 760, 0.95, t, t >= wa(W, ["solo", "partido"], D * 0.4))
    o += player(300, 1400 + 5 * math.sin(t * 4), 1.05, face="sad", mouth=m(a), pose="sad", **DER)
    tv = wa(W, ["treinta", "ocho."], D * 0.7)
    if t >= tv:
        k = ease((t - tv) / 0.3)
        o += (f'<g transform="translate(790,1300) scale({0.3 + 0.7 * k:.2f})">'
              + toon(f'<circle cx="0" cy="0" r="190" fill="#ffd60a"/><circle cx="0" cy="0" r="160" fill="#ffe55c"/>'
                     f'<text x="0" y="-10" {FONT} font-size="150" fill="#111">1</text>'
                     f'<text x="0" y="70" {FONT} font-size="52" fill="#111">DE 38</text>'
                     f'<ellipse cx="-70" cy="-110" rx="50" ry="16" fill="#fff" opacity=".5"/>') + '</g>')
    return o


def s2(t, a, W, D):  # 29 de marzo: descendido
    o = rain(t, 70)
    o += sheet(800, 760, 0.7, "MARZO", "29", t)
    o += player(330, 1400, 1.05, face="sad", mouth=m(a), pose="sad", **DER)
    td = wa(W, ["descendido:", "descendido"], D * 0.45)
    if t >= td:
        o += down_sign(330, 820, 0.8 * ease((t - td) / 0.3) + 0.01, t)
    tp = wa(W, ["primero"], D * 0.6)
    if t >= tp:
        o += board(700, 1100, "¡EL 1.º EN MARZO!", 0.3 + 0.25 * ease((t - tp) / 0.3), col="#ffd60a", w=1000, fs=96)
    return o


def s3(t, a, W, D):  # 18 años después, el récord sigue
    o = toon(trophy(800, 1000 + 8 * math.sin(t * 3), 0.95, label="PEOR"))
    tn = wa(W, ["nadie"], D * 0.4)
    if t >= tn:
        o += board(540, 620, "SIGUE: 11 PUNTOS", 0.3 + 0.5 * ease((t - tn) / 0.3), col="#ff4d5e", w=1100, fs=96)
    o += player(330, 1420 + 5 * math.sin(t * 4), 1.05, face="sad", mouth=m(a), pose="sad", **DER)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.45)
    if t < tc:
        o = big_ball(540, 870 + 20 * math.sin(t * 4), 110, t)
        o += player(540, 1370, 1.1, face="smile", mouth=m(a), hands=((-150, 240), (170, -200)), **RIV)
        o += (f'<text x="540" y="430" {FONT} font-size="76" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿EL PEOR EQUIPO</text><text x="540" y="530" {FONT} font-size="76" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">QUE HAS VISTO?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=980)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=2007), fn=s1, h="Derby County", sub="Premier League 2007-08"),
    dict(bg=bg_pitch(), fn=s2, h="29 de marzo de 2008"),
    dict(bg=bg_trophyroom(), fn=s3, h="Récord negativo"),
    dict(bg=bg_stadium(night=True, seed=78), fn=s4),
]

META = dict(
    title="11 puntos: el peor equipo de la Premier",
    thumb="¡UNA SOLA VICTORIA!",
    description="El Derby County de la temporada 2007-08 hizo 11 puntos en 38 partidos de la Premier League: una sola "
                "victoria, 8 empates y 29 derrotas. El 29 de marzo de 2008 ya estaba descendido, el primer equipo de "
                "la Premier en bajar en marzo. Es el peor registro de la historia de la competición. "
                "Locuras del fútbol #52.\n"
                "Y comenta: sales en la grada del Estadio Santiago.\n"
                "#shorts #futbol #premierleague #derbycounty #curiosidadesfutbol",
    tags=["Derby County", "11 puntos", "peor equipo Premier", "Derby 2007-08", "peor equipo de la historia",
          "récord negativo fútbol", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Cuál es el peor equipo que has visto? Vota el escudo en el episodio 4: A león, B águila, C estrella, "
           "D balón con corona",
    related="Mi equipo ya tiene camiseta (74/100)",
    made_for_kids=False,
)

facts = [
    ("Derby County 2007-08: 11 puntos en 38 partidos (1 victoria, 8 empates, 29 derrotas), mínimo de la historia de "
     "la Premier League; sigue siendo el récord tras 2025-26 (Wolves, 20 puntos)",
     "FourFourTwo ('Derby County's shocking 2007/08 revisited'); The National ('When Derby County became the worst "
     "team in Premier League history'); The Analyst ('Worst Premier League teams'); SI / Sky Sports 2026 (vía buscador, 31/12)",
     "verificado"),
    ("El 29-3-2008 (Derby 2-2 Fulham, Birmingham 3-1 Man City) el Derby quedó descendido: primer equipo de la Premier "
     "en descender en marzo",
     "FourFourTwo ('On this day in 2008: Derby's record-breaking relegation'); Sports Mole ('Derby County suffer "
     "earliest ever Premier League relegation'); Wikipedia 2007-08 Derby County season (vía buscador, 31/12)",
     "verificado"),
]
