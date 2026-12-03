import math
from common import dirnote

SEG = [("Controles", "Furgonetas de B&W en la salida hacia La Reineta"), ("Perros", "Sultán olfatea; carteles en los comercios"),
       ("La visita", "Kessler cena con la familia de un PJ"), ("El rumor del ERE", "Los padres reciben cartas"),
       ("El cerco", "Furgonetas por todas las calles"), ("Captura", "Alex, al colector: la Escena 8 es un rescate")]
COL = ["#E9B33A", "#E39A2F", "#D77A26", "#C55A1F", "#B3441A", "#5b1d0b"]

def arc(cx, cy, r1, r2, a0, a1):
    p = lambda r, a: (cx + r * math.sin(a), cy - r * math.cos(a))
    x0, y0 = p(r2, a0); x1, y1 = p(r2, a1); x2, y2 = p(r1, a1); x3, y3 = p(r1, a0)
    return f"M{x0:.2f},{y0:.2f} A{r2},{r2} 0 0,1 {x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} A{r1},{r1} 0 0,0 {x3:.2f},{y3:.2f} Z"

def wrap(t, n):
    out, line = [], ""
    for w in t.split():
        if len(line) + len(w) + 1 > n and line: out.append(line); line = w
        else: line = (line + " " + w).strip()
    return out + [line]

def reloj():
    g = ""
    for i, (lab, det) in enumerate(SEG):
        a0, a1 = math.radians(i * 60 + 1.2), math.radians((i + 1) * 60 - 1.2)
        g += f'<path d="{arc(120,120,50,112,a0,a1)}" fill="{COL[i]}" stroke="#1F1B18" stroke-width="2.2"/>'
        am = math.radians(i * 60 + 30); cx, cy = 120 + 84 * math.sin(am), 120 - 84 * math.cos(am)
        fc = "#1F1B18" if i < 3 else "#fff"
        lines = wrap(lab.upper(), 10)
        y0 = cy - 6 - (len(lines) - 1) * 6
        g += f'<text x="{cx:.1f}" y="{y0:.1f}" text-anchor="middle" font-family="Anton" font-size="28" fill="{fc}">{i+1}</text>'
        for k, l in enumerate(lines):
            g += f'<text x="{cx:.1f}" y="{y0+17+k*13:.1f}" text-anchor="middle" font-family="Anton" font-size="12.5" letter-spacing=".6" fill="{fc}">{l}</text>'
    centro = ('<circle cx="120" cy="120" r="47" fill="#F4EBD6" stroke="#1F1B18" stroke-width="2.2"/>'
              '<g stroke="#1F1B18" stroke-width="2.6" fill="none"><circle cx="104" cy="110" r="10"/><circle cx="136" cy="110" r="10"/><path d="M114,110 q6,-5 12,0 M94,108 l-8,-3 M146,108 l8,-3"/></g>'
              '<text x="120" y="138" text-anchor="middle" font-family="Anton" font-size="10.5" letter-spacing="1">EL RELOJ</text>'
              '<text x="120" y="151" text-anchor="middle" font-family="Anton" font-size="10.5" letter-spacing="1">DE KESSLER</text>')
    return f'<svg viewBox="0 0 240 240" width="112mm" height="112mm"><circle cx="120" cy="120" r="117" fill="#1F1B18"/>{g}{centro}</svg>'

def ficha(i):
    return f'''<div class="cut noscis fa" style="left:{11.5+(i%8)*23.6}mm;top:{231+(i//8)*25}mm"><svg viewBox="0 0 100 100" width="21mm" height="21mm">
<defs><radialGradient id="fa{i}" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#7ff0c9"/><stop offset=".55" stop-color="#1E9E7C"/><stop offset="1" stop-color="#0b4f3d"/></radialGradient></defs>
<circle cx="50" cy="50" r="49" fill="url(#fa{i})" stroke="#06261d" stroke-width="2"/>
<g stroke="#e9fff6" stroke-width="2.2" fill="none" opacity=".9"><circle cx="50" cy="50" r="43.5" stroke-dasharray="4 3"/></g>
<g transform="translate(50,52) scale(.78)" fill="#e9fff6"><circle r="13" fill="none" stroke="#e9fff6" stroke-width="3.4"/>{"".join(f'<rect x="-2.6" y="-19" width="5.2" height="7" transform="rotate({k*45})"/>' for k in range(8))}<circle r="4"/></g>
<text x="50" y="79" text-anchor="middle" font-family="'Press Start 2P'" font-size="5.8" fill="#e9fff6">ADVERSIDAD</text>
<text x="50" y="28" text-anchor="middle" font-family="'Press Start 2P'" font-size="6.4" fill="#e9fff6">FICHA</text></svg></div>'''

def html():
    casillas = "".join(f'<div class="cs"><span>{n}</span></div>' for n in range(1, 13))
    fichas = "".join(ficha(i) for i in range(16))
    return f'''
<section class="page marcadores">
<style>
.marcadores h2{{position:absolute;left:12mm;top:7mm;margin:0;font:12pt "Anton";letter-spacing:.12em;color:var(--acero)}}
.marcadores .rel{{left:12mm;top:20mm;width:112mm;height:112mm;border-radius:50%;outline-offset:1.4mm}}
.marcadores .rel::before{{right:auto;left:50mm}}
.marcadores .reg{{position:absolute;left:131mm;top:20mm;width:67mm;font:8.6pt/1.3 "Alegreya Sans"}}
.marcadores .reg h3{{margin:0 0 1.2mm;font:11pt "Anton";letter-spacing:.06em;color:var(--oxido);font-weight:normal}}
.marcadores .reg ul{{margin:0 0 2.4mm;padding-left:4mm}}
.marcadores .reg .bx{{border:.5mm solid var(--tinta);background:var(--papel);padding:2mm 2.6mm;margin-top:2mm}}
.marcadores .res{{left:12mm;top:144mm;width:186mm;height:78mm;border:.8mm solid var(--tinta);background:#0f2b26;color:#e9fff6;padding:3mm 4mm}}
.marcadores .res .t{{font:17pt "Bangers";letter-spacing:.04em;color:#7ff0c9}}
.marcadores .res .t small{{font:9pt "Alegreya Sans";color:#cfe;letter-spacing:0;margin-left:2mm}}
.marcadores .track{{display:flex;gap:1.6mm;margin:2mm 0 2.6mm}}
.marcadores .cs{{width:13.4mm;height:13.4mm;border-radius:50%;border:.5mm dashed #7ff0c9;position:relative;background:rgba(127,240,201,.08)}}
.marcadores .cs span{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:12pt "Anton";color:rgba(127,240,201,.55)}}
.marcadores .cs:nth-child(12){{border-style:solid;border-color:#E9B33A}}
.marcadores .cs:nth-child(12) span{{color:#E9B33A}}
.marcadores .cols{{display:flex;gap:4mm}}
.marcadores .cols>div{{flex:1;font:8.3pt/1.28 "Alegreya Sans"}}
.marcadores .cols h4{{margin:0 0 1mm;font:9.4pt "Anton";letter-spacing:.08em;color:#E9B33A;font-weight:normal}}
.marcadores .cols table{{border-collapse:collapse;width:100%}}
.marcadores .cols td{{padding:.6mm 1mm;border-bottom:.2mm solid rgba(127,240,201,.3);vertical-align:top}}
.marcadores .cols td.c{{font:10pt "Anton";color:#7ff0c9;white-space:nowrap;width:9mm}}
.marcadores .lbl{{position:absolute;left:12mm;top:226mm;font:8pt "Anton";letter-spacing:.1em;color:var(--oxido)}}
.marcadores .fa{{border-radius:50%;outline-offset:.9mm}}
</style>
<h2>MARCADORES DE MESA · RECORTAR EN CARTULINA</h2>
<div class="cut rel">{reloj()}</div>
<div class="reg"><h3>EL RELOJ DE KESSLER · AVANZA 1 CUANDO…</h3>
<ul><li>un poder de Alex provoca una <b>Fuga de Éter</b>;</li><li>la cuadrilla es <b>vista con Alex</b> o falla ruidosamente una infiltración;</li><li><b>termina un día</b> y han dejado un rastro claro (huellas, testigos, una bici abandonada).</li></ul>
<div class="bx"><b>Escena 6:</b> con <b>4 o más marcas</b>, Kessler acude en persona. Con menos, solo van Gorostiza y sus guardias.<br><b>Marca 5:</b> la Escena 6 empieza ya, aunque no toque. Con 5 o más, la entrada de la Escena 8 tiene guardias en cada pasillo (Dif. +2).<br><b>Marca 6:</b> la Escena 8 es un rescate (Dificultades +2 en la entrada).</div>
<div class="bx">{"".join(f"<b>{i+1}. {l}:</b> {d.replace(chr(38), chr(38)+chr(97)+chr(109)+chr(112)+chr(59))}.<br>" for i, (l, d) in enumerate(SEG))}<i>Ponlo a la vista del Director y marca cada segmento con un clip o una chapa.</i></div></div>
<div class="cut res"><div class="t">LA RESERVA DE ALEX <small>máximo 12 · es la única forma de usar poderes</small></div>
<div class="track">{casillas}</div>
<div class="cols">
<div><h4>CÓMO SE LLENA</h4>Cualquiera puede dar fichas a la Reserva en cualquier momento, pero <b>tiene que decirle algo a Alex</b> en voz de su personaje: ánimo, una confesión, una promesa. Quien lo haga con ganas recibe de inmediato <b>1 ficha propia</b> (máximo 6).</div>
<div><h4>PODERES</h4><table>
<tr><td class="c">1</td><td><b>Telequinesis menor:</b> mover hasta 10 kg, atrancar una puerta, accionar una palanca lejana.</td></tr>
<tr><td class="c">1</td><td><b>Visión de energía:</b> ver el rastro verde del Éter, cables y cámaras.</td></tr>
<tr><td class="c">2</td><td><b>Escudo de resonancia:</b> frenar una furgoneta, amortiguar una caída.</td></tr>
<tr><td class="c">3</td><td><b>Distorsión temporal:</b> congelar unos segundos.</td></tr></table></div>
<div><h4>EL PRECIO · 1d6</h4>Con un poder de <b>2 fichas o más</b> (o si el Director lo pide en un lugar cargado de Éter), quien lo activa tira 1d6:<table>
<tr><td class="c">1–3</td><td><b>Zumbido:</b> mareo, un hilo de sangre en la nariz.</td></tr>
<tr><td class="c">4–5</td><td><b>Fuga de Éter:</b> luces que estallan. <b>Reloj +1.</b></td></tr>
<tr><td class="c">6</td><td><b>Sobrecarga:</b> Alex se desmaya y levita; hay que protegerlo.</td></tr></table></div></div></div>
<div class="lbl">16 FICHAS DE ADVERSIDAD</div>
{fichas}
{dirnote(6, "Marcadores de mesa", "Reloj: Escena 1 · Reserva: Escena 5 · Fichas: siempre")}
</section>'''
