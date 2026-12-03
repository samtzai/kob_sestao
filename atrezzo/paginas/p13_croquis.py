import math
from common import dirnote, wobble

B = "#1d3f9e"
RUTA = [(36, 58), (58, 72), (72, 98), (104, 116), (126, 146), (148, 176), (160, 206), (166, 232)]

def offset(pts, d):
    out = []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        out.append((x - dy / L * d, y + dx / L * d))
    return out

def ticks():
    segs = list(zip(RUTA, RUTA[1:])); total = sum(math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in segs)
    out = ""
    for k in range(1, 8):
        target = total * k / 8; acc = 0
        for a, b in segs:
            L = math.hypot(b[0]-a[0], b[1]-a[1])
            if acc + L >= target:
                t = (target - acc) / L; x, y = a[0] + (b[0]-a[0]) * t, a[1] + (b[1]-a[1]) * t
                nx, ny = -(b[1]-a[1]) / L, (b[0]-a[0]) / L
                out += f'<line x1="{x-nx*4:.1f}" y1="{y-ny*4:.1f}" x2="{x+nx*4:.1f}" y2="{y+ny*4:.1f}" stroke="{B}" stroke-width=".45"/>'
                out += f'<text x="{x+nx*6.5:.1f}" y="{y+ny*6.5+1.2:.1f}" font-size="3.6" text-anchor="middle">{k*50} m</text>'
                break
            acc += L
    return out

def html():
    l1 = wobble(offset(RUTA, 2.2), .35, 1); l2 = wobble(offset(RUTA, -2.2), .35, 2)
    svg = f'''<svg viewBox="0 0 190 272" width="190mm" height="272mm" font-family="Kalam" fill="{B}">
<g stroke="{B}" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="{wobble([(14,62),(14,44),(22,36),(34,36),(42,44),(42,62)], .4, 3)}" stroke-width=".8"/>
<path d="{wobble([(10,62),(48,62)], .4, 4)}" stroke-width=".6"/>
<path d="{l1}" stroke-width=".65"/><path d="{l2}" stroke-width=".65"/>
<path d="M33,52 l6,6 M39,52 l-6,6" stroke-width="1"/>
<path d="{wobble([(128,236),(186,236),(186,262),(128,262),(128,236)], .4, 5)}" stroke-width=".8"/>
<path d="{wobble([(158,236),(158,262)], .3, 6)}" stroke-width=".4" stroke-dasharray="1.5 1"/>
<path d="M161,229 l5,3 l-5,3 M166,232 l-9,0" stroke-width=".55"/>
<path d="{wobble([(18,182),(48,182),(48,214),(18,214),(18,182)], .35, 7)}" stroke-width=".7"/>
<path d="M26,214 q-2,-10 6,-14 q4,-2 5,-6 M33,194 a2.6,2.6 0 1,1 .1,0 M30,203 l6,-3 M34,205 l3,9 M31,206 l-4,8" stroke-width=".55"/>
<path d="M52,182 l0,32 M50,182 l4,0 M50,214 l4,0 M18,218 l30,0 M18,216 l0,4 M48,216 l0,4" stroke-width=".4"/>
<path d="M74,98 q-12,-4 -18,6" stroke-width=".4"/>
<path d="M101,152 q3,-6 10,-8" stroke-width=".4"/>
<circle cx="108" cy="117" r="2.2" stroke-width=".5"/><path d="M108,115 l0,-14" stroke-width=".4" stroke-dasharray="1 1"/>
<path d="M150,186 l6,-4 M152,190 l6,-4 M154,194 l6,-4" stroke-width=".5"/>
</g>
{ticks()}
<text x="8" y="31" font-size="5">BOCAMINA (La Arboleda)</text>
<text x="46" y="50" font-size="3.8">tablones = entrada tapada</text>
<text x="10" y="70" font-size="3.6">bajar por la galería vieja,</text><text x="10" y="74.5" font-size="3.6">a la dcha. del agua</text>
<text x="34" y="106" font-size="3.8">codo · a la izq.</text>
<text x="113" y="100" font-size="3.6">pozo de aire</text>
<text x="68" y="128" font-size="3.6">agua hasta el tobillo</text>
<text x="84" y="160" font-size="3.6">¡OJO! derrumbe</text><text x="84" y="164.5" font-size="3.6">apuntalado (no tocar)</text>
<text x="112" y="194" font-size="3.6">vetas verdes →</text><text x="112" y="198.5" font-size="3.6">zumban, no mirar</text>
<text x="131" y="243" font-size="4.4" font-weight="bold">B&amp;W</text><text x="131" y="249" font-size="3.6">NAVE 9</text><text x="131" y="255" font-size="4.2" font-weight="bold">SÓTANO 3</text>
<text x="160" y="244" font-size="3.4">rejilla de</text><text x="160" y="248.5" font-size="3.4">hierro</text><text x="160" y="254" font-size="3.4">(llave: K.)</text>
<text x="18" y="178" font-size="3.8">sección del túnel</text>
<text x="54" y="200" font-size="3.6">1,20</text><text x="27" y="225" font-size="3.6">0,90</text>
<text x="60" y="190" font-size="3.4">hay que ir</text><text x="60" y="194" font-size="3.4">agachado</text>
<text x="108" y="22" font-size="4.4">nov-83 · turno de noche</text>
<text x="108" y="28" font-size="3.8">22 h → 6 h · 5 hombres</text>
<text x="108" y="34" font-size="3.8">40.000 pts/semana EN NEGRO</text>
<text x="108" y="41" font-size="4.4" font-weight="bold">NO DECIR NADA</text>
<path d="M106,44 l52,0" stroke="{B}" stroke-width=".5"/><path d="M106,45.6 l40,0" stroke="{B}" stroke-width=".4"/>
<text x="20" y="246" font-size="4">total ≈ 400 m</text><text x="20" y="252" font-size="3.6">(contados a pasos)</text>
<text x="112" y="268" font-size="4.6" transform="rotate(-4 112 268)">— A. M.</text>
</svg>'''
    return f'''
<section class="page croquis">
<style>
.croquis{{background:#d8d6cf}}
.croquis .hoja{{position:absolute;left:10mm;top:12mm;width:190mm;height:272mm;background-color:#fbfaf3;
  background-image:linear-gradient(rgba(70,110,180,.28) .2mm,transparent .2mm),linear-gradient(90deg,rgba(70,110,180,.28) .2mm,transparent .2mm);
  background-size:5mm 5mm;transform:rotate(-.8deg);
  clip-path:polygon(0 1.2%,3% .4%,6% 1.1%,9% .3%,12% 1%,15% .5%,18% 1.2%,21% .3%,24% 1%,27% .4%,30% 1.1%,33% .3%,36% 1%,39% .5%,42% 1.2%,45% .3%,48% 1%,51% .4%,54% 1.1%,57% .3%,60% 1%,63% .5%,66% 1.2%,69% .3%,72% 1%,75% .4%,78% 1.1%,81% .3%,84% 1%,87% .5%,90% 1.2%,93% .3%,96% 1%,100% .4%,100% 100%,0 100%)}}
.croquis .pv{{position:absolute;left:94mm;top:0;bottom:0;width:3mm;background:linear-gradient(90deg,rgba(0,0,0,0),rgba(0,0,0,.08) 45%,rgba(255,255,255,.55) 55%,rgba(0,0,0,0))}}
.croquis .ph{{position:absolute;top:134mm;left:0;right:0;height:3mm;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.08) 45%,rgba(255,255,255,.55) 55%,rgba(0,0,0,0))}}
.croquis .mancha{{position:absolute;left:120mm;top:196mm;width:30mm;height:22mm;border-radius:50%;background:radial-gradient(ellipse,rgba(150,110,40,.18),rgba(150,110,40,0) 70%)}}
.croquis svg{{position:absolute;left:0;top:0}}
</style>
<div class="hoja"><div class="mancha"></div>{svg}<div class="pv"></div><div class="ph"></div></div>
{dirnote(13, "Croquis del túnel (cajón del padre de Jonan)", "Inicio: a Jonan, en privado · o Interludio B · D1")}
</section>'''
