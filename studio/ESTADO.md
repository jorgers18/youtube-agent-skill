# Estado del estudio

Actualizado por el director y los agentes. Fases: idea → guion → verificación → escenas → producción → revisión humana → publicado.

**Semana 1 (30/11/2026)**: el dueño pidió primero UN vídeo por canal para dar el visto bueno al estilo. El resto
de la semana queda en espera hasta ese visto bueno.

| Vídeo | Canal | Fase | Necesita del dueño |
|-------|-------|------|--------------------|
| deportes/0001-sukur | deportes | **revisión humana** | ver y escuchar `out/video.mp4`; ¿publicar? (récord de 11 s comprobado: sigue vigente tras el Mundial 2026; el gol más rápido de 2026 fue a los ~64 s) |
| infantil/0001-ranas | infantil | archivado (dato para niños mayores) | — |
| infantil/0002-sonidos | infantil | **revisión humana** (voz de cuentacuentos, 2-5 años) | ver y escuchar; ¿publicar? (marcar "contenido para niños") |
| gta6/0001-vice-city | gta6 | **listo para revisión** (verificado 30/11/2026; check.json correcto; 23,4 s) · `out/video.mp4`, `out/upload.md`, copia en `zips/gta6_0001-vice-city.mp4` | ver y escuchar (sobre todo cómo suenan "GTA seis" y "Vice City"); dura 23,4 s, algo menos que los 25-35 s de la biblia; ¿vale el chip OFICIAL aunque "inspirada en Miami/Florida" lo diga la prensa y no Rockstar?; ¿ship it? |
| deportes/0002-pele | deportes | guion verificado 30/11/2026, **en espera del visto bueno** (sin escenas revisadas ni producir) | visto bueno al estilo de los pilotos |
| deportes/0003-klose | deportes | guion verificado y **corregido** 30/11/2026, **en espera del visto bueno** | visto bueno al estilo de los pilotos |
| deportes/0004-dos-balones | deportes | guion verificado 30/11/2026, **en espera del visto bueno** | visto bueno al estilo de los pilotos |
| infantil/0003 | infantil | **en espera del visto bueno** (sin crear; candidata: contamos hasta 5 con conejitos) | visto bueno al estilo del piloto 0002-sonidos |
| gta6/0002 | gta6 | **en espera del visto bueno** (sin crear; candidata: ya a la venta en PS5/Xbox, PC sin anunciar) | visto bueno al estilo del piloto |

## Verificación de la semana 1
- **0003-klose**: el dato "Klose, récord de 16 goles" ya NO es vigente. En el Mundial 2026 Mbappé acabó con 22 y Messi con 21.
  El guion se reescribió: cuenta cómo lo batió en el 7-1 y que su récord duró doce años (2014-2026).
- **0004-dos-balones**: confirmado (Sky Sports, WION, theScore): un tiempo con el balón de cada selección. Las fuentes no
  coinciden en quién lo decidió (FIFA, el árbitro o un sorteo), así que el guion no lo dice.
- **0002-pele**: todo confirmado (Guinness, FIFA, 11v11, History.com). Sigue siendo el goleador más joven de una final.
- **gta6/0001-vice-city**: Leonida y Vice City son oficiales (Rockstar). Que se inspiren en Florida y Miami lo dice la prensa,
  no Rockstar literalmente: se deja con el chip OFICIAL pero queda anotado en `facts`.
- **gta6/0001-vice-city (producción)**: la voz decía "cara seis" y "Bisse City"; se reescribieron las frases en fonética ("Ge te a", "Vais Síti") y se alargaron (de 19,8 s a 23,4 s). Regla añadida en `channels/gta6/CANAL.md`.
- **gta6**: las cifras de ventas del lanzamiento no coinciden entre fuentes; no se usan.

- **4/12 8:00** entregado: deportes/0004-dos-balones, infantil/0006-cuerpo, gta6/0005-record-trailer (cifras de Rockstar vía prensa; rockstargames.com bloqueado).

- **4/12 17:00** entregado ~18:45: deportes/0006-trece-goles, infantil/0007-dientes, gta6/0006-seis-regiones. Retraso: el bucle de espera usaba `pgrep -f "make.py all"`, que se encontraba a sí mismo. Producir en cadena con un solo comando, sin esperas por pgrep.

- **5/12 8:00** entregado: deportes/0007-dinamarca-92, infantil/0008-juguetes, gta6/0007-dos-retrasos.

- **5/12 17:00** entregado: deportes/0008-perro-pickles, infantil/0009-naranja, gta6/0008-jason-y-lucia.

- **6/12 8:00** entregado: deportes/0009-milagro-berna, infantil/0010-grande-pequeno, gta6/0009-caiman-florida (primer Easter egg).

- **6/12** pilotos entregados: curiosidades/0001-pulpo-tres-corazones, historias/0001-mensaje-de-manana-cap1 (serie "Mensaje de mañana", 7 capítulos). Pendientes del visto bueno.

- **6/12 17:00** entregado (4 canales): deportes/0010-jeque-kuwait, gta6/0010-cartel-calzoncillos, curiosidades/0002-venus-dia-ano, historias/0002 cap 2.

- **7/12 8:00** entregado: deportes/0011-149-a-cero, gta6/0011-phil-trailer2, curiosidades/0003-bebe-300-huesos, historias/0003 cap 3.

- **7/12 17:00** entregado: deportes/0012-portero-goleador, gta6/0012-leonida-man, curiosidades/0004-ketchup-medicina, historias/0004 cap 4.

- 8/12 8:00: entregados deportes 0013-leicester-5000, gta6 0013-red-dead-billetes, curiosidades 0005-cleopatra-luna-piramides, historias cap 5.

- 8/12 17:00: entregados deportes 0014-gol-de-nayim, gta6 0014-telefonos-trailer, curiosidades 0006-wombat-caca-cubos, historias cap 6.

- 9/12 15:00: entregados deportes 0015-cuello-roto, gta6 0015-portal-vice-city, curiosidades 0007-rayo-mas-caliente-que-sol, historias cap 7 (final de "Mensaje de mañana").

- 10/12 15:00: entregados deportes 0016-pito-zico, gta6 0016-bigfoot-pantano, curiosidades 0008-platano-baya-fresa-no, historias "Planta 13" cap 1 (serie nueva).

- 11/12 15:00: entregados deportes 0017-padre-hijo, gta6 0017-huevo-torre, curiosidades 0009-astronautas-crecen-espacio, historias "Planta 13" cap 2.

- 12/12 15:00: entregados deportes 0018-tres-amarillas, gta6 0018-perro-moto-agua, curiosidades 0010-microondas-chocolatina, historias "Planta 13" cap 3.

- 13/12 15:00: entregados deportes 0019-maracanazo, gta6 0019-tortugas-alcantarilla, curiosidades 0011-tiburones-mas-antiguos-que-arboles, historias "Planta 13" cap 4.

- 14/12 15:00: entregados deportes 0020-escorpion, gta6 0020-gorras-mario, curiosidades 0012-francia-mas-husos-horarios, historias "Planta 13" cap 5.

- 15/12 15:00: entregados deportes 0021-tres-penaltis, gta6 0021-barco-michael, curiosidades 0013-himno-espana-sin-letra, historias "Planta 13" cap 6.

- 16/12 15:00: entregados deportes 0022-servilleta-messi, gta6 0022-ovni-abduccion, curiosidades 0014-caballito-mar-papa-embarazado, historias "Planta 13" cap 7 (final).

- 17/12 15:00: entregados deportes 0023-ovacion-ronaldinho, gta6 0023-casa-dexter, curiosidades 0015-primer-bug-polilla, historias "Radio Somonte" cap 1 (serie nueva).

- 18/12 15:00 entregado: deportes 0024-primera-roja, gta6 0024-sombrero-vaquero, curiosidades 0016-jingle-bells-espacio, historias 0016 Radio Somonte cap 2.

- 19/12 15:00 entregado (primer día con 8 vídeos, A y B): deportes 0025-0026, gta6 0025-0026, curiosidades 0017-0018, historias Radio Somonte caps 3-4.

- 20/12 15:00 entregado (8): deportes 0027-0028, gta6 0027-0028, curiosidades 0019-0020, historias Radio Somonte caps 5-6.

- 21/12 15:00 entregado (8 + recopilación Radio Somonte completa): deportes 0029-0030, gta6 0029-0030, curiosidades 0021-0022, historias 0021 final Radio Somonte y 0022 El último tren cap 1.

- 22/12 15:00 entregado (8): deportes 0031-0032, gta6 0031-0032, curiosidades 0023-0024, historias El último tren caps 2-3.

- 23/12 15:00 entregado (8, primera tanda con la fórmula viral §11 y historias completas): deportes 0033 y 0035, gta6 0033-0034, curiosidades 0025-0026, historias 0025 final tren y 0026 ventana piso 9. Fútbol: 44 suscriptores (32 el 22/12).

- 24/12 15:00 entregado (8 + 4 recopilaciones: fútbol 0025-0035, GTA 0025-0034, curiosidades 0017-0026, El último tren completa). Fútbol 44 suscriptores.

- 25/12 15:00 entregado (8): deportes 0039-0040, gta6 0037 + Garaje ep0, curiosidades 0029 + Museo ep0, historias 0029 + Edificio ep0. Subs: fútbol 45, GTA 30, Dato Loco 24, Historias 23.

- Regla del dueño (25/12): justo antes de mandar la tanda, volver a comprobar suscriptores y comentarios y actualizar los vídeos (COMUNIDAD.md, "Comprobación final").

- 26/12 15:00 entregado (8): deportes 0041 + Estadio ep2 césped, gta6 0039-0040, curiosidades 0031-0032, historias 0031-0032. Subs: fútbol 55, GTA 31, Dato Loco 38, Historias 27.

- 27/12 15:00 entregado (8): deportes 0043-0044, gta6 0041 + Garaje ep1, curiosidades 0033 + Museo ep1, historias 0033 + Edificio ep1. Subs: fútbol 67, GTA 32, Dato Loco 45, Historias 27.

- 28/12: tanda de 8 entregada. Subs: fútbol 71, GTA 32, Dato Loco 48, historias 27. Estadio = ESTADIO SANTIAGO.

- 29/12: tanda de 8 entregada. Subs: fútbol 72, GTA 33, Dato Loco 48, historias 27.

- 30/12: tanda de 8 entregada. Subs: fútbol 74, GTA 33, Dato Loco 48, historias 27.

- 31/12: tanda de 8 entregada (primera con calidad v4). Subs: fútbol 77, GTA 33, Dato Loco 48, historias 27.

- 01/01: tanda de 8 entregada. Subs: fútbol 79, GTA 33, Dato Loco 50 (sala 1 abierta), historias 27.

- 02/01: tanda de 8 entregada. Subs: fútbol 80, GTA 33, Dato Loco 50, historias 27.

## Plan semanal por defecto
3 deportes · 2 infantil · 2 GTA 6
