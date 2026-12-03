from common import dirnote

TIMES = [("22:59", "Empieza la fase parcial", "miércoles 9"), ("00:07", "Empieza la TOTALIDAD", "ya jueves 10"), ("00:44", "MÁXIMO del eclipse", ""),
         ("01:21", "Termina la totalidad", ""), ("02:28", "Termina la fase parcial", "")]

def diagrama():
    return '''<svg viewBox="0 0 600 170" width="160mm" height="45mm" font-family="Special Elite" fill="#3f2f86">
<circle cx="50" cy="85" r="40" fill="none" stroke="#3f2f86" stroke-width="2.4"/>
<g stroke="#3f2f86" stroke-width="2">''' + "".join(f'<line x1="{50+48*__import__("math").cos(a*0.5236):.1f}" y1="{85+48*__import__("math").sin(a*0.5236):.1f}" x2="{50+58*__import__("math").cos(a*0.5236):.1f}" y2="{85+58*__import__("math").sin(a*0.5236):.1f}"/>' for a in range(12)) + '''</g>
<text x="50" y="160" text-anchor="middle" font-size="14">SOL</text>
<path d="M90,45 L330,62 L560,78 M90,125 L330,108 L560,92" stroke="#3f2f86" stroke-width="1" fill="none" stroke-dasharray="4 4"/>
<path d="M330,62 L520,85 L330,108 Z" fill="#3f2f86" fill-opacity=".28" stroke="#3f2f86" stroke-width="1.2"/>
<circle cx="330" cy="85" r="24" fill="#fff" stroke="#3f2f86" stroke-width="2.4"/>
<path d="M318,72 q10,6 6,14 q-6,8 4,14 M336,66 q-4,10 6,12" stroke="#3f2f86" stroke-width="1.6" fill="none"/>
<text x="330" y="136" text-anchor="middle" font-size="14">TIERRA</text>
<circle cx="470" cy="85" r="11" fill="#b0405a" fill-opacity=".55" stroke="#3f2f86" stroke-width="2"/>
<text x="470" y="62" text-anchor="middle" font-size="14">LUNA</text>
<text x="420" y="128" text-anchor="middle" font-size="12">sombra (umbra)</text>
<text x="420" y="34" text-anchor="middle" font-size="12">penumbra</text>
<path d="M470,100 L470,112 M455,118 L440,124" stroke="#3f2f86" stroke-width="1"/>
</svg>'''

def recorrido():
    lunas = ""
    for i, (x, t) in enumerate([(70, "22:59"), (170, "00:07"), (270, "00:44"), (370, "01:21"), (470, "02:28")]):
        y = 64 - i * 6
        lunas += f'<circle cx="{x}" cy="{y}" r="22" fill="{"#b0405a" if 1 <= i <= 3 else "#fff"}" fill-opacity="{.55 if 1 <= i <= 3 else 1}" stroke="#3f2f86" stroke-width="2"/><text x="{x}" y="{y+42}" text-anchor="middle" font-size="15" font-family="Courier Prime" font-weight="bold">{t}</text>'
    return f'''<svg viewBox="0 0 540 120" width="122mm" height="27mm" fill="#3f2f86"><ellipse cx="270" cy="52" rx="150" ry="48" fill="#3f2f86" fill-opacity=".14" stroke="#3f2f86" stroke-dasharray="5 4"/>
<ellipse cx="270" cy="52" rx="62" ry="40" fill="#3f2f86" fill-opacity=".2"/>{lunas}<path d="M20,78 L520,30" stroke="#3f2f86" stroke-width="1" stroke-dasharray="2 4"/></svg>'''

def html():
    filas = "".join(f'<tr><td class="h">{h}</td><td>{t}</td><td class="d">{d}</td></tr>' for h, t, d in TIMES)
    circs = "".join(f'<div class="oc"><div class="c"></div><span>{t}</span></div>' for t in ("23:15", "23:45", "00:15", "00:44", "01:15", "01:45"))
    return f'''
<section class="page eclipse">
<style>
.eclipse{{background:#fff}}
.eclipse .hoja{{position:absolute;inset:8mm 8mm 9mm;background:url(img/fotocopia.jpg) center/cover;color:#3f2f86;padding:7mm 10mm}}
.eclipse .cab{{display:flex;justify-content:space-between;font:9pt "Special Elite";border-bottom:.5mm solid #3f2f86;padding-bottom:1.4mm}}
.eclipse h1{{font:29pt/1 "Archivo Black";margin:3mm 0 .6mm;letter-spacing:.01em;color:#3f2f86}}
.eclipse .fe{{font:13pt "Special Elite";margin-bottom:2mm}}
.eclipse .dg{{text-align:center;margin:1mm 0}}
.eclipse .row{{display:flex;gap:6mm}}
.eclipse table{{border-collapse:collapse;font:10.4pt "Special Elite";width:100%}}
.eclipse td{{border-bottom:.3mm dotted #3f2f86;padding:1.1mm 1.2mm}}
.eclipse td.h{{font:15pt "Courier Prime";font-weight:bold;width:21mm}}
.eclipse td.d{{font-size:8.6pt;text-align:right}}
.eclipse h3{{font:11pt "Archivo Black";margin:3mm 0 1mm;color:#3f2f86}}
.eclipse p{{font:9.6pt/1.36 "Special Elite";margin:0 0 1.4mm}}
.eclipse .obs{{display:flex;justify-content:space-between;margin-top:1.4mm}}
.eclipse .oc{{text-align:center;font:9pt "Courier Prime";font-weight:bold}}
.eclipse .oc .c{{width:21mm;height:21mm;border-radius:50%;border:.5mm solid #3f2f86;margin-bottom:.8mm}}
.eclipse .bolin{{font-family:"Kalam";color:#123a9a;line-height:1.12;flex:1}}
.eclipse .boli{{position:absolute;font-family:"Kalam";color:#123a9a;line-height:1.12}}
.eclipse .aut{{position:absolute;left:10mm;right:10mm;bottom:6mm;height:42mm;border-top:.4mm dashed #3f2f86;padding-top:4mm;font:8.8pt/1.7 "Special Elite"}}
.eclipse .aut b{{font:11pt "Archivo Black"}}
.eclipse .aut::before{{content:"✂";font-family:"DejaVu Sans";position:absolute;top:-3mm;left:-1mm;font-size:10pt;background:#fff;color:#3f2f86}}
.eclipse .ln{{display:inline-block;border-bottom:.3mm solid #3f2f86;width:58mm}}
</style>
<div class="hoja">
<div class="cab"><span>CIENCIAS NATURALES · 8.º de E.G.B.</span><span>Prof. Esteban · Hoja de observación n.º 12</span><span>Curso 1992-93</span></div>
<h1>ECLIPSE TOTAL DE LUNA</h1>
<div class="fe">Noche del miércoles 9 al jueves 10 de diciembre de 1992</div>
<div class="dg">{diagrama()}</div>
<div class="row"><div style="flex:1.1"><h3>HORARIO (hora peninsular)</h3><table>{filas}</table>
<p style="margin-top:1.6mm">La totalidad dura <b>1 h 14 min</b>. No hace falta telescopio: se ve a simple vista.</p></div>
<div style="flex:1"><h3>¿POR QUÉ SE PONE ROJA?</h3><p>Durante la totalidad la Luna no desaparece. La atmósfera de la Tierra desvía un poco de luz del Sol hacia la sombra, y solo deja pasar la luz roja (como en los atardeceres). Por eso la Luna se vuelve de color <b>cobre o rojo sangre</b>.</p>
<h3>QUÉ TRAER</h3><p>Ropa de abrigo · linterna con papel de celofán rojo · prismáticos si tenéis · este cuaderno y un lápiz · un termo de Cola Cao.</p></div></div>
<h3>RECORRIDO DE LA LUNA POR LA SOMBRA</h3><div class="row" style="align-items:center;gap:3mm"><div>{recorrido()}</div><div class="bolin" style="font-size:12pt;transform:rotate(-3deg)">¡OJO! A las 00:44, en el máximo, es cuando las brújulas se volverán locas del todo. ¡Traed brújula y apuntad hacia dónde marca! — E.</div></div>
<h3>DIBUJA LA LUNA A ESTAS HORAS <span class="bolin" style="font-size:11.5pt;font-weight:normal;margin-left:4mm">«Una Luna que se enciende justo cuando se apaga.»</span></h3><div class="obs">{circs}</div>
<div class="boli" style="right:14mm;top:44mm;font-size:16pt;transform:rotate(-6deg)">¡fascinante!</div>
<div class="aut"><b>AUTORIZACIÓN · OBSERVACIÓN DEL ECLIPSE</b> — azotea de la Sociedad de Ciencias Naturales, miércoles 9 de diciembre, de 22:30 a 01:30 h.<br>
D./D.ª <span class="ln" style="width:54mm"></span>, padre/madre de <span class="ln" style="width:50mm"></span>,<br>autorizo a mi hijo/a a asistir a la observación acompañado por el profesor Esteban. Firma: <span class="ln" style="width:36mm"></span></div>
</div>
{dirnote(9, "Hoja del eclipse del profe Esteban", "Escena 4 o Interludio C · C2")}
</section>'''
