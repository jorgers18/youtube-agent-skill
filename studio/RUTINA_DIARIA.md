# Rutina diaria (la ejecuta la tarea programada cada día a las 6:47, hora de Madrid)

Objetivo: tener a las 8:00 (Madrid) los 3 vídeos del día (uno por canal) y mandárselos al dueño. Nunca publicar.

1. **Preparar**: rama `claude/youtube-agent-skill-plugin-wkqwx6` actualizada; `bash studio/setup.sh` (STUDIO_HOME por
   defecto `~/.studio`). Lee `CLAUDE.md` (normas del dueño), `studio/PROCESO.md`, `studio/CALENDARIO.md`, `studio/ESTADO.md`.
2. **Qué toca**: la fila de hoy en `CALENDARIO.md`. Si no hay fila, elige la mejor idea pendiente de cada `ideas.md`.
3. **Por cada canal** (deportes → infantil → GTA 6), de uno en uno (máquina solo CPU):
   - Si el `video.py` no existe, escríbelo siguiendo el `CANAL.md` y el vídeo de referencia del canal.
   - Verifica los datos (web, dos fuentes; GTA 6: solo Rockstar/Take-Two es OFICIAL). Si algo no se confirma,
     cambia de idea; no se entrega nada sin verificar.
   - `make.py preview` y revisa `out/preview.png`; luego `make.py all` (borra antes `build/tts` si la voz es antigua).
   - Revisa `out/check.json`; si una frase falla, `make.py tts <carpeta> <i>` y `make.py render <carpeta>`.
   - **Voces fijadas**: no tocar `voice` de ningún `channel.json`.
4. **Entregar a las 8:00**: si acabas antes, espera hasta las 8:00 (Madrid) y manda los 3 `out/video.mp4` al dueño
   (archivo, sin explicaciones: una línea con el título de cada uno y, solo si hace falta, qué debe comprobar).
   Si alguno no está, manda los que haya y di en una línea cuál falta y por qué.
5. **Cerrar**: marca el día como "entregado" en `CALENDARIO.md`, añade una fila nueva para que siempre haya 3 días
   planificados, actualiza `ESTADO.md` e `ideas.md`, commit + push a la rama.
