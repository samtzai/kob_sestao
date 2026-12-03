import random
from common import dirnote

def barcode(w=60, h=11, seed=4172):
    r = random.Random(seed); x = 0; bars = ""
    while x < w - 1:
        bw = r.choice([.35, .35, .7, 1.05]); gap = r.choice([.35, .7, .35])
        bars += f'<rect x="{x:.2f}" y="0" width="{bw}" height="{h}"/>'; x += bw + gap
    return f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" fill="#111">{bars}</svg>'

def silueta():
    return ('<svg viewBox="0 0 40 50" width="100%" height="100%"><rect width="40" height="50" fill="#b9c3c7"/>'
            '<circle cx="20" cy="19" r="9" fill="#7d8a90"/><path d="M4 50 C6 34 34 34 36 50 Z" fill="#7d8a90"/>'
            '<path d="M13 15 Q20 7 27 15" stroke="#5f6b70" stroke-width="2.4" fill="none"/></svg>')

def billete(i):
    n = 18734 + i * 7
    return f'''<div class="cut bil" style="left:{13+(i%3)*63}mm;top:{126+(i//3)*36}mm">
<div class="b1">FUNICULAR DE LA REINETA</div>
<div class="b2"><span>LA ESCONTRILLA</span><span class="fl">⇄</span><span>LA REINETA</span></div>
<div class="b3"><span class="cl">IDA</span><span class="pr">55 <small>PTAS.</small></span><span class="no">N.º {n:06d}</span></div>
<div class="pun">04 DIC 92</div><div class="pie">Consérvese hasta la salida · Trapagaran</div></div>'''

def ficha(i):
    return f'''<div class="cut noscis tok" style="left:{14+i*31.5}mm;top:204mm"><svg viewBox="0 0 100 100" width="28mm" height="28mm">
<defs><radialGradient id="br{i}" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#ffe9a3"/><stop offset=".55" stop-color="#e9b33a"/><stop offset="1" stop-color="#9c6a12"/></radialGradient>
<path id="cir{i}" d="M50,50 m-37,0 a37,37 0 1,1 74,0 a37,37 0 1,1 -74,0"/></defs>
<circle cx="50" cy="50" r="49" fill="url(#br{i})" stroke="#6b4708" stroke-width="1.4"/><circle cx="50" cy="50" r="30" fill="none" stroke="#6b4708" stroke-width="1"/>
<text font-family="Archivo Black" font-size="7.6" fill="#4a3005" textLength="226" lengthAdjust="spacingAndGlyphs"><textPath href="#cir{i}" startOffset="0">SALA DE JUEGOS TXETXU ★ GRAN VÍA ★ SESTAO ★</textPath></text>
<text x="50" y="42" text-anchor="middle" font-family="Archivo Black" font-size="8" fill="#4a3005">VALE</text>
<text x="50" y="56" text-anchor="middle" font-family="'Press Start 2P'" font-size="11" fill="#4a3005">1</text>
<text x="50" y="65" text-anchor="middle" font-family="Archivo Black" font-size="6.4" fill="#4a3005">PARTIDA</text>
<text x="50" y="74" text-anchor="middle" font-family="Archivo Narrow" font-weight="700" font-size="5.6" fill="#4a3005">5 DUROS</text></svg></div>'''

def html():
    bils = "".join(billete(i) for i in range(6))
    fichas = "".join(ficha(i) for i in range(6))
    return f'''
<section class="page objetos">
<style>
.objetos h2{{position:absolute;left:13mm;top:6mm;margin:0;font:12pt "Anton";letter-spacing:.12em;color:var(--acero)}}
.objetos .lbl{{position:absolute;font:8pt "Anton";letter-spacing:.1em;color:var(--oxido)}}
.objetos .tarj{{left:19mm;top:20mm;width:171.2mm;height:54mm;display:flex}}
.objetos .cara{{width:85.6mm;height:54mm;border-radius:3.2mm;overflow:hidden;position:relative;background:linear-gradient(160deg,#f7f7f4,#e3e6e6)}}
.objetos .fold{{position:absolute;left:85.6mm;top:-3mm;bottom:-3mm;border-left:.3mm dashed #999}}
.objetos .fold span{{position:absolute;top:-3.6mm;left:-10mm;width:20mm;text-align:center;font:6.5pt "Alegreya Sans";color:#888}}
.objetos .top{{height:12mm;background:var(--acero);color:#fff;display:flex;align-items:center;padding:0 3mm;gap:2.2mm}}
.objetos .logo{{width:9mm;height:9mm;border:.6mm solid #fff;border-radius:1mm;font:7.5pt/8.2mm "Archivo Black";text-align:center;letter-spacing:-.02em}}
.objetos .emp{{font:7pt/1.15 "Archivo Narrow";font-weight:600;letter-spacing:.04em}}
.objetos .emp b{{font:9.2pt "Archivo Black";letter-spacing:.02em;display:block}}
.objetos .ftt{{position:absolute;left:3mm;top:15mm;width:19mm;height:24mm;border:.3mm solid #889}}
.objetos .dat{{position:absolute;left:25mm;top:15mm;right:3mm;font:7pt/1.32 "Archivo Narrow";color:#222}}
.objetos .dat .n{{font:10.5pt "Archivo Black";color:#111;line-height:1.1}}
.objetos .dat .c{{font-size:7.6pt;font-weight:600;color:var(--acero)}}
.objetos .acc{{position:absolute;left:0;right:0;bottom:0;height:9mm;background:repeating-linear-gradient(90deg,#F07A1A 0 6mm,#e06a0c 6mm 6.5mm);color:#fff;font:7.4pt "Archivo Black";letter-spacing:.12em;display:flex;align-items:center;justify-content:space-between;padding:0 3mm}}
.objetos .wm{{position:absolute;right:3mm;top:27mm;font:22pt "Archivo Black";color:rgba(44,88,111,.12);letter-spacing:-.02em}}
.objetos .chipx{{position:absolute;right:4mm;top:15.5mm;width:10mm;height:8mm;border-radius:1.4mm;background:linear-gradient(135deg,#e9cf7c,#b18a2c);border:.2mm solid #8a6a1b}}
.objetos .mag{{position:absolute;left:0;right:0;top:5mm;height:11mm;background:linear-gradient(#222,#000 40%,#1b1b1b)}}
.objetos .bk{{position:absolute;left:4mm;right:4mm;top:19mm;font:5.9pt/1.3 "Archivo Narrow";color:#333}}
.objetos .bk b{{font-weight:700}}
.objetos .bc{{position:absolute;left:4mm;bottom:4mm}}
.objetos .bcn{{position:absolute;left:4mm;bottom:1mm;font:5.5pt "Courier Prime";letter-spacing:.25em}}
.objetos .firma{{position:absolute;right:4mm;bottom:5mm;width:30mm;border-top:.2mm solid #555;font:5.5pt "Archivo Narrow";text-align:center;color:#555}}
.objetos .firma i{{position:absolute;left:3mm;top:-6mm;font:10pt "Kalam";color:#1d3f9e;font-style:normal;transform:rotate(-6deg)}}
.objetos .peg{{left:19mm;top:88mm;width:78mm;height:26mm;background:#F07A1A;border-radius:2mm;color:#111;display:flex;flex-direction:column;justify-content:center;align-items:center;
  box-shadow:inset 0 0 0 1.2mm #F07A1A,inset 0 0 0 1.6mm #111;clip-path:polygon(0 0,100% 0,100% 72%,88% 100%,0 100%)}}
.objetos .peg .a{{font:7pt "Archivo Black";letter-spacing:.22em}}
.objetos .peg .b{{font:19pt/1 "Archivo Black";letter-spacing:.04em}}
.objetos .peg .c{{font:6pt "Archivo Narrow";font-weight:600;letter-spacing:.1em}}
.objetos .pegnota{{position:absolute;left:104mm;top:88mm;width:90mm;font:8.6pt/1.35 "Alegreya Sans";color:var(--suave)}}
.objetos .bil{{width:57mm;height:30mm;border-radius:1mm;padding:1.6mm 2.4mm;background:#e7f0d2;overflow:hidden;
  background-image:repeating-linear-gradient(45deg,rgba(0,80,40,.05) 0 1mm,transparent 1mm 2mm)}}
.objetos .bil:nth-of-type(even){{background-color:#f6dcd6}}
.objetos .b1{{font:8.4pt "Archivo Black";letter-spacing:.06em;color:#1c4a2c;text-align:center;border-bottom:.3mm solid #1c4a2c;padding-bottom:.6mm}}
.objetos .b2{{display:flex;justify-content:space-between;font:6.6pt "Archivo Narrow";font-weight:700;margin-top:1.2mm;color:#222}}
.objetos .b2 .fl{{font-family:"DejaVu Sans"}}
.objetos .b3{{display:flex;justify-content:space-between;align-items:baseline;margin-top:1mm}}
.objetos .b3 .cl{{font:9pt "Anton";color:#b3441a;letter-spacing:.1em}}
.objetos .b3 .pr{{font:16pt "Anton";color:#111}}
.objetos .b3 .pr small{{font-size:7pt}}
.objetos .b3 .no{{font:7pt "Courier Prime";font-weight:bold;color:#a01010}}
.objetos .pun{{position:absolute;right:3mm;top:20.4mm;font:6.4pt "Courier Prime";font-weight:bold;color:#5b2a8a;transform:rotate(-4deg);opacity:.85}}
.objetos .pie{{position:absolute;left:2.4mm;bottom:1.1mm;font:5.2pt "Archivo Narrow";color:#555}}
.objetos .rec{{left:13mm;top:245mm;width:150mm;height:34mm;display:flex;background:#111}}
.objetos .scr{{width:92mm;padding:2mm 4mm;background:radial-gradient(ellipse at center,#14203a,#05070d);font-family:"Press Start 2P";color:#fff}}
.objetos .scr .t{{font-size:9pt;color:#ff4a3a;text-align:center;margin-bottom:2.4mm;letter-spacing:.1em}}
.objetos .scr .l{{display:flex;justify-content:space-between;font-size:7pt;margin:1.2mm 6mm;color:#7fe3ff}}
.objetos .scr .y{{color:#ffd23a}}
.objetos .side{{flex:1;background:var(--mostaza);padding:2.4mm 3mm;font:8pt/1.25 "Alegreya Sans";color:#111}}
.objetos .side b{{font:9pt "Archivo Black"}}
.objetos .side .p{{font-style:italic}}
.objetos .cst{{margin-top:1.6mm;font:6.6pt "Press Start 2P"}}
.objetos .tok{{border-radius:50%;outline-offset:1.2mm}}
</style>
<h2>OBJETOS DE LA CUADRILLA · RECORTAR</h2>
<div class="lbl" style="left:19mm;top:15mm">TARJETA MAGNÉTICA · LEIRE (VÍA B) — RECORTA, DOBLA POR EL CENTRO Y PEGA</div>
<div class="cut tarj"><div class="cara">
<div class="top"><div class="logo">B&amp;W</div><div class="emp"><b>BABCOCK &amp; WILCOX</b>ESPAÑOLA, S.A. · FÁBRICA DE GALINDO · SESTAO</div></div>
<div class="ftt">{silueta()}</div><div class="wm">B&amp;W</div>
<div class="dat"><div class="n">RAMÓN GARAI</div><div class="c">INGENIERO · DIRECCIÓN TÉCNICA</div>
Ficha n.º <b>04172</b> · Grupo prof. 1<br>Expedida: 03-I-1990 · Válida: 31-XII-1993<br>Acceso: OFICINAS · NAVES 1–9</div>
<div class="acc"><span>ACCESO</span><span>NIVEL 3</span></div></div>
<div class="cara" style="background:linear-gradient(200deg,#f3f3ef,#dfe2e2)"><div class="mag"></div>
<div class="bk"><b>TARJETA PERSONAL E INTRANSFERIBLE.</b> Su uso está sujeto a las normas de seguridad de la fábrica. Debe mostrarse en todo momento y pasarse por el lector a la entrada y a la salida de cada recinto.<br>Si la encuentra, devuélvala al Servicio de Seguridad (Prosegur) · Puerta principal · Fábrica de Galindo · 48910 Sestao (Vizcaya).</div>
<div class="bc">{barcode(44, 7)}</div><div class="bcn">0417 2199 0103</div>
<div class="firma"><i>R. Garai</i>Firma del titular</div></div>
<div class="fold"><span>doblar</span></div></div>
<div class="lbl" style="left:19mm;top:83mm">PEGATINA DE LA CAZADORA DE GORKA · NAIARA</div>
<div class="cut peg"><div class="a">B&amp;W · ACCESO RESTRINGIDO</div><div class="b">NAVE 9 · SÓTANO 3</div><div class="c">PERSONAL AUTORIZADO · TURNO DE NOCHE</div></div>
<div class="pegnota"><b>Consejo:</b> imprímela en papel adhesivo o pégala con celo en una cazadora vaquera de verdad. La esquina cortada es la que Gorka despegó con la uña.<br><br><b>Vales de Txetxu:</b> en cartulina, recorta los círculos. Txetxu regala uno «si le cuentas un rumor bueno». Vale por una partida de cinco duros (o úsalos como fichas extra).</div>
<div class="lbl" style="left:13mm;top:121mm">BILLETES DEL FUNICULAR DE LA REINETA · ESCENA 3 (VIERNES 4)</div>
{bils}
<div class="lbl" style="left:13mm;top:197mm">VALES DE LA SALA DE JUEGOS DE TXETXU (GRAN VÍA)</div>
{fichas}
<div class="lbl" style="left:13mm;top:238mm">RÉCORD DE LA MÁQUINA DE TXETXU · IKER (ESCENA 1) — «TXI» Y «ALX» SIGUEN ARRIBA</div>
<div class="cut rec"><div class="scr"><div class="t">HIGH SCORE</div>
<div class="l"><span>1ST</span><span>0987600</span><span class="y">ALX</span></div>
<div class="l"><span>2ND</span><span>0987400</span><span class="y">TXI</span></div>
<div class="l"><span>3RD</span><span>0512300</span><span>GKA</span></div>
<div class="l"><span>4TH</span><span>0498100</span><span>JON</span></div></div>
<div class="side"><b>SALA DE JUEGOS TXETXU</b><br>Gran Vía · Sestao<br><br>«No la desenchufo, chaval. Hasta que vuelva.»<br><span class="p">— Txetxu</span><div class="cst">5 DUROS · 1 CRÉDITO</div></div></div>
{dirnote(4, "Objetos de la cuadrilla", "Inicio (Leire, Naiara) · Escena 3 · Txetxu")}
</section>'''
