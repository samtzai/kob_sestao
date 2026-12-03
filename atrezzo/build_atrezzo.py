#!/usr/bin/env python3
"""Construye atrezzo.html y ../atrezzo.pdf con Chrome sin cabeza."""
import importlib, subprocess, sys, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ORDEN = ["p01_portada", "p02_cartel", "p03_secretos", "p04_objetos", "p05_mapa", "p06_marcadores",
         "p07_informe", "p08_plano", "p09_eclipse", "p10_cuaderno", "p11_ere", "p12_dibujos", "p13_croquis"]
solo = sys.argv[1:]  # opcional: construir solo algunas páginas
paginas = []
for m in ORDEN:
    if solo and m not in solo: continue
    try: mod = importlib.import_module("paginas." + m)
    except ModuleNotFoundError: print("falta", m); continue
    paginas.append(mod.html())
doc = ('<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Atrezzo · Entre barcos y acero · Sestao 1992</title>'
       '<link rel="stylesheet" href="atrezzo.css"></head><body>' + "\n".join(paginas) + "</body></html>")
(HERE / "atrezzo.html").write_text(doc, encoding="utf-8")
out = HERE.parent / "atrezzo.pdf"
chrome = shutil.which("google-chrome") or shutil.which("chromium") or "chromium"
subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                "--allow-file-access-from-files", "--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw",
                f"--print-to-pdf={out}", (HERE / "atrezzo.html").as_uri()], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(out, out.stat().st_size // 1024, "KB")
