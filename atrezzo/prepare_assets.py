#!/usr/bin/env python3
"""Genera las texturas y fotos tratadas del atrezzo (reproducible, semilla fija)."""
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"; SRC = HERE / "src"; REPO = HERE.parent
IMG.mkdir(exist_ok=True)
rng = np.random.default_rng(1992)
W, H = 1240, 1754  # A4 a 150 ppp

def lowfreq(w, h, scale, octaves=4):
    out = np.zeros((h, w))
    amp = 1.0
    for o in range(octaves):
        s = max(2, int(scale / (2 ** o)))
        small = rng.random((h // s + 2, w // s + 2))
        im = Image.fromarray((small * 255).astype(np.uint8)).resize((w + 2 * s, h + 2 * s), Image.BICUBIC)
        out += amp * (np.asarray(im, float)[:h, :w] / 255 - .5)
        amp *= .5
    return out

def save(arr, name, q=78):
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(IMG / name, quality=q, optimize=True)

# 1. Papel envejecido (informe 1974, carta, hoja de cuaderno)
def aged(name, base=(240, 231, 206), stain=20, grain=7):
    lf = lowfreq(W, H, 260)
    n = rng.normal(0, 1, (H, W))
    yy, xx = np.mgrid[0:H, 0:W]
    edge = np.minimum.reduce([xx, yy, W - xx, H - yy]) / 90.0
    vign = np.clip(1 - edge, 0, 1) ** 2
    img = np.zeros((H, W, 3))
    for c in range(3):
        k = [1.0, 1.1, 1.6][c]
        img[..., c] = base[c] + lf * stain * k - vign * 40 * k + n * grain
    # manchas de café
    for _ in range(1):
        cx, cy, r = rng.integers(100, W - 100), rng.integers(100, H - 100), rng.integers(60, 140)
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
        ring = (np.exp(-((d - r) ** 2) / (2 * 5 ** 2)) * .45 + (d < r) * .06) * (np.cos(np.arctan2(yy - cy, xx - cx) * 1.0) * .5 + .5)
        for c in range(3):
            img[..., c] -= ring * [30, 45, 70][c]
    save(img, name)

aged("papel_viejo.jpg")
aged("papel_carta.jpg", base=(245, 240, 226), stain=16, grain=6)
aged("papel_fotocopia_vieja.jpg", base=(226, 222, 210), stain=22, grain=10)

# 2. Fotocopia gris con motas (cartel, hoja del eclipse)
def photocopy(name, dark=0.0):
    n = rng.random((H, W))
    img = np.full((H, W), 246.0) + lowfreq(W, H, 300) * 14
    img[n > 0.9994] = 70
    specks = Image.fromarray((n > 0.99975).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(3))
    img[np.asarray(specks) > 0] = 90
    # bandas del tóner y sombra de borde
    yy, xx = np.mgrid[0:H, 0:W]
    img -= (np.sin(yy / 37.0) > 0.9995) * 6
    img -= np.clip(1 - xx / 50, 0, 1) * 110 + np.clip(1 - (W - xx) / 30, 0, 1) * 70
    img += rng.normal(0, 5, (H, W))
    save(np.stack([img] * 3, -1), name)

photocopy("fotocopia.jpg")

# 3. Papel arrugado (dibujos de la papelera)
def crumpled(name):
    h = np.zeros((H, W))
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    for _ in range(46):
        a = rng.uniform(0, np.pi); px, py = rng.uniform(0, W), rng.uniform(0, H)
        d = (xx - px) * np.sin(a) - (yy - py) * np.cos(a)
        h += rng.choice([-1, 1]) * rng.uniform(.4, 1.0) * np.clip(1 - np.abs(d) / rng.uniform(80, 260), 0, 1)
    h = np.asarray(Image.fromarray(((h - h.min()) / np.ptp(h) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), float)
    gx, gy = np.gradient(h)
    shade = 238 + (gx * .9 - gy * .9) * 26 + lowfreq(W, H, 300) * 10 + rng.normal(0, 3, (H, W))
    img = np.stack([shade, shade - 2, shade - 8], -1)
    save(img, name)

crumpled("papel_arrugado.jpg")

# 4. Dibujos: blanco del papel → multiplicable (se quedan en JPG, se usan con mix-blend-mode)
for f in SRC.glob("dibujo_*.jpg"):
    im = Image.open(f).convert("RGB")
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im.save(IMG / f.name, quality=84, optimize=True)

# 5. Foto de Alex para el cartel: escala de grises + trama de semitono de fotocopia
a = Image.open(SRC / "alex_foto_colegio_1989.jpg").convert("L")
w0, h0 = a.size
crop = a.crop((int(w0 * .08), int(h0 * .06), int(w0 * .92), int(h0 * .86)))
crop = ImageOps.autocontrast(crop, cutoff=2)
crop = ImageEnhance.Brightness(crop).enhance(1.25)
crop = ImageEnhance.Contrast(crop).enhance(1.25)
crop = crop.resize((900, int(900 * crop.size[1] / crop.size[0])), Image.LANCZOS)
g = (np.asarray(crop, float) / 255) ** 0.72
hh, ww = g.shape
yy, xx = np.mgrid[0:hh, 0:ww].astype(float)
pitch = 6.0; th = np.deg2rad(45)
u = (xx * np.cos(th) + yy * np.sin(th)) / pitch
v = (-xx * np.sin(th) + yy * np.cos(th)) / pitch
du, dv = u - np.round(u), v - np.round(v)
dist = np.sqrt(du ** 2 + dv ** 2) / 0.7071  # 0 centro → 1 esquina
ht = (dist > np.sqrt(1 - g) * 1.05).astype(float)
ht = np.clip(ht * 0.92 + rng.normal(0, .05, ht.shape) + 0.04, 0, 1)
Image.fromarray((ht * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)).save(IMG / "alex_semitono.png", optimize=True)
# 6. Retratos reducidos para las tarjetas de secreto
for k in ["iker", "naiara", "andoni", "jonan", "leire", "mai"]:
    im = Image.open(REPO / "images" / f"retrato_{k}.jpg").convert("RGB")
    im.thumbnail((420, 560)); im.save(IMG / f"retrato_{k}.jpg", quality=82, optimize=True)
print("ok")
