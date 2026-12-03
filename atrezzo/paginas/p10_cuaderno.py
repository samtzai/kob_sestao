from common import dirnote, glifo

def hoja(x, titulo, cuerpo, extra=""):
    return f'''<div class="cut hj" style="left:{x}mm;top:9mm"><div class="tapa"><span>{titulo}</span><span class="er">E. R.</span></div>
<div class="espiral">{"".join('<i></i>' for _ in range(17))}</div><div class="txt">{cuerpo}</div>{extra}</div>'''

def html():
    p1 = '''<p><b>Sujeto A.</b> — 11 años · aquí desde el 14-X-89</p>
<p><u>RESERVA</u>: no es energía, es <b>carga</b>. Se llena cuando alguien le <b>habla</b> (¡no con la máquina!). Máx. observado: <b class="r">12</b>.</p>
<p>Coste aprox. de cada cosa que hace:<br>· mover objetos (≤ 10 kg) → <b>1</b><br>· «ver» el rastro, cables, cámaras → <b>1</b><br>· escudo (paró el carro de la cena) → <b>2</b><br>· «parar el tiempo» (¿¿??) → <b>3</b></p>
<p><u>FUGAS DE ÉTER</u> — con 2 o más:<br>1–3 · zumbido, mareo, le sangra la nariz<br>4–5 · <b>FUGA</b>: estallan bombillas, silban las radios → K. lo detecta en control<br>6 · síncope + levitación. No tocarlo. Esperar.</p>
<p>2-XII: vio a su madre en la tele. No duerme. Pregunta por «ama».</p>
<p class="az">Yo le leo los cuentos. Y le pongo las inyecciones. Las dos cosas.</p>'''
    p2 = f'''<p><u>ECLIPSE · 9-XII-92</u> (hora peninsular)<br>parcial <b>22:59</b> · TOTAL <b>00:07 → 01:21</b><br>máx. <b>00:44</b> · fin parcial 02:28</p>
<p>K. quiere conectarlo al colector <b>durante la totalidad</b>. Dice que el Coro «despierta» con la sombra.</p>
<p>Estabilidad galerías Sestao–Trapagaran (3 modelos):<br>&nbsp; A → aguanta &nbsp;·&nbsp; B → aguanta &nbsp;·&nbsp; C → <b>colapso</b><br>P(colapso) ≈ <b>1/3</b></p>
<p class="gr">UNA VEZ DE TRES, SE HUNDE TODO.</p>
<p>K. no lo acepta. «Es un margen razonable.»</p>
<div class="gl"><div>{glifo(31, "#1F1B18", 2.2)}</div><p>Este signo sale en sus dibujos. El colgante late cuando pasa cerca de las máquinas. ¿Lo calma? ¿frecuencia más baja?</p></div>'''
    postit = '<div class="postit">Si lo encuentras, no se lo des a K. Lo siento.<span>E.R.</span></div>'
    return f'''
<section class="page land cuaderno">
<style>
.cuaderno{{background:#fff}}
.cuaderno .hj{{width:136mm;height:186mm;background:#fdfbf4;overflow:hidden;
  background-image:linear-gradient(90deg,transparent 15mm,rgba(214,60,60,.5) 15mm,rgba(214,60,60,.5) 15.3mm,transparent 15.3mm),repeating-linear-gradient(180deg,transparent 0 6.7mm,rgba(64,110,190,.35) 6.7mm 6.95mm);background-position:0 0,0 19.4mm}}
.cuaderno .tapa{{height:15mm;background:#F07A1A;display:flex;justify-content:space-between;align-items:center;padding:0 5mm 0 16mm;color:#fff;font:11pt "Archivo Black";letter-spacing:.06em;
  box-shadow:inset 0 -1.2mm 0 #c85f0c}}
.cuaderno .er{{font:15pt "Permanent Marker";letter-spacing:.04em}}
.cuaderno .espiral{{position:absolute;left:3mm;top:17mm;bottom:3mm;display:flex;flex-direction:column;justify-content:space-between}}
.cuaderno .espiral i{{display:block;width:4mm;height:4mm;border-radius:50%;background:#e7e2d4;box-shadow:inset .4mm .4mm .8mm rgba(0,0,0,.35)}}
.cuaderno .txt{{position:absolute;left:18mm;right:6mm;top:20.2mm;font:11.3pt/6.95mm "Kalam";color:#1b2a55}}
.cuaderno .txt p{{margin:0 0 6.95mm}}
.cuaderno .txt b{{font-weight:bold}}
.cuaderno .r{{color:#c0261a}}
.cuaderno .az{{color:#3a3a3a;font-style:italic}}
.cuaderno .gr{{font:16pt/6.95mm "Permanent Marker";color:#c0261a;text-decoration:underline double;text-underline-offset:1mm}}
.cuaderno .gl{{display:flex;gap:3mm;align-items:flex-start}}
.cuaderno .gl p{{margin:0}}
.cuaderno .postit{{position:absolute;right:8mm;bottom:5mm;width:62mm;height:33mm;background:#fff27a;transform:rotate(-2.5deg);padding:3mm 4mm;font:12.4pt/1.22 "Kalam";color:#1F1B18;
  box-shadow:.6mm 1.2mm 2mm rgba(0,0,0,.22)}}
.cuaderno .postit span{{display:block;text-align:right;font:15pt "Permanent Marker";margin-top:1mm}}
.cuaderno .mancha{{position:absolute;left:60mm;top:120mm;width:34mm;height:34mm;border-radius:50%;border:1.4mm solid rgba(120,70,20,.16);border-right-color:rgba(120,70,20,.05)}}
</style>
{hoja(9, "SUJETO A. · NOTAS", p1, '<div class="mancha"></div>')}
{hoja(152, "EL ECLIPSE", p2, postit)}
{dirnote(10, "Cuaderno naranja de la Dra. Ramos (2 páginas)", "Escena 5 · bolsillo de la bata de Alex · C1")}
</section>'''
