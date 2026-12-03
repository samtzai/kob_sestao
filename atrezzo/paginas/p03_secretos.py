from common import dirnote
# Texto publicado en pregenerados.tex (coherente con la tabla de 08_guia_director.tex)
PJ = [
 ("iker", "Iker «Txiki» Basurto", "12 años · El friki de los recreativos",
  "El día que Alex desapareció te pidió que fueras con él a ver «las piedras que brillan». Dijiste que no porque estabas a punto de batir tu récord. Nunca se lo has contado a nadie. Y conservas su walkie-talkie: a veces, de noche, crepita."),
 ("naiara", "Naiara Lekue", "13 años · La ciclista de «Azkarrak»",
  "Tu hermano Gorka (19) es vigilante nocturno en la Balco desde octubre. Ha dejado de dormir y de hablar del trabajo. En su cazadora hay una pegatina naranja que dice «Nave&nbsp;9 · Sótano&nbsp;3». Te ha pedido que no preguntes."),
 ("andoni", "Andoni Zubiaur", "12 años · El empollón de la Sociedad",
  "Fotocopiaste en secreto el informe de 1974 de Francisco. En la primera hoja pone, a mano: «No abrir. Kessler.» Lo guardas en tu cuaderno y no se lo has dicho a nadie, ni siquiera a Francisco."),
 ("jonan", "Jonan Mendia", "13 años · El hijo de obrero de AHV",
  "Tu padre, Amador, era uno de los cinco hombres que cavaron «algo» para B&amp;W en el 83 y cobraron en negro. Encontraste billetes viejos y un croquis de un túnel en un cajón. No sabes qué hay al otro lado."),
 ("leire", "Leire Garai", "13 años · La hija del ingeniero (Las Llanas)",
  "Tienes la tarjeta magnética de tu padre, Ramón (ingeniero de B&amp;W). La cogiste de su abrigo hace una semana y no sabes por qué. Sabes que trabaja hasta tarde en la «Nave&nbsp;9»."),
 ("mai", "Maialen «Mai» Etxebarria", "14 años · La hermana de Alex",
  "Vas todos los domingos a la bocamina de La Arboleda a dejar una flor. El último domingo viste a un hombre con bata hablando con un vigilante. Saliste corriendo y no se lo has dicho a nadie."),
]
OBJ = {"andoni": "Te llevas: la fotocopia del informe.", "jonan": "Te llevas: el croquis del túnel.",
       "leire": "Te llevas: la tarjeta magnética.", "iker": "Llevas en la mochila: el walkie-talkie de Alex.",
       "naiara": "Recuerdas: la pegatina naranja de la cazadora de Gorka.", "mai": "Llevas puesta: la sudadera de Alex, tres tallas grande."}

def html():
    cards = ""
    for i, (k, n, sub, t) in enumerate(PJ):
        x = 13 + (i % 2) * 96; y = 13 + (i // 2) * 89
        cards += f'''<div class="cut sc" style="left:{x}mm;top:{y}mm">
<div class="hd">TU SECRETO · SOLO LO SABE TU PERSONAJE</div>
<div class="bd"><div class="ret" style="background-image:url(img/retrato_{k}.jpg)"></div>
<div class="nm">{n}</div><div class="sb">{sub}</div></div>
<div class="tx">{t}</div>
<div class="ob">{OBJ[k]}</div>
<div class="ft">No se lo enseñes a nadie. Úsalo cuando más duela.</div></div>'''
    return f'''
<section class="page secretos">
<style>
.secretos .sc{{width:88mm;height:81mm;background:var(--papel);border:.6mm solid var(--tinta);overflow:hidden}}
.secretos .hd{{background:var(--tinta);color:var(--mostaza);font:8.6pt "Anton";letter-spacing:.12em;padding:1.6mm 3mm;text-align:center}}
.secretos .bd{{position:relative;height:25mm;padding:2.6mm 3mm 0 27mm;border-bottom:.35mm dashed #b3a37f}}
.secretos .ret{{position:absolute;left:3mm;top:2.2mm;width:21mm;height:21mm;border-radius:50%;background:center 18%/cover;border:.7mm solid var(--oxido)}}
.secretos .nm{{font:15pt/1 "Bangers";letter-spacing:.03em;color:var(--acero)}}
.secretos .sb{{font:italic 8.6pt "Alegreya";color:var(--suave);margin-top:.8mm}}
.secretos .tx{{font:11pt/1.32 "Alegreya Sans";padding:2.4mm 3.4mm 0}}
.secretos .ob{{position:absolute;left:3.4mm;right:3.4mm;bottom:6.4mm;font:9.6pt "Kalam";color:var(--boli)}}
.secretos .ft{{position:absolute;left:0;right:0;bottom:0;background:var(--oxido);color:#fff;font:7.4pt "Anton";letter-spacing:.1em;text-align:center;padding:1mm}}
</style>
{cards}
{dirnote(3, "Tarjetas de secreto de la cuadrilla", "Inicio de la sesión 1 · en privado")}
</section>'''
