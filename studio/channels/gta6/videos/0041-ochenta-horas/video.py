"""OFICIAL #41 — Un jefe de Rockstar tardó 80 horas en pasarse GTA 6.

No había un easter egg nuevo con dos medios serios (27/12/2026: créditos de 78-82 min solo en Inven Global / Insider
Gaming / webs de fans; pegatina "Buy more useless s***" de la Ultimate Edition: es promo, no del juego; coche de
"Christine": terror; nº de coches y de canciones: cifras que no cuadran entre medios). Así que el #41 es un dato
oficial con cifra, que no repite el 99 de Metacritic (0039) ni los 3.790 millones (0040).
Hecho: Rob Nelson, codirector de Rockstar North, contó a The New York Times que su partida de GTA 6 duró unas 80 horas,
con la historia y "algunos objetivos opcionales con consecuencias en la trama" (no el 100 %). Fue una partida interna
antes del lanzamiento (no versión final), según Insider Gaming.
Prensa seria (por resúmenes de búsqueda; gamesradar.com y techradar.com no accesibles desde el entorno):
  - GamesRadar, "How long is GTA 6? About 80 hours, according to one Rockstar dev's playthrough".
  - TechRadar, "GTA 6 will be a massive game and Rockstar's longest yet, as the studio confirms it can take up to 80
    hours to beat" (también en TechRadar España/México).
  - También: Vice ("gta-6-how-long-to-complete-80-hours"), Insider Gaming, TweakTown (113339), TechPowerUp, PSU.
Fuera de la voz: comparación con GTA V / RDR2 (cifras de HowLongToBeat, no de Rockstar), fecha exacta de la partida
(febrero de 2026: solo resúmenes), "el más largo de Rockstar" (titular de TechRadar, no cita literal).
"Más de tres días" es cuenta nuestra: 80 h / 24 = 3,3 días.

Ganchos (CRECIMIENTO.md §1 y §11):
  1. "Un jefe de Rocstar tardó ochenta horas en pasarse Ge te a seis."   <- ELEGIDO (cifra + quién; título en voz)
  2. "Ge te a seis se come tres días enteros de tu vida."                  (cifra, pero suena a opinión)
  3. "¿Cuánto dura Ge te a seis? Lo dijo su propio jefe."                  (pregunta, sin cifra en pantalla)
Bucle: la última frase acaba en "porque..." y enlaza con "Un jefe de Rocstar tardó ochenta horas..."; la escena final
es la imagen del gancho (mismo reloj "80 H"); la barra del garaje desaparece en los últimos 0,35 s.
Cierre: al decir "comenta", barra de El Garaje de Leonida SUBS/50 + "¡Comenta y tu coche entra en el garaje!"
(código copiado de 0039-nota-99).

Arte propio: reloj, calendario, sofá y jugador genérico de dibujos con mando sin marca; nada de logotipos, capturas,
periódico real ni parecido con personas reales (Rob Nelson no se dibuja).
"""
import math
from art import person, bg_neon_city
from core import ease, wt

TAG = "OFICIAL · #41"
SUBS, GOAL = 32, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar". Cifras en letra para el TTS.
    "Un jefe de Rocstar tardó ochenta horas en pasarse Ge te a seis.",
    "Lo contó Rob Nelson, codirector de Rocstar North, al diario New York Times.",
    "Y eso con la historia y solo algunas misiones opcionales: ni de lejos el cien por cien.",
    "Ochenta horas son más de tres días seguidos... sin dormir.",
    "¿Tú cuántas llevas? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
GAMER = dict(skin="tan", hair="curly", haircol="#111", shirt="#4df3ff", pants="#3d405b")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=60):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-64" width="{w}" height="128" rx="64" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def garage_bar(t, t0, y=1350):
    """Cierre del canal: barra de El Garaje de Leonida + '¡Comenta y tu coche entra en el garaje!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="{PINK}" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" text-anchor="middle" fill="#ffffff">EL GARAJE DE LEONIDA</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="{PINK}"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" text-anchor="middle" fill="#ffffff" stroke="#111" '
            f'stroke-width="3" paint-order="stroke">{SUBS} / {GOAL} · PORTÓN</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">¡COMENTA Y TU COCHE</text>'
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">ENTRA EN EL GARAJE!</text></g>')


def clock(x, y, s, t, txt="80 H", col=GOLD):
    """Reloj de dibujo con las agujas girando a toda velocidad."""
    a1, a2 = (t * 720) % 360, (t * 60) % 360
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<circle r="230" fill="#fff" stroke="#111" stroke-width="16"/><circle r="230" fill="none" stroke="{col}" '
            f'stroke-width="26" stroke-dasharray="40 20"/>'
            + ''.join(f'<rect x="-6" y="-210" width="12" height="34" fill="#111" transform="rotate({i * 30})"/>'
                      for i in range(12))
            + f'<rect x="-7" y="-170" width="14" height="170" rx="7" fill="#111" transform="rotate({a1:.0f})"/>'
            f'<rect x="-10" y="-120" width="20" height="120" rx="10" fill="{PINK}" transform="rotate({a2:.0f})"/>'
            f'<circle r="18" fill="#111"/>'
            f'<g transform="translate(0,330)"><rect x="-210" y="-90" width="420" height="160" rx="30" fill="{col}" '
            f'stroke="#111" stroke-width="10"/><text y="40" {FONT} font-size="130" text-anchor="middle" fill="#111">{txt}'
            f'</text></g></g>')


def gamepad(x, y, s):
    """Mando genérico sin marca."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><path d="M-90 -30 Q-120 -40 -130 20 Q-135 70 -100 60 '
            f'L-60 30 H60 L100 60 Q135 70 130 20 Q120 -40 90 -30 Z" fill="#22223b" stroke="#111" stroke-width="6"/>'
            f'<circle cx="-70" cy="0" r="12" fill="#fff"/><circle cx="75" cy="-8" r="9" fill="{PINK}"/>'
            f'<circle cx="95" cy="10" r="9" fill="{CYAN}"/></g>')


def sofa(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-330" y="-160" width="660" height="170" rx="40" '
            f'fill="#7209b7" stroke="#111" stroke-width="8"/><rect x="-370" y="-60" width="740" height="140" rx="40" '
            f'fill="#9d4edd" stroke="#111" stroke-width="8"/><rect x="-330" y="80" width="30" height="40" fill="#111"/>'
            f'<rect x="300" y="80" width="30" height="40" fill="#111"/></g>')


def hook_image(t, a, talk=True):
    o = clock(540, 1000, 1.0 + 0.03 * math.sin(t * 5), t)
    o += sofa(540, 1760, 0.9)
    o += person(540, 1800, 0.38, face="shock", mouth=m(a) if talk else None,
                hands=((-90, -200), (90, -200)), **GAMER)
    o += gamepad(540, 1640, 0.8)
    return o


def s0(t, a, W, D):  # gancho: reloj "80 H" en grande desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # lo contó un jefe del estudio a un periódico (dibujo genérico, sin cabecera real)
    tn = wa(W, ["Times", "diario"], D * 0.6)
    o = clock(540, 820, 0.55, t)
    k = ease((t - tn) / 0.4) if t >= tn else 0
    o += (f'<g transform="translate(540,1450) rotate({-4 + 4 * k:.1f}) scale({0.3 + 0.7 * k:.2f})" opacity="{k:.2f}">'
          f'<rect x="-380" y="-230" width="760" height="460" rx="12" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
          f'<rect x="-340" y="-190" width="680" height="16" fill="#111"/>'
          f'<text y="-90" {FONT} font-size="62" text-anchor="middle" fill="#111">"UNAS 80 HORAS"</text>'
          + ''.join(f'<rect x="-340" y="{-30 + i * 44}" width="{680 - (i % 3) * 120}" height="18" fill="#adb5bd"/>'
                    for i in range(5)) + '</g>')
    o += badge(540, 1820, ease((t - D * 0.1) / 0.35), "JEFE DE ROCKSTAR NORTH", fill="#fff", fs=46, rot=-2)
    return o


def s2(t, a, W, D):  # historia + algunas opcionales; el 100 % queda lejos
    tc = wa(W, ["cien"], D * 0.75)
    k = ease(t / 1.4)
    pct = 100 if t >= tc else 0
    o = (f'<rect x="90" y="900" width="900" height="110" rx="55" fill="#0d0f16" stroke="#fff" stroke-width="8"/>'
         f'<rect x="100" y="910" width="{560 * k:.0f}" height="90" rx="45" fill="{LIME}"/>'
         f'<text x="540" y="980" {FONT} font-size="56" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="3" '
         f'paint-order="stroke">HISTORIA + ALGUNAS EXTRA</text>')
    if pct:
        q = ease((t - tc) / 0.3)
        o += (f'<g transform="translate(860,1200) scale({q:.2f})"><rect x="-150" y="-80" width="300" height="160" rx="24" '
              f'fill="{PINK}" stroke="#111" stroke-width="8"/><text y="30" {FONT} font-size="90" text-anchor="middle" '
              f'fill="#fff">100 %</text><path d="M-130 -60 L130 60" stroke="#111" stroke-width="16"/></g>')
    o += person(300, 1800, 0.45, face="shock", mouth=m(a), hands=((-80, -220), (80, -220)), **GAMER)
    o += gamepad(300, 1600, 0.9)
    return o


def s3(t, a, W, D):  # 80 horas = más de 3 días sin dormir
    o = ""
    for i in range(3):
        ti = D * (0.15 + 0.2 * i)
        k = ease((t - ti) / 0.35) if t >= ti else 0
        x = 220 + i * 320
        o += (f'<g transform="translate({x},1050) scale({0.3 + 0.7 * k:.2f})" opacity="{k:.2f}">'
              f'<rect x="-130" y="-150" width="260" height="300" rx="20" fill="#fff" stroke="#111" stroke-width="8"/>'
              f'<rect x="-130" y="-150" width="260" height="80" rx="20" fill="{PINK}"/>'
              f'<text y="-90" {FONT} font-size="44" text-anchor="middle" fill="#fff">DÍA</text>'
              f'<text y="100" {FONT} font-size="150" text-anchor="middle" fill="#111">{i + 1}</text></g>')
    o += badge(540, 1350, ease((t - D * 0.65) / 0.3), "¡+3 DÍAS SIN DORMIR!", fill=GOLD, fs=60, rot=3 * math.sin(t * 6))
    o += sofa(540, 1760, 0.9)
    o += person(540, 1800, 0.38, face="sad", mouth=m(a), hands=((-90, -200), (90, -200)), **GAMER)
    o += gamepad(540, 1640, 0.8)
    for i in range(3):  # zetas de sueño
        z = (t * 0.8 + i * 0.33) % 1
        o += (f'<text x="{640 + 40 * i}" y="{1500 - z * 200:.0f}" {FONT} font-size="{50 + 20 * i}" fill="#fff" '
              f'opacity="{1 - z:.2f}">Z</text>')
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.35)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1430, ease(t / 0.3), "¿TÚ CUÁNTAS LLEVAS?", fill=GOLD, fs=54, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


SCENES = [
    dict(bg=bg_neon_city(42), fn=s0, big="80 HORAS", h="Tardó 80 horas en pasarse GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#14213d"/>', fn=s1, h="Lo dijo un jefe de Rockstar",
         sub="al New York Times"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s2, h="Y no es el 100 %", sub="historia + algunas extra"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s3, h="80 horas = 3,3 días", sub="sin parar"),
    dict(bg=bg_neon_city(42), fn=s4, big="80 HORAS", h="Tardó 80 horas en pasarse GTA 6"),
]

META = dict(
    title="Tardó 80 horas en pasarse GTA 6",
    thumb="#41 80 HORAS",
    description="Rob Nelson, codirector de Rockstar North, contó a The New York Times que su partida de GTA 6 duró unas "
                "80 horas, con la historia y algunos objetivos opcionales: no el 100 %. 80 horas son más de 3 días "
                "seguidos. Lo recogen GamesRadar, TechRadar y Vice. Sin spoilers. Arte propio, sin capturas ni "
                "logotipos.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #rockstar #cuantodura",
    tags=["GTA 6", "GTA VI", "cuánto dura GTA 6", "GTA 6 80 horas", "GTA 6 duración", "Rob Nelson", "Rockstar North",
          "GTA 6 historia", "GTA 6 curiosidades", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Cuántas horas llevas tú? Pon tu cifra aquí abajo. Esta noche, episodio 1 del Garaje: los primeros coches",
    related="Oficial #40: GTA 6 ganó 3.790 millones en un solo día (0040-record-de-ventas)",
)

facts = [
    ("Rob Nelson, codirector de Rockstar North, dijo a The New York Times que su partida de GTA 6 duró unas 80 horas, "
     "con la historia y algunos objetivos opcionales con consecuencias en la trama (no el 100 %)",
     "GamesRadar (how-long-is-gta-6-about-80-hours-according-to-one-rockstar-devs-playthrough); TechRadar (gta-6-will-"
     "be-a-massive-game-and-rockstars-longest-yet-as-the-studio-confirms-it-can-take-up-to-80-hours-to-beat); también "
     "Vice, Insider Gaming, TweakTown (113339), TechPowerUp (352127), PSU",
     "consultado 2026-12-27 por resúmenes de búsqueda (gamesradar.com y techradar.com no accesibles desde el entorno)"),
    ("80 horas / 24 = 3,33 días ('más de tres días seguidos')", "cálculo propio", "2026-12-27"),
    ("NO usados: comparación con GTA V (~30 h) y RDR2 (50-60 h) (HowLongToBeat, no Rockstar); que fuese partida interna "
     "de febrero de 2026, no versión final (Insider Gaming); créditos de 78-82 min (sin 2 medios serios)",
     "cifras de terceros o una sola fuente", "descartado"),
]
