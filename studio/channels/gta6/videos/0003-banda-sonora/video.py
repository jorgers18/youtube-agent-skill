"""OFICIAL #3 — La música de GTA 6: el álbum oficial (34 temas, Rockstar + Atlantic, con el lanzamiento), la edición
deluxe sorpresa del 23-11-2026 (+23 temas = 57) y las seis primeras radios presentadas en el Newswire (8-10-2026).

Own art only: neon city, beach, generic people, generic vinyl discs, gift box and a car radio dial.
No logos, no footage, no song titles on screen (station names only as short text).
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "OFICIAL"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6, "Vais Síti" = Vice City, "efe eme" = FM. En pantalla y META, bien escrito.
    "¡La música de Ge te a seis ya no cabe en un disco: son cincuenta y siete temas nuevos!",
    "Rockstar y Atlantic Records sacaron el álbum oficial junto al juego, con treinta y cuatro temas inéditos.",
    "Y el veintitrés de noviembre llegó por sorpresa la edición deluxe, con veintitrés temas más.",
    "Dentro del juego, Rockstar presentó en octubre seis emisoras para conducir por Leonida.",
    "Flash efe eme pone pop, Cocoteo efe eme ritmos latinos y AfroBank, música africana.",
    "¿Cuál será tu emisora favorita? Cuéntamelo. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#1a120c", shirt="#ff7f50", pants="#264653", glasses=True)
GIRL = dict(skin="brown", hair="curly", haircol="#111", shirt="#4df3ff", pants="#3d0066")
PINK, CYAN, GOLD = "#ff4fd8", "#4df3ff", "#ffd60a"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def vinyl(x, y, r, rot=0, label=PINK, op=1.0):
    """Generic vinyl record (no artwork)."""
    grooves = "".join(f'<circle r="{r * f:.0f}" fill="none" stroke="#333" stroke-width="3"/>' for f in (0.85, 0.72, 0.6))
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f})" opacity="{op:.2f}"><circle r="{r}" fill="#111"/>{grooves}'
            f'<circle r="{r * 0.35:.0f}" fill="{label}"/><rect x="-6" y="{-r * 0.3:.0f}" width="12" height="{r * 0.18:.0f}" fill="#fff" opacity="0.6"/>'
            '<circle r="10" fill="#fff"/></g>')


def note(x, y, s=1.0, col="#fff"):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})"><ellipse cx="-20" cy="40" rx="28" ry="20" fill="{col}"/>'
            f'<rect x="4" y="-60" width="10" height="100" fill="{col}"/><path d="M14 -60 Q60 -40 50 0 Q44 -30 14 -30 Z" fill="{col}"/></g>')


def counter(x, y, n, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-190" y="-120" width="380" height="220" rx="40" fill="#14002b" stroke="{CYAN}" stroke-width="12"/>'
            f'<text y="70" {FONT} font-size="190" text-anchor="middle" fill="{GOLD}">{n}</text></g>')


def s0(t, a, W, D):  # records rain down and a counter climbs to 57 on "cincuenta"
    tc = wt(W, "cincuenta", D * 0.7)
    n = min(57, int(57 * t / max(0.5, tc)))
    recs = ""
    for i in range(6):
        k = ease((t - i * 0.25) / 0.5)
        if k > 0:
            recs += vinyl(170 + i * 150, 560 + 380 * k + (i % 2) * 60, 90, rot=t * 200 + i * 40, label=[PINK, CYAN, GOLD][i % 3])
    notes = "".join(note(120 + i * 280, 1340 - 40 * math.sin(t * 4 + i), 0.8, [PINK, CYAN][i % 2]) for i in range(4))
    pulse = 1.0 + (0.05 * math.sin(t * 10) if n >= 57 else 0)
    return (recs + counter(540, 1150, n, pulse) + notes
            + person(540, 1560, 0.7, face="joy" if t >= tc else "smile", pose="celebrate" if t >= tc else "stand",
                     mouth=a if a > 0.05 else None, **GUY))


def s1(t, a, W, D):  # a big spinning record (the album) with "34" stamped on "treinta"
    tt = wt(W, "treinta", D * 0.75)
    k = ease((t - tt) / 0.35) if t >= tt else 0
    disc = vinyl(560, 900, 300, rot=t * 120, label=PINK)
    stamp = (f'<g transform="translate(800,700) rotate(-12) scale({0.5 + 0.5 * k:.2f})" opacity="{k:.2f}">'
             f'<circle r="120" fill="{GOLD}" stroke="#fff" stroke-width="10"/>'
             f'<text y="45" {FONT} font-size="130" text-anchor="middle" fill="#14002b">34</text></g>') if k > 0 else ""
    return disc + stamp + person(260, 1500, 0.75, mouth=a if a > 0.05 else None, **GIRL)


def s2(t, a, W, D):  # a gift box opens on "sorpresa" and "+23" pops out with flying notes
    ts = wt(W, "sorpresa", D * 0.4)
    k = ease((t - ts) / 0.4) if t >= ts else 0
    lid_y = 900 - 80 * k
    box = (f'<g transform="translate(540,1080)"><rect x="-230" y="-150" width="460" height="300" rx="20" fill="{PINK}" stroke="#fff" stroke-width="10"/>'
           f'<rect x="-30" y="-150" width="60" height="300" fill="{GOLD}"/></g>'
           f'<g transform="translate({540 + 330 * k:.0f},{lid_y:.0f}) rotate({30 * k:.0f})"><rect x="-260" y="-40" width="520" height="80" rx="16" fill="{PINK}" stroke="#fff" stroke-width="10"/>'
           f'<rect x="-30" y="-40" width="60" height="80" fill="{GOLD}"/></g>')
    plus = (f'<text x="540" y="{1000 - 120 * k:.0f}" {FONT} font-size="{120 + 60 * k:.0f}" text-anchor="middle" fill="{CYAN}" '
            f'stroke="#14002b" stroke-width="8" paint-order="stroke" opacity="{k:.2f}">+23</text>') if k > 0 else ""
    notes = "".join(note(540 + (i - 2) * 160 * k, 900 - 300 * k - 60 * math.sin(t * 5 + i), 0.7, [CYAN, GOLD][i % 2]) for i in range(5)) if k > 0 else ""
    return box + notes + plus + person(860, 1520, 0.65, flip=True, face="joy" if k > 0 else "smile", mouth=a if a > 0.05 else None, **GUY)


def dial(x, y, freq, label, s=1.0):
    """Generic car-radio panel with a frequency needle and a station label."""
    nx = -200 + 400 * freq
    ticks = "".join(f'<line x1="{-200 + i * 40}" y1="-20" x2="{-200 + i * 40}" y2="{0 if i % 2 else 15}" stroke="#9aa" stroke-width="5"/>' for i in range(11))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-300" y="-170" width="600" height="340" rx="40" fill="#14002b" stroke="{PINK}" stroke-width="12"/>'
            f'<rect x="-240" y="-120" width="480" height="150" rx="16" fill="#0a2a33"/>{ticks}'
            f'<line x1="{nx:.0f}" y1="-110" x2="{nx:.0f}" y2="20" stroke="#e63946" stroke-width="8"/>'
            f'<text y="-50" {FONT} font-size="54" text-anchor="middle" fill="{CYAN}">{label}</text>'
            '<circle cx="-180" cy="100" r="40" fill="#2a1450" stroke="#fff" stroke-width="6"/>'
            '<circle cx="180" cy="100" r="40" fill="#2a1450" stroke="#fff" stroke-width="6"/></g>')


def s3(t, a, W, D):  # a car cruises the neon city; the radio counts up to 6 stations on "seis"
    ts = wt(W, "seis", D * 0.45)
    n = 0 if t < ts else min(6, 1 + int((t - ts) / 0.18))
    x = -350 + 1800 * (t / max(1.0, D + 0.3))
    lights = "".join(f'<circle cx="{540 + (i - 2.5) * 80:.0f}" cy="1290" r="26" fill="{GOLD if i < n else "#2a1450"}" stroke="#fff" stroke-width="5"/>' for i in range(6))
    return dial(540, 1010, (t / max(1.0, D)) % 1, "RADIO", 1.0) + lights + car(x, 1680, 0.9, color=CYAN, lights=True, wheel_rot=-t * 600)


def s4(t, a, W, D):  # the dial jumps between three stations, timed to their names; she bobs to the beat
    tf, tc, ta = wt(W, "flash", 0.0), wt(W, "cocoteo", D * 0.35), wt(W, "afrobank", D * 0.7)
    if t >= ta:
        label, f, col = "AfroBank FM", 0.8, GOLD
    elif t >= tc:
        label, f, col = "Cocoteo FM", 0.5, PINK
    else:
        label, f, col = "Flash FM", 0.2, CYAN
    bob = abs(math.sin(t * 7)) * 30
    notes = "".join(note(200 + i * 340, 1340 - 60 * math.sin(t * 5 + i), 0.8, col) for i in range(3))
    return dial(540, 1010, f, label, 1.05) + notes + person(540, 1560 - bob, 0.7, face="joy", mouth=a if a > 0.05 else None, **GIRL)


def s5(t, a, W, D):  # question + CTA: he points at the radio, she waves
    sway = 6 * math.sin(t * 3)
    return (note(540, 760 - 30 * math.sin(t * 4), 1.4, GOLD)
            + person(330, 1350, 0.9, tilt=sway, hands=((-170, -60), (170, -60)), **GUY)
            + person(770, 1350, 0.9, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(7), fn=s0, big="57", h="Temas nuevos", sub="La música de GTA 6"),
    dict(bg=bg_beach_sunset(), fn=s1, h="El álbum oficial", sub="Rockstar · Atlantic Records"),
    dict(bg=bg_neon_city(8), fn=s2, h="Edición deluxe", sub="23 de noviembre · +23 temas"),
    dict(bg=bg_neon_city(9), fn=s3, h="6 radios presentadas", sub="Newswire de Rockstar · octubre"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s4, h="Pop · Latino · Africana", sub="Flash FM · Cocoteo FM · AfroBank FM"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Tu emisora favorita?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="GTA 6 ya tiene 57 canciones nuevas (y estas radios)",
    thumb="¡57 TEMAS!",
    description="La música de GTA 6: Rockstar Games y Atlantic Records publicaron con el lanzamiento del juego GTA VI: The "
                "Album, con 34 temas inéditos, y el 23 de noviembre de 2026 la edición deluxe sorpresa con 23 temas más (57 en "
                "total). En el Newswire de Rockstar del 8 de octubre se presentaron las primeras emisoras del juego, como Flash FM "
                "(pop), Cocoteo FM (ritmos latinos) y AfroBank FM (música africana). Solo información oficial. "
                "#gta6 #gtavi #leonida #rockstar",
    tags=["GTA 6", "GTA VI", "música GTA 6", "radios GTA 6", "GTA VI The Album", "banda sonora GTA 6", "Leonida"],
    made_for_kids=False,
)

facts = [
    ("GTA VI: The Album, de Rockstar Games y Atlantic Records, con 34 temas originales, publicado junto al juego (19-11-2026)",
     "Rockstar/Atlantic, anuncio de septiembre 2026 (citado por Gematsu: gematsu.com/2026/09/grand-theft-auto-vi-the-album-announced; "
     "PSU: psu.com/news/grand-theft-auto-vi-the-album-features-34-tracks...); Yahoo/CBS8 ('Rockstar announces GTA VI: The Album', fecha 19 nov); GTAVice.net",
     "verificado 2026-12-03 por resúmenes de búsqueda (rockstargames.com no accesible desde la red del estudio). "
     "Algunas tiendas dan el 20-11: por eso la voz dice 'junto al juego' y no la fecha"),
    ("Edición deluxe sorpresa el 23-11-2026 con 23 temas más (57 en total)",
     "The Fader (thefader.com/2026/11/23/grand-theft-auto-vi-album-deluxe-slayyyter-tana-overmono); Stereogum; Paste Magazine; "
     "Rockstar Intel; página oficial rockstargames.com/VI/music", "verificado 2026-12-03"),
    ("Newswire de Rockstar del 8-10-2026 'The Music of Grand Theft Auto VI: In-Game Radio Stations' presenta seis emisoras: Flash FM, "
     "Cocoteo FM, Back Country Radio, AfroBank FM, The Chamber 106.6 y Dirty South Classics",
     "Rockstar Newswire (rockstargames.com/newswire/article/o3982oa93a23k4/...); comicbookco.com ('Rockstar Reveals GTA VI's First Radio Stations'); "
     "timesaver.gg; ResetEra (hilo de la noticia)", "verificado 2026-12-03 por resúmenes de búsqueda"),
    ("Géneros: Flash FM pop; Cocoteo FM latina (bachata, merengue, dembow, reguetón); AfroBank FM música africana (amapiano, 3-Step)",
     "Rockstar Newswire (citado); howtovideogame.com; timesaver.gg", "verificado 2026-12-03"),
    ("NO usados: número total de emisoras del juego final (21-22 según la fuente), nombres de artistas y canciones, "
     "banda sonora original de Justice (fecha sin confirmar por Rockstar)", "las fuentes no coinciden o no es dato oficial confirmado", "descartado"),
]
