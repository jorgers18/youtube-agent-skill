# El estudio

Un estudio de Shorts animados en español de España para tres canales de YouTube, llevado por agentes de Claude.
Tú decides y publicas; los agentes investigan, escriben, verifican y producen.

## Organigrama

```
                        TÚ (dueño)
           ve, escucha, dice "ship it", publica
                            │
                  director-estudio
     planifica la semana · reparte · controla calidad
                            │
     ┌──────────────────────┼──────────────────────┐
productor-deportes   productor-infantil     productor-gta6
 fútbol, 25-35 s      animales, 30-40 s      GTA 6, 25-35 s
     └──────────────────────┼──────────────────────┘
                       verificador
        datos con 2 fuentes · normas de YouTube · derechos
```

Los agentes están en `.claude/agents/`. En Claude Code se usan pidiéndoselo al director
("director-estudio, planifica la semana") o directamente a cada uno ("productor-infantil, haz el vídeo de los conejos").

## Canales

| Canal | Carpeta | Público | Voz |
|-------|---------|---------|-----|
| Fútbol en 30 segundos (provisional) | `channels/deportes/` | 14-40 años | castellana, animada |
| Animalitos Curiosos (provisional) | `channels/infantil/` | 3-8 años, **contenido para niños** | castellana, cálida y lenta |
| Leonida al Día (provisional) | `channels/gta6/` | 14-35 años | castellana, enérgica |

Cada canal tiene `CANAL.md` (biblia: tono, formato, reglas), `ideas.md` (lista de ideas), `channel.json` (voz y
colores) y `videos/` (un `video.py` por vídeo).

## Cómo se trabaja
- Las fases y reglas de producción: `PROCESO.md`.
- Dónde está cada vídeo: `ESTADO.md`.
- El motor: `engine/` (dibujos en `art.py`, animación en `core.py`, todo el proceso en `make.py`).
- Primera vez en una máquina o sesión: `bash studio/setup.sh`.

## Lo que el estudio NO hace
- **No publica.** No hay conexión con tu cuenta de YouTube; cada vídeo sale con `out/upload.md` (título,
  descripción, etiquetas y ajustes) para que lo subas tú.
- No usa material con derechos: ni clips, ni logotipos, ni música, ni personajes de terceros. Todo el arte es propio.
- No inventa datos: cada dato lleva dos fuentes y lo firma el verificador.
