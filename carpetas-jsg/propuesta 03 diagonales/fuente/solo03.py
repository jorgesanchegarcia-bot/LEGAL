# Genera solo la propuesta 03 Diagonales a tamaño real (mm 1:1): portada, exterior abierto e interior abierto.
import sys
src = open("generar.py", encoding="utf-8").read()
from rotulo03 import parchear
src = parchear(src)   # rotulo JSG nuevo en la portada
exec(src.split("FONTS = \"\"")[0])
d = [x for x in D if x["num"] == 3][0]
FONTS = ""
for fam, files in {
    "Josefin": [(300, "normal", "josefin-sans-latin-300-normal"), (400, "normal", "josefin-sans-latin-400-normal"),
                (600, "normal", "josefin-sans-latin-600-normal"), (700, "normal", "josefin-sans-latin-700-normal")],
    "Montserrat": [(w, "normal", f"montserrat-latin-{w}-normal") for w in (300, 400, 500, 600)],
    "Cormorant": [(w, st, f"cormorant-garamond-latin-{w}-{st}") for w in (400, 500, 600) for st in ("normal", "italic")],
    "Marcellus": [(400, "normal", "marcellus-latin-400-normal")],
}.items():
    for wt, st, f in files:
        FONTS += f"@font-face{{font-family:'{fam}';font-weight:{wt};font-style:{st};src:url('fonts/{f}.woff2') format('woff2');}}\n"
piezas = {"portada": (W, portada(d)), "exterior": (2 * W + LOMO, exterior(d)), "interior": (2 * W + LOMO, interior(d))}
for nombre, (ancho, cuerpo) in piezas.items():
    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>JSG 03 {nombre}</title>
<style>{FONTS}
@page {{ size: {ancho}mm {H}mm; margin: 0 }}
html,body {{ margin:0; padding:0 }}
.pieza {{ position:relative; width:{ancho}mm; height:{H}mm; overflow:hidden; -webkit-print-color-adjust:exact; print-color-adjust:exact }}
img {{ display:block }}
</style></head><body><div class="pieza">{cuerpo}</div></body></html>"""
    open(f"build/solo03_{nombre}.html", "w", encoding="utf-8").write(html)
    print("ok", nombre, ancho, "x", H, "mm")
