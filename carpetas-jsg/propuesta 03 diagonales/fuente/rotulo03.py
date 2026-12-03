# Rotulo JSG de la propuesta 03: letras serif con degradado azul, sombra plateada, filete con rombo y ABOGADOS justificado.
ROTULO = r'''
def rotulo_jsg(x, y, fam="Cormorant", wt=600, size=30, ancho=56, uid="r", abo_t=None):
    # (x, y): esquina superior izquierda del bloque en mm del panel. Todo vectorial (SVG). q escala los adornos.
    q = size / 34
    abo_t = 4.3 * q if abo_t is None else abo_t   # cuerpo de ABOGADOS
    base = size * 0.74                     # linea base de JSG
    fil = base + size * 0.29               # filete por debajo del rabo de la J
    abo = fil + 3.4 * q + 0.7 * abo_t      # linea base de ABOGADOS
    h = abo + 2 * q
    c = ancho / 2
    so, fh, ro, hu = 0.45 * q, 0.4 * q, 2 * q, 3 * q
    g = (f'<defs><linearGradient id="{uid}A" x1="0" y1="1" x2="1" y2="0">'
         f'<stop offset="0" stop-color="#0A3142"/><stop offset=".5" stop-color="#1A6783"/><stop offset="1" stop-color="#3D8AA8"/></linearGradient>'
         f'<linearGradient id="{uid}S" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#A9B4BA"/>'
         f'<stop offset=".45" stop-color="#E9EDEF"/><stop offset=".6" stop-color="#C5CDD2"/><stop offset="1" stop-color="#9AA6AD"/></linearGradient></defs>')
    jsg = (f'font-family="{fam}" font-weight="{wt}" font-size="{size}" textLength="{ancho}" lengthAdjust="spacing"')
    t = (f'<text x="{so:.3f}" y="{base+so:.3f}" {jsg} fill="url(#{uid}S)">JSG</text>'
         f'<text x="0" y="{base:.3f}" {jsg} fill="url(#{uid}A)">JSG</text>'
         f'<rect x="0" y="{fil-fh/2:.3f}" width="{c-hu:.3f}" height="{fh:.3f}" fill="url(#{uid}S)"/>'
         f'<rect x="{c+hu:.3f}" y="{fil-fh/2:.3f}" width="{c-hu:.3f}" height="{fh:.3f}" fill="url(#{uid}S)"/>'
         f'<rect x="{c-ro/2:.3f}" y="{fil-ro/2:.3f}" width="{ro:.3f}" height="{ro:.3f}" fill="#1A6783" transform="rotate(45 {c:.3f} {fil:.3f})"/>'
         f'<text x="0" y="{abo:.3f}" font-family="Montserrat" font-weight="500" font-size="{abo_t:.3f}" textLength="{ancho}" '
         f'lengthAdjust="spacing" fill="#0E4B62">ABOGADOS</text>')
    m = 2 * q
    return (f'<svg viewBox="0 {-m:.3f} {ancho+m:.3f} {h+m:.3f}" style="position:absolute;left:{x}mm;top:{y-m:.3f}mm;width:{ancho+m:.3f}mm;'
            f'height:{h+m:.3f}mm;overflow:visible" xmlns="http://www.w3.org/2000/svg">{g}{t}</svg>'), y + h
'''
VIEJO = ('             txt(28, 136, "JSG", 15, AZ, "J", 700, ls=0.04) +\n'
         '             txt(28.6, 153, "ABOGADOS", 4.6, AZO, "J", 300, ls=0.34) +\n'
         '             txt(28.6, 163, "Tu confianza,<br>nuestra mejor defensa", 5, GRIS, "C", 500, it=True, lh=1.1))')

def nuevo(fam="Cormorant", wt=600, size=34, ancho=57):
    return (f'             rotulo_jsg(28, 124, "{fam}", {wt}, {size}, {ancho})[0] +\n'
            f'             txt(28, rotulo_jsg(28, 124, "{fam}", {wt}, {size}, {ancho})[1] + 5.5, '
            f'"Tu confianza,<br>nuestra mejor defensa", 5.4, GRIS, "C", 500, it=True, lh=1.12))')

TARJ_V = ('            f\'{txt(31, 17, "JSG", 5.2, tinta, "J", 700, w=50)}\'\n'
          '            f\'{txt(31, 23.6, "ABOGADOS", 2.6, tinta, "J", 300, w=50, ls=0.36)}\'\n')
TARJ_N = '            f\'{rotulo_jsg(31, 13.5, "Cormorant", 600, 10.7, 18, "b", 2.0)[0]}\'\n'

def parchear(src, **k):
    assert VIEJO in src and "def contacto(" in src and TARJ_V in src
    src = src.replace(VIEJO, nuevo(**k)).replace(TARJ_V, TARJ_N)   # portada y tarjeta dibujada en el bolsillo
    return src.replace("def contacto(", ROTULO.strip() + "\n\ndef contacto(", 1)
