# CAMBIOS — rama `mejora/historia-y-diseno`

Base: `53e42cd`. Solo cambios locales (nada subido). El detalle de los problemas del original está en [`REVISION.md`](REVISION.md).

## Objetivo
Que la aventura sea **fácil de llevar en mesa**, **teatral** y **coherente**: pocas reglas añadidas, voces de PNJ fuertes, dilemas, textos para leer en voz alta y guía de escena. Sistema: Kids on Bikes, tal cual.

## Historia (y por qué)
| Antes | Ahora |
|---|---|
| Kessler, villano de tebeo («batería biológica»). | Kessler **cree** que salva a la Margen Izquierda (el proyecto de B&W como futuro industrial de la Margen Izquierda; ofrece trabajo a los padres). Frase, tic, deseo y secreto. |
| Los PJ no se juegan nada. | Cada pregenerado tiene **vínculo con Alex, Quiere/Teme y un secreto** ligado a un hilo de la trama (hermano vigilante, padre que cavó, tarjeta del ingeniero…), más una *escena de casa* con la familia. |
| Alex es un objeto compartido. | Alex tiene deseos, miedo y una **pregunta propia**; puede decir que no. La madre (Maite) y su hermana Mai existen y duelen. |
| Pistas sin escena que las entregue. | **Mapa de pistas** con la regla de las tres pistas por conclusión y cada pista asignada a una escena. |
| Final lineal («Kessler detenido, nadie se enteró»). | **Tres dilemas** (¿se lo decimos a Maite?, la oferta de Kessler, ¿qué quiere Alex?), más la decisión final apagar/sellar/encender, y epílogos abiertos según lo decidido. |
| Cronología contradictoria (incendio «hoy» vs «hace 3 días»; eclipse mal fechado). | **Calendario de la semana** (jueves 3 → jueves 10 de diciembre de 1992; el eclipse cae la noche del miércoles 9) y **Reloj de Kessler** de 6 segmentos. Eclipse total real: 00:07–01:21 del 10-XII. |
| Entrada única. | **Tres vías de entrada a la Balco** (Interludio A: Maite; B: Patxi y el túnel; C: Esteban y Toño), a jugar el lunes 7 y el martes 8 en el orden que quiera la mesa. |
| Spoilers en la parte de jugadores. | El secreto vive en la Parte II. `jugadores.pdf` (23 págs) no incluye nada del Director. |
| Descripciones de lugares. | Cada lugar: *qué hay aquí* y *a quién te encuentras*. Sabor local (ría, Balco, Larreineta, Txetxu, 25 pesetas, el bocata de chorizo). |

## Reglas (simplificadas, sin tocar el motor)
Regla del telón (decirlo en voz de personaje baja la Dificultad en 2), Fortaleza/Defecto de una línea, **escena de casa**, Reserva de Alex en fichas, estrés con 1d6, y tabla de dificultades original. Se corrige el arquetipo con d6 duplicado y sin d8 (R1).

## Personajes
* `pregenerados.pdf`: 6 fichas A4 rellenas (Iker, Naiara, Andoni, Jonan, Leire, Mai), cada una con dados, bici, voz, frase y **secreto**.
* `ficha_personaje.pdf`, `ficha_alex_potenciado.pdf`: rehechas con el estilo nuevo y las reglas nuevas, cada una en una página.

## Diseño (identidad propia, sin relación con otros proyectos)
Estética de **tebeo/BMX de los 90 en la Margen Izquierda**: papel crema, tinta casi negra, óxido, acero y mostaza; tipografías Anton y Bangers para titulares, Alegreya para el texto, Special Elite para documentos y Caveat para notas manuscritas. Portada con la ilustración original, números de página en forma de rueda de bici, cajas con nombre propio (Lectura en voz alta, Dilema, Secreto, Éter, Regla, Documento, Ficha de PNJ), tres partes con página de apertura ilustrada, contraportada. Todas las fuentes en `fonts/` con su licencia.

## Técnico
* Reescrito `kob_sestao.sty`; `build.sh` (3 pasadas); `Makefile` con un objetivo por documento; `jugadores.tex` nuevo.
* README reescrito (enlaces rotos `.png`→`.jpg`, sin «43 págs», aviso de obra no oficial); previews regenerados.
* `video_prompt.txt`: póster de 1989 (8 años) y «Protección Civil».

## Resultado
| Archivo | Págs |
|---|---|
| `main.pdf` (A5) | 67 |
| `jugadores.pdf` | 23 |
| `ficha_personaje.pdf` / `ficha_alex_potenciado.pdf` (A4) | 1 / 1 |
| `pregenerados.pdf` (A4) | 6 |

Comparativa: `previews/antes-despues.png`. PDFs en `out-new/`.

## Pendiente para Artzai
* Validar los nombres y el tono de los PNJ nuevos (Maite, Gorostiza, Patxi, Esteban, Toño, Dra. Ramos…) y los dilemas.
* La ilustración `images/2.4…` tiene los bocadillos en francés y no se usa; `banner_titulo.png` (foto aérea) tampoco, por no saber el origen.
* Revisar los datos locales marcados en «Licencias de la ficción» (Sociedad de Ciencias, Casa del Indiano, Gazteleku son inventados).
