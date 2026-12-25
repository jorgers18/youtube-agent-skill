"""EASTER EGG #37 — GTA 6 esconde a Messi en un cromo (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Entre los cromos coleccionables de fútbol del juego (colección
"Vice City Club de Fútbol") hay uno de un futbolista inventado llamado León Correo; jugadores y prensa lo leen como
guiño a Leo Messi (Vice City = Miami, donde juega Messi). Rockstar no lo confirma.
Prensa seria (por resúmenes de búsqueda; vandal.elespanol.com no accesible desde el entorno):
  - Vandal, noticia 2026340013 "GTA 6 incluye un pequeño homenaje a Leo Messi: te enseñamos cómo puedes encontrarlo".
  - Kotaku en Español (es.kotaku.com), "GTA 6: los 12 mejores Easter eggs y dónde encontrarlos" (2000058775), que
    cita también a MeriStation.
  - Fuera de la lista: Récord (México), Khel Now, Dexterto wiki (ficha "Leon Correo card"), GamerGuides (guía).
  AVISO: Kotaku en Español es la edición en español de Kotaku (en la lista); si no cuenta como Kotaku, solo queda Vandal.
Fuera de la voz (una sola fuente o detalle dudoso): estadísticas del cromo (53 goles, 18 asistencias, 60 partidos:
solo MeriStation vía Kotaku ES), número de cromo (23 de 30: Dexerto), versiones oro/plata/rosa (fuentes discrepan),
color de la camiseta, si está firmado, dónde se encuentra.

Ganchos (CRECIMIENTO.md §1 y §11):
  1. "Ge te a seis esconde a Messi en un cromo."            <- ELEGIDO (imposible, 6 palabras, título en voz;
     fútbol + GTA = público de España; cruza con el canal de fútbol)
  2. "Hay un Messi escondido dentro de Ge te a seis."         (no empieza por GTA 6)
  3. "¿Por qué hay un tal León Correo en Ge te a seis?"       (pregunta, el nombre solo no engancha)
Bucle: la última frase acaba en "porque..." y enlaza con "Ge te a seis esconde a Messi en un cromo."; la escena final
es la imagen del gancho (misma ciudad, mismo cromo, mismo "¿MESSI?"); la barra del garaje desaparece en los últimos 0,35 s.
Cierre (COMUNIDAD.md): al decir "comenta", barra de El Garaje de Leonida 30/50 + "¡Comenta y tu coche entra en el garaje!".

Arte propio: cromo genérico dibujado por nosotros, futbolista de dibujos genérico (sin parecido con nadie), escudo
inventado. Nada de capturas, logotipos ni personajes del juego; no se dibuja a Messi.
"""
import math
from art import person, player, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #37"
SUBS, GOAL = 30, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar".
    "¿Ge te a seis esconde a Messi en un cromo?",
    "Entre los cromos de fútbol del juego hay un delantero que se llama León Correo.",
    "Y juega en el Vice City Club de Fútbol: un club inventado de Miami... ¿Te suena?",
    "Rocstar no lo ha confirmado: lo encontraron los jugadores.",
    "¿Es Messi o no? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
FAN = dict(skin="tan", hair="curly", haircol="#111", shirt="#4df3ff", pants="#3d405b")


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


def crest(x, y, s=1.0):
    """Escudo inventado: palmera + balón + rayas rosas (nuestro dibujo)."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<path d="M-60 -70 H60 V10 Q60 60 0 85 Q-60 60 -60 10Z" fill="#fff" stroke="#111" stroke-width="7"/>'
            f'<path d="M-60 -40 H60 M-60 -10 H60" stroke="{PINK}" stroke-width="14"/>'
            f'<circle cx="0" cy="35" r="22" fill="#fff" stroke="#111" stroke-width="5"/>'
            f'<path d="M-8 28 l8 -6 l8 6 l-3 9 h-10z" fill="#111"/></g>')


def card(x, y, s=1.0, rot=0.0, name=True, shine=0.0):
    """Cromo genérico de fútbol (dibujo propio)."""
    if s <= 0:
        return ""
    o = (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
         f'<rect x="-230" y="-330" width="460" height="660" rx="30" fill="{GOLD}" stroke="#111" stroke-width="10"/>'
         f'<rect x="-200" y="-300" width="400" height="460" rx="18" fill="{CYAN}"/>'
         f'<rect x="-200" y="40" width="400" height="120" fill="{PINK}" opacity=".85"/>')
    o += player(0, 40, 0.38, skin="light", hair="buzz", haircol="#5a3a1a", shirt="#ffffff", shirt2=PINK, stripes=True,
                shorts="#111", num="9", numcol="#111", face="joy")
    o += crest(150, -230, 0.55)
    if name:
        o += (f'<text y="225" {FONT} font-size="50" text-anchor="middle" fill="#111">LEÓN CORREO</text>'
              f'<text y="282" {FONT} font-size="30" text-anchor="middle" fill="#111">VICE CITY C.F.</text>')
    if shine > 0:
        sx = -300 + 600 * (shine % 1)
        o += (f'<path d="M{sx - 40:.0f} -330 L{sx + 20:.0f} -330 L{sx - 100:.0f} 330 L{sx - 160:.0f} 330Z" fill="#fff" '
              f'opacity=".35"/>')
    return o + '</g>'


def card_back(x, y, s=0.6, rot=0.0, col=PINK):
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-230" y="-330" width="460" height="660" rx="30" fill="{col}" stroke="#111" stroke-width="10"/>'
            f'<circle r="120" fill="none" stroke="#fff" stroke-width="18"/>'
            f'<text y="40" {FONT} font-size="120" text-anchor="middle" fill="#fff">?</text></g>')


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


def hook_image(t, a, talk=True):
    o = card(540, 1180, 0.95, rot=4 * math.sin(t * 2), shine=t * 0.6)
    o += person(170, 1760, 0.42, face="shock", hands=((-160, -80), (160, -80)), **FAN)
    o += person(910, 1760, 0.42, flip=True, face="joy", mouth=m(a) if talk else None,
                skin="brown", hair="buzz", haircol="#111", shirt=PINK, pants="#1d3557",
                hands=((-150, 240), (170 + 15 * math.sin(t * 10), -110)))
    return o


def s0(t, a, W, D):  # gancho: "¿MESSI?" en grande y el cromo desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # álbum de cromos; aparece el de León Correo
    tl = wa(W, ["León", "Leon", "Correo"], D * 0.7)
    o = ""
    for i, (x, y, r, c) in enumerate(((220, 1000, -8, PINK), (540, 960, 3, CYAN), (860, 1000, 9, LIME),
                                      (300, 1500, 6, GOLD), (780, 1500, -5, PINK))):
        o += card_back(x, y + 8 * math.sin(t * 3 + i), 0.5, r, c)
    if t >= tl:
        k = ease((t - tl) / 0.4)
        o += card(540, 1250, 0.4 + 0.55 * k, rot=-8 * (1 - k), shine=(t - tl) * 0.8)
        o += badge(540, 1700, ease((t - tl - 0.2) / 0.3), "LEÓN CORREO", fill=GOLD, fs=62, rot=-3)
    return o


def s2(t, a, W, D):  # el club inventado de Miami
    ts = wa(W, ["suena"], D * 0.85)
    tm = wa(W, ["Miami"], D * 0.6)
    o = crest(540, 980, 2.2 + 0.05 * math.sin(t * 3))
    o += badge(540, 1290, ease((t - D * 0.1) / 0.4), "VICE CITY C.F.", fill=CYAN, fs=60, rot=2)
    o += badge(540, 1450, ease((t - tm) / 0.4), "CLUB INVENTADO · MIAMI", fill="#fff", fs=46, rot=-2)
    if t >= ts:
        o += badge(540, 1640, ease((t - ts) / 0.3), "¿TE SUENA?", fill=PINK, ink="#fff", fs=70,
                   rot=-4 + 2 * math.sin(t * 8))
    return o


def s3(t, a, W, D):  # Rockstar no lo confirma
    tj = wa(W, ["jugadores"], D * 0.6)
    o = card(540, 1250, 0.7, rot=-3, shine=t * 0.5)
    o += badge(540, 820, ease((t - D * 0.1) / 0.4), "ROCKSTAR NO LO CONFIRMA", fill="#fff", fs=46, rot=-2)
    o += badge(540, 1700, ease((t - tj) / 0.4), "LO ENCONTRARON LOS JUGADORES", fill=GOLD, fs=42, rot=3)
    o += person(170, 1800, 0.36, face="shock", mouth=m(a), **FAN)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.35)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1620, ease(t / 0.3), "¿ES MESSI O NO?", fill=GOLD, fs=58, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


SCENES = [
    dict(bg=bg_neon_city(37), fn=s0, big="¿MESSI?", h="¿GTA 6 esconde a Messi en un cromo?"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s1, h="Cromos de fútbol", sub="dentro del juego"),
    dict(bg=bg_beach_sunset(), fn=s2, h="Vice City C.F.", sub="¿A quién te recuerda?"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s3, h="¿Guiño de Rockstar?",
         sub="Lo encontraron los jugadores"),
    dict(bg=bg_neon_city(37), fn=s4, big="¿MESSI?", h="¿GTA 6 esconde a Messi en un cromo?"),
]

META = dict(
    title="¿GTA 6 esconde a Messi en un cromo?",
    thumb="#37 ¿MESSI?",
    description="¿GTA 6 esconde a Messi en un cromo? entre los cromos de fútbol del juego hay un delantero inventado "
                "llamado León Correo, del Vice City Club de Fútbol (Vice City es el Miami del juego). Rockstar no lo ha "
                "confirmado: lo encontraron los jugadores y lo cuentan Vandal y Kotaku en Español. Easter egg #37 de la "
                "serie. Sin spoilers. Arte propio, sin capturas ni personajes del juego.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #eastereggs #gtavi #messi",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Messi", "León Correo", "Messi GTA 6", "cromos GTA 6",
          "GTA 6 secretos", "easter eggs GTA 6", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Es Messi o no? Sí o no en los comentarios. Esta noche, el Garaje de Leonida: tu coche puede salir",
    related="Easter egg #36: GTA 6 convirtió un meme de 2008 en una app (0036-meme-scooter-bros)",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0036", "consultado 2026-12-25"),
    ("Entre los cromos coleccionables de fútbol del juego hay uno de un delantero inventado llamado León Correo, "
     "que jugadores y prensa leen como guiño a Messi",
     "Vandal (vandal.elespanol.com/noticia/2026340013/gta-6-incluye-un-pequeno-homenaje-a-leo-messi-te-ensenamos-"
     "como-puedes-encontrarlo/); Kotaku en Español (es.kotaku.com/gta-6-mejores-easter-eggs-secretos-ubicaciones-"
     "2000058775); también Récord, Khel Now, ficha de Dexerto",
     "consultado 2026-12-25 por resúmenes de búsqueda"),
    ("Juega en el Vice City Club de Fútbol (club inventado; Vice City = Miami del juego)",
     "Vandal ('el club representado en el cromo'); Kotaku en Español ('Vice City Club de Fútbol'); Dexerto (colección "
     "'Vice City Club de Futbol')", "consultado 2026-12-25"),
    ("Rockstar no lo confirma", "Kotaku en Español ('no es una aparición oficial'); Récord ('no hay confirmaciones "
     "oficiales')", "consultado 2026-12-25"),
    ("NO usados: estadísticas del cromo (solo MeriStation), número 23/30 (Dexerto), versiones oro/plata/rosa "
     "(discrepan), color de camiseta, ubicación", "una sola fuente o discrepancia", "descartado"),
]
