License: Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)

# ENTRE BARCOS Y ACERO · SESTAO 1992
### *Una aventura para Kids on Bikes*

> Aventura de misterio juvenil para 3–5 jugadores y un Director, en bici, en la Margen Izquierda de 1992: ría, chimeneas, recreativos y una nave que nadie debería haber enterrado bajo La Arboleda.
> **Sistema:** Kids on Bikes (Hunters Entertainment) · **Autor:** Samtzai · **Idioma:** español
> *Fan-made y no oficial: no está afiliado a Hunters Entertainment ni a Renegade Game Studios.*

| 📖 Libro completo | 🧒 Solo para jugadores | 📋 Ficha | ⚡ Ficha de Alex |
| :---: | :---: | :---: | :---: |
| [![Libro](images/cover_preview.png)](https://github.com/samtzai/kob_sestao/raw/main/main.pdf) | [Hoja de mesa sin spoilers](https://github.com/samtzai/kob_sestao/raw/main/jugadores.pdf) | [![Ficha](images/ficha_preview.png)](https://github.com/samtzai/kob_sestao/raw/main/ficha_personaje.pdf) | [![Ficha de Alex](images/ficha_alex_preview.png)](https://github.com/samtzai/kob_sestao/raw/main/ficha_alex_potenciado.pdf) |
| [`main.pdf`](https://github.com/samtzai/kob_sestao/raw/main/main.pdf) (A5) | [`jugadores.pdf`](https://github.com/samtzai/kob_sestao/raw/main/jugadores.pdf) | [`ficha_personaje.pdf`](https://github.com/samtzai/kob_sestao/raw/main/ficha_personaje.pdf) | [`ficha_alex_potenciado.pdf`](https://github.com/samtzai/kob_sestao/raw/main/ficha_alex_potenciado.pdf) |

Además: [`pregenerados.pdf`](https://github.com/samtzai/kob_sestao/raw/main/pregenerados.pdf) (6 fichas A4 ya rellenas, cada una con su secreto).

## Descargas

Enlaces de **descarga directa** de los PDF compilados (rama `main`):

| Documento | Contenido | Descarga |
| :--- | :--- | :--- |
| Libro completo | Edición del Director, A5 | [**main.pdf**](https://github.com/samtzai/kob_sestao/raw/main/main.pdf) (67 pp., 37,1 MiB) |
| Solo para jugadores | Hoja de mesa sin spoilers, A5 | [**jugadores.pdf**](https://github.com/samtzai/kob_sestao/raw/main/jugadores.pdf) (23 pp., 18,0 MiB) |
| Atrezzo imprimible | 12 piezas recortables, A4 (3 apaisadas) | [**atrezzo.pdf**](https://github.com/samtzai/kob_sestao/raw/main/atrezzo.pdf) (13 pp., 8,6 MiB) |
| Pregenerados | 6 fichas A4 ya rellenas, cada una con su secreto | [**pregenerados.pdf**](https://github.com/samtzai/kob_sestao/raw/main/pregenerados.pdf) (6 pp., 6,3 MiB) |
| Ficha en blanco | Hoja de personaje, A4 | [**ficha_personaje.pdf**](https://github.com/samtzai/kob_sestao/raw/main/ficha_personaje.pdf) (1 p.) |
| Ficha de Alex | Personaje potenciado, A4 | [**ficha_alex_potenciado.pdf**](https://github.com/samtzai/kob_sestao/raw/main/ficha_alex_potenciado.pdf) (1 p., 1,2 MiB) |

## La historia en una frase
En octubre de 1989 Alex Etxebarria, con ocho años, desapareció en las galerías de La Arboleda. Tres años después vuelve a aparecer, con once, la noche de un incendio en Babcock & Wilcox, y con algo en su cuerpo que no es de este mundo. Los chavales tienen hasta el **miércoles 9 de diciembre**, noche del eclipse total de Luna, para decidir qué hacer con él.

## Cómo se juega (en cuatro líneas)
1. Cada jugador lleva un chaval de la cuadrilla con seis atributos (d20 a d4), una Fortaleza, un Defecto y un secreto.
2. Se habla en voz de personaje. Se tira solo cuando hay riesgo. Fallar da fichas de Adversidad.
3. Alex es un Personaje Potenciado compartido: los jugadores se reparten sus cuatro aspectos.
4. El Director sigue el **calendario de la semana**, el **Reloj de Kessler** y el **mapa de pistas**; el final lo deciden los jugadores en tres dilemas.

## Contenido del libro
Parte I, *Para todos*: Sestao 1992, motor de Kids on Bikes y personajes pregenerados. Parte II, *Para el Director*: secreto, PNJ, Alex, guía de dirección. Parte III, *La campaña*: ocho escenas, tres interludios, epílogos y resumen de una página.

## Compilar
XeLaTeX con las fuentes incluidas en `fonts/` (Alegreya, Alegreya Sans, Anton, Bangers, Caveat, Special Elite; todas bajo licencia OFL salvo Special Elite: Apache 2.0).

```bash
sudo apt-get install -y texlive-xetex texlive-latex-extra texlive-fonts-recommended texlive-lang-spanish
./build.sh main jugadores ficha_personaje ficha_alex_potenciado pregenerados   # 3 pasadas cada uno
# o: make   (make fichas, make clean)
```
La opción `\usepackage[imprimir]{kob_sestao}` quita el fondo de papel para imprimir en casa.

## Atrezzo imprimible
[`atrezzo.pdf`](https://github.com/samtzai/kob_sestao/raw/main/atrezzo.pdf) (13 páginas A4, 3 apaisadas, 8,6 MiB) reúne 12 piezas para imprimir y recortar: cartel de Alex, tarjetas de secreto, tarjeta magnética, pegatina, billetes y vales, mapa de 1992, Reloj de Kessler, Reserva de Alex y Fichas de Adversidad, informe de 1974, plano de la nave fósil, hoja del eclipse, cuaderno naranja, carta del ERE, dibujos de la papelera y croquis del túnel. La primera página indica al Director cuándo se entrega cada una.

```bash
make atrezzo   # HTML + CSS -> PDF con Google Chrome sin cabeza (Python 3, Pillow y NumPy)
```
El código está en `atrezzo/paginas/*.py` (una página por archivo), `atrezzo/atrezzo.css` y `atrezzo/build_atrezzo.py`; `atrezzo/prepare_assets.py` regenera las texturas y la foto de Alex. Las fuentes tipográficas extra van en `atrezzo/fonts/`.

## Estructura
```text
main.tex · jugadores.tex            libros
ficha_personaje.tex · ficha_alex_potenciado.tex · pregenerados.tex   fichas A4
kob_sestao.sty                      estilo propio (tebeo/BMX de los 90)
chapters/                           00 portada · 01 introducción · 02 Sestao 1992 · 03 motor · 04 pregenerados
                                    05 secreto · 06 PNJ · 07 Alex · 08 guía · 09 campaña · 10 apéndices
images/ · fonts/ · REVISION.md · CAMBIOS.md
```
`video_prompt.txt` contiene el guion del tráiler de prólogo (opcional).
