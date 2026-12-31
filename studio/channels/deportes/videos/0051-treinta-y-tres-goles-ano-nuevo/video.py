"""LOCURAS DEL FÚTBOL #51 — 33 goles en un solo día de Año Nuevo (Premier League, 1-1-2015).

El 1-1-2015 se jugaron los 10 partidos de la jornada de la Premier League y se marcaron 33 goles, récord para un
1 de enero en la Premier (el anterior: 29, en 1996 y 2005). El partido más loco: Tottenham 5-3 Chelsea (White Hart
Lane), con el Chelsea líder; Harry Kane marcó dos.
Evitado en voz: que el récord siga vigente hoy (no hay fuente posterior que lo confirme): se dice "batió el récord".

CRECIMIENTO.md §11/§15/§16: "33 GOLES" enorme desde el fotograma 0, 5 frases, ~55 palabras, 18-23 s, primera
frase = título en voz. Protagonista grande (balón/jugador ~50 % del ancho), dibujos propios con art.toon.
Ganchos (hookscore.py, calibrado en inglés: se decide a mano):
  1. "Treinta y tres goles... en un solo día de Año Nuevo."   <- ELEGIDO: cifra en la 1.ª palabra; bucle "...fueron..."
  2. "El día de Año Nuevo la Premier se volvió loca."         (sin cifra)
  3. "¿Cuántos goles caben en un 1 de enero?"                (pregunta, cifra escondida)
Título + portada (title.py): "33 goles en un solo día de Año Nuevo" (36 car.) + "¡LLUVIA DE GOLES!".
Cierre del canal (ESTADIO.md): barra 77/100, "FALTAN 23" con "¡Comenta y sales en la grada!".
"""
import math
from art import player, ball_svg, bg_stadium, bg_scoreboard, bg_trophyroom, trophy, confetti, toon
from core import ease, wt

SUBS, GOAL = 77, 100
TAG = "LOCURAS DEL FÚTBOL #51"

LINES = [
    "Treinta y tres goles... en un solo día de Año Nuevo.",
    "Fue el uno de enero de 2015: diez partidos de la Premier League.",
    "El más loco: el Tottenham le metió cinco al líder, el Chelsea. Cinco a tres.",
    "Aquel día se batió el récord de goles de un Año Nuevo en la Premier.",
    "¿Cuántos goles meterías tú en Año Nuevo? Comenta y sales en la grada... porque fueron...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
WHT = dict(skin="light", hair="short", haircol="#2b1d14", shirt="#f5f5f5", shorts="#0b1f4d", num="10", numcol="#0b1f4d")
BLU = dict(skin="tan", hair="curly", haircol="#111111", shirt="#1d4ed8", shorts="#1d4ed8", num="7", numcol="#ffffff")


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


def firework(cx, cy, t, ph, col, r=150):
    """Fuego artificial: rayos que se abren y se apagan en bucle (movimiento continuo)."""
    p = ((t + ph) % 1.6) / 1.6
    rr, op = r * ease(min(1, p * 1.6)), max(0.0, 1 - p)
    o = ''.join(f'<line x1="{cx + 0.3 * rr * math.cos(i * math.pi / 6):.0f}" y1="{cy + 0.3 * rr * math.sin(i * math.pi / 6):.0f}" '
                f'x2="{cx + rr * math.cos(i * math.pi / 6):.0f}" y2="{cy + rr * math.sin(i * math.pi / 6):.0f}" '
                f'stroke="{col}" stroke-width="9" stroke-linecap="round"/>' for i in range(12))
    return f'<g opacity="{op:.2f}">{o}<circle cx="{cx}" cy="{cy}" r="{14 * op:.0f}" fill="#fff"/></g>'


def fireworks(t, n=4):
    pts = [(200, 300, 0.0, "#ffd60a"), (860, 260, 0.5, "#ef476f"), (520, 180, 1.0, "#3ddc97"), (930, 640, 0.3, "#4cc9f0"),
           (130, 700, 0.8, "#f72585")]
    return ''.join(firework(x, y, t, ph, c) for x, y, ph, c in pts[:n])


def calendar(x, y, s, t):
    """Hoja de calendario '1 ENERO' con anillas, sombra y brillo (art.toon)."""
    sw = 3 * math.sin(t * 3)
    g = (f'<defs><linearGradient id="cal51" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/>'
         f'<stop offset="1" stop-color="#d9dde8"/></linearGradient><linearGradient id="calr51" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="#ff4d5e"/><stop offset="1" stop-color="#b5172a"/></linearGradient></defs>'
         f'<rect x="-190" y="-200" width="380" height="420" rx="30" fill="url(#cal51)"/>'
         f'<rect x="-190" y="-200" width="380" height="120" rx="30" fill="url(#calr51)"/>'
         f'<rect x="-190" y="-110" width="380" height="30" fill="#b5172a"/>'
         f'<text x="0" y="-115" {FONT} font-size="64" fill="#ffffff">ENERO</text>'
         f'<text x="0" y="140" {FONT} font-size="230" fill="#1a1420">1</text>'
         f'<rect x="-120" y="-230" width="26" height="70" rx="13" fill="#9aa3c0"/><rect x="94" y="-230" width="26" '
         f'height="70" rx="13" fill="#9aa3c0"/><path d="M-170 190 h340" stroke="#c3c8d6" stroke-width="6"/>'
         f'<ellipse cx="-110" cy="-150" rx="50" ry="14" fill="#fff" opacity=".35"/>')
    return f'<g transform="translate({x},{y}) rotate({sw:.1f}) scale({s})">{toon(g)}</g>'


def big_ball(x, y, r, t):
    sh = f'<ellipse cx="{x}" cy="{y + r + 30}" rx="{r * 0.9:.0f}" ry="{r * 0.18:.0f}" fill="#000" opacity=".35"/>'
    return sh + toon(ball_svg(x, y, r, rot=t * 90))


def counter(x, y, t, t0, D, n=33):
    v = int(min(n, max(0, (t - t0) / max(0.1, D * 0.5 - t0) * n)))
    return board(x, y, f"{v} GOLES", 0.9, col="#ffd60a", w=760, fs=120)


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="560" {FONT} font-size="320" fill="#ffd60a" stroke="#111" stroke-width="16" '
            f'paint-order="stroke">33</text><text x="540" y="700" {FONT} font-size="130" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">GOLES</text>')
HOOK_BG = bg_stadium(night=True, seed=51) + HOOK_TXT


def hook_image(t, a):
    o = fireworks(t, 3)
    o += player(540, 1335 + 6 * math.sin(t * 5), 1.15, face="joy", mouth=m(a), hands=((-170, -190), (170, -190)),
                pose="celebrate", **WHT)
    return o


def s0(t, a, W, D):  # gancho: "33 GOLES" desde el fotograma 0
    o = hook_image(t, a)
    tm = wa(W, ["Año", "Nuevo"], D * 0.6)
    if t >= tm:
        o += board(540, 880, "¡EN UN SOLO DÍA!", 0.3 + 0.55 * ease((t - tm) / 0.3), col="#3ddc97", w=960, fs=96)
    return o


def s1(t, a, W, D):  # 1 de enero de 2015, 10 partidos
    o = fireworks(t, 2)
    o += calendar(270, 820, 0.75, t)
    o += player(720, 1350 + 5 * math.sin(t * 4), 1.1, face="smile", mouth=m(a), hands=((-170, -120), (170, 200)), **BLU)
    td = wa(W, ["diez", "partidos"], D * 0.55)
    if t >= td:
        o += board(720, 680, "10 PARTIDOS", 0.3 + 0.35 * ease((t - td) / 0.3), col="#ffd60a", w=900, fs=116)
    o += f'<text x="270" y="1060" {FONT} font-size="76" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">2015</text>'
    return o


def s2(t, a, W, D):  # Tottenham 5-3 Chelsea (líder)
    tl = wa(W, ["líder"], D * 0.35)
    tf = wa(W, ["tres"], D * 0.8)
    o = ''
    if t >= tl:
        k = ease((t - tl) / 0.3)
        tag = (f'<rect x="-150" y="-50" width="300" height="100" rx="20" fill="#facc15"/>'
               f'<text x="0" y="24" {FONT} font-size="60" fill="#111">LÍDER</text>')
        o += f'<g transform="translate(770,620) scale({0.3 + 0.7 * k:.2f})">{toon(tag)}</g>'
    o += player(270, 1470 + 6 * math.sin(t * 5), 0.9, face="joy", mouth=m(a), pose="celebrate", **WHT)
    o += player(820, 1470, 0.9, face="shock" if t >= tf else "sad", flip=True, **BLU)
    o += big_ball(540, 1640 - 60 * abs(math.sin(t * 4)), 80, t)
    if t >= tf:
        o += confetti(seed=53)
    return o


def s3(t, a, W, D):  # récord de goles de un Año Nuevo
    o = fireworks(t, 4)
    o += toon(trophy(540, 1020 + 8 * math.sin(t * 3), 1.0, label="RÉCORD"))
    tg = wa(W, ["récord"], D * 0.4)
    if t >= tg:
        o += counter(540, 610, t, tg, D)
        o += (f'<text x="540" y="745" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="6" '
              f'paint-order="stroke">ANTES: 29</text>')
    o += player(540, 1430 + 5 * math.sin(t * 5), 1.0, face="joy", mouth=m(a), hands=((-170, -160), (170, -160)), **WHT)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.45)
    if t < tc:
        o = fireworks(t, 3)
        o += big_ball(540, 870 + 20 * math.sin(t * 4), 110, t)
        o += player(540, 1370, 1.1, face="smile", mouth=m(a), hands=((-150, 240), (170, -200)), **BLU)
        o += (f'<text x="540" y="430" {FONT} font-size="76" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿CUÁNTOS GOLES</text><text x="540" y="530" {FONT} font-size="76" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">EN AÑO NUEVO?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=980)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=True, seed=2015), fn=s1, h="1 de enero de 2015", sub="Premier League"),
    dict(bg=bg_scoreboard("TOTTENHAM", "CHELSEA", "5", "3", "#f5f5f5", "#1d4ed8", note="1-1-2015"), fn=s2),
    dict(bg=bg_trophyroom(), fn=s3, h="Récord de Año Nuevo"),
    dict(bg=bg_stadium(night=True, seed=77), fn=s4),
]

META = dict(
    title="33 goles en un solo día de Año Nuevo",
    thumb="¡LLUVIA DE GOLES!",
    description="El 1 de enero de 2015 se jugaron los diez partidos de la jornada de la Premier League y cayeron "
                "33 goles, récord para un día de Año Nuevo en la Premier (el anterior era 29). El más loco: "
                "Tottenham 5-3 Chelsea, que llegaba como líder. Locuras del fútbol #51.\n"
                "Y comenta: sales en la grada del Estadio Santiago.\n"
                "#shorts #futbol #premierleague #añonuevo #curiosidadesfutbol",
    tags=["33 goles", "Año Nuevo fútbol", "Premier League récord", "Tottenham 5-3 Chelsea", "1 de enero 2015",
          "récord de goles", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Cuántos goles meterías tú en Año Nuevo? Esta noche, la #52. Y vota el escudo del estadio en el episodio 4",
    related="Mi equipo ya tiene camiseta (74/100)",
    made_for_kids=False,
)

facts = [
    ("El 1-1-2015 se marcaron 33 goles en los 10 partidos de la Premier League, récord para un 1 de enero en la "
     "Premier (el anterior: 29, en 1996 y 2005)",
     "Sky Sports ('Martin Tyler's stats and facts... the highest-scoring New Year's Days'); theScore ('3 things from "
     "New Year's Day's Premier League action'); Tribal Football / Opta (vía buscador, 31/12)",
     "verificado"),
    ("Tottenham 5-3 Chelsea (White Hart Lane, 1-1-2015); el Chelsea llegaba líder; dos goles de Harry Kane",
     "UEFA.com ('Spurs stun Chelsea in thriller'); premierleague.com (Matchweek 20/21); Sky Sports (vía buscador, 31/12)",
     "verificado"),
]
