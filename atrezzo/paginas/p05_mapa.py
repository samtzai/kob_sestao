import math, random
from common import dirnote

def pip(x, y, poly):
    ins = False; j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]; xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi: ins = not ins
        j = i
    return ins

def dseg(px, py, a, b):
    (x1, y1), (x2, y2) = a, b
    t = max(0, min(1, ((px - x1) * (x2 - x1) + (py - y1) * (y2 - y1)) / ((x2 - x1) ** 2 + (y2 - y1) ** 2)))
    return math.hypot(px - (x1 + t * (x2 - x1)), py - (y1 + t * (y2 - y1)))

def smooth(pts):
    d = f"M{pts[0][0]},{pts[0][1]}"
    for i in range(1, len(pts) - 1):
        mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
        d += f" Q{pts[i][0]},{pts[i][1]} {mx},{my}"
    return d + f" L{pts[-1][0]},{pts[-1][1]}"

TOWN = [(110, 222), (250, 208), (430, 206), (575, 214), (600, 250), (596, 392), (505, 420), (300, 432), (150, 418), (100, 330)]
GV = ((140, 392), (578, 226))
SKIP = [(548, 272, 610, 352), (300, 262, 360, 310), (180, 236, 240, 282), (370, 330, 430, 372), (430, 286, 490, 322), (240, 330, 300, 375)]
GALINDO = [(756, 640), (748, 570), (772, 500), (760, 420), (770, 340), (758, 262), (766, 182), (748, 112)]

def bloques():
    r = random.Random(1992); out = ""
    for gy in range(214, 432, 25):
        for gx in range(104, 600, 30):
            x, y = gx + r.uniform(-3, 3), gy + r.uniform(-2, 2)
            if not pip(x + 10, y + 7, TOWN): continue
            if dseg(x + 10, y + 7, *GV) < 17: continue
            if any(a - 4 < x + 10 < c + 4 and b - 4 < y + 7 < d + 4 for a, b, c, d in SKIP): continue
            w, h = r.uniform(17, 23), r.uniform(12, 16)
            out += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="1.5" transform="rotate(-9 {x+w/2:.1f} {y+h/2:.1f})"/>'
    return f'<g fill="#e2b79a" stroke="#9c5d3c" stroke-width="1">{out}</g>'

def nave(x, y, w, n, lab=""):
    roof = "".join(f'<path d="M{x+i*w/n:.1f},{y} l{w/n*0.6:.1f},-12 l{w/n*0.4:.1f},12 z"/>' for i in range(n))
    t = f'<text x="{x+w/2}" y="{y+19}" text-anchor="middle" font-family="Archivo Black" font-size="11" fill="#fff">{lab}</text>' if lab else ""
    return f'<g><rect x="{x}" y="{y}" width="{w}" height="26" fill="#a9b4b8" stroke="#3b4a52" stroke-width="1.4"/><g fill="#c0392b" stroke="#6d1b12" stroke-width="1">{roof}</g>{t}</g>'

def pin(n, x, y):
    return (f'<g><circle cx="{x}" cy="{y}" r="11" fill="#B3441A" stroke="#fff" stroke-width="2.4"/>'
            f'<text x="{x}" y="{y+4.6}" text-anchor="middle" font-family="Anton" font-size="13" fill="#fff">{n}</text></g>')

def html():
    galindo = smooth(GALINDO)
    contornos = "".join(f'<ellipse cx="230" cy="585" rx="{200-i*30}" ry="{125-i*20}" fill="none" stroke="#a8764d" stroke-width="1.2" stroke-dasharray="{6 if i%2 else 0} 3" opacity=".75"/>' for i in range(6))
    tren = "".join(f'<line x1="{701}" y1="{y}" x2="{719}" y2="{y}" stroke="#333" stroke-width="1.4"/>' for y in range(372, 640, 9))
    svg = f'''<svg viewBox="0 0 1000 640" width="281mm" height="180mm" font-family="Kalam">
<defs><pattern id="agua" width="26" height="12" patternUnits="userSpaceOnUse"><path d="M0,6 q6.5,-5 13,0 t13,0" fill="none" stroke="#5b7f86" stroke-width="1" opacity=".55"/></pattern>
<pattern id="huerta" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(20)"><rect width="14" height="14" fill="#a9c47f"/><path d="M0,7 h14" stroke="#6f8f45" stroke-width="2"/></pattern>
<pattern id="escombro" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#8a6a50"/><circle cx="6" cy="6" r=".8" fill="#8a6a50"/></pattern></defs>
<!-- margen derecha -->
<path d="M0,0 H1000 V20 C900,30 820,26 700,40 C560,52 420,40 300,52 C200,60 80,50 0,58 Z" fill="#ded3b6" stroke="#9c8b67" stroke-width="1.2"/>
<text x="560" y="28" font-family="Gochi Hand" font-size="15" fill="#7a6a4c">margen derecha · Erandio y Leioa</text>
<!-- ría -->
<path d="M0,58 C80,50 200,60 300,52 C420,40 560,52 700,40 C820,26 900,30 1000,20 V64 C900,76 840,82 752,100 C640,120 560,130 430,140 C300,150 200,146 110,152 C70,154 30,152 0,156 Z" fill="#9fb8bb"/>
<path d="M0,58 C80,50 200,60 300,52 C420,40 560,52 700,40 C820,26 900,30 1000,20 V64 C900,76 840,82 752,100 C640,120 560,130 430,140 C300,150 200,146 110,152 C70,154 30,152 0,156 Z" fill="url(#agua)" stroke="#4d6d73" stroke-width="1.6"/>
<text x="470" y="100" text-anchor="middle" font-family="Anton" font-size="24" letter-spacing="8" fill="#2C586F" opacity=".85">RÍA DEL NERVIÓN</text>
<text x="18" y="125" font-family="Gochi Hand" font-size="15" fill="#2C586F">← al Abra y al mar</text>
<text x="985" y="54" text-anchor="end" font-family="Gochi Hand" font-size="15" fill="#2C586F">a Bilbao →</text>
<!-- Galindo -->
<path d="{galindo} L748,104" fill="none" stroke="#4d6d73" stroke-width="17" stroke-linecap="round"/>
<path d="{galindo} L748,104" fill="none" stroke="#9fb8bb" stroke-width="13" stroke-linecap="round"/>
<text font-family="Gochi Hand" font-size="15" fill="#2C586F" transform="translate(796,350) rotate(-84)">río Galindo</text>
<!-- AHV -->
<g><rect x="230" y="160" width="330" height="40" fill="#b9b2a6" stroke="#4a443d" stroke-width="1.2" rx="2"/>
{''.join(f'<rect x="{x}" y="128" width="16" height="44" fill="#6e655b" stroke="#2f2a25"/><ellipse cx="{x+8}" cy="122" rx="20" ry="9" fill="#857b70" opacity=".55"/>' for x in (262, 318, 374))}
<rect x="455" y="112" width="8" height="52" fill="#4a443d"/><rect x="480" y="120" width="8" height="44" fill="#4a443d"/>
<text x="395" y="191" text-anchor="middle" font-family="Archivo Black" font-size="12" fill="#2f2a25">ALTOS HORNOS DE VIZCAYA (AHV)</text></g>
<!-- Sestao -->
{bloques()}
<path d="M{GV[0][0]},{GV[0][1]} L{GV[1][0]},{GV[1][1]}" stroke="#7d4a2e" stroke-width="14" stroke-linecap="round"/>
<path d="M{GV[0][0]},{GV[0][1]} L{GV[1][0]},{GV[1][1]}" stroke="#fff4dc" stroke-width="10" stroke-linecap="round"/>
<text font-family="Anton" font-size="13" letter-spacing="3" fill="#7d4a2e" transform="translate(275,350) rotate(-20.8)">GRAN VÍA</text>
<text x="330" y="462" text-anchor="middle" font-family="Anton" font-size="30" letter-spacing="10" fill="#1F1B18" opacity=".88">SESTAO</text>
<text x="18" y="300" font-family="Gochi Hand" font-size="16" fill="#5A524B">← Portugalete</text>
<!-- Markonzaga -->
<path d="M552,280 C565,268 600,270 608,290 C614,312 606,346 584,350 C560,352 546,330 548,306 Z" fill="#8fb36a" stroke="#4f7330" stroke-width="1.6"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#4f7330"/>' for x, y in ((566, 292), (590, 300), (574, 330), (595, 330)))}
<!-- huerta y caseta -->
<path d="M505,440 L598,428 L612,486 L520,496 Z" fill="url(#huerta)" stroke="#4f7330" stroke-width="1.4"/>
<path d="M556,452 h16 v12 h-16 z M553,453 l11,-8 l11,8" fill="#c9a36b" stroke="#5a3d1c" stroke-width="1.4"/>
<!-- B&W -->
<path d="M612,196 L744,188 L752,262 L746,366 L620,372 Z" fill="#cfd3cc" stroke="#1F1B18" stroke-width="1.8" stroke-dasharray="7 4"/>
{nave(626, 216, 104, 5)}{nave(626, 258, 104, 5, "NAVE 9")}{nave(626, 300, 104, 5)}{nave(640, 340, 76, 4)}
<text x="682" y="206" text-anchor="middle" font-family="Archivo Black" font-size="11.5" fill="#1F1B18">BABCOCK &amp; WILCOX</text>
<text x="672" y="184" text-anchor="middle" font-family="Gochi Hand" font-size="13.5" fill="#1F1B18">«la Balco» · vega del Galindo</text>
<rect x="607" y="318" width="10" height="10" fill="#2C586F"/><text x="604" y="398" font-family="Gochi Hand" font-size="12" fill="#2C586F">garitas y perros</text><rect x="738" y="300" width="10" height="10" fill="#2C586F"/>
<!-- vías Renfe -->
<path d="M704,640 L704,372 M716,640 L716,372" stroke="#333" stroke-width="1.4"/>{tren}
<text font-family="Gochi Hand" font-size="14" fill="#333" transform="translate(696,630) rotate(-90)">vías de mercancías (Renfe)</text>
<text x="905" y="208" text-anchor="middle" font-family="Anton" font-size="24" letter-spacing="4" fill="#1F1B18" opacity=".8">BARAKALDO</text>
<!-- Trapagaran -->
<g fill="#e2b79a" stroke="#9c5d3c" stroke-width="1">{''.join(f'<rect x="{x}" y="{y}" width="18" height="13" rx="1.5"/>' for x, y in ((478,540),(502,528),(528,540),(552,530),(578,544),(604,532),(496,566),(522,578),(548,566),(574,578),(600,566),(626,552)))}</g>
<text x="555" y="612" text-anchor="middle" font-family="Anton" font-size="19" letter-spacing="3" fill="#1F1B18" opacity=".85">TRAPAGARAN</text>
<!-- La Arboleda -->
{contornos}
<path d="M60,640 C80,520 160,470 260,468 C340,468 400,520 430,640 Z" fill="#c9a47a" opacity=".28"/>
<ellipse cx="160" cy="532" rx="38" ry="18" fill="#6c9a7c" stroke="#3d6a4f" stroke-width="1.4"/><text x="160" y="537" text-anchor="middle" font-size="13" fill="#fff">Hostión</text>
<ellipse cx="262" cy="598" rx="34" ry="15" fill="#8a7a52" stroke="#5b4f33" stroke-width="1.4"/><text x="262" y="603" text-anchor="middle" font-size="13" fill="#fff">Blondis</text>
<ellipse cx="112" cy="604" rx="28" ry="13" fill="#6c9a7c" stroke="#3d6a4f" stroke-width="1.4"/><text x="112" y="609" text-anchor="middle" font-size="12" fill="#fff">Parkotxa</text>
<path d="M330,505 l26,0 l-4,-18 l-18,0 z" fill="url(#escombro)" stroke="#5b4f33"/>
<path d="M300,520 q14,-24 28,0 z" fill="#1F1B18"/><text x="314" y="540" text-anchor="middle" font-family="Archivo Black" font-size="9" fill="#B3441A">PELIGRO</text>
<text x="190" y="508" text-anchor="middle" font-family="Anton" font-size="22" letter-spacing="4" fill="#5b3a1e">LA ARBOLEDA</text>
<!-- funicular -->
<path d="M512,556 L372,586" stroke="#1F1B18" stroke-width="2.2" stroke-dasharray="9 5"/>
<rect x="430" y="562" width="18" height="12" rx="2" fill="#E9B33A" stroke="#1F1B18" transform="rotate(-12 439 568)"/>
<circle cx="512" cy="556" r="5" fill="#1F1B18"/><circle cx="372" cy="586" r="5" fill="#1F1B18"/>
<text x="378" y="612" font-family="Gochi Hand" font-size="14.5" fill="#1F1B18">La Reineta</text>
<text x="452" y="526" font-family="Gochi Hand" font-size="14.5" fill="#1F1B18">La Escontrilla</text>
<text font-family="Gochi Hand" font-size="13" fill="#1F1B18" transform="translate(396,566) rotate(-12)">funicular · 10 min</text>
<!-- rutas en bici -->
<path d="M560,460 C530,500 520,520 512,552" fill="none" stroke="#F07A1A" stroke-width="3" stroke-dasharray="1 7" stroke-linecap="round"/>
<path d="M556,452 C548,400 560,360 574,350" fill="none" stroke="#F07A1A" stroke-width="3" stroke-dasharray="1 7" stroke-linecap="round"/>
<path d="M372,586 C350,560 336,540 326,522" fill="none" stroke="#F07A1A" stroke-width="3" stroke-dasharray="1 7" stroke-linecap="round"/>
<text x="408" y="512" font-family="Gochi Hand" font-size="14" fill="#c4560c" transform="rotate(-8 408 512)">la cuesta (sin frenos)</text>
<!-- Casa del Indiano -->
<path d="M196,262 h22 v14 h-22 z M193,263 l14,-10 l14,10" fill="#efe4c8" stroke="#5a3d1c" stroke-width="1.4"/>
<path d="M188,276 v-16 M228,276 v-16" stroke="#3d6a4f" stroke-width="2"/><path d="M182,258 q6,-6 12,0 M222,258 q6,-6 12,0" stroke="#3d6a4f" stroke-width="2.4" fill="none"/>
<!-- pins -->
{pin(1, 402, 302)}{pin(2, 590, 270)}{pin(3, 600, 466)}{pin(4, 744, 230)}{pin(5, 330, 284)}{pin(6, 512, 540)}{pin(7, 314, 504)}{pin(8, 208, 242)}{pin(9, 400, 352)}{pin(10, 460, 300)}
<!-- rosa de los vientos -->
<g transform="translate(905,290)"><circle r="30" fill="#fbf6ea" stroke="#1F1B18" stroke-width="1.2"/><path d="M0,-27 L7,0 L0,27 L-7,0 Z" fill="#1F1B18"/><path d="M0,-27 L7,0 L-7,0 Z" fill="#B3441A"/>
<text y="-34" text-anchor="middle" font-family="Anton" font-size="15">N</text></g>
</svg>'''
    leyenda = "".join(f'<li><span class="pn">{n}</span>{t}</li>' for n, t in [
        (1, "Sala de Juegos de Txetxu (Gran Vía)"), (2, "Parque de Markonzaga, sobre el Galindo"), (3, "La huerta: el cuartel"),
        (4, "Babcock &amp; Wilcox (la Balco)"), (5, "Sociedad de Ciencias Naturales"), (6, "Funicular de La Reineta (sube desde La Escontrilla)"),
        (7, "La Arboleda: lagos y bocamina"), (8, "Casa del Indiano"), (9, "Gazteleku"), (10, "Asociación de Parados")])
    return f'''
<section class="page land mapa">
<style>
.mapa{{background:url(img/papel_carta.jpg) center/cover}}
.mapa .marco{{position:absolute;left:8mm;top:8mm;width:281mm;height:180mm;border:1.2mm solid var(--tinta);overflow:hidden;background:#f1e8cf}}
.mapa .tit{{position:absolute;left:12mm;top:12mm;background:#fbf6ea;border:.7mm solid var(--tinta);padding:2mm 4mm;box-shadow:1.2mm 1.2mm 0 var(--mostaza)}}
.mapa .tit .a{{font:23pt/1 "Bangers";letter-spacing:.03em}}
.mapa .tit .b{{font:9pt "Alegreya Sans";color:var(--suave)}}
.mapa .ley{{position:absolute;right:10.5mm;bottom:10.5mm;width:58mm;background:#fbf6ea;border:.6mm solid var(--tinta);padding:2mm 3mm;font:7.3pt/1.22 "Alegreya Sans"}}
.mapa .ley h4{{margin:0 0 1mm;font:9pt "Anton";letter-spacing:.1em;color:var(--acero);font-weight:normal}}
.mapa .ley ul{{list-style:none;margin:0;padding:0}}
.mapa .ley li{{display:flex;align-items:center;gap:1.6mm;margin:.55mm 0}}
.mapa .pn{{display:inline-block;min-width:4.2mm;height:4.2mm;border-radius:50%;background:var(--oxido);color:#fff;font:7pt/4.2mm "Anton";text-align:center}}
.mapa .ley .ru{{margin-top:1.2mm;font-size:7.2pt;color:var(--suave)}}
.mapa .ley .ru i{{display:inline-block;width:9mm;border-top:.8mm dotted #F07A1A;vertical-align:middle;margin-right:1mm}}
.mapa .pie{{position:absolute;left:8mm;bottom:12.5mm;font:7pt "Alegreya Sans";color:var(--suave)}}
</style>
<div class="marco">{svg}</div>
<div class="tit"><div class="a">SESTAO Y LA ARBOLEDA · 1992</div><div class="b">Mapa del cuartel · para recorrer en bici · no está a escala</div></div>
<div class="ley"><h4>DÓNDE ESTÁ CADA COSA</h4><ul>{leyenda}</ul><div class="ru"><i></i>atajos de la cuadrilla en bici</div></div>
{dirnote(5, "Mapa de Sestao y La Arboleda", "Sobre la mesa desde el inicio · sin spoilers")}
</section>'''
