from common import dirnote
TEL = "(94) 496 21 87"

def html():
    tabs = "".join(f'<div class="tab"><span>ALEX · {TEL}</span></div>' for _ in range(9))
    return f'''
<section class="page cartel">
<style>
.cartel{{background:#d9d9d6}}
.cartel .hoja{{position:absolute;left:14mm;top:13mm;width:182mm;height:266mm;background:url(img/fotocopia.jpg) center/cover;transform:rotate(-1.1deg);
  box-shadow:0 0 0 .2mm #aaa}}
.cartel .cont{{position:absolute;inset:7mm 9mm 0 9mm;transform:rotate(.6deg)}}
.cartel h1{{font:50pt/0.9 "Anton";text-align:center;margin:0;letter-spacing:.04em;color:#111}}
.cartel .ext{{font:17pt "Archivo Black";text-align:center;letter-spacing:.18em;margin:2mm 0 4mm;border-top:1.2mm solid #111;border-bottom:1.2mm solid #111;padding:1.2mm 0;color:#111}}
.cartel .row{{display:flex;gap:6mm}}
.cartel .foto{{width:82mm;height:106mm;background:url(img/alex_semitono.png) center 20%/cover;border:1mm solid #111}}
.cartel .datos{{flex:1;font:12pt/1.34 "Archivo Narrow";color:#111}}
.cartel .nombre{{font:26pt/1 "Anton";letter-spacing:.03em;margin-bottom:2mm}}
.cartel .edad{{font:15pt "Archivo Black";margin-bottom:3mm}}
.cartel .datos b{{font-weight:700}}
.cartel .dl{{margin:0;padding:0;list-style:none}}
.cartel .dl li{{margin-bottom:1.3mm}}
.cartel .llamar{{margin-top:9mm;text-align:center;font:14pt "Archivo Black";color:#111}}
.cartel .tel{{font:46pt/1 "Anton";text-align:center;letter-spacing:.05em;color:#111}}
.cartel .peq{{text-align:center;font:10.5pt "Archivo Narrow";margin-top:1.5mm;color:#111}}
.cartel .tabs{{position:absolute;left:0;right:0;bottom:0;height:52mm;display:flex;border-top:.4mm dashed #333}}
.cartel .tab{{flex:1;border-right:.4mm dashed #333;position:relative}}
.cartel .tab:last-child{{border-right:0}}
.cartel .tab span{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-90deg);white-space:nowrap;font:9.6pt "Archivo Black";color:#111}}
.cartel .tape{{position:absolute;width:36mm;height:11mm;background:rgba(236,230,196,.72);box-shadow:0 .3mm .6mm rgba(0,0,0,.15)}}
.cartel .rasgado{{position:absolute;bottom:-1mm;left:-1mm;width:21.4mm;height:45mm;background:#d9d9d6;clip-path:polygon(0 4%,30% 0,62% 6%,100% 2%,100% 100%,0 100%)}}
.cartel .nota{{position:absolute;right:6mm;top:131mm;font:15pt "Kalam";color:#222;transform:rotate(-7deg);opacity:.85}}
</style>
<div class="hoja"><div class="cont">
<h1>DESAPARECIDO</h1>
<div class="ext">NIÑO EXTRAVIADO · ¿LO HAS VISTO?</div>
<div class="row"><div class="foto"></div>
<div class="datos"><div class="nombre">ALEX ETXEBARRIA</div><div class="edad">8 AÑOS</div>
<ul class="dl">
<li><b>Desapareció</b> el sábado <b>14 de octubre de 1989</b>, por la tarde, en la zona de minas de <b>La Arboleda</b> (Valle de Trápaga).</li>
<li><b>Estatura:</b> 1,28 m. Delgado. Pelo castaño oscuro, alborotado. Ojos marrones.</li>
<li><b>Vestía:</b> jersey de rayas granate y azul marino, camisa blanca, pantalón de chándal azul y zapatillas blancas.</li>
<li><b>Iba con</b> su bici pequeña, con un cascabel en el manillar.</li>
<li>Es un niño tímido. Si le llamas por su nombre, <b>contesta</b>.</li></ul></div></div>
<div class="llamar">SI TIENE CUALQUIER INFORMACIÓN, LLAME A LA FAMILIA</div>
<div class="tel">{TEL}</div>
<div class="peq">o avise en la Policía Municipal de Sestao o en cualquier comisaría. <b>Se agradecerá cualquier dato.</b> Gracias.</div>
<div class="nota">ya tiene 11 años</div>
</div>
<div class="tabs">{tabs}</div>
<div class="rasgado"></div>
</div>
<div class="tape" style="left:8mm;top:9mm;transform:rotate(-38deg)"></div>
<div class="tape" style="right:9mm;top:9mm;transform:rotate(33deg)"></div>
<div class="tape" style="left:6mm;bottom:58mm;transform:rotate(30deg)"></div>
<div class="tape" style="right:7mm;bottom:60mm;transform:rotate(-28deg)"></div>
{dirnote(2, "Cartel de Alex (fotocopia de 1989)", "Escena 1 · Reloj marca 2 · Interludio A")}
</section>'''
