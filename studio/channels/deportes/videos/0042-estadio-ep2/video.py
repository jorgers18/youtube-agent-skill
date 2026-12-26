"""EL ESTADIO DE LA AFICIÓN — Episodio 2: ¡CÉSPED! (55/100).

Serie propia del canal (reglas en channels/deportes/ESTADIO.md). Datos del dueño (26/12/2026): 55 suscriptores
(eran 44 en el ep. 1): cruzada la meta de 50 = césped. Siguiente meta: 100 = porterías y banquillos.
Grada: los 4 del ep. 1 + 9 nuevos = 13 @ (en pantalla, legibles; en voz no se leen).
Votación del nombre (opciones del ep. 1): Santiago 2 · Joel 2 · Hugo 1 · Mayco 0 ("Bernabéu", fuera de lista, no
cuenta) -> empate Santiago-Joel; la votación sigue abierta y se decide en el episodio 3.

CRECIMIENTO.md: cartel "¡CÉSPED!" grande desde el fotograma 0, 5 frases, ~18-22 s, primera frase = título en voz.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Mi estadio ya tiene césped."                       <- ELEGIDO: corto, cumple el título y enseña el hito.
  2. "Habéis conseguido el césped de mi estadio."        (más personal, más largo)
  3. "¿Cuánto tarda en crecer el césped de un estadio?"  (pregunta floja)
Bucle: la última frase acaba en "...porque..." y vuelve al gancho; la escena final es la imagen del gancho (cartel +
césped); la barra 55/100 desaparece en los últimos 0,35 s.
Título + portada (title.py): "Mi estadio ya tiene césped (55/100)" (35 car.) + "¡CÉSPED!".
"""
import math
from art import person
from core import ease, wt

TAG = "EL ESTADIO · EP. 2"
SUBS, PREV, GOAL = 55, 44, 100  # suscriptores ahora, en el ep. 1 y siguiente meta (porterías y banquillos)

LINES = [
    "Mi estadio ya tiene césped.",
    "Del cuarenta y cuatro hemos pasado al cincuenta y cinco, y ya hay trece aficionados en la grada.",
    "Votación del nombre: empate entre Santiago y Joel. ¡Desempatad!",
    "La próxima meta, a los cien: las porterías y los banquillos.",
    "Comenta y sales en la grada del episodio tres, porque...",
]

OLD = ["@VanessaGòmez-b1f", "@TheAnnggelitto", "@ElJoelinton777", "@gabrielaherrera666"]
NEW = ["@agustinlopez3402", "@sellamapereira", "@Joantube_hispanohablante12", "@Mateofisic", "@justoanamaria4099",
       "@Tiziano-h3t", "@HugoGarciaJiménez-q5p", "@Anouar-s6e5u", "@Lospinguinoslocos"]
FANS = OLD + NEW  # 13
VOTES = [("SANTIAGO", 2, "#ff2d95"), ("JOEL", 2, "#ffd60a"), ("HUGO", 1, "#3a86ff"), ("MAYCO", 0, "#3ddc97")]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
GROUND = 1180

OB1 = dict(skin="tan", hair="short", haircol="#3a2a1a", shirt="#ff7a00", pants="#2b3a55", cap="#ffd60a")
OB2 = dict(skin="dark", hair="buzz", haircol="#111111", shirt="#ff7a00", pants="#2b3a55", cap="#ffd60a")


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


def hook_sign():
    return (f'<g transform="translate(540,560)"><rect x="-470" y="-230" width="940" height="430" rx="34" fill="#0d0f16" '
            f'stroke="#3ddc97" stroke-width="12"/><rect x="-470" y="-230" width="940" height="40" fill="#3ddc97"/>'
            f'<path d="M-470 -190 h940" stroke="#111" stroke-width="40" stroke-dasharray="50 50"/>'
            f'<text x="0" y="-80" {FONT} font-size="64" fill="#ffffff">MI ESTADIO YA TIENE</text>'
            f'<text x="0" y="90" {FONT} font-size="170" fill="#3ddc97" stroke="#111" stroke-width="6" '
            f'paint-order="stroke">¡CÉSPED!</text><text x="0" y="170" {FONT} font-size="50" fill="#ffffff">'
            f'{SUBS} SUSCRIPTORES</text></g>')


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


# ------------------------------------------------------------------ grada con los 13 @
# 6 filas de 2 + 1 fila sola (la arroba más larga), en asientos rojos; los 4 del ep. 1 llevan estrella.
def seat_pos():
    pos, i = [], 0
    for r in range(7):
        y = 760 + r * 112
        if r == 3:
            pos.append((540, y, 760))
        else:
            pos += [(277, y, 520), (803, y, 520)]
    return pos[:13]


ORDER = list(range(13))  # la fila sola (asiento 6) es FANS[6] = @Joantube_hispanohablante12, la más larga
SEATS = seat_pos()


def grada(t, pop=None):
    o = (f'<rect x="10" y="690" width="1060" height="{7 * 112 + 30}" rx="20" fill="#5c677d"/>')
    for r in range(7):
        y = 760 + r * 112
        o += f'<rect x="10" y="{y + 30}" width="1060" height="22" fill="#d62828"/>'
    for n, fi in enumerate(ORDER):
        x, y, w = SEATS[n] if n != 6 else SEATS[6]
        tag = FANS[fi]
        k = 1 if pop is None else ease((t - pop - n * 0.08) / 0.3)
        if k <= 0:
            continue
        star = "★ " if fi < 4 else ""
        fs = 34 if len(tag) < 20 else 31
        bob = 4 * math.sin(t * 5 + n)
        o += (f'<g transform="translate({x},{y + bob:.0f}) scale({k:.2f})"><rect x="{-w / 2}" y="-40" width="{w}" '
              f'height="66" rx="12" fill="#ffffff" stroke="{"#ffd60a" if fi < 4 else "#111"}" stroke-width="6"/>'
              f'<text x="0" y="8" {FONT} font-size="{fs}" fill="#111">{star}{tag}</text></g>')
    return o


# ------------------------------------------------------------------ escenas
def s0(t, a, W, D):  # gancho: cartel ¡CÉSPED! desde el fotograma 0; el césped crece
    o = grass(t, grass_k(t))
    o += person(540, 1730, 0.34, face="joy", mouth=m(a), hands=((-150, 240), (190, -40 + 30 * math.sin(t * 6))), **OB1)
    return o


def s1(t, a, W, D):  # 44 -> 55 y los 13 en la grada
    k = ease(t / 1.4)
    val = PREV + (SUBS - PREV) * k
    x50 = 98 + 884 * 50 / GOAL
    o = grass(t, 1)
    o += (f'<rect x="90" y="540" width="900" height="90" rx="45" fill="#0d0f16" stroke="#ffffff" stroke-width="8"/>'
          f'<rect x="98" y="548" width="{884 * val / GOAL:.0f}" height="74" rx="37" fill="#3ddc97"/>'
          f'<line x1="{x50:.0f}" y1="530" x2="{x50:.0f}" y2="640" stroke="#ffd60a" stroke-width="6"/>'
          f'<text x="780" y="604" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
          f'{round(val)} / {GOAL}</text>'
          f'<text x="{x50:.0f}" y="520" {FONT} font-size="30" fill="#ffffff" stroke="#111" stroke-width="6" '
          f'paint-order="stroke">50 CÉSPED ✓</text>')
    o += grada(t, pop=0.3)
    o += (f'<text x="540" y="1600" {FONT} font-size="66" fill="#ffd60a" stroke="#111" stroke-width="10" '
          f'paint-order="stroke">13 EN LA GRADA</text>')
    o += person(540, 1820, 0.26, face="joy", mouth=m(a), hands=((-150, 240), (190, -40 + 30 * math.sin(t * 6))), **OB2)
    return o


def s2(t, a, W, D):  # votación: empate Santiago-Joel
    o = grass(t, 1)
    o += card(540, 600, 900, 140, [("NOMBRE DEL ESTADIO", 22, 62, "#ffd60a")], 1)
    k = ease(t / 1.0)
    for i, (n, v, c) in enumerate(VOTES):
        y = 760 + i * 120
        o += (f'<text x="330" y="{y + 18}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="8" '
              f'paint-order="stroke" text-anchor="end" style="text-anchor:end">{n}</text>'
              f'<rect x="350" y="{y - 30}" width="{max(8, 260 * v * k):.0f}" height="64" rx="14" fill="{c}" stroke="#111" '
              f'stroke-width="4"/><text x="{380 + 260 * v * k:.0f}" y="{y + 18}" font-family="DejaVu Sans" '
              f'font-weight="bold" font-size="54" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">{v}</text>')
    te = wa(W, ["empate"], D * 0.3)
    if t >= te:
        ke = ease((t - te) / 0.3)
        o += (f'<g transform="translate(540,1250) rotate(-8) scale({0.4 + 0.6 * ke:.2f})"><rect x="-200" y="-60" '
              f'width="400" height="120" rx="16" fill="#ffffff" stroke="#ff3b1f" stroke-width="12"/><text x="0" y="28" {FONT} '
              f'font-size="80" fill="#ff3b1f">EMPATE</text></g>')
    td = wa(W, ["desempatad"], D * 0.55)
    if t >= td:
        o += card(540, 1440, 860, 150, [("¡DESEMPATAD!", 30, 96, "#ffffff")], 0.4 + 0.6 * ease((t - td) / 0.3), "#ff3b1f")
    o += person(540, 1760, 0.32, face="joy", mouth=m(a), hands=((-150, 240), (-80, -150)), **OB1)
    return o


def goal_frame(x, y, s=1.0, op=1.0, dash=False):
    d = ' stroke-dasharray="24 18"' if dash else ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})" opacity="{op:.2f}"><path d="M-260 0 V-200 H260 V0" '
            f'stroke="#ffffff" stroke-width="18" fill="none"{d}/><path d="M-260 -200 l60 50 h400 l60 -50 M-200 -150 V0 M200 '
            f'-150 V0" stroke="#ffffff" stroke-width="5" fill="none"{d}/></g>')


def bench(x, y, op=1.0):
    return (f'<g transform="translate({x},{y})" opacity="{op:.2f}"><path d="M-130 0 V-120 Q0 -170 130 -120 V0" '
            f'fill="#9fd0f0" fill-opacity=".5" stroke="#ffffff" stroke-width="8" stroke-dasharray="20 14"/>'
            f'<rect x="-110" y="-40" width="220" height="20" fill="#ffffff" opacity=".7"/></g>')


def s3(t, a, W, D):  # próxima meta: 100 = porterías y banquillos (fantasma parpadeando)
    o = grass(t, 1)
    tp = wa(W, ["porterías", "porterias"], D * 0.5)
    o += card(540, 600, 760, 200, [("PRÓXIMA META", -20, 56, "#ffffff"), (f"{GOAL}", 75, 110, "#ffd60a")])
    for i, (num, lab, kind) in enumerate(MILESTONES):
        x = 140 + i * 200
        o += ms_icon(kind, x, 860, done=(i == 0))
        o += (f'<text x="{x}" y="950" {FONT} font-size="34" fill="{"#3ddc97" if i == 0 else "#ffffff"}" stroke="#111" '
              f'stroke-width="6" paint-order="stroke">{num}</text>')
    if t >= tp:
        p = 0.45 + 0.3 * math.sin(t * 7)
        o += goal_frame(540, 1320, 1.0, p, dash=True)
        o += bench(190, 1330, p) + bench(890, 1330, p)
        o += card(540, 1460, 860, 120, [("PORTERÍAS Y BANQUILLOS", 20, 56, "#ffd60a")],
                  0.4 + 0.6 * ease((t - tp) / 0.3), "#ffd60a")
    o += workers(t, a, talk=1, wave=False)
    return o


def s4(t, a, W, D):  # cierre + bucle: imagen del gancho con la barra 55/100
    o = grass(t, 1)
    o += person(540, 1730, 0.34, face="joy", mouth=m(a), hands=((-150, 240), (190, -40 + 30 * math.sin(t * 6))), **OB1)
    if t < D - 0.35:
        k = ease(t / 0.3)
        o += (f'<g transform="translate(540,1000) scale({0.4 + 0.6 * k:.2f}) translate(-540,-1000)">'
              f'<rect x="60" y="900" width="960" height="190" rx="28" fill="#0d0f16" opacity=".94"/>'
              f'<text x="540" y="965" {FONT} font-size="42" fill="#ffd60a">¡COMENTA Y SALES EN EL EP. 3!</text>'
              + bar(120, 985, 840, SUBS, GOAL, 1) + '</g>')
    return o


SCENES = [
    dict(bg=bg_solar(seed=0) + hook_sign(), fn=s0),
    dict(bg=bg_solar(grass=True, seed=1, sky=("#3a6fb0", "#9fd0f0")), fn=s1, h="De 44 a 55"),
    dict(bg=bg_solar(grass=True, seed=2, sky=("#6a4c93", "#c9b6e4")), fn=s2, h="¿Cómo se llama el estadio?"),
    dict(bg=bg_solar(grass=True, seed=3, sky=("#f6a54a", "#ffe2b8")), fn=s3, h="Siguiente obra", sub="meta: 100 suscriptores"),
    dict(bg=bg_solar(grass=True, seed=0) + hook_sign(), fn=s4),
]

META = dict(
    title="Mi estadio ya tiene césped (55/100)",
    thumb="¡CÉSPED!",
    description="EL ESTADIO DE LA AFICIÓN, episodio 2: ¡ya tenemos césped! Del 44 al 55: meta de 50 cumplida. La "
                "siguiente, a los 100: porterías y banquillos.\n\n"
                "EN LA GRADA (13): @VanessaGòmez-b1f · @TheAnnggelitto · @ElJoelinton777 · @gabrielaherrera666 · "
                "@agustinlopez3402 · @sellamapereira · @Joantube_hispanohablante12 · @Mateofisic · @justoanamaria4099 · "
                "@Tiziano-h3t · @HugoGarciaJiménez-q5p · @Anouar-s6e5u · @Lospinguinoslocos\n\n"
                "VOTACIÓN DEL NOMBRE (recuento): Santiago 2 · Joel 2 · Hugo 1 · Mayco 0. ¡Empate! La votación sigue "
                "abierta y se decide en el episodio 3. (Bernabéu no estaba en la lista: solo cuentan Santiago, Hugo, "
                "Joel y Mayco.)\n\nREGLAS:\n"
                "1) Cada suscriptor hace crecer el estadio. Metas: 50 césped ✓ · 100 porterías y banquillos · 250 "
                "primera grada · 500 focos · 1.000 marcador con el nombre que elijáis · 2.500 segunda grada · 5.000 techo "
                "· 10.000 estadio lleno y partido inaugural.\n"
                "2) Si comentas, sales en la grada del próximo episodio con tu @ (solo el @, nada de nombres reales).\n"
                "3) Votación en curso: el nombre del estadio (desempate Santiago-Joel).\n\n"
                "#shorts #futbol #estadio #elestadiodelaaficion #curiosidadesfutbol",
    tags=["El Estadio de la Afición", "construir un estadio", "estadio suscriptores", "césped estadio",
          "fútbol en 30 segundos", "curiosidades fútbol", "comenta y sales", "shorts fútbol"],
    pinned="Empate Santiago-Joel. Desempata en comentarios. Y comenta: sales en la grada del episodio 3",
    related="Ya hay 4 aficionados en mi estadio",
    made_for_kids=False,
)

facts = [
    ("El canal tiene 55 suscriptores (eran 44 en el episodio 1): meta de 50 = césped cruzada; siguiente meta 100",
     "dato del dueño (26/12/2026); channels/deportes/ESTADIO.md",
     "verificado"),
    ("Grada: 4 del ep. 1 + 9 comentaristas nuevos (13 @); votos: Santiago 2, Joel 2, Hugo 1, Mayco 0",
     "comentarios pasados por el dueño (26/12/2026)",
     "verificado"),
]
