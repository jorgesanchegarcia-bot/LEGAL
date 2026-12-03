# Pliego plano de imprenta de la propuesta 03 Diagonales: ANVERSO (cara exterior) y REVERSO (cara interior).
# Unidades mm. Pliego abierto 445 x 422: contraportada 220 + lomo 5 + portada 220; solapa del bolsillo 112 bajo la contraportada.
src = open("generar.py", encoding="utf-8").read()
from rotulo03 import parchear
src = parchear(src)   # rotulo JSG nuevo en la portada
# 1) los SVG dejan dibujar fuera de su caja para que el arte llegue al sangrado
src = src.replace('style="position:absolute;left:0;top:0;width:{W}mm;height:{H}mm;{extra}"',
                  'style="position:absolute;left:0;top:0;width:{W}mm;height:{H}mm;overflow:visible;{extra}"')
# 2) las franjas que tocan el borde del panel se prolongan 8 mm en su misma diagonal
src = src.replace(
    '    def p(b0, b1):\n        return f"{b0+dx},{310+dy} {b1+dx},{310+dy} {b1+120*k+dx},{dy} {b0+120*k+dx},{dy}"',
    '    def p(b0, b1):\n        e = 8 if dy == 0 else 0\n        s = 120 * k * e / 310\n'
    '        return f"{b0+dx-s},{310+dy+e} {b1+dx-s},{310+dy+e} {b1+120*k+dx+s},{dy-e} {b0+120*k+dx+s},{dy-e}"')
assert "overflow:visible;{extra}" in src and "e = 8 if dy == 0" in src
exec(src.split("FONTS = \"\"")[0])
exec("FONTS = \"\"" + src.split("FONTS = \"\"")[1].split("html = f")[0])
d = [x for x in D if x["num"] == 3][0]

O, S = 15, 3                      # margen hasta el corte y sangrado
SW, SH, SOL = 2 * W + LOMO, 422, 112
PW_, PH_ = SW + 2 * O, SH + 2 * O

def caja_panel(x, y, w, h, bl, bt, br, bb, fondo, cuerpo):
    # caja del panel con sangrado solo en sus bordes exteriores; el arte se coloca en coordenadas del panel
    return (f'<div style="position:absolute;left:{O+x-bl}mm;top:{O+y-bt}mm;width:{w+bl+br}mm;height:{h+bt+bb}mm;'
            f'overflow:hidden;{fondo}"><div style="position:absolute;left:{bl}mm;top:{bt}mm;width:{w}mm;height:{h}mm">'
            f'{cuerpo}</div></div>')

def solapa():
    # cara impresa del bolsillo, girada 180 grados bajo la contraportada (x_A = 220 - x_B ; y_A = 620 - y_B)
    s = LOGO_D * 1.24
    franjas = bandas(dx=60, dy=0).replace('id="gA"', 'id="fA"').replace('id="gS"', 'id="fS"') \
                                 .replace("url(#gA)", "url(#fA)").replace("url(#gS)", "url(#fS)")
    return (f'<svg viewBox="-3 310 226 115" style="position:absolute;left:{O-S}mm;top:{O+310}mm;width:226mm;height:115mm" '
            f'xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">'
            f'<defs><clipPath id="cs"><rect x="-3" y="{310-SOL-S}" width="226" height="{SOL+S}"/></clipPath></defs>'
            f'<g transform="translate(220,620) rotate(180)">'
            f'<rect x="-3" y="{310-SOL-S}" width="226" height="{SOL+S}" fill="#F5F7F8"/>'
            f'<g clip-path="url(#cs)">{franjas}</g>'
            f'<image href="logo_s.png" x="{40 - s/2:.3f}" y="{268 - s/2:.3f}" width="{s:.3f}" height="{s:.3f}"/>'
            f'</g></svg>')
LOGO_D = 34

def marcas(cara):
    L = []
    k = 0.1
    def ln(x1, y1, x2, y2, dash=False):
        da = ' stroke-dasharray="1.2 0.8"' if dash else ""
        L.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="{k}"{da}/>')
    g = O - S - 2                         # las marcas acaban 2 mm antes del sangrado
    for X, Y in ((0, 0), (SW, 0), (0, SH), (SW, SH)):
        X, Y = O + X, O + Y
        hx = -1 if X == O else 1
        vy = -1 if Y == O else 1
        ln(X + hx * (S + 2), Y, X + hx * (S + 2 + 8), Y)
        ln(X, Y + vy * (S + 2), X, Y + vy * (S + 2 + 8))
    for xf in (W, W + LOMO):              # pliegues del lomo
        ln(O + xf, 7, O + xf, g, True)
        ln(O + xf, PH_ - 10, O + xf, PH_ - g, True)
    yf = O + H                            # pliegue de la solapa
    if cara == "A":
        ln(2, yf, g, yf, True)
    else:
        ln(PW_ - 2, yf, PW_ - g, yf, True)
    return (f'<svg viewBox="0 0 {PW_} {PH_}" style="position:absolute;left:0;top:0;width:{PW_}mm;height:{PH_}mm" '
            f'xmlns="http://www.w3.org/2000/svg">{"".join(L)}</svg>')

def rotulo(x, y, s, w, align="center", size=2.1):
    return txt(x, y, s, size, "#555555", "M", 500, align, w, ls=0.12)

NOTA = ("JSG ABOGADOS · CARPETA A4 CON BOLSILLO · PROPUESTA 03 DIAGONALES · PLIEGO ABIERTO 445 x 422 mm · "
        "SANGRADO 3 mm · LOMO 5 mm · LÍNEAS DISCONTINUAS: PLIEGUES · CORTE, HENDIDO, PESTAÑAS Y RANURAS DE TARJETA SEGÚN EL TROQUEL DE LA IMPRENTA")

anverso = (caja_panel(0, 0, W, H, S, S, 0, 0, d["back"][0], d["back"][1]) +
           f'<div style="position:absolute;left:{O+W}mm;top:{O-S}mm;width:{LOMO}mm;height:{H+2*S}mm;{d["lomo"]}"></div>' +
           caja_panel(W + LOMO, 0, W, H, 0, S, S, S, d["front"][0], d["front"][1]) +
           solapa() + marcas("A") +
           rotulo(O + W / 2, 5, "CONTRAPORTADA", 120) + rotulo(O + W + LOMO + 2, 2.6, "LOMO 5 mm", 30, "left") +
           rotulo(O + W + LOMO + W / 2, 5, "PORTADA", 120) +
           rotulo(O + W / 2, O + SH + S + 3.5, "SOLAPA DEL BOLSILLO · SE DOBLA HACIA DENTRO POR EL PLIEGUE", 200) +
           rotulo(O + W + LOMO + 3, O + SH + S + 3.5, "ANVERSO · CARA EXTERIOR", 120, "left", 2.6) +
           rotulo(O + 12, PH_ - 4.2, NOTA, SW - 20, "left", 1.7))
reverso = (caja_panel(0, 0, W, H, S, S, 0, S, d["inl"][0], d["inl"][1]) +
           caja_panel(W + LOMO, 0, W, H, 0, S, S, 0, d["inr"][0], d["inr"][1]) +
           marcas("B") +
           rotulo(O + W / 2, 5, "INTERIOR IZQUIERDO · DORSO DE LA PORTADA", 160) + rotulo(O + W + LOMO + 2, 2.6, "LOMO 5 mm", 30, "left") +
           rotulo(O + W + LOMO + W / 2, 5, "INTERIOR DERECHO · DORSO DE LA CONTRAPORTADA · LLEVA EL BOLSILLO", 200) +
           rotulo(O + W + LOMO + W / 2, O + SH + S + 3.5, "CARA INTERNA DE LA SOLAPA · SIN IMPRESIÓN", 200) +
           rotulo(O + 3, O + SH + S + 3.5, "REVERSO · CARA INTERIOR", 120, "left", 2.6) +
           rotulo(O + 12, PH_ - 4.2, NOTA, SW - 20, "left", 1.7))

# Tapas sueltas, para la imprenta que monta el arte sobre su propia plantilla: 220 x 310 con sangrado de 3 mm en los cuatro lados.
TW_, TH_ = W + 2 * O, H + 2 * O
def marcas_tapa():
    L = []
    for X, Y in ((0, 0), (W, 0), (0, H), (W, H)):
        X, Y = O + X, O + Y
        hx = -1 if X == O else 1
        vy = -1 if Y == O else 1
        L.append(f'<line x1="{X + hx*(S+2)}" y1="{Y}" x2="{X + hx*(S+10)}" y2="{Y}" stroke="#000" stroke-width="0.1"/>')
        L.append(f'<line x1="{X}" y1="{Y + vy*(S+2)}" x2="{X}" y2="{Y + vy*(S+10)}" stroke="#000" stroke-width="0.1"/>')
    return (f'<svg viewBox="0 0 {TW_} {TH_}" style="position:absolute;left:0;top:0;width:{TW_}mm;height:{TH_}mm" '
            f'xmlns="http://www.w3.org/2000/svg">{"".join(L)}</svg>')
NOTA_T = "JSG ABOGADOS · CARPETA A4 · PROPUESTA 03 DIAGONALES · 220 x 310 mm · SANGRADO 3 mm"
portada_s = (caja_panel(0, 0, W, H, S, S, S, S, d["front"][0], d["front"][1]) + marcas_tapa() +
             rotulo(O + W / 2, 5, "PORTADA · PARTE DELANTERA DE LA CARPETA", 160, size=2.4) +
             rotulo(O + 12, TH_ - 4.2, NOTA_T, W - 20, "left", 1.7))
contra_s = (caja_panel(0, 0, W, H, S, S, S, S, d["back"][0], d["back"][1]) + marcas_tapa() +
            rotulo(O + W / 2, 5, "CONTRAPORTADA · PARTE TRASERA DE LA CARPETA", 160, size=2.4) +
            rotulo(O + 12, TH_ - 4.2, NOTA_T, W - 20, "left", 1.7))

for nombre_, (cuerpo, PW_, PH_) in {"anverso": (anverso, PW_, PH_), "reverso": (reverso, PW_, PH_),
                                    "portada": (portada_s, TW_, TH_), "contraportada": (contra_s, TW_, TH_)}.items():
    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>JSG carpeta 03 {nombre_}</title>
<style>{FONTS}
@page {{ size: {PW_}mm {PH_}mm; margin: 0 }}
html,body {{ margin:0; padding:0; background:#FFFFFF }} img {{ display:block }}
.pieza {{ position:relative; width:{PW_}mm; height:{PH_}mm; overflow:hidden; background:#FFFFFF;
  -webkit-print-color-adjust:exact; print-color-adjust:exact }}
</style></head><body><div class="pieza">{cuerpo}</div></body></html>"""
    open(f"build/imprenta03_{nombre_}.html", "w", encoding="utf-8").write(html)
    print("ok", nombre_, PW_, "x", PH_, "mm")
