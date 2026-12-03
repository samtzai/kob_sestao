from common import dirnote

def html():
    return f'''
<section class="page informe">
<style>
.informe{{background:#cfcfcb}}
.informe .hoja{{position:absolute;left:12mm;top:10mm;width:186mm;height:272mm;background:url(img/papel_fotocopia_vieja.jpg) center/cover;transform:rotate(.7deg);box-shadow:0 0 0 .2mm #999}}
.informe .tx{{position:absolute;left:19mm;top:31mm;right:16mm;font:10.2pt/1.42 "Special Elite";color:#1b1a18;transform:rotate(-.35deg)}}
.informe .cab{{text-align:center;border-bottom:.5mm double #222;padding-bottom:2mm;margin-bottom:3mm}}
.informe .cab .a{{font:13pt "Courier Prime";font-weight:bold;letter-spacing:.06em}}
.informe .cab .b{{font-size:9pt;letter-spacing:.12em}}
.informe .meta{{display:grid;grid-template-columns:28mm 1fr;gap:.6mm 2mm;margin-bottom:3mm;font-size:9.8pt}}
.informe h4{{font:10.2pt "Special Elite";margin:2.6mm 0 .8mm;text-decoration:underline}}
.informe p{{margin:0 0 1.6mm;text-align:justify}}
.informe .sub{{text-decoration:underline;text-decoration-color:#a01e12;text-decoration-thickness:.5mm}}
.informe .tach{{text-decoration:line-through}}
.informe .firma{{margin-top:3mm;display:flex;justify-content:space-between;align-items:flex-end}}
.informe .firma i{{font:15pt "Kalam";color:#1d2a5e;font-style:normal;display:block;transform:rotate(-4deg);margin-bottom:-2mm}}
.informe .sello{{position:absolute;left:22mm;top:234mm;width:52mm;height:26mm;border:.9mm solid #5c2b7a;color:#5c2b7a;border-radius:2mm;
  transform:rotate(-9deg);font:8pt/1.15 "Courier Prime";font-weight:bold;text-align:center;padding-top:1.6mm;opacity:.8}}
.informe .sello b{{font:13pt "Archivo Black";display:block;letter-spacing:.1em}}
.informe .rojo{{position:absolute;right:16mm;top:6mm;font:bold 27pt/1 "Kalam";color:#c0261a;transform:rotate(-6deg);opacity:.92}}
.informe .rojo2{{position:absolute;right:18mm;top:246mm;font:13pt "Kalam";color:#c0261a;transform:rotate(-5deg);line-height:1.1}}
.informe .pag{{position:absolute;bottom:8mm;left:0;right:0;text-align:center;font:9pt "Special Elite"}}
.informe .grapa{{position:absolute;left:6mm;top:6mm;width:12mm;height:2.4mm;background:linear-gradient(#999,#555);transform:rotate(-40deg);border-radius:.6mm}}
.informe .fotocop{{position:absolute;left:0;top:0;bottom:0;width:7mm;background:linear-gradient(90deg,rgba(0,0,0,.55),rgba(0,0,0,0))}}
</style>
<div class="hoja"><div class="fotocop"></div><div class="grapa"></div>
<div class="tx">
<div class="cab"><div class="a">SOCIEDAD DE CIENCIAS NATURALES DE SESTAO</div><div class="b">SECCIÓN DE PALEONTOLOGÍA Y GEOLOGÍA · VIZCAYA</div></div>
<div class="meta"><span>INFORME N.º:</span><span>7/1974 (RESERVADO)</span><span>ASUNTO:</span><span>Anomalía mineralógica y restos fósiles en la Galería de las Ánimas, La Arboleda (Valle de Trápaga).</span>
<span>AUTOR:</span><span>Francisco Ugarte, conservador de la Sección.</span><span>FECHA:</span><span>Sestao, 21 de junio de 1974.</span></div>
<h4>1. ANTECEDENTES</h4>
<p>A petición de antiguos mineros de la zona, el que suscribe visitó entre los días 3 y 14 del presente mes la galería abandonada conocida como «de las Ánimas», bajo los antiguos tajos de hierro de La Arboleda, a unos 40 m por debajo de la bocamina.</p>
<h4>2. OBSERVACIONES</h4>
<p>a) En las paredes del tramo final aparecen <span class="sub">vetas verdes, cristalinas, que emiten una luz débil</span> sin fuente aparente. No corresponden a ningún mineral de hierro conocido en la cuenca (hematites, siderita).</p>
<p>b) Junto a las vetas se percibe un <b>zumbido</b> continuo, más «en los dientes» que en los oídos. La brújula se desvía hasta 40°. Mi reloj de pulsera se paró dos veces.</p>
<p>c) En la roca madre afloran <b>amonites de tamaño excepcional</b> (algunos de más de 2 m de diámetro), dispuestos en gradas, como un teatro. Entre ejemplares se observan <span class="sub">conexiones filamentosas que parecen nervios</span>.</p>
<p>d) El día 14, al perforar la roca madre, se produjo un escape de <b>gas de color esmeralda</b>. El personal presente (dos peones y el que suscribe) sufrió llanto sin causa aparente durante varios minutos.</p>
<h4>3. HIPÓTESIS</h4>
<p>Los datos no encajan con un yacimiento fósil corriente. Con todas las reservas, <span class="sub">podría tratarse no de restos, sino de una colonia dormida</span>. <span class="tach">Hay que avisar a la Diputación.</span></p>
<h4>4. RECOMENDACIONES</h4>
<p>Cerrar el acceso a la galería. No volver a perforar. Tomar muestras solo con autorización. Se remite copia a <b>D. Víctor Kessler, Departamento de Ingeniería de Babcock &amp; Wilcox</b>, que se ha ofrecido a financiar el estudio.</p>
<div class="firma"><span>Ver diario de campo, 14-VI-1974.<br>Anexo: plano n.º 3 (corte esquemático).</span><span><i>F. Ugarte</i>Fdo.: Francisco Ugarte</span></div>
</div>
<div class="sello">SOCIEDAD DE CC. NN. · ARCHIVO<b>RESERVADO</b>Reg. n.º 1974/112</div>
<div class="rojo">No abrir. Kessler.</div>
<div class="rojo2">¿colonia? ¿viva? — F.</div>
<div class="pag">— 1 —</div></div>
{dirnote(7, "Fotocopia del informe de 1974 (Francisco)", "Inicio: a Andoni, en privado · Escena 4 (B2)")}
</section>'''
