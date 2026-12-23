"""LOCURAS DEL FÚTBOL #35 — La "Batalla de Bramall Lane" (2002): el Sheffield United se queda con 6 y se suspende.

Hecho histórico cerrado. Sheffield United-West Bromwich Albion (First Division inglesa, la segunda categoría,
Bramall Lane, 16-03-2002). A los 9 minutos expulsan al portero del Sheffield (Simon Tracey). Con el West Brom ganando,
en plena tangana, dos rojas más (Georges Santos y Patrick Suffo). Luego dos jugadores se retiran lesionados (Michael
Brown y Rob Ullathorne) y el Sheffield se queda con 6; el reglamento exige un mínimo de 7 y el árbitro (Eddie
Wolstenholme) suspende el partido en el minuto 82 con 0-3. El resultado (3-0 para el West Brom) se dio por bueno. Único
partido del fútbol profesional inglés suspendido por falta de jugadores.
Evitado en voz: los nombres, el minuto exacto de la 2.ª y 3.ª roja, la sospecha de lesiones fingidas (no probada),
la multa y qué organismo dio el resultado por bueno (Football League / FA según fuente). El minuto de la suspensión
(82' / 83' según fuente) solo va como "a ocho del final" implícito: no se dice en voz.
Fonética en LINES: "Shéfild Iunáited", "Uest Brom". En pantalla, nombres originales.

CRECIMIENTO.md §11 (fórmula viral): situación imposible que se entiende sin saber de fútbol (un equipo con 6), el "6"
enorme desde el fotograma 0, 5 frases, 68 palabras, objetivo 22-24 s, primera frase = título en voz.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Se quedaron con seis... y suspendieron el partido."   32  <- ELEGIDO: la cifra en la 4.ª palabra y la
     consecuencia imposible; el bucle cierra con "...porque ellos..." -> "Se quedaron con seis...".
  2. "Les expulsaron tres y se lesionaron dos."              31  (cuenta, pero no dice qué pasó)
  3. "¿Cuántos jugadores hacen falta para jugar?"            33  (pregunta; tarda en llegar a lo chocante)
Título + portada (title.py): "Se quedaron con 6 y suspendieron el partido" (43 car., 98/100) + "3 ROJAS + 2 LESIONES".
Cierre del canal (ESTADIO.md): al decir "comenta", barra del estadio (44/50, curl del 23/12/2026) con "¡Comenta y sales
en la grada!" (~2 s); desaparece en los últimos 0,35 s para que el bucle empalme con la imagen del gancho.
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt

TAG = "LOCURAS DEL FÚTBOL #35"
SUBS, GOAL = 44, 50  # suscriptores (curl 23/12/2026) y meta del césped

LINES = [
    "Se quedaron con seis... y suspendieron el partido.",
    "Inglaterra, dos mil dos: al Shéfild Iunáited le expulsan el portero a los nueve minutos.",
    "Van perdiendo contra el Uest Brom y, en una tangana, dos rojas más.",
    "Se lesionan dos más... y quedan seis. Con menos de siete, no se juega.",
    "Suspendido: tres a cero para el Uest Brom. ¿Lo habías visto? Comenta y sales en la grada... porque ellos...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos: Sheffield a rayas rojas y blancas, West Brom a rayas azul marino y blancas.
SHE = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#d62828", shirt2="#ffffff", stripes=True,
           shorts="#111111", num="8", numcol="#111111")
SHE_GK = dict(skin="light", hair="buzz", haircol="#6b4a2a", shirt="#3ddc97", shorts="#111111", num="1", numcol="#111111")
WBA = dict(skin="tan", hair="curly", haircol="#111111", shirt="#1d2b5a", shirt2="#ffffff", stripes=True,
           shorts="#ffffff", num="9", numcol="#ffd60a")
REF = dict(skin="light", hair="buzz", haircol="#444444", shirt="#111111", shorts="#111111", num="", numcol="#ffffff")
SKINS = ("light", "tan", "brown", "dark", "light", "tan")
NUMS = ("2", "4", "5", "7", "10", "11")


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper writes numbers as digits, so pass both forms)."""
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


def red_card(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.2f})"><rect x="-55" y="-80" width="110" height="160" '
            f'rx="12" fill="#e11d2e" stroke="#111" stroke-width="6"/></g>')


def stadium_bar(t, t0, y=800):
    """Cierre del canal: barra del estadio + '¡Comenta y sales en la grada!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="#3ddc97" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">EL ESTADIO DE LA AFICIÓN</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL} · CÉSPED</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="64" fill="#ffd60a">¡COMENTA Y SALES</text>'
            f'<text x="540" y="{y + 222}" {FONT} font-size="64" fill="#ffd60a">EN LA GRADA!</text></g>')


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="620" {FONT} font-size="330" fill="#ffd60a" stroke="#111" stroke-width="14" '
            f'paint-order="stroke">6</text><text x="540" y="740" {FONT} font-size="92" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">JUGADORES</text>')
HOOK_BG = bg_stadium(night=True, seed=35) + HOOK_TXT


def six(t, y=1560, s=0.27, faces="sad"):
    """Los seis que quedan del Sheffield, en fila."""
    o = ""
    for i in range(6):
        x = 120 + i * 168
        o += player(x, y + 6 * math.sin(t * 4 + i), s, face=faces,
                    **dict(SHE, num=NUMS[i], skin=SKINS[i]))
    return o


def hook_image(t, a):
    o = six(t, 1580)
    o += player(540, 1300, 0.3, face="smile", mouth=m(a), hands=((-150, 240), (170, -130 + 20 * math.sin(t * 5))), **REF)
    return o


def s0(t, a, W, D):  # gancho: "6 JUGADORES" ya en el fotograma 0
    o = hook_image(t, a)
    ts = wa(W, ["suspendieron"], D * 0.6)
    if t >= ts:
        o += board(540, 1060, "¡SUSPENDIDO!", 0.3 + 0.55 * ease((t - ts) / 0.3), col="#ff3b1f", w=860, fs=100)
    return o


def s1(t, a, W, D):  # los dos equipos; a los 9 minutos, roja al portero
    tp = wa(W, ["portero"], D * 0.8)
    o = player(260, 1620, 0.4, face="smile", mouth=m(a) if t < tp else None, **WBA)
    o += player(820, 1620, 0.4, face="shock" if t >= tp else "smile", flip=True, **SHE_GK)
    if t >= tp:
        k = ease((t - tp) / 0.3)
        o += player(540, 1500, 0.3, face="smile", mouth=m(a), hands=((-150, 240), (170, -170)), **REF)
        o += red_card(620, 1180, 0.4 + 0.6 * k, rot=8)
        o += board(540, 960, "MINUTO 9", 0.3 + 0.5 * k, col="#ff3b1f", w=640, fs=110)
    return o


def s2(t, a, W, D):  # tangana; dos rojas más -> 3 rojas
    tr = wa(W, ["rojas"], D * 0.85)
    o = ""
    for i in range(4):  # tangana: jugadores que se empujan
        x = 300 + i * 160 + 18 * math.sin(t * 9 + i)
        o += player(x, 1640, 0.32, face="shock", flip=i % 2 == 1, **(SHE if i % 2 == 0 else WBA))
    o += red_card(260, 1100, 0.8, rot=-10)
    if t >= tr:
        for j, (x, rot) in enumerate(((540, 0), (820, 10))):
            k = ease((t - tr - 0.15 * j) / 0.3)
            if k > 0:
                o += red_card(x, 1100, 0.3 + 0.5 * k, rot=rot)
        o += board(540, 870, "3 ROJAS", 0.3 + 0.5 * ease((t - tr) / 0.3), col="#ff3b1f", w=640, fs=120)
    return o


def s3(t, a, W, D):  # dos lesionados -> 6; el mínimo es 7
    tl = wa(W, ["lesionan"], D * 0.25)
    ts = wa(W, ["siete"], D * 0.8)
    n = 8 if t < tl else 6
    o = ""
    for i in range(n):
        x = 110 + (i % 4) * 285
        y = 1380 + (i // 4) * 240
        o += player(x, y, 0.26, face="sad" if t >= tl else "smile", mouth=m(a) if i == 0 else None,
                    **dict(SHE, num=(NUMS + ("3", "6"))[i], skin=SKINS[i % 6]))
    if t >= tl:  # los dos lesionados se van (fuera, tumbados)
        k = ease((t - tl) / 0.5)
        for j, x in enumerate((690, 970)):
            o += (f'<g transform="translate({x + 200 * k:.0f},{1720}) rotate(-90)">'
                  f'{player(0, 0, 0.24, face="sad", **dict(SHE, num=("3", "6")[j]))}</g>')
    cnt = "8" if t < tl else "6"
    o += board(540, 930, f"QUEDAN {cnt}", 0.8, col="#ffffff", w=700, fs=110)
    if t >= ts:
        o += board(540, 1150, "MÍNIMO: 7", 0.3 + 0.5 * ease((t - ts) / 0.3), col="#ff3b1f", w=640, fs=100)
    return o


def s4(t, a, W, D):  # 3-0 (marcador del fondo); al decir "comenta", barra del estadio; bucle: termina en el gancho
    tc = wa(W, ["comenta"], D * 0.62)
    if t < tc:
        o = player(540, 1640, 0.4, face="smile", mouth=m(a), hands=((-150, 240), (170, -150)), **REF)
        o += (f'<text x="540" y="430" {FONT} font-size="84" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿LO HABÍAS</text><text x="540" y="530" {FONT} font-size="84" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">VISTO?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # tapa el marcador: el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=925)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=2002), fn=s1, h="Inglaterra, 2002", sub="Sheffield Utd - West Brom"),
    dict(bg=bg_stadium(night=True, seed=82), fn=s2, h="¡Tangana!"),
    dict(bg=bg_pitch(), fn=s3, h="Dos lesionados..."),
    dict(bg=bg_scoreboard("WEST BROM", "SHEFFIELD UTD", "3", "0", "#1d2b5a", "#d62828", "PARTIDO SUSPENDIDO"), fn=s4),
]

META = dict(
    title="Se quedaron con 6 y suspendieron el partido",
    thumb="3 ROJAS + 2 LESIONES",
    description="Inglaterra, 2002: en el Sheffield United-West Brom expulsaron al portero a los 9 minutos, luego dos "
                "rojas más en una tangana y después dos lesionados. Con 6 jugadores (el mínimo es 7) el árbitro suspendió "
                "el partido y el 3-0 para el West Brom se dio por bueno. Locuras del fútbol #35.\n"
                "Y comenta: sales en la grada de El Estadio de la Afición.\n"
                "#shorts #futbol #sheffieldunited #westbrom #curiosidadesfutbol",
    tags=["Batalla de Bramall Lane", "Sheffield United West Brom 2002", "partido suspendido", "se quedaron con 6",
          "tres expulsados", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Habías visto un equipo quedarse con 6? Mañana, más. Comenta y sales en la grada del estadio",
    related="Un estadio que crece con cada suscriptor",
    made_for_kids=False,
)

facts = [
    ("Sheffield United-West Brom (Bramall Lane, 16-03-2002, segunda categoría inglesa): expulsan al portero del "
     "Sheffield a los 9 minutos",
     "Wikipedia ('Battle of Bramall Lane'); FourFourTwo ('On This Day in 2002: Sheffield United v West Brom abandoned by "
     "referee'); Sportsmole ('On This Day: ... abandoned after Battle of Bramall Lane') (vía buscador, 23/12)",
     "verificado"),
    ("Dos rojas más en una tangana (3 expulsados en total)",
     "Sportsmole; Yahoo/PA ('West Brom awarded three points after Battle of Bramall Lane'); Wikipedia (vía buscador). "
     "Minutos exactos omitidos",
     "verificado"),
    ("Dos lesionados más y el Sheffield se queda con 6: partido suspendido (mínimo 7) con 0-3, en el min. 82",
     "Sportsmole; FourFourTwo; Outlook India/PA; Wikipedia (vía buscador). Minuto 82/83 según fuente: no se dice en voz",
     "verificado"),
    ("El 3-0 para el West Brom se dio por bueno",
     "Yahoo/PA (21-03-2002, la Football League da los 3 puntos al West Brom); Wikipedia (la FA da por bueno el "
     "resultado); Soccernews (vía buscador)",
     "verificado"),
]
