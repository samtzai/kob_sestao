"""Piezas comunes (SVG reutilizables) del atrezzo."""
import math

def dirnote(num, nombre, cuando):
    return (f'<div class="dirnote"><span><b>ATREZZO {num:02d}</b> · {nombre}</span>'
            f'<span>{cuando}</span><span>Entre barcos y acero · Sestao 1992</span></div>')

def glifo(size_mm=40, color="#1F1B18", sw=2.2, glow=False):
    """Glifo del Coro: espiral de amonites inscrita en un triángulo y un círculo, con siete puntos."""
    pts = []
    a, b = 1.2, 0.165
    for i in range(0, 470):
        t = i / 40.0
        r = a * math.exp(b * t)
        if r > 38: break
        pts.append((50 + r * math.cos(t), 50 + r * math.sin(t)))
    spiral = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    tri = []
    for k in range(3):
        ang = -math.pi / 2 + k * 2 * math.pi / 3
        tri.append((50 + 44 * math.cos(ang), 50 + 44 * math.sin(ang)))
    tri_d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in tri) + " Z"
    dots = ""
    for k in range(7):
        ang = -math.pi / 2 + k * 2 * math.pi / 7
        dots += f'<circle cx="{50+48.5*math.cos(ang):.2f}" cy="{50+48.5*math.sin(ang):.2f}" r="2.2" fill="{color}"/>'
    rays = ""
    for k in range(3):
        ang = math.pi / 2 + k * 2 * math.pi / 3
        rays += f'<line x1="50" y1="50" x2="{50+44*math.cos(ang):.2f}" y2="{50+44*math.sin(ang):.2f}" stroke="{color}" stroke-width="{sw*0.45}" stroke-dasharray="2 2.4"/>'
    g = (f'<filter id="gl{size_mm}"><feGaussianBlur stdDeviation="2.2"/></filter>'
         f'<g filter="url(#gl{size_mm})" opacity=".55"><path d="{spiral}" stroke="#2fe0a8" stroke-width="{sw*2.4}" fill="none"/></g>') if glow else ""
    return (f'<svg width="{size_mm}mm" height="{size_mm}mm" viewBox="-2 -2 104 104">{g}'
            f'<circle cx="50" cy="50" r="44" fill="none" stroke="{color}" stroke-width="{sw*0.6}"/>'
            f'<path d="{tri_d}" fill="none" stroke="{color}" stroke-width="{sw*0.8}" stroke-linejoin="round"/>{rays}'
            f'<path d="{spiral}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>{dots}</svg>')

def wobble(points, amp=0.6, seed=0):
    """Polilínea con un temblor leve, como trazada a mano."""
    import random
    r = random.Random(seed)
    out = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 6))
        for i in range(n):
            t = i / n
            out.append((x0 + (x1 - x0) * t + r.uniform(-amp, amp), y0 + (y1 - y0) * t + r.uniform(-amp, amp)))
    out.append(points[-1])
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in out)
