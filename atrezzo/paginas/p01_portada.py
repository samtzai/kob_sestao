from common import dirnote

FILAS = [
 ("02", "Cartel «Desaparecido / niño extraviado» (Alex)", "Escena 1: pegado al cristal de Txetxu. Reloj marca 2: aparecen más en los comercios. Interludio A: el de la nevera de Maite.", "Ambiente"),
 ("03", "6 tarjetas de secreto de la cuadrilla", "Antes de empezar la sesión 1, <b>en privado</b>, a cada jugador la suya.", "Secretos"),
 ("04", "Objetos de la cuadrilla: tarjeta magnética, pegatina, billetes, vales", "Inicio: tarjeta → Leire; pegatina → Naiara. Escena 3: billetes del funicular. Cuando Txetxu regale una ficha: vale.", "D2 · ambiente"),
 ("05", "Mapa de Sestao y La Arboleda (1992)", "Sobre la mesa desde el principio. Es el mapa del cuartel: sin spoilers.", "Libre"),
 ("06", "Marcadores: Reloj de Kessler, Reserva de Alex, Fichas de Adversidad", "Reloj: a la vista del Director desde la Escena 1. Reserva: al abrirse en la Escena 5. Fichas: siempre.", "Mesa"),
 ("07", "Fotocopia del informe de 1974 de Francisco", "Inicio: en privado a Andoni (es su secreto). Sin Andoni: Francisco lo da en la Escena 4.", "B2"),
 ("08", "Plano de la nave fósil y la Galería de las Ánimas", "Escena 4 (éxito pleno con Francisco) o Escena 7 (llega Francisco). Reduce a Dif. 4 «encontrar el glifo».", "B3 · C3"),
 ("09", "Hoja del eclipse del profe Esteban (+ autorización)", "Escena 4 (entra Esteban) o Interludio C. La autorización es la excusa para salir el miércoles.", "C2"),
 ("10", "Cuaderno naranja de la Dra. Ramos (2 páginas)", "Escena 5: en el bolsillo de la bata de Alex. Escena 8: baja a Dif. 5 la «una de tres».", "C1"),
 ("11", "Carta del ERE de Babcock &amp; Wilcox", "Reloj de Kessler, marca 4: «los padres reciben cartas». Rellena el nombre del padre o la madre de un PJ.", "Presión"),
 ("12", "Los dibujos de la papelera (3 dibujos)", "Interludio A: Maite los saca de un cajón, con la ría verde y la Luna roja del «9-XII».", "A2"),
 ("13", "Croquis del túnel (cajón del padre de Jonan)", "Inicio: en privado a Jonan. Sin Jonan: es el plano que Patxi dibuja en el Interludio B.", "D1"),
]

def html():
    rows = "".join(f'<tr><td class="n">{n}</td><td class="pz">{p}</td><td>{c}</td><td class="pi">{pi}</td></tr>' for n, p, c, pi in FILAS)
    return f'''
<section class="page portada">
<style>
.portada{{background:var(--papel);padding:13mm 13mm 0}}
.portada .kick{{font:13pt "Anton";letter-spacing:.22em;color:var(--oxido)}}
.portada h1{{font:58pt/0.9 "Bangers";margin:1mm 0 0;color:var(--tinta);letter-spacing:.02em;text-shadow:1.2mm 1.2mm 0 var(--mostaza)}}
.portada .sub{{font:italic 13pt "Alegreya";margin:2mm 0 4mm;color:var(--acero)}}
.portada .aviso{{background:var(--tinta);color:var(--papel);padding:2.4mm 4mm;font:10pt "Alegreya Sans";border-left:3mm solid var(--oxido);margin-bottom:4mm}}
.portada .aviso b{{color:var(--mostaza);font-family:"Anton";letter-spacing:.08em;font-weight:normal}}
.portada table{{width:100%;border-collapse:collapse;font-size:8.6pt;line-height:1.22}}
.portada th{{background:var(--acero);color:#fff;font:9pt "Anton";letter-spacing:.08em;text-align:left;padding:1.4mm 2mm;font-weight:normal}}
.portada td{{padding:1.35mm 2mm;border-bottom:.25mm solid #cdbd98;vertical-align:top}}
.portada tr:nth-child(even) td{{background:#efe3c6}}
.portada td.n{{font:15pt "Anton";color:var(--oxido);width:11mm;text-align:center}}
.portada td.pz{{font-weight:bold;width:52mm}}
.portada td.pi{{font:8pt "Anton";letter-spacing:.06em;color:var(--eter);width:17mm;text-align:center}}
.portada .cols{{display:flex;gap:5mm;margin-top:4mm}}
.portada .box{{flex:1;border:.5mm solid var(--tinta);padding:2.6mm 3.4mm;font-size:8.7pt;line-height:1.3;background:#fbf6ea}}
.portada .box h3{{font:10.5pt "Anton";letter-spacing:.08em;margin:0 0 1.2mm;color:var(--acero);font-weight:normal}}
.portada .box ul{{margin:0;padding-left:4mm}}
.portada .sello{{position:absolute;right:14mm;top:14mm;width:34mm;height:34mm;border-radius:50%;border:1mm solid var(--oxido);color:var(--oxido);
  font:10pt/1.05 "Anton";text-align:center;display:flex;align-items:center;justify-content:center;transform:rotate(12deg);letter-spacing:.06em;opacity:.85}}
</style>
<div class="sello">SOLO PARA<br>EL DIRECTOR<br>✶ 1992 ✶</div>
<div class="kick">KIDS ON BIKES · MATERIAL DE MESA</div>
<h1>ATREZZO<br>IMPRIMIBLE</h1>
<div class="sub">Entre barcos y acero · Sestao, diciembre de 1992 — 12 piezas para imprimir, recortar y repartir</div>
<div class="aviso"><b>NO REPARTAS NADA ANTES DE TIEMPO.</b> Cada página lleva en el pie, fuera de las líneas de corte, su número y cuándo se entrega. Recorta por la línea de puntos (✂) y el pie desaparece: a los jugadores solo les llega el objeto.</div>
<table><tr><th>PÁG.</th><th>PIEZA</th><th>CUÁNDO SE ENTREGA</th><th>PISTA</th></tr>{rows}</table>
<div class="cols">
<div class="box"><h3>CÓMO IMPRIMIR</h3><ul>
<li>Imprime al <b>100 %</b> («tamaño real», sin «ajustar a página»). Las páginas 05, 08 y 10 son apaisadas.</li>
<li>Papel normal de 80–90 g para documentos y cartas; <b>cartulina de 160–200 g</b> para la 04 y la 06.</li>
<li>Para envejecer el informe y el croquis: arrúgalos, plánchalos y pásales una bolsita de té frío.</li></ul></div>
<div class="box"><h3>QUIÉN LO SABE YA</h3><ul>
<li><b>Andoni</b> lleva la fotocopia del informe (07) en su cuaderno.</li>
<li><b>Jonan</b> encontró el croquis (13) en un cajón; <b>Leire</b> tiene la tarjeta y <b>Naiara</b> ha visto la pegatina (04).</li>
<li>Si un PJ no se juega, su objeto entra por el PNJ que indica la tabla.</li></ul></div>
</div>
{dirnote(1, "Portada y guía de recorte", "No se entrega")}
</section>'''
