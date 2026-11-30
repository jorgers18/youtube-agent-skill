# Proceso de producción

Cada vídeo pasa por estas fases, en este orden. Un vídeo no avanza de fase hasta cumplir la anterior.
El estado de cada vídeo se apunta en `studio/ESTADO.md`.

| # | Fase | Quién | Sale de la fase cuando… |
|---|------|-------|--------------------------|
| 1 | Idea | productor del canal | está en `ideas.md` con el dato y por qué engancha (usa `/yt-viral` para ver qué funciona) |
| 2 | Guion | productor | `video.py` tiene `LINES`, `META` y `facts` con dos fuentes por dato; gancho revisado con `/yt-script` y título con `/yt-package` |
| 3 | Verificación | **verificador** | cada dato de `facts` está comprobado o el guion se ha cambiado; cumple la biblia del canal (`CANAL.md`) |
| 4 | Escenas | productor | `SCENES` completo; `make.py preview` revisado mirando `out/preview.png` |
| 5 | Producción | productor | `make.py all` terminado sin errores; `out/check.json` coincide con el guion |
| 6 | Revisión humana | **tú** | has visto y escuchado `out/video.mp4` y has dicho "ship it" |
| 7 | Publicación | **tú** | subido a YouTube con los datos de `out/upload.md` |

**Nadie publica salvo tú.** Los agentes dejan el vídeo listo y el paquete de subida; la subida la haces tú.

## Cómo se hace un vídeo

```
studio/channels/<canal>/videos/<NNNN-slug>/video.py   # lo único que se escribe a mano
python3 studio/engine/make.py preview <carpeta>        # fotogramas de prueba -> out/preview.png
python3 studio/engine/make.py all <carpeta>            # voz + animación + comprobación + paquete
python3 studio/engine/make.py tts <carpeta> 3          # rehacer solo la frase 3 si suena mal
python3 studio/engine/make.py render <carpeta>         # volver a animar sin regenerar la voz
```

Primera vez en una máquina o sesión nueva: `bash studio/setup.sh` (5-10 min).

## Reglas para escribir `video.py`
Lee primero `studio/channels/deportes/videos/0001-sukur/video.py`: es el ejemplo de referencia.

- **Una frase por escena**, 50-100 caracteres. Números escritos en letra ("dos mil dos", "once").
  Nombres extranjeros escritos como se pronuncian en la voz ("Hakan Shukur"), y bien escritos en pantalla ("Şükür").
  Si escribes algo fonéticamente, añade en `channel.json` → `voice.aliases` cómo lo escribe Whisper
  (`"vice city": "vais síti"`) para que la comprobación no rechace las tomas buenas.
- Cada escena: fondo distinto (`bg`), y una función `fn(t, a, W, D)` que devuelve el SVG del primer plano:
  - `a` (volumen de la voz 0..1): úsalo como `mouth=a` en el personaje que "habla".
  - `wt(W, "palabra", por_defecto)`: el segundo en que se dice esa palabra. **Las acciones van atadas a palabras**
    (el balón sale cuando se dice "pierde", el marcador cambia con "tres"...).
  - Entradas con `ease()`, botes con `math.sin`, confeti con `confetti_fall`.
- Textos en pantalla cortos: `big` (número o año), `h` (titular), `sub` (etiqueta blanca).
- `META`: título (≤ 60 caracteres, con número o nombre), texto de portada (≤ 3 palabras, distinto del título),
  descripción con hashtags, etiquetas, `made_for_kids`.
- `facts`: lista de `(dato, fuentes, estado)`. Estado `verificado AAAA-MM-DD` solo lo escribe el verificador.

## Calidad mínima (si falla, no se entrega)
- `out/check.json`: lo que oye Whisper coincide con el guion (los números salen en cifras; es normal).
  Si una frase suena mal: `make.py tts <carpeta> <i>` y `make.py render <carpeta>`.
- La vista previa no tiene textos tapando caras ni personajes cortados por el borde.
- Duración 20-40 s.

## Voz
Chatterbox multilingüe clonando una referencia castellana (`$STUDIO_HOME/voices/ref_castellano.wav`), con los
ajustes de `channel.json`. Cada frase se transcribe con Whisper y se repite hasta que se oye entera, sin palabras
inventadas ni cortes. El audio lleva una marca de agua inaudible de IA (Perth): en YouTube se marca
"contenido alterado o sintético".
