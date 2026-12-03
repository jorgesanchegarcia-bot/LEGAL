# Piezas sueltas de la propuesta 03 para las escenas: contraportada, interior sin bolsillo y bolsillo con fondo transparente.
src = open("generar.py", encoding="utf-8").read()
from rotulo03 import parchear
src = parchear(src)   # rotulo JSG nuevo
exec(src.split("FONTS = \"\"")[0])
exec("FONTS = \"\"" + src.split("FONTS = \"\"")[1].split("html = f")[0])
d = [x for x in D if x["num"] == 3][0]
pliegue = (f'<div style="position:absolute;left:{W}mm;top:0;width:{LOMO}mm;height:{H}mm;'
           f'background:linear-gradient(90deg,rgba(0,0,0,.10),rgba(0,0,0,0) 45%,rgba(0,0,0,.08));{d["inr"][0]}"></div>')
piezas = {
    "contraportada": (W, panel(0, d["back"]), "background:#F5F7F8"),
    "interior_base": (2 * W + LOMO, panel(0, d["inl"]) + pliegue + panel(W + LOMO, d["inr"]), ""),
    "bolsillo_alfa": (W, d["bol"], "background:transparent"),
}
for n, (ancho, cuerpo, bg) in piezas.items():
    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{FONTS}
html,body {{ margin:0; padding:0; background:transparent }} img {{ display:block }}
.pieza {{ position:relative; width:{ancho}mm; height:{H}mm; overflow:hidden; {bg} }}
</style></head><body><div class="pieza">{cuerpo}</div></body></html>"""
    open(f"build/solo03_{n}.html", "w", encoding="utf-8").write(html)
    print("ok", n)
