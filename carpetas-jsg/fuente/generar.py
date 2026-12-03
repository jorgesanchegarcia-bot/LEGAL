# Genera 10 propuestas de carpeta corporativa A4 para JSG Abogados.
# Unidades: milimetros. Panel cerrado: 220 x 310 mm. Lomo: 5 mm.
import sys, os

OUT = sys.argv[1] if len(sys.argv) > 1 else "build/carpetas.html"

W, H, LOMO = 220, 310, 5

AZ = "#1A6783"        # azul JSG (centro del sello)
AZO = "#0E4B62"       # azul oscuro
AZP = "#0A3142"       # azul profundo
AZC = "#3D8AA8"       # azul claro
AQ = "#DCEAF0"        # aguamarina palido
PL = "#C5CDD2"        # plata
PLC = "#EDF0F2"       # plata clara
TINTA = "#1E2C33"
GRIS = "#53656E"
METAL = "linear-gradient(135deg,#F7F9FA 0%,#C9D1D6 38%,#F1F4F5 55%,#AEB8BE 100%)"

TEL = "+34 652 355 620"
MAIL = "jsanchez@abogadoenbenalmadena.com"
LOC = "Benalmádena (Málaga)"
WEB = "www.abogadoenbenalmadena.com"
LEMA = "Tu confianza, nuestra mejor defensa"

# ---------------------------------------------------------------- piezas
def caja(x, y, w, h, css=""):
    return f'<div style="position:absolute;left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm;{css}"></div>'

def logo(cx, cy, d, extra=""):
    s = d * 1.24
    return (f'<img src="logo_s.png" style="position:absolute;left:{cx - s/2:.2f}mm;top:{cy - s/2:.2f}mm;'
            f'width:{s:.2f}mm;height:{s:.2f}mm;{extra}">')

def txt(x, y, s, size, color, fam="M", wt=400, align="left", w=None, ls=0, it=False, lh=1.15, extra=""):
    fams = {"M": "Montserrat", "J": "Josefin", "C": "Cormorant", "R": "Marcellus"}
    if w is None:
        w = 180
    left = x
    if align == "center":
        left = x - w / 2
    elif align == "right":
        left = x - w
    st = "italic" if it else "normal"
    return (f'<div style="position:absolute;left:{left:.2f}mm;top:{y:.2f}mm;width:{w}mm;text-align:{align};'
            f'font-family:{fams[fam]};font-weight:{wt};font-style:{st};font-size:{size}mm;line-height:{lh};'
            f'letter-spacing:{ls}em;color:{color};white-space:nowrap;{extra}">{s}</div>')

def nombre(x, y, size, c1, c2, align="center", w=200, ls=0.32, gap=0.5):
    s = (f'<span style="font-weight:700;color:{c1};letter-spacing:0.06em">JSG</span>'
         f'<span style="display:inline-block;width:{gap}em"></span>'
         f'<span style="font-weight:300;color:{c2};letter-spacing:{ls}em">ABOGADOS</span>')
    return txt(x, y, s, size, c1, "J", 400, align, w)

ICON = {
    "tel": '<rect x="7" y="2.5" width="10" height="19" rx="2"/><line x1="10.5" y1="18.3" x2="13.5" y2="18.3"/>',
    "mail": '<rect x="3" y="5.5" width="18" height="13" rx="1.6"/><path d="M3.6 6.6l8.4 6.6 8.4-6.6"/>',
    "loc": '<path d="M12 21.2s-6.4-6-6.4-10.9a6.4 6.4 0 0 1 12.8 0c0 4.9-6.4 10.9-6.4 10.9z"/><circle cx="12" cy="10.2" r="2.2"/>',
    "web": '<circle cx="12" cy="12" r="8.8"/><path d="M3.4 12h17.2M12 3.2c2.7 2.9 2.7 14.7 0 17.6M12 3.2c-2.7 2.9-2.7 14.7 0 17.6"/>',
}

def icono(k, size, color):
    return (f'<svg viewBox="0 0 24 24" style="width:{size}mm;height:{size}mm;flex:none" fill="none" '
            f'stroke="{color}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg>')

def contacto(x, y, color, icol, size=3.2, align="left", w=110, web=True, gap=2.2, wt=400):
    items = [("tel", TEL), ("mail", MAIL), ("loc", LOC)] + ([("web", WEB)] if web else [])
    jc = {"left": "flex-start", "center": "center", "right": "flex-end"}[align]
    left = x - w / 2 if align == "center" else (x - w if align == "right" else x)
    rows = "".join(
        f'<div style="display:flex;align-items:center;justify-content:{jc};gap:{size*0.8:.2f}mm;margin-bottom:{gap}mm">'
        f'{icono(k, size*1.35, icol)}<span>{t}</span></div>' for k, t in items)
    return (f'<div style="position:absolute;left:{left:.2f}mm;top:{y}mm;width:{w}mm;font-family:Montserrat;'
            f'font-weight:{wt};font-size:{size}mm;color:{color};letter-spacing:0.02em">{rows}</div>')

def svg(body, extra=""):
    return (f'<svg viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0;width:{W}mm;height:{H}mm;{extra}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')

def balanza(cx, cy, size, color, op, sw=1.3):
    # balanza de trazo, eco del sello; dibujada en caja 200x200
    k = size / 200.0
    b = (f'<g transform="translate({cx - size/2:.2f},{cy - size/2:.2f}) scale({k:.4f})" fill="none" stroke="{color}" '
         f'stroke-opacity="{op}" stroke-width="{sw/k:.2f}" stroke-linejoin="round">'
         '<circle cx="28" cy="38" r="4"/><circle cx="172" cy="38" r="4"/><line x1="32" y1="38" x2="168" y2="38"/>'
         '<rect x="89" y="27" width="22" height="20"/><rect x="94" y="47" width="12" height="96"/>'
         '<line x1="28" y1="42" x2="10" y2="118"/><line x1="28" y1="42" x2="46" y2="118"/>'
         '<path d="M4 118H52L46 130H10Z"/>'
         '<line x1="172" y1="42" x2="154" y2="118"/><line x1="172" y1="42" x2="190" y2="118"/>'
         '<path d="M148 118H196L190 130H154Z"/>'
         '<path d="M94 143L88 152H112L106 143"/><rect x="78" y="152" width="44" height="8"/>'
         '<rect x="66" y="160" width="68" height="8"/><rect x="54" y="168" width="92" height="8"/></g>')
    return b

def trama(pid, c1, o1, c2, o2, paso=1.7, sw=0.28):
    return (f'<defs><pattern id="{pid}" width="{paso}" height="{paso}" patternUnits="userSpaceOnUse" '
            f'patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="{paso}" stroke="{c1}" stroke-opacity="{o1}" '
            f'stroke-width="{sw}"/><line x1="0" y1="0" x2="{paso}" y2="0" stroke="{c2}" stroke-opacity="{o2}" '
            f'stroke-width="{sw}"/></pattern></defs>')

# bolsillo (solapa interior), sobre la cara interior derecha
BOLS = "M0,234 L0,310 L220,310 L220,198 L62,198 Q50,198 42,204 L8,229 Q4,234 0,234 Z"

def tarjeta(fondo="#FFFFFF", tinta=AZ):
    # tarjeta de visita encajada en dos ranuras diagonales (SVG puro)
    x, y, w, h = 122, 222, 85, 55
    pts = f"{x+10},{y} {x+w},{y} {x+w},{y+h} {x+10},{y+h} {x},{y+h-10} {x},{y+10}"
    sombra = f"{x+10.3},{y+0.6} {x+w+0.3},{y+0.6} {x+w+0.3},{y+h+0.6} {x+10.3},{y+h+0.6} {x+0.3},{y+h-9.4} {x+0.3},{y+10.6}"
    fig = svg(f'<polygon points="{sombra}" fill="#000" fill-opacity=".14"/>'
              f'<polygon points="{pts}" fill="{fondo}"/>'
              f'<g stroke="rgba(0,0,0,.45)" stroke-width="0.35" stroke-linecap="round">'
              f'<line x1="{x-3}" y1="{y+13}" x2="{x+13}" y2="{y-3}"/>'
              f'<line x1="{x-3}" y1="{y+h-13}" x2="{x+13}" y2="{y+h+3}"/></g>')
    gris = "#B9CCD4" if fondo != "#FFFFFF" else GRIS
    cont = (f'<div style="position:absolute;left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm">'
            f'{logo(16, 27.5, 19)}'
            f'{txt(31, 17, "JSG", 5.2, tinta, "J", 700, w=50)}'
            f'{txt(31, 23.6, "ABOGADOS", 2.6, tinta, "J", 300, w=50, ls=0.36)}'
            f'{txt(31, 33, TEL, 2.15, gris, "M", 400, w=52)}'
            f'{txt(31, 37.2, MAIL, 2.0, gris, "M", 400, w=52)}'
            f'{txt(31, 41.4, WEB, 2.0, gris, "M", 400, w=52)}</div>')
    return fig + cont

_BID = [0]
def bolsillo(fill, defs="", interior_svg="", html="", borde=None, tarj=True, tarj_fondo="#FFFFFF", tarj_tinta=AZ):
    _BID[0] += 1
    cid = f"cb{_BID[0]}"
    sh = "".join(f'<path d="{BOLS}" transform="translate(0,-{dy})" fill="#000" fill-opacity="{op}"/>'
                 for dy, op in ((1.8, .025), (1.2, .04), (0.6, .07)))
    bd = f'<path d="{BOLS}" fill="none" stroke="{borde[0]}" stroke-opacity="{borde[2] if len(borde)>2 else 1}" stroke-width="{borde[1]}"/>' if borde else ""
    fig = svg(f'<defs><clipPath id="{cid}"><path d="{BOLS}"/></clipPath>{defs}</defs>' + sh +
              f'<path d="{BOLS}" fill="{fill}"/><g clip-path="url(#{cid})">{interior_svg}</g>' + bd)
    return fig + html + (tarjeta(tarj_fondo, tarj_tinta) if tarj else "")

def lin(gid, *stops, vertical=True, x2=0, y2=1):
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>'

MM = 3.7795275591  # px por mm en CSS

def scale_path(p):
    out, num = [], ""
    for ch in p + " ":
        if ch.isdigit() or ch in ".-":
            num += ch
        else:
            if num:
                out.append(f"{float(num) * MM:.2f}")
                num = ""
            out.append(ch)
    return "".join(out).strip()

def marco(ins, color, sw, x0=0, w=W, h=H, op=1):
    return svg(f'<rect x="{x0+ins}" y="{ins}" width="{w-2*ins}" height="{h-2*ins}" fill="none" stroke="{color}" '
               f'stroke-opacity="{op}" stroke-width="{sw}"/>')

def vertical(x, y_bottom, s, size, color, fam="M", wt=300, ls=0.12):
    # texto vertical de abajo arriba; x es el centro de la linea
    fams = {"M": "Montserrat", "J": "Josefin"}
    return (f'<div style="position:absolute;left:{x - size*0.6:.2f}mm;top:{y_bottom - 250:.2f}mm;height:250mm;'
            f'width:{size*1.2:.2f}mm;writing-mode:vertical-rl;transform:rotate(180deg);text-align:left;'
            f'font-family:{fams[fam]};font-weight:{wt};font-size:{size}mm;letter-spacing:{ls}em;color:{color};'
            f'white-space:nowrap;line-height:1.2">{s}</div>')

# ---------------------------------------------------------------- disenos
D = []

def diseno(num, nombre_d, desc):
    def deco(fn):
        D.append(dict(num=num, nombre=nombre_d, desc=desc, **fn()))
        return fn
    return deco

@diseno(1, "Institucional", "Blanco, marco doble en azul y plata, sello centrado. El más sobrio y el que mejor envejece.")
def _():
    front = ("background:#FFFFFF", marco(11, AZ, 0.6) + marco(14, PL, 0.35) +
             logo(110, 112, 96) + nombre(110, 178, 6.2, AZ, AZO) +
             svg(f'<line x1="98" y1="194" x2="122" y2="194" stroke="{PL}" stroke-width="0.5"/>') +
             txt(110, 199, LEMA, 5.6, "#4A6470", "C", 500, "center", it=True) +
             txt(110, 279, "DESPACHO DE ABOGADOS · BENALMÁDENA", 2.3, AZ, "M", 500, "center", ls=0.32))
    back = ("background:#FFFFFF", marco(11, AZ, 0.6) + marco(14, PL, 0.35) +
            logo(110, 178, 34) + contacto(110, 206, TINTA, AZ, 3.2, "center", 120, web=False) +
            txt(110, 254, WEB, 3.4, AZ, "M", 600, "center", ls=0.04))
    lomo = f"background:{AZ}"
    inl = ("background:#F3F6F8", marco(12, PL, 0.35) + svg(balanza(110, 135, 135, AZ, 0.07, 1.2)) +
           txt(110, 238, LEMA, 7, AZO, "C", 500, "center", it=True))
    inr = ("background:#FFFFFF", "")
    bol = bolsillo(AZ, html=logo(40, 268, 34) + txt(110, 296, WEB, 2.6, "#D7E6EC", "M", 500, "center", ls=0.12),
                   borde=(PL, 1.2))
    return dict(front=front, back=back, lomo=lomo, inl=inl, inr=inr, bol=bol)

@diseno(2, "Azul profundo", "La versión oscura bien hecha: azul del sello en lugar de negro, plata en lugar de oro.")
def _():
    g = "background:radial-gradient(ellipse 90% 70% at 50% 38%,#1E6A86 0%,#0F4459 48%,#0A2C3B 100%)"
    front = (g, marco(10, "#DDE7EC", 0.35, op=0.55) + marco(12, "#DDE7EC", 0.2, op=0.35) +
             logo(110, 118, 104) + nombre(110, 190, 6.6, "#F2F6F8", "#D5E1E6") +
             txt(110, 205, LEMA, 5.6, "#A9C6D2", "C", 500, "center", it=True) +
             txt(110, 284, WEB, 2.4, "#9FBCC8", "M", 400, "center", ls=0.22))
    back = ("background:radial-gradient(ellipse 90% 70% at 50% 62%,#1E6A86 0%,#0F4459 48%,#0A2C3B 100%)",
            marco(10, "#DDE7EC", 0.35, op=0.55) + logo(110, 170, 32) +
            contacto(110, 198, "#E6EEF1", "#A9C6D2", 3.2, "center", 120))
    lomo = "background:#0A2C3B"
    inl = ("background:#E9EEF1", svg(balanza(110, 150, 150, AZO, 0.06, 1.2)))
    inr = ("background:#F8FAFB", "")
    rg = ('<radialGradient id="rg2" cx="0.5" cy="0.75" r="0.8"><stop offset="0" stop-color="#1E6A86"/>'
          '<stop offset=".48" stop-color="#0F4459"/><stop offset="1" stop-color="#0A2C3B"/></radialGradient>')
    bol = bolsillo("url(#rg2)", rg, html=logo(40, 268, 34) + txt(110, 296, WEB, 2.6, "#A9C6D2", "M", 400, "center", ls=0.14),
                   borde=("#DDE7EC", 0.9, 0.7), tarj_fondo="#0F4459", tarj_tinta="#F2F6F8")
    return dict(front=front, back=back, lomo=lomo, inl=inl, inr=inr, bol=bol)

def bandas(dx=0, dy=0, k=1.0):
    defs = ('<defs><linearGradient id="gA" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#0E4B62"/>'
            '<stop offset=".55" stop-color="#2B7C9B"/><stop offset="1" stop-color="#4E9DBB"/></linearGradient>'
            '<linearGradient id="gS" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E9EDEF"/>'
            '<stop offset=".45" stop-color="#B7C1C7"/><stop offset=".6" stop-color="#F4F6F7"/>'
            '<stop offset="1" stop-color="#A9B4BA"/></linearGradient></defs>')
    def p(b0, b1):
        return f"{b0+dx},{310+dy} {b1+dx},{310+dy} {b1+120*k+dx},{dy} {b0+120*k+dx},{dy}"
    return (defs + f'<polygon points="{p(40,92)}" fill="url(#gA)"/>'
            f'<polygon points="{p(98,105)}" fill="{AZP}"/>'
            f'<polygon points="{p(111,134)}" fill="url(#gS)"/>'
            f'<polygon points="{p(140,143)}" fill="{AZC}"/>')

@diseno(3, "Diagonales", "Tu diseño actual, rehecho: mismas franjas diagonales, pero en azul y plata sobre blanco.")
def _():
    front = ("background:#F5F7F8", svg(bandas()) + logo(172, 64, 62) +
             vertical(15, 296, WEB, 4.4, AZ, "M", 300, 0.1) +
             contacto(28, 22, TINTA, AZ, 3.0, web=False, gap=1.8) +
             txt(28, 136, "JSG", 15, AZ, "J", 700, ls=0.04) +
             txt(28.6, 153, "ABOGADOS", 4.6, AZO, "J", 300, ls=0.34) +
             txt(28.6, 163, "Tu confianza,<br>nuestra mejor defensa", 5, GRIS, "C", 500, it=True, lh=1.1))
    back = ("background:#F5F7F8", svg(bandas(dx=-150, dy=150, k=1.0)) + logo(110, 92, 36) +
            contacto(110, 120, TINTA, AZ, 3.2, "center", 120))
    lomo = f"background:{AZO}"
    inl = ("background:#FFFFFF", svg(bandas(dx=-150, dy=150), "opacity:.12"))
    inr = ("background:#FFFFFF", "")
    bol = bolsillo("#F5F7F8", interior_svg=bandas(dx=60, dy=0).replace('id="gA"', 'id="gA3"').replace('id="gS"', 'id="gS3"').replace('url(#gA)', 'url(#gA3)').replace('url(#gS)', 'url(#gS3)'),
                   html=logo(40, 268, 34), borde=(PL, 0.8))
    return dict(front=front, back=back, lomo=lomo, inl=inl, inr=inr, bol=bol)

def partido(corte, base_css_alto="linear-gradient(180deg,#FFFFFF 0%,#E9EDF0 100%)"):
    return (caja(0, 0, W, corte, f"background:{base_css_alto}") +
            caja(0, corte, W, H - corte, f"background:linear-gradient(180deg,{AZ} 0%,{AZO} 100%)") +
            svg(trama("tp", "#FFFFFF", 0.07, "#000000", 0.10) +
                f'<rect x="0" y="{corte}" width="{W}" height="{H-corte}" fill="url(#tp)"/>') +
            caja(0, corte - 0.5, W, 1.0, f"background:{METAL}"))

@diseno(4, "Moneda partida", "La portada se parte como el sello: plata arriba, azul con trama abajo. Coherencia total con el logo.")
def _():
    front = ("background:#FFFFFF", partido(150) + logo(110, 150, 112) +
             nombre(110, 40, 7.2, AZ, AZO) +
             txt(110, 56, "DESPACHO DE ABOGADOS EN BENALMÁDENA", 2.2, GRIS, "M", 500, "center", ls=0.3) +
             txt(110, 236, LEMA, 6.4, "#FFFFFF", "C", 500, "center", it=True) +
             txt(110, 284, WEB, 2.5, "#CFE2EA", "M", 400, "center", ls=0.2))
    back = ("background:#FFFFFF", partido(150) + logo(110, 52, 30) +
            contacto(110, 78, TINTA, AZ, 3.1, "center", 120, web=False, gap=1.9) +
            txt(110, 214, WEB, 3.6, "#FFFFFF", "M", 500, "center", ls=0.06))
    lomo = f"background:linear-gradient(180deg,#F3F5F6 0 {150/H*100:.2f}%,{AZ} {150/H*100:.2f}% 100%)"
    inl = ("background:#F4F6F7", caja(0, 149.6, W, 0.8, f"background:{PL}"))
    inr = ("background:#FFFFFF", "")
    bol = bolsillo("url(#l4)", lin("l4", (0, AZ), (1, AZO)),
                   interior_svg=trama("tb", "#FFFFFF", 0.07, "#000000", 0.1) + f'<rect width="{W}" height="{H}" fill="url(#tb)"/>',
                   html=logo(40, 268, 34) + txt(110, 296, LEMA, 3.6, "#DCEAF0", "C", 500, "center", it=True),
                   borde=("#DDE5E9", 1.4))
    return dict(front=front, back=back, lomo=lomo, inl=inl, inr=inr, bol=bol)

def trama_total(fid):
    return svg(trama(fid, "#FFFFFF", 0.08, "#000000", 0.13, 1.6, 0.3) +
               f'<rect width="{W}" height="{H}" fill="url(#{fid})"/>')

@diseno(5, "Trama", "Toda la portada con la textura del sello y un doble aro plata. El más premium; luce mucho con stamping plata.")
def _():
    base = f"background:linear-gradient(180deg,#1F7090 0%,{AZ} 45%,{AZO} 100%)"
    vin = caja(0, 0, W, H, "background:radial-gradient(ellipse 75% 60% at 50% 42%,rgba(0,0,0,0) 40%,rgba(4,25,35,.55) 100%)")
    front = (base, trama_total("t5") + vin +
             svg(f'<circle cx="110" cy="128" r="71" fill="none" stroke="#E4ECF0" stroke-opacity=".55" stroke-width="0.45"/>'
                 f'<circle cx="110" cy="128" r="75" fill="none" stroke="#E4ECF0" stroke-opacity=".3" stroke-width="0.25"/>') +
             logo(110, 128, 112) +
             txt(110, 26, "DESPACHO DE ABOGADOS", 2.2, "#CFE0E7", "M", 500, "center", ls=0.45) +
             nombre(110, 226, 7.4, "#FFFFFF", "#DDE8EC") +
             txt(110, 243, LEMA, 5.4, "#BCD3DC", "C", 500, "center", it=True) +
             txt(110, 286, "BENALMÁDENA · MÁLAGA", 2.2, "#AFC8D2", "M", 500, "center", ls=0.4))
    back = (base, trama_total("t5b") + vin + logo(110, 170, 32) +
            contacto(110, 198, "#EAF1F4", "#BCD3DC", 3.2, "center", 120))
    lomo = f"background:{AZO}"
    inl = ("background:#EEF2F4", svg(trama("t5c", AZ, 0.06, AZ, 0.06, 1.6, 0.3) + f'<rect width="{W}" height="{H}" fill="url(#t5c)"/>'))
    inr = ("background:#FFFFFF", "")
    bol = bolsillo("url(#l5)", lin("l5", (0, "#1F7090"), (1, AZO)),
                   interior_svg=trama("t5d", "#FFFFFF", 0.08, "#000000", 0.13, 1.6, 0.3) + f'<rect width="{W}" height="{H}" fill="url(#t5d)"/>',
                   html=logo(40, 268, 34) + txt(110, 296, WEB, 2.6, "#CFE0E7", "M", 400, "center", ls=0.14),
                   borde=("#E4ECF0", 1, 0.8))
    return dict(front=front, back=back, lomo=lomo, inl=inl, inr=inr, bol=bol)

@diseno(6, "Lateral", "Mucho blanco y una banda azul en el lomo que, abierta, une portada y contraportada. Moderno y limpio.")
def _():
    banda = f"background:linear-gradient(180deg,{AZ} 0%,{AZO} 100%)"
    front = ("background:#FFFFFF", caja(0, 0, 34, H, banda) + caja(34, 0, 1.4, H, f"background:{METAL}") +
             vertical(17, 290, WEB, 4.2, "#FFFFFF", "M", 300, 0.14) +
             logo(84, 66, 62) +
             txt(52, 176, "JSG", 24, AZ, "J", 700, ls=0.03) +
             txt(53, 204, "ABOGADOS", 6.2, AZO, "J", 300, ls=0.5) +
             caja(53, 218, 44, 0.45, f"background:{PL}") +
             txt(53, 223, LEMA, 5.4, GRIS, "C", 500, it=True) +
             contacto(53, 262, TINTA, AZ, 2.9, web=False, gap=1.6))
    back = ("background:#FFFFFF", caja(186, 0, 34, H, banda) + caja(184.6, 0, 1.4, H, f"background:{METAL}") +
            logo(93, 168, 32) + contacto(93, 196, TINTA, AZ, 3.1, "center", 120))
    lomo = banda
    inl = ("background:#F2F6F8", "")
    inr = ("background:#FFFFFF", "")
    bol = bolsillo("url(#l6)", lin("l6", (0, AZ), (1, AZO)),
                   html=logo(40, 268, 34) + txt(110, 296, WEB, 2.6, "#D5E5EC", "M", 400, "center", ls=0.14),
                   borde=("#E4ECF0", 1))
    return dict(front=front, back=back, lomo=lomo, inl=inl, inr=inr, bol=bol)

def ondas(cx, cy, col_a=AZ, col_b=PL, rmax=260):
    radios = [62, 71, 82, 95, 110, 127, 146, 168, 192, 218, 246, 276]
    out = ""
    for i, r in enumerate(radios):
        if r > rmax:
            break
        if i % 2 == 0:
            op = max(0.07, 0.42 - i * 0.035)
            out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col_a}" stroke-opacity="{op:.2f}" stroke-width="{0.9 - i*0.04:.2f}"/>'
        else:
            out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col_b}" stroke-opacity=".8" stroke-width="0.45"/>'
    return out

@diseno(7, "Ondas", "Aros concéntricos que nacen del sello y cruzan el lomo hasta la contraportada. Dinámico sin perder seriedad.")
def _():
    bg = "background:linear-gradient(160deg,#FFFFFF 0%,#E8F1F4 100%)"
    front = (bg, svg(ondas(110, 132)) + logo(110, 132, 104) +
             txt(110, 22, "DESPACHO DE ABOGADOS", 2.2, AZ, "M", 500, "center", ls=0.45) +
             nombre(110, 254, 6.6, AZ, AZO) +
             txt(110, 270, LEMA, 5.2, GRIS, "C", 500, "center", it=True))
    back = ("background:linear-gradient(200deg,#FFFFFF 0%,#E8F1F4 100%)",
            svg(ondas(W + LOMO + 110, 132)) + logo(42, 206, 30) +
            contacto(24, 232, TINTA, AZ, 3.1, gap=2.0))
    lomo = f"background:{AZ}"
    inl = ("background:#FFFFFF", svg(ondas(W + LOMO, 155, AZ, PL), "opacity:.35"))
    inr = ("background:#FFFFFF", "")
    bol = bolsillo("url(#l7)", lin("l7", (0, AZ), (1, AZO)),
                   interior_svg=f'<g opacity=".35">{ondas(220, 310, "#FFFFFF", "#FFFFFF")}</g>',
                   html=logo(40, 268, 34), borde=("#E4ECF0", 1))
    return dict(front=front, back=back, lomo=lomo, inl=inl, inr=inr, bol=bol)

@diseno(8, "Lema", "El lema como protagonista, en serif grande, con una balanza de trazo al fondo. El más cálido para el cliente.")
def _():
    bg = "background:linear-gradient(180deg,#E2EEF2 0%,#F6FAFB 58%,#FFFFFF 100%)"
    front = (bg, svg(balanza(110, 150, 205, AZ, 0.065, 1.1)) + logo(110, 70, 72) +
             txt(110, 146, "Tu confianza,<br>nuestra mejor<br>defensa.", 12.5, AZO, "C", 500, "center", lh=1.02) +
             caja(98, 236, 24, 0.5, f"background:{AZ}") +
             nombre(110, 242, 5.4, AZ, AZO) +
             txt(110, 285, WEB, 2.4, AZ, "M", 500, "center", ls=0.2))
    back = ("background:linear-gradient(0deg,#E2EEF2 0%,#F6FAFB 58%,#FFFFFF 100%)",
            logo(110, 176, 32) + contacto(110, 204, TINTA, AZ, 3.2, "center", 120))
    lomo = f"background:{AZO}"
    inl = ("background:#F6FAFB", svg(balanza(110, 150, 170, AZ, 0.06, 1.1)))
    inr = ("background:#FFFFFF", "")
    bol = bolsillo(AZO, html=logo(40, 268, 34) + txt(110, 294, LEMA, 3.8, "#DCEAF0", "C", 500, "center", it=True),
                   borde=("#DDE7EC", 1))
    return dict(front=front, back=back, lomo=lomo, inl=inl, inr=inr, bol=bol)

def jsg_contorno(x, y, size, color, sw, op=1):
    return (f'<text x="{x}" y="{y}" font-family="Josefin" font-weight="700" font-size="{size}" fill="none" '
            f'stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" letter-spacing="2">JSG</text>')

@diseno(9, "Editorial", "Tipografía protagonista: un «JSG» enorme en trazo fino, como en las letras del sello. Moderno y con personalidad.")
def _():
    bg = "background:#FBFCFC"
    front = (bg, svg(f'<line x1="18" y1="24" x2="202" y2="24" stroke="{AZ}" stroke-width="0.5"/>'
                     f'<line x1="18" y1="292" x2="202" y2="292" stroke="{AZ}" stroke-width="0.5"/>' +
                     jsg_contorno(12, 152, 112, AZ, 0.55)) +
             txt(18, 16, "JSG ABOGADOS", 2.3, AZ, "M", 600, ls=0.3) +
             txt(202, 16, "BENALMÁDENA · MÁLAGA", 2.3, AZ, "M", 500, "right", ls=0.3) +
             txt(19, 176, "ABOGADOS", 8, AZO, "J", 300, ls=0.62) +
             logo(162, 222, 66) +
             txt(19, 206, "Tu confianza,<br>nuestra mejor<br>defensa.", 6.6, GRIS, "C", 500, it=True, lh=1.08) +
             txt(19, 272, TEL + "&nbsp;&nbsp;·&nbsp;&nbsp;" + WEB, 2.5, TINTA, "M", 400, w=184) +
             txt(19, 278.5, MAIL, 2.5, TINTA, "M", 400, w=184))
    back = (bg, svg(f'<line x1="18" y1="24" x2="202" y2="24" stroke="{AZ}" stroke-width="0.5"/>'
                    f'<line x1="18" y1="292" x2="202" y2="292" stroke="{AZ}" stroke-width="0.5"/>' +
                    jsg_contorno(30, 230, 80, AZ, 0.35, 0.25)) +
            txt(18, 16, "JSG ABOGADOS", 2.3, AZ, "M", 600, ls=0.3) +
            logo(40, 262, 26) + contacto(60, 252, TINTA, AZ, 2.9, gap=1.6, w=140))
    lomo = f"background:{AZ}"
    inl = (f"background:linear-gradient(180deg,{AZ},{AZO})",
           svg(jsg_contorno(-6, 205, 120, "#FFFFFF", 0.5, 0.22)) +
           txt(110, 262, LEMA, 6, "#DCEAF0", "C", 500, "center", it=True))
    inr = ("background:#FFFFFF", "")
    bol = bolsillo("#FBFCFC", interior_svg=f'<line x1="70" y1="292" x2="202" y2="292" stroke="{AZ}" stroke-width="0.4"/>',
                   html=logo(40, 268, 34) + txt(202, 296, WEB, 2.5, AZ, "M", 500, "right", ls=0.12),
                   borde=(AZ, 0.9))
    return dict(front=front, back=back, lomo=lomo, inl=inl, inr=inr, bol=bol)

@diseno(10, "Bloques", "Composición en bloques de color (azul, azul claro y plata) con el sello en el cruce. Arquitectónico y muy reconocible.")
def _():
    front = ("background:#FFFFFF",
             caja(0, 0, 132, 190, f"background:linear-gradient(160deg,#1F7393 0%,{AZ} 55%,{AZO} 100%)") +
             caja(132, 0, 88, 92, f"background:{AZC}") +
             caja(132, 92, 88, 98, f"background:{METAL}") +
             caja(0, 190, 132, 4, f"background:{AZP}") +
             txt(18, 30, "JSG", 17, "#FFFFFF", "J", 700, ls=0.04) +
             txt(18.8, 50, "ABOGADOS", 5.2, "#E1ECF1", "J", 300, ls=0.42) +
             txt(138, 80, "BENALMÁDENA<br>MÁLAGA", 2.5, "#FFFFFF", "M", 500, ls=0.3, lh=1.4) +
             logo(132, 190, 92) +
             txt(18, 246, "Tu confianza,<br>nuestra mejor defensa", 6.4, AZO, "C", 500, it=True, lh=1.08) +
             txt(18, 284, WEB, 2.6, AZ, "M", 600, ls=0.12))
    back = ("background:#FFFFFF",
            caja(88, 0, 132, 190, f"background:linear-gradient(200deg,#1F7393 0%,{AZ} 55%,{AZO} 100%)") +
            caja(0, 0, 88, 92, f"background:{METAL}") +
            caja(0, 92, 88, 98, f"background:{AZC}") +
            caja(88, 190, 132, 4, f"background:{AZP}") +
            logo(154, 95, 40) +
            contacto(22, 218, TINTA, AZ, 3.2, gap=2.1))
    lomo = f"background:linear-gradient(180deg,{AZ} 0 {190/H*100:.2f}%,{AZP} {190/H*100:.2f}% {194/H*100:.2f}%,#FFFFFF {194/H*100:.2f}% 100%)"
    inl = ("background:#EEF1F3", caja(0, 250, W, 60, f"background:{AZC};opacity:.18"))
    inr = ("background:#FFFFFF", "")
    bol = bolsillo("url(#l10)", lin("l10", (0, "#1F7393"), (1, AZO), x2=1, y2=1),
                   interior_svg=f'<rect x="170" y="190" width="50" height="38" fill="{AZC}"/>',
                   html=logo(40, 268, 34), borde=("#E4ECF0", 1))
    return dict(front=front, back=back, lomo=lomo, inl=inl, inr=inr, bol=bol)

# ---------------------------------------------------------------- montaje
def panel(x, css_inner, extra="", shadow=False):
    bg, body = css_inner
    sh = "box-shadow:0 1.2mm 4mm rgba(10,30,40,.28);" if shadow else ""
    return f'<div style="position:absolute;left:{x}mm;top:0;width:{W}mm;height:{H}mm;overflow:hidden;{bg};{sh}">{body}{extra}</div>'

def vista(left, top, s, inner, wtot, htot=H, shadow=True):
    sh = "box-shadow:0 1mm 2.6mm rgba(10,30,40,.30);" if shadow else ""
    return (f'<div style="position:absolute;left:{left}mm;top:{top}mm;width:{wtot*s:.2f}mm;height:{htot*s:.2f}mm;{sh}">'
            f'<div style="position:absolute;left:0;top:0;width:{wtot}mm;height:{htot}mm;transform:scale({s});'
            f'transform-origin:0 0">{inner}</div></div>')

def exterior(d):
    return (panel(0, d["back"]) +
            f'<div style="position:absolute;left:{W}mm;top:0;width:{LOMO}mm;height:{H}mm;{d["lomo"]}"></div>' +
            panel(W + LOMO, d["front"]))

def interior(d):
    pliegue = (f'<div style="position:absolute;left:{W}mm;top:0;width:{LOMO}mm;height:{H}mm;'
               f'background:linear-gradient(90deg,rgba(0,0,0,.10),rgba(0,0,0,0) 45%,rgba(0,0,0,.08));{d["inr"][0]}"></div>')
    return (panel(0, d["inl"]) + pliegue + panel(W + LOMO, d["inr"], d["bol"]))

def portada(d):
    return panel(0, d["front"])

def etiqueta(x, y, s, w=120, align="left"):
    return txt(x, y, s, 2.6, "#5B6E77", "M", 600, align, w, ls=0.22)

def lamina(d):
    n = f"{d['num']:02d}"
    h = (f'<div class="lamina">'
         f'{txt(18, 12, "JSG ABOGADOS · CARPETA CORPORATIVA A4 CON BOLSILLO", 2.5, "#5B6E77", "M", 600, ls=0.3, w=200)}'
         f'{txt(402, 12, "PROPUESTA " + n + " DE 10", 2.5, "#5B6E77", "M", 600, "right", ls=0.3, w=100)}'
         f'{txt(18, 18.5, n + "&nbsp;&nbsp;" + d["nombre"], 9, "#0E4B62", "J", 600, w=240)}'
         f'{txt(18.4, 30.5, d["desc"], 3.4, "#33454D", "M", 400, w=384)}'
         f'{etiqueta(18, 42, "PORTADA")}'
         f'{vista(18, 47, 0.755, portada(d), W)}'
         f'{etiqueta(212, 42, "EXTERIOR ABIERTO · CONTRAPORTADA · LOMO · PORTADA", 200)}'
         f'{vista(212, 47, 0.37, exterior(d), 2*W+LOMO)}'
         f'{etiqueta(212, 168, "INTERIOR ABIERTO · BOLSILLO CON RANURAS PARA TARJETA", 200)}'
         f'{vista(212, 173, 0.37, interior(d), 2*W+LOMO)}'
         f'{txt(18, 286, "Maqueta de presentación. Medidas finales, sangrado y troquel según la plantilla de la imprenta.", 2.2, "#7A8B93", "M", 400, w=300)}'
         f'</div>')
    return h

def comparativa():
    s = 0.335
    cw = W * s
    gapx = (420 - 36 - 5 * cw) / 4
    out = (f'<div class="lamina">'
           f'{txt(18, 12, "JSG ABOGADOS · CARPETA CORPORATIVA A4", 2.5, "#5B6E77", "M", 600, ls=0.3, w=200)}'
           f'{txt(18, 18.5, "Diez propuestas de portada", 9, "#0E4B62", "J", 600, w=300)}'
           f'{txt(18.4, 30.5, "Vista rápida para elegir. Cada propuesta tiene después su lámina con portada, exterior abierto e interior con bolsillo.", 3.4, "#33454D", "M", 400, w=384)}')
    for i, d in enumerate(D):
        col, fila = i % 5, i // 5
        x = 18 + col * (cw + gapx)
        y = 42 + fila * (H * s + 14)
        out += vista(x, y, s, portada(d), W)
        out += txt(x, y + H * s + 2.5, f"{d['num']:02d}&nbsp;&nbsp;{d['nombre']}", 3.4, "#0E4B62", "J", 600, w=cw)
    out += "</div>"
    return out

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

html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>JSG Abogados · Carpetas</title>
<style>{FONTS}
@page {{ size: 420mm 297mm; margin: 0 }}
html,body {{ margin:0; padding:0 }}
.lamina {{ position:relative; width:420mm; height:297mm; overflow:hidden; break-after:page;
  background:linear-gradient(180deg,#F1F3F4 0%,#E3E7EA 100%); -webkit-print-color-adjust:exact; print-color-adjust:exact }}
img {{ display:block }}
</style></head><body>
{comparativa()}
{''.join(lamina(d) for d in D)}
</body></html>"""

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(html)
print("ok", OUT, len(D), "disenos")
