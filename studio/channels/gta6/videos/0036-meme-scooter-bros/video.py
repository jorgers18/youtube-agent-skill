"""EASTER EGG #36 — GTA 6 convirtió un meme de 2008 en una app (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). La app del móvil que te trae tu coche registrado se llama
"Scooter Bros". El nombre viene de un vídeo viral de GTA 4 (2008): un jugador en escúter se cruza con otro
conductor de escúter y le grita que son "scooter brothers" (hermanos de escúter). Rockstar ya lo guiñó en GTA 5
(Trevor, en escúter, se lo grita a un transeúnte en un evento aleatorio).
Prensa seria (por resúmenes de búsqueda; kotaku.com no accesible desde el entorno):
  - Kotaku, "GTA 6 Contains A Reference To An 18-Year-Old GTA 4 Meme" (2000757517).
  - GameStar (Alemania), "GTA 6: Ein 18 Jahre altes Meme ... als echte Mechanik im Spiel" (artikel 3462485).
  - Avance de la revista Edge (citado por GamesRadar+ según otras webs; no visto directamente).
  - También Digital Citizen, Mezha, TLDR Daily News.
  AVISO: solo Kotaku está en la lista de medios del CANAL; GameStar y Edge son serios pero no figuran.
Fuera de la voz: nombre del streamer/podcast (persona real), visitas del vídeo original, precios de la app y
Premium, misión que la desbloquea, anuncio de tele del depósito (solo TheGamer), si el repartidor se va en escúter
(solo el avance de Edge, de segunda mano).

Ganchos (CRECIMIENTO.md §1 y §11):
  1. "Ge te a seis convirtió un meme de 2008 en una app."          <- ELEGIDO (cifra, título en voz)
  2. "Un meme de hace 18 años está dentro de Ge te a seis."         (no empieza por GTA 6)
  3. "¿Sabes por qué la app de coches de Ge te a seis se llama así?" (pregunta, sin cifra)
Bucle: la última frase acaba en "porque" y enlaza con "Ge te a seis convirtió un meme de 2008 en una app."

Own art only: generic cartoon scooters and riders, a generic phone app with our own icon, art.car(). No screenshot,
no logo, no game character, no real person.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #36"

LINES = [
    # Fonética: "Ge te a seis/cuatro/cinco" = GTA 6/4/5; "escúter" = scooter; "Escúter Bros"; "Rocstar".
    "Ge te a seis convirtió un meme de 2008 en una app.",
    "En un vídeo viral de Ge te a cuatro, un jugador en escúter se cruza con otro y le grita: ¡hermanos de escúter!",
    "Y en Ge te a seis, la app del móvil que te trae el coche se llama Escúter Bros.",
    "Rocstar no lo ha comentado: lo encontraron los jugadores.",
    "¿Te acordabas del meme? Comenta y sígueme, porque",
]

GUY = dict(skin="brown", hair="buzz", haircol="#111", shirt="#ff4fd8", pants="#1d3557")
GIRL = dict(skin="light", hair="curly", haircol="#c1121f", shirt="#80ffdb", pants="#3a0ca3")
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def scooter(x, y, s=1.0, col="#e63946", flip=False, t=0.0, rider=None, face="joy", mouth=None):
    """Generic cartoon scooter (our drawing), optional seated rider."""
    sx = -s if flip else s
    bob = 4 * math.sin(t * 10)
    out = (f'<g transform="translate({x},{y + bob:.0f}) scale({sx:.2f},{s:.2f})">'
           f'<ellipse cx="0" cy="95" rx="190" ry="16" fill="rgba(0,0,0,.3)"/>'
           f'<circle cx="-120" cy="60" r="38" fill="#111"/><circle cx="-120" cy="60" r="14" fill="#aaa"/>'
           f'<circle cx="120" cy="60" r="38" fill="#111"/><circle cx="120" cy="60" r="14" fill="#aaa"/>'
           f'<path d="M-170 40 Q-170 -40 -60 -30 L60 -30 L90 40Z" fill="{col}" stroke="#111" stroke-width="7"/>'
           f'<rect x="-120" y="-55" width="110" height="28" rx="12" fill="#111"/>'
           f'<path d="M80 40 L120 -110" stroke="#111" stroke-width="14" stroke-linecap="round"/>'
           f'<rect x="95" y="-128" width="70" height="18" rx="8" fill="#111"/>'
           f'<circle cx="150" cy="-90" r="14" fill="{GOLD}" stroke="#111" stroke-width="4"/></g>')
    if rider:
        out += person(x - 30 * sx / abs(sx), y - 150 + bob, 0.32 * s, flip=flip, face=face, mouth=mouth,
                      hands=((150, 40), (170, 30)), **rider)
    return out


def phone(x, y, s=1.0, k=1.0, t=0.0):
    """Generic phone with our own app icon (no real logo)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate({3 * math.sin(t * 2):.1f})">'
            f'<rect x="-210" y="-380" width="420" height="760" rx="50" fill="#111"/>'
            f'<rect x="-185" y="-340" width="370" height="680" rx="30" fill="#e0fbfc"/>'
            f'<rect x="-120" y="-220" width="240" height="240" rx="50" fill="{RED}" stroke="#111" stroke-width="8" '
            f'transform="scale({0.6 + 0.4 * k:.2f})"/>'
            f'<circle cx="-50" cy="-40" r="26" fill="#111"/><circle cx="50" cy="-40" r="26" fill="#111"/>'
            f'<path d="M-60 -90 L60 -90 L40 -140 L-40 -140Z" fill="#fff"/>'
            f'<text y="110" {FONT} font-size="50" text-anchor="middle" fill="#111" opacity="{k:.2f}">SCOOTER</text>'
            f'<text y="170" {FONT} font-size="50" text-anchor="middle" fill="#111" opacity="{k:.2f}">BROS</text>'
            f'<rect x="-140" y="230" width="280" height="70" rx="35" fill="{LIME}" stroke="#111" stroke-width="5"/>'
            f'<text y="278" {FONT} font-size="34" text-anchor="middle" fill="#111">PEDIR COCHE</text></g>')


def s0(t, a, W, D):  # hook: two scooters meeting, "2008" big from frame 0
    return (scooter(300 + 30 * math.sin(t * 2), 1450, 1.1, RED, t=t, rider=GUY, mouth=a if a > 0.05 else None)
            + scooter(780 - 30 * math.sin(t * 2), 1450, 1.1, CYAN, flip=True, t=t, rider=GIRL, face="shock")
            + badge(540, 1760, ease((t - wt(W, "app", D * 0.7)) / 0.3), "¿UNA APP?", fill=PINK, ink="#fff", fs=70,
                    rot=-3))


def s1(t, a, W, D):  # the viral GTA 4 clip
    k = ease((t - wt(W, "hermanos", D * 0.7)) / 0.3)
    return (scooter(300, 1300, 1.0, RED, t=t, rider=GUY, face="joy", mouth=a if a > 0.05 else None)
            + scooter(780, 1300, 1.0, LIME, flip=True, t=t, rider=GIRL, face="shock")
            + badge(540, 760, ease((t - wt(W, "viral", D * 0.2)) / 0.4), "VÍDEO VIRAL · 2008", fill=CYAN, fs=56, rot=2)
            + badge(540, 1650, k, "¡HERMANOS DE ESCÚTER!", fill=GOLD, fs=54, rot=-4 + 2 * math.sin(t * 8)))


def s2(t, a, W, D):  # the GTA 6 app that brings your car
    k = ease((t - wt(W, "Bros", D * 0.8)) / 0.4)
    c = ease((t - wt(W, "coche", D * 0.55)) / 0.6)
    return (phone(330, 1050, 0.9, k, t)
            + car(1300 - 520 * c, 1650, 0.75, color=GOLD, kind="sport", flip=True, wheel_rot=t * 400)
            + badge(760, 700, c, "TE TRAE EL COCHE", fill=LIME, fs=48, rot=3))


def s3(t, a, W, D):  # Rockstar already did it in GTA 5
    k = ease((t - wt(W, "jugadores", D * 0.55)) / 0.4)
    return (scooter(540, 1250, 1.2, "#f77f00", t=t, rider=dict(skin="tan", hair="curly", haircol="#111",
                                                               shirt="#4df3ff", pants="#3d405b"),
                    face="shock", mouth=a if a > 0.05 else None)
            + badge(540, 720, ease((t - wt(W, "comentado", D * 0.1)) / 0.4), "ROCKSTAR NO LO COMENTA", fill="#fff",
                    fs=50, rot=-2)
            + badge(540, 1640, k, "LO VIERON LOS JUGADORES", fill=GOLD, fs=50, rot=3))


def s4(t, a, W, D):  # CTA, loops back to the two scooters
    return (scooter(540, 1300, 0.9, RED, t=t, rider=GUY)
            + badge(540, 680, 1.0, "¿TE ACORDABAS?", fs=60, rot=4 * math.sin(t * 2))
            + person(190, 1720, 0.5, hands=((-170, -60), (170, -60)), **GIRL)
            + person(890, 1720, 0.5, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GUY))


SCENES = [
    dict(bg=bg_neon_city(36), fn=s0, big="2008", h="GTA 6 convirtió un meme en una app", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s1, h="GTA 4, 2008", sub="Un vídeo viral"),
    dict(bg='<rect width="1080" height="1920" fill="#1d3557"/>', fn=s2, h="GTA 6, 2026", sub="La app del coche"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s3, h="¿Guiño de Rockstar?", sub="Lo vieron los jugadores"),
    dict(bg=bg_beach_sunset(), fn=s4, h="¿Te acordabas?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6 convirtió un meme de 2008 en una app",
    thumb="#36 2008",
    description="GTA 6 convirtió un meme de 2008 en una app: la app del móvil que te trae el coche se llama "
                "\"Scooter Bros\", como el vídeo viral de GTA 4 en el que un jugador en escúter le grita a otro "
                "\"¡hermanos de escúter!\". Lo cuenta Kotaku. Easter egg "
                "#36 de la serie. Sin spoilers. Arte propio, sin capturas ni personajes del juego.\n"
                "#shorts #gta6 #eastereggs #gtavi #gta4",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "Scooter Bros", "scooter brothers", "GTA 4 meme", "GTA 4",
          "GTA 6 secretos", "easter eggs GTA 6", "Rockstar Games"],
    made_for_kids=False,
    pinned="¿Te acordabas del meme? Sí o no en los comentarios. Mañana, el #37. Y si te gustan las bromas de "
           "Rockstar, mira el #35: GTA 6 vende «remasters de los remakes».",
    related="Easter egg #35: remasters de los remakes (0035-remaster-del-remake), la otra broma de Rockstar de hoy",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0034", "consultado 2026-12-24"),
    ("La app del móvil que trae tu coche registrado se llama Scooter Bros",
     "Kotaku (kotaku.com/gta-6s-car-management-app-is-connected-to-an-18-year-old-gta-4-meme-2000757517); GameStar "
     "(gamestar.de/artikel/gta-6-scooter-brothers,3462485.html); avance de Edge (de segunda mano)",
     "consultado 2026-12-24 por resúmenes de búsqueda"),
    ("El nombre viene de un vídeo viral de GTA 4 (2008) en el que un jugador en escúter grita 'scooter brothers' a otro",
     "Kotaku ('18-year-old GTA 4 meme'); GameStar ('18 Jahre altes Meme'); también Digital Citizen, Mezha",
     "consultado 2026-12-24"),
    ("Trevor en GTA 5: QUITADO del guion (no está en dos medios serios)", "-", "descartado"),
    ("NO usados: nombre del streamer/podcast (persona real), visitas del vídeo, precios y Premium, misión de "
     "desbloqueo, anuncio de tele (solo TheGamer), repartidor que se va en escúter (solo Edge de segunda mano)",
     "persona real o una sola fuente", "descartado"),
]
