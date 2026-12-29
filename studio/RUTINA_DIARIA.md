# Rutina diaria (desde el 19/12/2026: UNA tanda al día, arranca 13:23 y se entrega a las 15:00, hora de Madrid)

Objetivo: tener a las 15:00 (Madrid) los 8 vídeos del día (DOS por canal activo: "A" y "B") y mandárselos al dueño. Nunca publicar.
Todos siguen `studio/CRECIMIENTO.md`. Nombres: `zips/entregas/AAAA-MM-DD_15h_<Canal>_A.mp4` y `_B.mp4`.

1. **Preparar**: las tareas se ejecutan en la sesión principal del estudio (desde el 3/12/2026), que ya tiene acceso de
   escritura al repositorio y el entorno instalado en `STUDIO_HOME`. Rama `claude/youtube-agent-skill-plugin-wkqwx6` actualizada; `bash studio/setup.sh` (STUDIO_HOME por
   defecto `~/.studio`). Lee `CLAUDE.md` (normas del dueño), `studio/PROCESO.md`, `studio/CALENDARIO.md`, `studio/ESTADO.md`.
2. **Qué toca**: la fila de hoy y de tu tanda en `CALENDARIO.md` (haz `git pull` antes: la otra tanda puede haber
   cambiado cosas). Si no hay fila, elige la mejor idea pendiente de cada `ideas.md` sin repetir temas ya hechos.
3. **Por cada canal activo** (deportes → GTA 6 → curiosidades → historias; infantil PARADO desde el 6/12/2026), de uno en uno (máquina solo CPU):
   - Cola recomendada: `studio/engine/runq.sh <cola.txt>` procesa las carpetas que se van añadiendo a la cola, una a una, hasta una línea END.
   - Producción en cadena en UN solo comando en segundo plano (`make.py all A; make.py all B; make.py all C`). Nunca esperar con `pgrep -f "make.py"`: se encuentra a sí mismo y se queda colgado (pasó el 4/12/2026).
   - Si el `video.py` no existe, escríbelo siguiendo el `CANAL.md` y el vídeo de referencia del canal.
   - Verifica los datos (web, dos fuentes; GTA 6: solo Rockstar/Take-Two es OFICIAL). Si algo no se confirma,
     cambia de idea; no se entrega nada sin verificar.
   - `make.py preview` y revisa `out/preview.png`; luego `make.py all` (borra antes `build/tts` si la voz es antigua).
   - Revisa `out/check.json`; si una frase falla, `make.py tts <carpeta> <i>` y `make.py render <carpeta>`.
   - **Voces fijadas**: no tocar `voice` de ningún `channel.json`.
4. **Nombre del archivo (orden del dueño, 4/12/2026)**: nunca mandar "video.mp4". Copia cada vídeo a `zips/entregas/AAAA-MM-DD_HHh_Canal.mp4` (Canal = Futbol, Infantil o GTA6; p. ej. `2026-12-05_08h_Futbol.mp4`) y manda esa copia.
4. **Entregar en cuanto estén** (hacia la hora de la tanda): NO esperes a la hora exacta — la sesión se cierra al terminar el turno
   y la entrega se pierde (pasó el 2/12/2026). Manda los 3 `out/video.mp4` al dueño con SendUserFile
   y, en el mismo mensaje, para cada vídeo: canal, **título**, **descripción** (lista para copiar), **etiquetas** y si es
   "contenido para niños" (sacado de `META` / `out/upload.md`). Nada más, salvo algo que deba comprobar.
   Si alguno no está, manda los que haya y di en una línea cuál falta y por qué.
5. **Cerrar**: marca el día como "entregado" en `CALENDARIO.md`, añade filas para que siempre haya 2 días (4 tandas)
   planificados, actualiza `ESTADO.md` e `ideas.md`, commit + push a la rama.

## Orden del dueño (28/12): el mensaje de entrega lleva TODO el texto
Por cada vídeo, en el mismo mensaje que los vídeos y en bloques de código para copiar: título, descripción COMPLETA, etiquetas y comentario fijado (tal cual de `out/upload.md`), más la hora. Nunca mandar solo una tabla resumen.
