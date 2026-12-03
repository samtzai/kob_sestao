from common import dirnote

def html():
    return f'''
<section class="page ere">
<style>
.ere{{background:url(img/papel_carta.jpg) center/cover}}
.ere .in{{position:absolute;left:22mm;right:20mm;top:16mm;bottom:14mm;font:10.6pt/1.5 "Courier Prime";color:#1b1b1b}}
.ere .mem{{display:flex;align-items:center;gap:4mm;border-bottom:.9mm solid var(--acero);padding-bottom:3mm}}
.ere .logo{{width:19mm;height:19mm;background:var(--acero);color:#fff;font:15pt/19mm "Archivo Black";text-align:center;letter-spacing:-.04em;border-radius:1mm}}
.ere .emp b{{font:15.5pt "Archivo Black";color:var(--acero);display:block;letter-spacing:.02em}}
.ere .emp{{font:8.2pt/1.35 "Archivo Narrow";font-weight:600;color:#333}}
.ere .ref{{display:flex;justify-content:space-between;margin:5mm 0 4mm;font-size:9.6pt}}
.ere .dest{{margin-left:82mm;margin-bottom:6mm;line-height:1.75}}
.ere .ln{{display:inline-block;border-bottom:.3mm solid #444;width:58mm}}
.ere .asunto{{font-weight:bold;margin-bottom:4mm}}
.ere p{{margin:0 0 3.4mm;text-align:justify}}
.ere .fd{{margin-top:6mm;display:flex;justify-content:space-between;align-items:flex-end}}
.ere .fd .f{{text-align:center;width:66mm}}
.ere .fd .f i{{display:block;font:24pt "Kalam";color:#1d2a6e;font-style:normal;transform:rotate(-5deg);height:12mm}}
.ere .sello{{width:36mm;height:36mm;border-radius:50%;border:.8mm solid #2c3f8f;color:#2c3f8f;opacity:.6;transform:rotate(-14deg);display:flex;align-items:center;justify-content:center;text-align:center;font:7.4pt/1.2 "Archivo Narrow";font-weight:700}}
.ere .pd{{margin-top:7mm;margin-left:6mm;font:14.5pt/1.25 "Kalam";color:#123a9a;transform:rotate(-2deg)}}
.ere .pie{{position:absolute;left:0;right:0;bottom:0;border-top:.3mm solid var(--acero);padding-top:1.6mm;font:7.2pt "Archivo Narrow";color:#555;text-align:center}}
.ere .conf{{position:absolute;right:0;top:34mm;font:9pt "Archivo Black";color:#B3441A;border:.6mm solid #B3441A;padding:.6mm 2mm;transform:rotate(6deg);letter-spacing:.12em}}
</style>
<div class="in">
<div class="mem"><div class="logo">B&amp;W</div><div class="emp"><b>BABCOCK &amp; WILCOX ESPAÑOLA, S.A.</b>Fábrica de Galindo · Apartado de Correos 15 · 48910 SESTAO (Vizcaya)<br>Teléfono (94) 495 60 00 · Télex 32715 BWSE E · Grupo INI</div></div>
<div class="conf">CONFIDENCIAL</div>
<div class="ref"><span>Ref.: DP/ERE-92/1147<br>Dirección de Personal</span><span>Sestao, 4 de diciembre de 1992</span></div>
<div class="dest">Sr./Sra. D. <span class="ln" style="width:52mm"></span><br>Ficha n.º <span class="ln" style="width:18mm"></span> Sección <span class="ln" style="width:22mm"></span><br>EN SU DOMICILIO</div>
<div class="asunto">ASUNTO: Expediente de Regulación de Empleo 1993. Comunicación individual.</div>
<p>Muy señor/a nuestro/a:</p>
<p>Como ya conocerá por la prensa y por la información facilitada al Comité de Empresa, la grave caída de la cartera de pedidos de bienes de equipo y la falta de nuevos proyectos energéticos obligan a esta Compañía a adoptar medidas para asegurar su continuidad.</p>
<p>En consecuencia, la Dirección ha presentado ante el Departamento de Trabajo y Seguridad Social del Gobierno Vasco un <b>Expediente de Regulación de Empleo</b> que afectará a parte de la plantilla de la Fábrica de Galindo mediante suspensiones temporales de contrato y bajas incentivadas, con efectos a partir del <b>1 de enero de 1993</b>.</p>
<p>Le comunicamos que su puesto de trabajo <b>figura en la relación provisional</b> del personal afectado. En los próximos días recibirá citación para una entrevista con el Servicio de Personal, a la que podrá acudir acompañado de un representante sindical.</p>
<p>Lamentamos sinceramente tener que hacerle llegar esta comunicación en fechas tan señaladas. La Dirección confía en que el esfuerzo de todos permita mantener la actividad de la Fábrica.</p>
<p>Atentamente,</p>
<div class="fd"><div class="sello">BABCOCK &amp; WILCOX<br>ESPAÑOLA, S.A.<br>— DIRECCIÓN DE —<br>PERSONAL<br>SESTAO</div>
<div class="f"><i>J. M. Arrieta</i>Fdo.: El Director de Personal</div></div>
<div class="pd">P. D.: Hay otra salida. Mi puerta está abierta. — V. K.</div>

<div class="pie">Babcock &amp; Wilcox Española, S.A. · Reg. Merc. de Vizcaya · Domicilio social: Alameda de Recalde · Bilbao · c.c. Comité de Empresa</div>
</div>
{dirnote(11, "Carta del ERE de Babcock &amp; Wilcox", "Reloj de Kessler · marca 4 · rellena el nombre de un padre o madre")}
</section>'''
