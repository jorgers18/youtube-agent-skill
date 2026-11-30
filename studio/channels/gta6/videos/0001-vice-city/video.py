"""OFICIAL #1 — GTA 6 vuelve a Vice City (inspirada en Miami), en el estado de Leonida (inspirado en Florida).

Pilot for the GTA 6 channel: own art only (neon city, beach, generic people and cars), no logos or game footage.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "OFICIAL"

LINES = [
    # Voz con ortografía fonética: "Ge te a" = GTA, "Vais Síti" = Vice City (en pantalla van bien escritos).
    "¡Ge te a seis vuelve a una ciudad que muchos jugadores ya conocen muy bien!",
    "Se llama Vais Síti, y está inspirada en la ciudad de Miami.",
    "Ya salió en Ge te a Vais Síti, en el año dos mil dos. ¡Hace más de veinte años!",
    "Pero ahora forma parte de un estado entero: Leonida, inspirado en Florida.",
    "¿Qué zona de Leonida quieres explorar primero? ¡Cuéntamelo en los comentarios!",
    "Sígueme para más noticias de Leonida.",
]

GUY = dict(skin="tan", hair="short", haircol="#1a120c", shirt="#ff7f50", pants="#264653", glasses=True)
GIRL = dict(skin="brown", hair="curly", haircol="#111", shirt="#4df3ff", pants="#3d0066")


def s0(t, a, W, D):  # sports car drives in with lights, driver talks
    x = 1500 - 960 * ease(t / 1.0)
    return car(x, 1720, 1.0, color="#ff4fd8", lights=True, wheel_rot=-t * 600) + person(250, 1250, 0.85, mouth=a if a > 0.05 else None, **GUY)


def s1(t, a, W, D):  # on "Miami": both turn to the camera, she points up
    tm = wt(W, "miami", D * 0.7)
    point = ((-150, 240), (175, -140)) if t >= tm else None
    return (person(330, 1300, 0.95, mouth=a if (a > 0.05 and t < tm) else None, **GUY)
            + person(770, 1300, 0.95, flip=True, face="joy" if t >= tm else "smile", mouth=a if (a > 0.05 and t >= tm) else None, hands=point, **GIRL))


def s2(t, a, W, D):  # retro 2002 badge pops on "dos mil dos"
    ty = wt(W, "dos", D * 0.6); k = ease((t - ty) / 0.35) if t >= ty else 0
    badge = (f'<g transform="translate(540,1180) scale({k:.2f}) rotate(-8)"><rect x="-260" y="-110" width="520" height="220" rx="30" fill="#ffe066" stroke="#111" stroke-width="10"/>'
             '<text x="0" y="45" font-family="DejaVu Sans" font-weight="bold" font-size="150" text-anchor="middle" fill="#ff4fd8" stroke="#111" stroke-width="6">2002</text></g>') if k > 0 else ""
    return badge + person(540, 1450, 0.8, mouth=a if a > 0.05 else None, **GUY)


def s3(t, a, W, D):  # map reveal on "Leonida": a simple peninsula outline grows
    tl = wt(W, "leonida", D * 0.5); k = ease((t - tl) / 0.6) if t >= tl else 0
    shape = ('<path d="M420 760 L700 740 L720 900 L760 1080 L820 1260 L800 1380 L740 1420 L690 1330 L640 1180 L560 1050 L470 950 Z" '
             'fill="#06d6a0" stroke="#fff" stroke-width="10" opacity="{:.2f}" transform="translate(540 1080) scale({:.2f}) translate(-540 -1080)"/>').format(k, 0.6 + 0.4 * k)
    star = f'<circle cx="770" cy="1300" r="{22 + 6 * math.sin(t * 8):.0f}" fill="#ff4fd8" stroke="#fff" stroke-width="6" opacity="{k:.2f}"/>'
    return shape + star + person(230, 1450, 0.7, mouth=a if a > 0.05 else None, **GIRL)


def s4(t, a, W, D):  # question to the audience: both shrug/think
    sway = 6 * math.sin(t * 3)
    return (person(330, 1300, 0.95, tilt=sway, hands=((-170, -60), (170, -60)), mouth=a if a > 0.05 else None, **GUY)
            + person(770, 1300, 0.95, flip=True, tilt=-sway, face="joy", **GIRL))


def s5(t, a, W, D):  # police car passes, lights flashing
    x = -400 + 1900 * (t / max(1.0, D + 0.9))
    flash = "#e63946" if int(t * 6) % 2 else "#3a86ff"
    return (car(x, 1720, 0.9, kind="police", wheel_rot=t * 600) + f'<circle cx="{x + 15:.0f}" cy="1570" r="40" fill="{flash}" opacity=".6"/>'
            + person(540, 1250, 0.85, face="joy", mouth=a if a > 0.05 else None, hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(1), fn=s0, h="GTA 6 vuelve a casa"),
    dict(bg=bg_beach_sunset(), fn=s1, big="VICE CITY", h="Inspirada en Miami"),
    dict(bg=bg_neon_city(2), fn=s2, h="Ya existía en", sub="GTA Vice City"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s3, big="Leonida", sub="Inspirado en Florida"),
    dict(bg=bg_beach_sunset(), fn=s4, h="¿Qué zona explorarías primero?"),
    dict(bg=bg_neon_city(3), fn=s5, h="Sígueme", sub="Más de Leonida cada semana"),
]

META = dict(
    title="GTA 6 vuelve a Vice City: esto es Leonida",
    thumb="DE VUELTA",
    description="GTA 6 regresa a Vice City, la ciudad inspirada en Miami, dentro del estado de Leonida, inspirado en Florida. "
                "Información oficial de Rockstar Games. #gta6 #gtavi #vicecity #leonida",
    tags=["GTA 6", "GTA VI", "Vice City", "Leonida", "Rockstar", "noticias GTA 6"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 está ambientado en el estado de Leonida e incluye Vice City",
     "Rockstar Games, descripción oficial del tráiler 1 ('heads to the state of Leonida, home to the neon-soaked streets of Vice City'); "
     "GameSpot (gamespot.com/articles/gta-6-trailer-2025-release/1100-6518649/); Gematsu (gematsu.com/2025/05/grand-theft-auto-vi-second-trailer-characters-and-places-detailed)",
     "verificado 2026-11-30"),
    ("Vice City está inspirada en Miami y Leonida en Florida",
     "AV Club (avclub.com/grand-theft-auto-6-trailer); WJLA (wjla.com ... florida-inspired-vice-city-leonida ...); Miami New Times",
     "verificado 2026-11-30 como dato de PRENSA: Rockstar no dice 'Miami' ni 'Florida' literalmente; es la lectura unánime de la prensa y del original de 2002"),
    ("GTA Vice City salió en 2002", "GameSpot (misma pieza: 'first appeared on 2002's Grand Theft Auto: Vice City'); Rockstar Games (catálogo)", "verificado 2026-11-30"),
    ("Contexto a 30-11-2026: GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S; sin versión de PC anunciada (el guion no lo menciona)",
     "Take-Two, resultados 2.º trimestre fiscal 2027 (09-11-2026); Guinness World Records (noviembre 2026); VGC guía PC", "verificado 2026-11-30"),
]
