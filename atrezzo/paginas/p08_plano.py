import math
from common import dirnote, glifo

def amonites(cx, cy, r, sw=1.2):
    pts = []
    for i in range(0, 200):
        t = i / 18.0; rr = r * math.exp(-0.18 * (11 - t))
        if t > 11: break
        pts.append((cx + rr * math.cos(t), cy + rr * math.sin(t)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    ribs = "".join(f'<line x1="{cx+r*0.55*math.cos(a):.1f}" y1="{cy+r*0.55*math.sin(a):.1f}" x2="{cx+r*math.cos(a):.1f}" y2="{cy+r*math.sin(a):.1f}"/>' for a in [k * math.pi / 6 for k in range(12)])
    return f'<g stroke="#1F1B18" stroke-width="{sw}" fill="none"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#d8cfb8"/><path d="{d}"/><g stroke-width="{sw*0.6}">{ribs}</g><circle cx="{cx}" cy="{cy}" r="{r*0.18}" fill="#1E9E7C" stroke="none" opacity=".85"/></g>'

def html():
    surf = "M0,96 L60,92 C120,86 170,100 205,108 L232,112 C270,104 300,96 340,104 C420,124 480,190 560,258 C600,292 640,318 700,326 L1000,330"
    coro = "".join(amonites(x, y, r) for x, y, r in [(372,222,14),(404,218,15),(436,224,13),(356,246,12),(388,244,13),(420,246,13),(452,246,11),(372,268,10),(404,268,11),(436,268,10)])
    venas = "".join(f'<path d="{d}" stroke="#1E9E7C" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".9"/>' for d in [
        "M440,281 C520,300 580,320 640,332", "M436,305 C540,335 660,380 768,390", "M300,282 C262,252 246,206 240,160", "M425,325 C520,390 660,450 780,450", "M350,250 C360,215 380,190 396,160"])
    naves = "".join(f'<g><rect x="{x}" y="296" width="54" height="30" fill="#c7cdcf" stroke="#1F1B18" stroke-width="1.4"/><path d="M{x},296 l18,-14 l0,14 l18,-14 l0,14 l18,-14 l0,14" fill="#c0392b" stroke="#1F1B18" stroke-width="1"/></g>' for x in (640, 700, 760, 820))
    svg = f'''<svg viewBox="0 0 1000 600" width="281mm" height="168.6mm" font-family="Courier Prime">
<defs>
<pattern id="cal" width="16" height="10" patternUnits="userSpaceOnUse"><rect width="16" height="10" fill="#e7cfa8"/><path d="M0,10 h16 M8,0 v5 M0,5 h16 M0,0 v5 M16,5 v5" stroke="#9a7a52" stroke-width=".8" fill="none"/></pattern>
<pattern id="mar" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#d6d2c4"/><path d="M0,3 h6 M4,8 h6" stroke="#8a8676" stroke-width=".8"/></pattern>
<pattern id="are" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="#e9dfc3"/><circle cx="2" cy="2" r=".9" fill="#8a7a5a"/><circle cx="6.5" cy="6" r=".9" fill="#8a7a5a"/></pattern>
<pattern id="alu" width="12" height="6" patternUnits="userSpaceOnUse"><rect width="12" height="6" fill="#dfe3d0"/><path d="M0,3 q3,-2 6,0 t6,0" stroke="#7d8a6a" stroke-width=".7" fill="none"/></pattern>
</defs>
<rect width="1000" height="600" fill="#f6f0df"/>
<!-- estratos -->
<path d="{surf} L1000,600 L0,600 Z" fill="url(#are)"/>
<path d="{surf} L1000,360 C860,380 700,350 600,330 C470,300 380,330 250,300 C160,282 80,300 0,290 Z" fill="url(#cal)"/>
<path d="M0,290 C80,300 160,282 250,300 C380,330 470,300 600,330 C700,350 860,380 1000,360 L1000,410 C860,430 700,410 560,400 C420,390 300,420 160,400 C100,392 50,396 0,392 Z" fill="url(#mar)"/>
<path d="M560,258 C600,292 640,318 700,326 L1000,330 L1000,352 C880,360 760,350 680,342 C620,334 590,300 560,258 Z" fill="url(#alu)"/>
<path d="{surf}" fill="none" stroke="#1F1B18" stroke-width="2.4"/>
<!-- cotas -->
<g font-size="11" fill="#5A524B">{''.join(f'<line x1="0" y1="{y}" x2="14" y2="{y}" stroke="#1F1B18"/><text x="18" y="{y+4}" font-weight="bold" fill="#1F1B18" stroke="#f6f0df" stroke-width="3" paint-order="stroke">{c}</text>' for y, c in ((96,"+300"),(173,"+200"),(250,"+100"),(328,"0")))}</g>
<line x1="0" y1="328" x2="1000" y2="328" stroke="#2C586F" stroke-width=".8" stroke-dasharray="3 4"/>
<text x="990" y="322" text-anchor="end" font-size="11" fill="#2C586F">cota 0 · nivel de la ría</text>
<!-- superficie: lagos, bocamina, vega -->
<path d="M110,88 q24,10 48,0 z" fill="#6c9a7c" stroke="#1F1B18"/><text x="134" y="80" text-anchor="middle" font-size="11">lago</text>
<path d="M226,112 l10,0 l0,8 l-10,0 z" fill="#1F1B18"/>
<text x="232" y="64" text-anchor="middle" font-family="Archivo Black" font-size="13">BOCAMINA</text>
<text x="232" y="78" text-anchor="middle" font-size="11">La Arboleda</text><line x1="232" y1="82" x2="232" y2="108" stroke="#1F1B18" stroke-width="1"/>
{naves}
<text x="760" y="274" text-anchor="middle" font-family="Archivo Black" font-size="13">BABCOCK &amp; WILCOX · vega del Galindo</text>
<text x="787" y="318" text-anchor="middle" font-family="Archivo Black" font-size="10" fill="#fff">NAVE 9</text>
<path d="M944,330 q12,14 24,0" fill="#9fb8bb" stroke="#1F1B18"/><text x="956" y="350" text-anchor="middle" font-size="11" fill="#2C586F">Galindo</text>
<!-- galerías (tinta, 1974) -->
<g stroke="#1F1B18" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M231,118 L231,150 L420,150"/><path d="M231,150 L150,150"/></g>
<g stroke="#f6f0df" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M231,118 L231,150 L420,150"/><path d="M231,150 L150,150"/></g>
<text x="300" y="174" text-anchor="middle" font-family="Archivo Black" font-size="12.5">GALERÍA DE LAS ÁNIMAS</text>
<text x="96" y="138" font-size="10.5">galería ciega (agua)</text>
<text x="246" y="128" font-size="10.5">−40 m</text>
<!-- la nave fósil --><g transform="translate(-30,45)">
<path d="M332,176 C340,160 470,156 484,178 C500,210 494,272 470,286 C430,300 360,300 338,284 C318,262 320,200 332,176 Z" fill="#20302c" stroke="#1F1B18" stroke-width="2"/>
<path d="M430,106 L430,170" stroke="#1F1B18" stroke-width="5"/><path d="M430,106 L430,172" stroke="#f6f0df" stroke-width="2.4"/>
{coro}

<g transform="translate(476,190)"><circle r="9" fill="#f6f0df" stroke="#B3441A" stroke-width="1.6"/><text y="4.5" text-anchor="middle" font-family="Archivo Black" font-size="12" fill="#B3441A">✱</text></g>
<text x="514" y="180" font-size="10.5" fill="#B3441A">signo grabado en la roca</text>
<text x="514" y="192" font-size="10.5" fill="#B3441A">(ver detalle)</text></g>
<text x="380" y="368" text-anchor="middle" font-family="Archivo Black" font-size="13">LA NAVE FÓSIL · «EL CORO»</text>
<text x="380" y="381" text-anchor="middle" font-size="10.5">cúpula con amonites en gradas, como un teatro</text>
<!-- vetas -->
{venas}
<!-- añadidos a lápiz rojo -->
<g font-family="Kalam" fill="#c0261a">
<path d="M300,96 L300,150" stroke="#c0261a" stroke-width="2.2" stroke-dasharray="4 3"/>
<text x="262" y="40" font-size="15">pozo abierto por B&amp;W (¿1989?)</text><path d="M300,46 L300,92" stroke="#c0261a" stroke-width="1"/>
<path d="M190,150 C190,280 230,400 400,402 C560,404 680,393 770,392" stroke="#c0261a" stroke-width="3" stroke-dasharray="10 6" fill="none"/>
<text x="118" y="226" font-size="14" transform="rotate(74 118 226)">túnel de B&amp;W · 1983–84</text>
<text x="470" y="424" font-size="15">≈ 400 m a oscuras · 1,20 de alto</text>
<text x="64" y="186" font-size="14">entrada tapada</text><text x="64" y="201" font-size="14">con tablones →</text>
<rect x="770" y="348" width="76" height="16" fill="none" stroke="#c0261a" stroke-width="1.4"/><rect x="770" y="366" width="76" height="16" fill="none" stroke="#c0261a" stroke-width="1.4"/>
<rect x="770" y="384" width="76" height="16" fill="#c0261a" fill-opacity=".18" stroke="#c0261a" stroke-width="2.4"/>
<text x="808" y="360" text-anchor="middle" font-size="11">sótano 1</text><text x="808" y="378" text-anchor="middle" font-size="11">sótano 2</text>
<text x="808" y="397" text-anchor="middle" font-size="12.5" font-weight="bold">SÓTANO 3</text>
<path d="M808,326 L808,348" stroke="#c0261a" stroke-width="1.6"/>
<path d="M760,470 C760,420 900,420 900,470 Z" fill="#c0261a" fill-opacity=".1" stroke="#c0261a" stroke-width="2" stroke-dasharray="6 4"/>
<path d="M808,400 L820,430" stroke="#c0261a" stroke-width="1.6"/>
<text x="830" y="496" text-anchor="middle" font-size="15">¿colector? cobre y hormigón · 1992</text>
<text x="600" y="520" font-size="14">las vetas brillan más cuanto más cerca…</text>
</g>
<!-- leyenda -->
<g font-size="10.5" transform="translate(20,440)"><rect width="300" height="140" fill="#fbf6ea" stroke="#1F1B18"/>
<text x="10" y="18" font-family="Archivo Black" font-size="11">LEYENDA</text>
<rect x="10" y="28" width="22" height="13" fill="url(#cal)" stroke="#1F1B18" stroke-width=".6"/><text x="40" y="38">Calizas con hierro (Cretácico inferior)</text>
<rect x="10" y="47" width="22" height="13" fill="url(#mar)" stroke="#1F1B18" stroke-width=".6"/><text x="40" y="57">Margas</text>
<rect x="10" y="66" width="22" height="13" fill="url(#are)" stroke="#1F1B18" stroke-width=".6"/><text x="40" y="76">Areniscas</text>
<rect x="10" y="85" width="22" height="13" fill="url(#alu)" stroke="#1F1B18" stroke-width=".6"/><text x="40" y="95">Aluvial de la vega del Galindo</text>
<line x1="10" y1="110" x2="32" y2="110" stroke="#1E9E7C" stroke-width="2.4"/><text x="40" y="114">Vetas verdes luminosas («zumban»)</text>
<line x1="10" y1="128" x2="32" y2="128" stroke="#c0261a" stroke-width="2.4" stroke-dasharray="6 3"/><text x="40" y="132" fill="#c0261a">Añadidos posteriores a lápiz rojo</text></g>
</svg>'''
    return f'''
<section class="page land plano">
<style>
.plano{{background:#e9e5da}}
.plano .marco{{position:absolute;left:8mm;top:8mm;width:281mm;height:168.6mm;border:.8mm solid var(--tinta);overflow:hidden}}
.plano .cajetin{{position:absolute;right:8mm;top:176.6mm;width:281mm;height:22mm;border:.8mm solid var(--tinta);border-top:0;background:#fbf6ea;display:flex;font:8pt/1.25 "Courier Prime"}}
.plano .cajetin>div{{border-right:.4mm solid var(--tinta);padding:1.6mm 2.4mm}}
.plano .cajetin .t{{flex:2.2}}
.plano .cajetin .t b{{font:11.5pt "Archivo Black";display:block;letter-spacing:.02em}}
.plano .cajetin .n{{flex:.7;text-align:center}}
.plano .cajetin .n b{{font:22pt/1 "Archivo Black";display:block}}
.plano .cajetin .g{{flex:1.15;display:flex;gap:2mm;align-items:center;border-right:0}}
.plano .cajetin .g span{{font:7.4pt/1.2 "Courier Prime"}}
.plano .det{{position:absolute;left:12mm;top:11mm;width:40mm;background:#fbf6ea;border:.5mm solid var(--tinta);padding:1.4mm;text-align:center;font:7.4pt "Courier Prime"}}
.plano .nc{{position:absolute;right:14mm;top:12mm;font:15pt "Permanent Marker";color:#c0261a;transform:rotate(4deg)}}
</style>
<div class="marco">{svg}</div>
<div class="cajetin"><div class="t"><b>CORTE ESQUEMÁTICO LA ARBOLEDA – VEGA DEL GALINDO</b>Sociedad de Ciencias Naturales de Sestao · Sección de Paleontología<br>Levantado: F. Ugarte, junio de 1974 · Añadidos a lápiz rojo: 1984–1992<br>Escala horizontal aprox. 1:10.000 · vertical exagerada · no apto para minería</div>
<div class="n">PLANO N.º<b>3</b>Anexo al informe 7/1974</div>
<div class="g">{glifo(17, "#1F1B18", 2.4)}<span><b>✱ Detalle del signo</b><br>grabado en la pared<br>este de la cúpula.<br>Ø aprox. 1,5 m</span></div></div>
<div class="nc">NO COPIAR</div>
{dirnote(8, "Plano de la nave fósil (caja fuerte de Francisco)", "Escena 4 (éxito pleno) o Escena 7 · B3 · glifo Dif. 4")}
</section>'''
