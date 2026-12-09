"""EASTER EGG #15 — El portal secreto de GTA 6 que te lleva al Vice City de 2002 (dentro del juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores (el youtuber Memeio, tras unos tres días) resolvieron
un Easter egg en el juego: se enciende una tele en lo alto de la torre de radio de Badger R&D (Key Lento) que muestra un
logo del club Malibu; luego hay que visitar en orden 12 subestaciones eléctricas de LPL cuyas letras forman el truco de
Vice City "life is passing me by"; de noche (19:00-06:00), en el Reactor 2 de la central de Turtlehead Beach, se abre un
portal a una versión con gráficos de PS2 del club Malibu. Recompensa: la camisa hawaiana azul de Tommy Vercetti y una
moto. Prensa: VGC (noticia + guía), Dot Esports (también Nerdist, Notebookcheck, 80.lv). Rockstar no lo ha comentado:
se dice en voz que lo encontraron los jugadores. No es un tráiler ni spoiler de la historia.

Own art only: a generic radio tower with a TV we draw, generic grey electrical boxes with big letters, a swirl portal,
a blocky "retro" club drawn by us (no Malibu logo, no game character), a generic blue Hawaiian shirt and a generic
chopper bike. Narrators: the channel's generic hosts (0007-0014). No logo, screenshot, game character or real person.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Vais Síti" = Vice City; "Rocstar" = Rockstar.
    "¡Ge te a seis esconde un portal secreto que te lleva al Vais Síti de hace más de veinte años!",
    "Lo encontraron los jugadores. Todo empieza encendiendo una tele en lo alto de una torre de radio.",
    "Luego hay que visitar doce subestaciones eléctricas en orden. Sus letras forman un truco del Vais Síti original.",
    "De noche, junto a un reactor, se abre el portal... y apareces en un club con gráficos de dos mil dos.",
    "Al volver te llevas una camisa hawaiana azul y una moto. Rocstar no ha dicho nada oficial.",
    "¿Lo has encontrado ya? Cuéntamelo en comentarios. ¡Sígueme para más secretos de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, RED, GREEN, BLUE = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653", "#3a86ff"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
WORD = "LIFEISPASSINGMEBY"  # 17 letters; we show 12 boxes with the first letters as a teaser


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def portal(x, y, s, t):
    """Swirling portal drawn by us."""
    if s <= 0:
        return ""
    rings = "".join(f'<ellipse rx="{300 - i * 45}" ry="{420 - i * 60}" fill="none" stroke="{(CYAN, PINK, GOLD)[i % 3]}" '
                    f'stroke-width="{22 - i * 2}" stroke-dasharray="{90 + i * 20} 40" '
                    f'transform="rotate({(t * (80 + i * 40) * (1 if i % 2 else -1)) % 360:.0f})" opacity="{0.95 - i * 0.1:.2f}"/>'
                    for i in range(6))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<ellipse rx="320" ry="440" fill="#7b2cbf" opacity=".35"/><ellipse rx="120" ry="170" fill="#fff" opacity=".8"/>'
            f'{rings}</g>')


def tower(x, y, s, tv=0.0, t=0.0):
    """Generic lattice radio tower with a small TV on top (our drawing)."""
    if s <= 0:
        return ""
    lat = "".join(f'<line x1="{-120 + i * 12}" y1="{600 - i * 80}" x2="{120 - (i + 1) * 12}" y2="{600 - (i + 1) * 80}" '
                  f'stroke="#adb5bd" stroke-width="8"/>' for i in range(8))
    blink = 0.4 + 0.6 * (math.sin(t * 6) > 0)
    scr = (f'<rect x="-75" y="-95" width="150" height="100" rx="8" fill="{PINK}" opacity="{tv:.2f}"/>'
           f'<text y="-30" {FONT} font-size="44" text-anchor="middle" fill="#fff" opacity="{tv:.2f}">CLUB</text>')
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<path d="M-130 600 L-20 -40 L20 -40 L130 600" fill="none" stroke="#ced4da" stroke-width="14"/>{lat}'
            f'<circle cx="0" cy="-260" r="16" fill="{RED}" opacity="{blink:.2f}"/>'
            f'<line x1="0" y1="-250" x2="0" y2="-120" stroke="#ced4da" stroke-width="10"/>'
            f'<rect x="-95" y="-120" width="190" height="140" rx="14" fill="#343a40" stroke="#111" stroke-width="8"/>{scr}</g>')


def box(x, y, s, letter, on=0.0):
    """Generic grey electrical substation box with a big painted letter."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-80" y="-90" width="160" height="180" rx="10" fill="#6c757d" stroke="#111" stroke-width="6"/>'
            f'<path d="M-15 -70 L10 -70 L-5 -30 L20 -30 L-20 30 L-8 -15 L-28 -15 Z" fill="{GOLD}" opacity=".8"/>'
            f'<text y="75" {FONT} font-size="80" text-anchor="middle" fill="{CYAN if on > 0.5 else "#fff"}">{letter}</text>'
            f'<circle cx="55" cy="-65" r="12" fill="{GREEN if on > 0.5 else RED}"/></g>')


def retro_club(k, t):
    """Blocky low-poly club drawn by us: big pixels, pink and teal, no logo."""
    if k <= 0:
        return ""
    o = [f'<g opacity="{k:.2f}">',
         '<rect x="140" y="560" width="800" height="520" fill="#2b2d42"/>',
         f'<rect x="140" y="500" width="800" height="80" fill="{PINK}"/>',
         f'<text x="540" y="560" {FONT} font-size="60" text-anchor="middle" fill="#fff">CLUB</text>']
    for i in range(8):
        for j in range(4):
            on = (i + j + int(t * 4)) % 3 == 0
            o.append(f'<rect x="{170 + i * 96}" y="{620 + j * 110}" width="80" height="80" '
                     f'fill="{(CYAN if (i + j) % 2 else PINK) if on else "#3d405b"}"/>')
    o.append('</g>')
    return "".join(o)


def shirt(x, y, s):
    if s <= 0:
        return ""
    flowers = "".join(f'<circle cx="{cx}" cy="{cy}" r="22" fill="#fff" opacity=".9"/>'
                      for cx, cy in ((-110, -40), (60, -80), (-30, 60), (110, 40), (-120, 130), (60, 150)))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<path d="M-90 -170 L-250 -90 L-190 20 L-150 0 L-150 200 L150 200 L150 0 L190 20 L250 -90 L90 -170 '
            f'L40 -120 L-40 -120 Z" fill="{BLUE}" stroke="#111" stroke-width="8"/>{flowers}'
            f'<line x1="0" y1="-120" x2="0" y2="200" stroke="#111" stroke-width="5"/></g>')


def bike(x, y, s, t):
    """Generic chopper motorbike (no brand)."""
    if s <= 0:
        return ""
    r = -t * 500
    wheel = lambda cx: (f'<g transform="translate({cx},60) rotate({r:.0f})"><circle r="70" fill="#111"/>'
                        f'<circle r="40" fill="#adb5bd"/><rect x="-4" y="-40" width="8" height="80" fill="#111"/></g>')
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">{wheel(-200)}{wheel(210)}'
            f'<path d="M-200 60 L-60 -20 L80 -20 L210 60" fill="none" stroke="#adb5bd" stroke-width="14"/>'
            f'<ellipse cx="0" cy="-40" rx="110" ry="40" fill="{RED}"/>'
            f'<rect x="-40" y="-60" width="80" height="20" fill="#fff"/>'
            f'<line x1="140" y1="-140" x2="210" y2="60" stroke="#adb5bd" stroke-width="12"/>'
            f'<line x1="100" y1="-150" x2="180" y2="-150" stroke="#111" stroke-width="12"/></g>')


def s0(t, a, W, D):  # hook: neon city, portal opens, hosts shocked
    k = ease((t - wt(W, "portal", D * 0.3)) / 0.5)
    q = ease((t - wt(W, "veinte", D * 0.8)) / 0.3)
    return (portal(540, 900, 0.9 * k, t)
            + badge(540, 1420, q, "¿VICE CITY 2002?", fill=PINK, ink="#fff", rot=-5, fs=64)
            + person(220, 1760, 0.4, face="shock" if k > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(860, 1760, 0.4, flip=True, face="shock" if q > 0.5 else "smile", **GIRL))


def s1(t, a, W, D):  # radio tower, TV switches on
    k = ease(t / 0.5)
    tv = ease((t - wt(W, "tele", D * 0.6)) / 0.3)
    return (f'<rect x="0" y="1500" width="1080" height="420" fill="#1b4332"/>'
            + tower(560, 880, 1.0 * k, tv=tv, t=t)
            + badge(540, 1380, tv, "TORRE DE RADIO", fill=CYAN, fs=58, rot=-3)
            + person(180, 1840, 0.3, face="smile", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170, -160)), **GIRL))


def s2(t, a, W, D):  # 12 boxes light up one by one
    st = wt(W, "doce", D * 0.25)
    n = max(0, min(12, int((t - st) * 5))) if t > st else 0
    g = ease((t - wt(W, "truco", D * 0.75)) / 0.3)
    out = ""
    for i in range(12):
        bx, by = 190 + (i % 4) * 233, 660 + (i // 4) * 220
        out += box(bx, by, ease((t - i * 0.05) / 0.3), WORD[i], on=1.0 if i < n else 0.0)
    return (out + badge(540, 1420, g, "UN TRUCO DE 2002", fill=GOLD, fs=60, rot=3)
            + person(860, 1830, 0.32, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-185, -110), (185, -110)), **GUY))


def s3(t, a, W, D):  # night reactor: portal then blocky retro club
    p = ease((t - wt(W, "portal", D * 0.35)) / 0.4)
    c = ease((t - wt(W, "club", D * 0.65)) / 0.4)
    moon = '<circle cx="880" cy="260" r="80" fill="#f8f9fa" opacity=".9"/>'
    return (moon + portal(540, 820, 0.8 * p * (1 - c), t) + retro_club(c, t)
            + badge(540, 1300, c, "GRÁFICOS DE 2002", fill=PINK, ink="#fff", fs=60, rot=-3)
            + person(220, 1830, 0.32, face="shock", mouth=a if a > 0.05 else None, **GIRL))


def s4(t, a, W, D):  # rewards: shirt and bike, "sin confirmar"
    sh = ease((t - wt(W, "camisa", D * 0.3)) / 0.35)
    bk = ease((t - wt(W, "moto", D * 0.5)) / 0.35)
    r = ease((t - wt(W, "oficial", D * 0.8)) / 0.3)
    return (shirt(540, 700, 1.0 * sh) + bike(540 + 60 * (1 - bk), 1080, 1.3 * bk, t)
            + badge(540, 1400, r, "ROCKSTAR NO LO COMENTA", fill="#fff", fs=46, rot=2)
            + person(540, 1820, 0.34, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-185, -110), (185, -110)), **GUY))


def s5(t, a, W, D):  # beach CTA
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 1150, 1.0, "¿LO HAS ENCONTRADO?", fs=58, rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(45), fn=s0, big="🌀", h="Portal secreto", sub="Easter egg de GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#0b2545"/>', fn=s1, h="Empieza en una torre", sub="Lo hallaron los jugadores"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s2, h="12 subestaciones", sub="En orden"),
    dict(bg='<rect width="1080" height="1920" fill="#03045e"/>', fn=s3, h="De noche, el portal", sub="Vice City retro"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s4, h="El premio", sub="Camisa y moto"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Lo tienes ya?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="El portal secreto de GTA 6 que te lleva a 2002 #shorts",
    thumb="PORTAL A 2002",
    description="Los jugadores de Grand Theft Auto VI han resuelto uno de sus Easter eggs más elaborados: una tele en "
                "lo alto de una torre de radio, doce subestaciones eléctricas cuyas letras forman un truco del Vice "
                "City original y, de noche, un portal junto a un reactor que te lleva a un club con gráficos de la "
                "época de PS2. Al volver te llevas una camisa hawaiana azul y una moto. Lo descubrió un youtuber y lo "
                "cuentan medios como VGC y Dot Esports; Rockstar Games no lo ha comentado. Arte propio, sin capturas ni "
                "personajes del juego. #gta6 #gtavi #vicecity #eastereggs #secretos",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 portal", "GTA 6 Vice City 2002", "GTA 6 secretos",
          "easter eggs GTA 6", "GTA 6 camisa Tommy", "Vice City", "GTA 6 curiosidades", "GTA 6 subestaciones"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "Al Jazeera, 'Grand Theft Auto VI launches to rave reviews after 13-year wait' (aljazeera.com/news/2026/11/19/...); "
     "ideas.md #2 (Take-Two, resultados 09-11-2026)", "consultado 2026-12-09 por resumen de búsqueda"),
    ("Easter egg en el juego: tele en la torre de radio de Badger R&D (Key Lento) -> 12 subestaciones LPL en orden, "
     "cuyas letras forman el truco de Vice City 'life is passing me by' -> Reactor 2 (Turtlehead Beach) de 19:00 a 06:00 "
     "-> portal a un club Malibu con gráficos de PS2; recompensa: camisa hawaiana azul de Tommy Vercetti y una moto",
     "VGC, 'One of GTA 6's most elaborate Easter eggs has been solved' y guía 'GTA 6: Full Vice City retro easter egg "
     "walkthrough, all rewards' (videogameschronicle.com); Dot Esports, 'GTA 6 player discovers portal back to 2002's "
     "Vice City' (dotesports.com/gta/news/gta-6-portal-vice-city-easter-egg-tommy-vercetti-time-travel); también Nerdist, "
     "Notebookcheck, 80.lv", "consultado 2026-12-09 por resúmenes de búsqueda (webs no accesibles desde la sesión)"),
    ("Lo descubrió el youtuber Memeio (unos tres días siguiendo los tendidos eléctricos); Rockstar no lo ha comentado",
     "Dot Esports (pie de imagen 'via Memeio'); Toy People; resúmenes de búsqueda", "consultado 2026-12-09"),
    ("NO usados: número exacto de días (3 o 4 según medio), nombre/modelo de la moto (difiere entre medios), personaje "
     "que aparece en el club, pasos detallados de botones, cualquier filtración", "prensa", "descartado"),
]
