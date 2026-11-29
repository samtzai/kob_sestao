# REVISIÓN — «Entre barcos y acero · Sestao 1992» (Kids on Bikes)

Revisión del repo `samtzai/kob_sestao` en el commit `53e42cd` (todas las referencias `archivo:línea` son de ese commit, es decir, **antes** de los cambios descritos en `CAMBIOS.md`).

## 0. Qué es

* **Aventura de campaña para *Kids on Bikes*** (Hunters Books), en español, ambientada en **Sestao (Margen Izquierda de Bizkaia), otoño de 1992**. Un niño desaparecido en 1989 (Alex Etxebarria) reaparece con poderes psíquicos porque cayó sobre una colonia alienígena fosilizada bajo La Arboleda; el Dr. Kessler (Babcock & Wilcox) lo retuvo tres años para conectarlo a un «colector de Éter» durante el eclipse lunar de diciembre.
* **Sistema:** *Kids on Bikes* (6 atributos con dado d20…d4, dados explosivos, Fichas de Adversidad, Personaje Potenciado compartido).
* **Estructura:** libro A5 XeLaTeX (`main.tex` + 10 capítulos + `kob_sestao.sty`), dos fichas A4 (`ficha_personaje.tex`, `ficha_alex_potenciado.tex`), `video_prompt.txt` (guion para generar un teaser) y 17 ilustraciones IA en `images/` (todo en **Git LFS**: `*.jpg`, `*.png`, `*.pdf`, `*.mp4`). Compilación con `make` (xelatex ×2 por documento). El build original **compila** (39 págs, 3 *Overfull*), pero el README dice 43.
* **Contenido:** 5 «arquetipos pregenerados» (sin nombre), 8 escenas, un reloj de 6 segmentos, 4 pistas, tabla de rumores 1d8, 3 PNJ con nombre (Francisco, Esteban, Toño) y un antagonista (Kessler).

## 1. Lo que funciona (y hay que conservar)

* **Un sitio real y concreto**: Markonzaga, Txetxu, La Arboleda, La Reineta, la vega de Galindo, AHV, la reconversión. Es lo mejor del libro y casi nadie lo tiene.
* **El gancho** (el amigo perdido que vuelve, cambiado) y el **reloj natural** (un eclipse total de Luna) son clásicos que funcionan.
* **Personaje Potenciado compartido** entre la mesa: buen uso de KoB y muy teatral (cada jugador «presta la voz» a una parte de Alex).
* **Tabla de rumores con verdad/mentira**: excelente herramienta de Director.
* **Tono**: nostalgia de cuaderno de verano, olores y sonidos, «los adultos no os creerán».

## 2. Crítica honesta de la historia

| Problema | Por qué importa en mesa |
|---|---|
| **Kessler es un villano de tebeo** (alto, gélido, «batería biológica»). | Sin motivación humana no hay dilema: la mesa solo puede combatirlo. La reconversión de la Margen Izquierda daba para un villano que *cree* que salva el pueblo. |
| **Los personajes no tienen nada que perder.** Solo una «pregunta de vínculo» por arquetipo. | El peso de la historia (Alex perdido) no toca a la familia, el colegio ni las casas de los PJ. |
| **Alex no tiene familia ni deseos.** Nadie lo busca (la madre ni aparece) y él no quiere nada. | El reencuentro es la escena más teatral posible y está ausente. Alex es un «objeto» que se reparte entre jugadores. |
| **Cadena de pistas rota** (ver §3.3): hay 4 pistas pero ninguna escena las entrega. | El Director tiene que improvisar de dónde sale cada cosa. |
| **Escenas lineales sin «y si falla…»**. | Una mesa que se salta Escena 3 o falla la infiltración no tiene salida. |
| **Sin dilema ni final con coste.** El final es «Kessler detenido… y ningún adulto se enteró». | Es contradictorio y no cuesta nada. Un buen final de KoB deja una decisión agridulce. |
| **Los PNJ no tienen voz**: son descripciones («bondadoso», «torpe»). | El teatro de mesa necesita un tic, una frase, un deseo y un secreto por PNJ. |
| **Spoilers estructurales**: el «secreto» (cap. 2) está en medio de la parte de jugadores, y el prólogo (cap. 1) enseña a Alex y a Kessler antes de la Escena 1. | Si un jugador hojea el libro, pierde el misterio. |
| **El misterio se resuelve con tecnobabble** («invertir el colector»). | Es una tirada, no una escena. Falta que la mesa *decida* algo. |

## 3. Inconsistencias, errores y huecos

Severidad: **CRÍTICA** (rompe la partida o la coherencia central) · **ALTA** · **MEDIA** · **BAJA**.

### 3.1 Cronología y datos del mundo

| # | Sev. | Dónde | Problema | Arreglo aplicado |
|---|---|---|---|---|
| T1 | **CRÍTICA** | `chapters/02_secreto_director.tex:34` vs `09_campana_escenas.tex:11-17` y `01_introduccion.tex:18` | El incendio ocurrió «tres días antes del inicio de la partida» (02:34), pero la Escena 1 ocurre *hoy* y Kessler grita que «el sujeto se ha escapado» durante el incendio. | El incendio es el **jueves 3 dic** (Escena 1); Alex pasa dos noches escondido y llega el sábado (Esc. 5). Calendario completo en el cap. de campaña. |
| T2 | **CRÍTICA** | `02_secreto_director.tex:31`; `08_guia_director.tex:14,24`; `09:5,88`; `fichas:146`; README | El eclipse total de Luna **no fue el 8 de diciembre de 1992 sino la noche del 9 al 10**: parcial 22:59 CET (9 dic), **totalidad 00:07–01:21 (10 dic)**, máximo 00:44 CET (NASA/Espenak, Saros 125; «Medianoche del 8» es incorrecto y además el 8 es la Inmaculada). | Eclipse = **miércoles 9 de diciembre**, con las horas reales. El festivo del 8 (martes, puente) pasa a ser el día libre para la Escena 7. |
| T3 | **ALTA** | `01_introduccion.tex:42`, `video_prompt.txt:24`, `ficha_alex:50`, README:63 vs `02_secreto:23` | Edad de Alex: cartel «11 años», README «niño de 11 años que desapareció en 1989», pero el cap. 2 dice que tenía **8** al caer. | Desapareció con **8** (oct. 1989), hoy tiene 11. El cartel dice «8 años». |
| T4 | **ALTA** | `01_introduccion.tex:18`, `04_sociedades_facciones.tex:34`, `09_campana_escenas.tex:21` | «Hace tres años Paco Lobatón sacó su foto en *Quién sabe dónde*». El programa se estrenó el **5-mar-1992**; Lobatón lo presenta desde el **14-oct-1992** (miércoles, TVE-1). En 1989 no existía. | El caso de Alex *vuelve* a salir este otoño en el programa de los miércoles (y el eclipse cae en miércoles). |
| T5 | MEDIA | `01_introduccion.tex:5,18` / `04:32` | Alex, de 8 años en 1989, y los PJ de «11 a 15» años (ficha:52): un chaval de 15 no era «amigo del colegio» de un niño de 8. | PJ de **11 a 14 años**; el que tiene 14 es **su hermana mayor**. |
| T6 | MEDIA | `03_sestao:15,`, `ficha:61`, `01:16` | «Colegio Las Llanas» no existe en Sestao (hay CP Markonzaga, Kueto, La Salle, y el IES Ángela Figuera en Pablo Sarasate 7). En 1992 la gente de 11–14 años iba a **EGB** (colegio), no a instituto. | Colegios: CP Markonzaga, La Salle (Begoñako Andra Mari), Kueto; BUP en el Ángela Figuera. |
| T7 | MEDIA | `01:14`, `04:15`, `02:17` | B&W se describe como «multinacional»; en 1992 era una empresa del **INI** (Teneo desde 1992). | «Empresa del INI» → encaja con «recurso estratégico del Estado» (09:67) y con la reconversión. |
| T8 | MEDIA | `01:30`, `03:`, `00_portada:16` etc. | «Bidegorri de La Benedicta» (01:35): los bidegorris no existían en 1992. | «Paseo de la ría / camino de servicio junto a la vía». |
| T9 | BAJA | `01:42`, `01:16` | «Sestao Sport lucha por no descender en Segunda» (verificar categoría). | Se elimina la categoría. |
| T10 | BAJA | `08_guia:21` | «ETB … Paco Lobatón emite un especial»: Lobatón presenta en TVE-1, no en ETB. | TVE-1, miércoles. |
| T11 | BAJA | `03_sestao:21,26,29` | Sociedad de Ciencias, Casa del Indiano y Gazteleku son **ficción** (no localizados). El libro los presenta como reales (incluso «antigua sede de la AISS»). | Se añade una nota «Licencias de la ficción» y se quita la «AISS». |
| T12 | BAJA | `07_arquetipos.tex:41` | **Torrot** fabricaba motos/ciclomotores, no «bicicletas clásicas». | Se sustituye por bici BH heredada del hermano. |

### 3.2 Reglas y números

| # | Sev. | Dónde | Problema | Arreglo |
|---|---|---|---|---|
| R1 | **CRÍTICA** | `07_arquetipos.tex:48` | La arquetipo 5 tiene **d6 dos veces** (Combate d6, Vigor d6) y ningún d8: no es una asignación válida de d20-d12-d10-d8-d6-d4. | Reasignada: cada pregenerado usa los seis dados una vez. |
| R2 | ALTA | `05_motor_kob.tex:57-58` vs `07:13,22,49` | Tabla de bicis incoherente: el cap. 5 dice que la bici de montaña «lleva un segundo pasajero», el 7 dice que eso es el transportín del Torrot; la de montaña da «+1 velocidad en carretera» (sin tirada asociada). BH California/Orbea dan +1 Reflejos «en bordillos» pero cada arquetipo repite la regla con otras palabras. | Una sola tabla de bicis, cada bici da +1 a **una maniobra concreta**. |
| R3 | ALTA | `06:32-37` | Cada uso de un poder = 1d6 de estrés con **50 % de «Fuga de Éter»** (3-5): se castiga siempre, y la «alerta de telemetría» no tiene consecuencia en la partida (no se enlaza con el reloj). | Estrés solo en poderes de 2+ fichas; «Fuga» = +1 al Reloj de Kessler; Sobrecarga = Alex cae y hay una escena para protegerlo. |
| R4 | ALTA | `06:9-15`, `ficha_alex:60-90` | Reparto de 4 Aspectos sin decir qué pasa con 3 o 6 jugadores. | Regla de reparto 3-6 jugadores. |
| R5 | MEDIA | `ficha_alex:57` (12 casillas) vs `ficha_personaje:127` (10) | Reserva colectiva con 12 casillas y reserva personal con 10, sin regla de máximo en el libro. | Límite de 6 fichas por personaje y 12 en la reserva, escrito en el capítulo de reglas. |
| R6 | MEDIA | `05:47-50` | «Cada tirada fallida otorga 1 ficha» **sin decir quién ni cuándo** se usa para ayudar a un compañero ni si se puede gastar tras ver el dado. | Regla resumida en un recuadro (se escribe tal como la usa la mesa). |
| R7 | MEDIA | `09:15,31,68` | Dificultades sueltas (Dif. 5, 7, 8) sin «qué pasa si falla». | Cada escena lleva «Si falla…». |
| R8 | MEDIA | `07:9-13` ... `07:45` | El arquetipo «Empollón» tiene **Combate d12** y Músculo d4 (incoherente con «no encaja en las peleas»); la «Pija» tiene Vigor d6. | Los seis pregenerados se han redistribuido con sentido. |
| R9 | BAJA | `05:5` | Sin **sección de seguridad/pacto de mesa** (aventura con niños desaparecidos). | Recuadro «Pacto de mesa» en la introducción. |

### 3.3 Pistas, escenas y flujo

| # | Sev. | Dónde | Problema | Arreglo |
|---|---|---|---|---|
| P1 | **CRÍTICA** | `08_guia:31-34` vs `09:*` | **Ninguna pista tiene escena de entrega.** Pista 1 (informe de 1974): Francisco «los muestra» pero nadie lo entrega. Pista 2 (libreta B&W «en el coche de un ingeniero»): no aparece en ninguna escena. Pista 3 (colgante): Alex aparece en bata (09:54) y el colgante solo surge en la Escena 7 (09:80). Pista 4 (plano de la nave «en la caja fuerte de Francisco»): Francisco nunca abre la caja. | Mapa de pistas con 3 pistas por conclusión; cada una con escena, tirada y plan B del PNJ. |
| P2 | **CRÍTICA** | `09:90` | «Planos de ventilación conseguidos en la Sociedad de Ciencias»: una sociedad de paleontología no tiene planos de B&W; no hay escena en que se consigan. | Tres vías de entrada (túnel de Patxi, pase de limpiadoras, vía de mercancías) con sus escenas y PNJ. |
| P3 | ALTA | `09:76-82` | Escena 7: Alex «sufre una llamada psíquica» y Francisco «llega al lugar» sin motivo. | Alex *oye* la colonia (le llama); Francisco aparece porque les siguió o porque Maite le avisó, con tirada de la mesa. |
| P4 | ALTA | `09:81,94` | «Invertir el colector» es una frase, no un reto: no hay cómo, ni quién, ni riesgo. | Escena 8 en tres «tiempos» (entrar, sala del colector, decisión) con tiradas, **y una decisión de tres finales**. |
| P5 | ALTA | `09:95` | **Final contradictorio**: «Kessler es detenido o desenmascarado ante la opinión pública» y a la vez «sin que ningún adulto se haya enterado jamás». Además «Francisco asume la custodia tutelar de Alex» es jurídicamente absurdo y **olvida a la madre y la familia de Alex**. | Tres finales con coste y epílogo; Maite y la familia son parte del desenlace. |
| P6 | ALTA | `04:36` (rumor 5) | **Patxi el Bajo** «el túnel»: se menciona que «Kessler eliminó a los testigos que cavaron el túnel»; el túnel no existe en ninguna otra parte. Es un cabo suelto (y muy oscuro para el tono). | Patxi vive, está asustado y sabe el túnel; es la vía de entrada A. |
| P7 | MEDIA | `01:27-62`, `video_prompt.txt` | El prólogo audiovisual (que se proyecta **antes de la Escena 1**) enseña a Alex con poderes, su frase sobre el eclipse y a Kessler: *spoilea* las escenas 1, 5 y 8. | Se deja como «teaser opcional» y se añade una versión *sin spoilers*. |
| P8 | MEDIA | `08_guia:21-24` | El reloj (6 segmentos) mezcla causas (descansar, fallar, sobrecarga) con hitos del calendario; el segmento 5 «Kessler cerca el refugio» ocurre antes de la emboscada de la Escena 6 y el 6 es «medianoche del 8». | Reloj reescrito: causas claras, efectos en la partida y relación fija con la Escena 6. |
| P9 | MEDIA | `09:15-17` | Escena 1: Kessler *grita* en público la clave de la trama («el colector… el sujeto se ha escapado»), delante de periodistas. | Los personajes oyen solo «el sujeto»; la frase completa es el premio de una tirada. |
| P10 | MEDIA | `09:21` | Escena 2: «Paco Lobatón repasa el caso… menciona el aniversario» a la hora de cenar; el programa es en *prime time* de los miércoles y la Escena 1 cae en jueves. | Ver T4: la emisión es de la semana anterior y se *repone* en el vídeo del bar de Txetxu. |
| P11 | MEDIA | `09:64` | La Escena 6 lleva a Alex «a casa de Francisco» sin que nadie lo haya decidido ni se haya establecido que Francisco vive cerca. | Francisco ofrece su sótano en Esc. 4, y puede rechazarse. |
| P12 | MEDIA | `09:5` | «2 a 3 sesiones de 3-4 h» sin guía de ritmo ni de cortes de sesión. | Guía de sesiones (3 sesiones) y escenas opcionales. |
| P13 | BAJA | `04:9`, `07:28` | «Esteban Esteban» (nombre y apellido iguales; parece errata). | «Esteban», el profe de Naturales y Astronomía. |
| P14 | BAJA | `03_sestao.tex:30` | Cada lugar es una descripción; ninguno dice **qué se puede encontrar o hacer allí** (ni quién hay). | Cada lugar tiene «Qué hay aquí» y «A quién se encuentra». |

### 3.4 Presentación, fichas y *build*

| # | Sev. | Dónde | Problema | Arreglo |
|---|---|---|---|---|
| B1 | ALTA | `07_arquetipos.tex:12,30,48` | Los `\dado{…}` en una sola caja **sobresalen del margen** (3 *Overfull hbox* de 12,5 pt en el log). | Los dados pasan a tabla/inline-blocks que parten línea. |
| B2 | ALTA | `00_portada.tex:18` + imagen 2.1 | La portada pone el título tipográfico **encima** de una imagen que ya lleva el título pintado («ENTRE BARCOS Y ACERO / SESTAO 1992»): duplicado. Además la portada tiene una ilustración tipo álbum de cómic (`01_emergencia_bw.jpg`) **sin usar**. | Portada nueva a página completa con `01_emergencia_bw.jpg` + contraportada con `08_backcover.jpg`. |
| B3 | MEDIA | `00_portada.tex:21` | «**Adaptación oficial**»: la obra es un fan-módulo no oficial. Riesgo legal y de claridad. | «Aventura no oficial para Kids on Bikes (fan-made)», con los créditos del juego. |
| B4 | MEDIA | `main.tex:12-18` | Parte I mezcla capítulos de jugadores y el **secreto del Director** (cap. 2). | Libro en 3 partes (Jugadores / Director / Aventura) y un `jugadores.pdf` sin spoilers. |
| B5 | MEDIA | `kob_sestao.sty:182-188` | `\kobfigure` con `[htbp]` deja páginas medio vacías (se ve en las páginas de escenas). Imagen de la Escena 5 (`04_aparicion_alex.jpg`) se usa **dos veces** (06:7 y 09:50). | Figuras en banda a ancho completo, cada imagen se usa una vez. |
| B6 | MEDIA | `kob_sestao.sty:25-28` | Tipografías TeX Gyre (Pagella/Adventor/Cursor): legible pero genérico; sin identidad de «tebeo». | Tipografía propia (Anton/Alegreya/Special Elite/Caveat, OFL) en `fonts/`. |
| B7 | MEDIA | `ficha_personaje.tex:67-107` | Ficha sin: **Fortaleza/Defecto**, **qué quiero / qué temo**, nombre de bici con bonus, casilla de **vínculo con Alex** más allá de un campo; 10 casillas de adversidad sin límite explicado. | Ficha rediseñada (ver `CAMBIOS.md`). |
| B8 | MEDIA | README:17,25,27,66,68,92,94 | Enlaces/imágenes **rotos**: `images/*.png` (son `.jpg`), `trailer_preview.gif` (no existe). README:18,126,136 «43 págs» (son 39). README:112 «tipografías TeX Gyre». | README reescrito. |
| B9 | BAJA | `images/.gitattributes` | Duplica el `.gitattributes` raíz y lista ficheros que no existen (p. ej. `Boy_uses_telekinesis…`). Los nombres con espacios y «…» en `images/` son frágiles. | Se deja `.gitattributes` raíz; se avisa de los nombres (no se renombran para no romper enlaces). |
| B10 | BAJA | `images/2.4 Comic_book_collage…jpg` | La ilustración tiene los bocadillos **en francés** («Le parc de Markonzaga…»). No se usa. | No se incluye en el libro; se avisa. |
| B11 | BAJA | `ficha_*.tex` + `Makefile:8-13` | El Makefile lista cada `.tex` seis veces y `clean` borra a mano. Sin `jugadores.pdf`. | Makefile con reglas por documento. |
| B12 | BAJA | `video_prompt.txt:36` | «Protection Civil» (mezcla inglés/castellano). | «Protección Civil». |

## 4. Resumen

* **Críticas (5):** T1 (incendio hoy vs hace 3 días), T2 (fecha real del eclipse), R1 (dados mal asignados), P1 (pistas sin entrega), P2 (planos de B&W sin origen).
* **Altas (11), medias (20) y bajas (11):** ver tablas (47 hallazgos en total).
