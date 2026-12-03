# Tarjeta de visita 85 x 55 mm a juego con la propuesta 03 Diagonales: frente y dorso.
src = open("generar.py", encoding="utf-8").read()
from rotulo03 import parchear
src = parchear(src)   # trae rotulo_jsg, el rotulo JSG de la portada
exec(src.split("FONTS = \"\"")[0])
exec("FONTS = \"\"" + src.split("FONTS = \"\"")[1].split("html = f")[0])
TW, TH = 85, 55
def franjas(dx):
    # mismas franjas que la carpeta, en miniatura, en el viewBox de la tarjeta
    def p(b0, b1):
        return f"{b0+dx},{TH} {b1+dx},{TH} {b1+22+dx},0 {b0+22+dx},0"
    return ('<defs><linearGradient id="tA" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#0E4B62"/>'
            '<stop offset=".55" stop-color="#2B7C9B"/><stop offset="1" stop-color="#4E9DBB"/></linearGradient>'
            '<linearGradient id="tS" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E9EDEF"/>'
            '<stop offset=".45" stop-color="#B7C1C7"/><stop offset=".6" stop-color="#F4F6F7"/>'
            '<stop offset="1" stop-color="#A9B4BA"/></linearGradient></defs>'
            f'<polygon points="{p(0,13)}" fill="url(#tA)"/><polygon points="{p(14.6,16.4)}" fill="{AZP}"/>'
            f'<polygon points="{p(18,23.5)}" fill="url(#tS)"/><polygon points="{p(25,25.8)}" fill="{AZC}"/>')
def tsvg(body):
    return (f'<svg viewBox="0 0 {TW} {TH}" style="position:absolute;left:0;top:0;width:{TW}mm;height:{TH}mm" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')
frente = ("background:#F5F7F8",
          tsvg(franjas(62)) + logo(14.5, 27.5, 18) +
          rotulo_jsg(27.5, 12.5, "Cormorant", 600, 10.7, 18, "t", 2.0)[0] +
          txt(27.8, 31.5, TEL, 2.1, TINTA, "M", 400, w=46) +
          txt(27.8, 35.6, MAIL, 1.85, TINTA, "M", 400, w=46) +
          txt(27.8, 39.7, WEB, 1.85, TINTA, "M", 400, w=46))
dorso = (f"background:linear-gradient(135deg,{AZ} 0%,{AZO} 70%,{AZP} 100%)",
         tsvg(franjas(-14)) + logo(52, 24.5, 26) +
         txt(52, 42.5, "Tu confianza, nuestra mejor defensa", 3.0, "#FFFFFF", "C", 500, "center", 60, it=True))
for nombre_, (bg, cuerpo) in {"frente": frente, "dorso": dorso}.items():
    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{FONTS}
html,body {{ margin:0; padding:0 }} img {{ display:block }}
.pieza {{ position:relative; width:{TW}mm; height:{TH}mm; overflow:hidden; {bg} }}
</style></head><body><div class="pieza">{cuerpo}</div></body></html>"""
    open(f"build/tarjeta_{nombre_}.html", "w", encoding="utf-8").write(html)
    print("ok", nombre_)
