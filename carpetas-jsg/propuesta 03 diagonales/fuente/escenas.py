# Escenas realistas de la propuesta 03 Diagonales (unidades: px CSS; 2,6 px = 1 mm). Lienzo 1500 x 1000.
K = 2.6
PW, PH = round(220 * K), round(310 * K)          # panel 572 x 806
EW = round(445 * K)                                # pliego abierto 1157
TW, TH = round(85 * K), round(55 * K)              # tarjeta 221 x 143

BASE = """<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
@font-face{font-family:'Josefin';font-weight:700;src:url('fonts/josefin-sans-latin-700-normal.woff2') format('woff2')}@font-face{font-family:'Josefin';font-weight:300;src:url('fonts/josefin-sans-latin-300-normal.woff2') format('woff2')}@font-face{font-family:'Cormorant';font-weight:600;src:url('fonts/cormorant-garamond-latin-600-normal.woff2') format('woff2')}@font-face{font-family:'Montserrat';font-weight:500;src:url('fonts/montserrat-latin-500-normal.woff2') format('woff2')}
html,body{margin:0;padding:0;background:#000}
.escena{position:relative;width:1500px;height:1000px;overflow:hidden;
  background:radial-gradient(ellipse 95% 85% at 32% 28%,#F4F2EE 0%,#E5E1DA 50%,#C9C3BA 100%)}
.abs{position:absolute}
.ruido{position:absolute;inset:0;background:url(ruido.png);background-size:256px;opacity:.07;mix-blend-mode:overlay;pointer-events:none}
.vineta{position:absolute;inset:0;background:radial-gradient(ellipse 80% 75% at 45% 42%,rgba(0,0,0,0) 55%,rgba(40,32,24,.22) 100%)}
.ventana{position:absolute;left:-300px;top:-300px;width:2400px;height:1800px;transform:rotate(-24deg);
  background:repeating-linear-gradient(90deg,rgba(0,0,0,0) 0 330px,rgba(60,50,40,.16) 330px 372px);
  filter:blur(34px);mix-blend-mode:multiply}
.capa{position:absolute;left:0;top:0;width:100%;height:100%}
.luz{background:linear-gradient(125deg,rgba(255,255,255,.20) 0%,rgba(255,255,255,0) 38%,rgba(0,0,0,0) 62%,rgba(0,0,0,.09) 100%)}
.brillo{background:linear-gradient(108deg,rgba(255,255,255,0) 38%,rgba(255,255,255,.10) 47%,rgba(255,255,255,0) 57%)}
</style></head><body><div class="escena">%s<div class="ventana"></div><div class="vineta"></div><div class="ruido"></div></div></body></html>"""

def sombra(w, h, r=0, dx=14, dy=22, blur=26, op=.42, cdx=1.5, cdy=2.5, cblur=3, cop=.45):
    return (f'<div class="abs" style="left:{dx}px;top:{dy}px;width:{w}px;height:{h}px;border-radius:{r}px;'
            f'background:rgba(28,24,20,{op});filter:blur({blur}px)"></div>'
            f'<div class="abs" style="left:{cdx}px;top:{cdy}px;width:{w}px;height:{h}px;border-radius:{r}px;'
            f'background:rgba(20,18,16,{cop});filter:blur({cblur}px)"></div>')

def cuerpo(img, w, h, extra="", canto=3, cc="#D5DADD"):
    # cartulina con canto visible abajo y a la derecha, imagen impresa, luz y brillo
    return (f'<div class="abs" style="left:{canto*0.4}px;top:{canto}px;width:{w}px;height:{h}px;background:{cc}"></div>'
            f'<div class="abs" style="left:0;top:0;width:{w}px;height:{h}px;overflow:hidden;'
            f'background:url({img}) center/100% 100% no-repeat">{extra}<div class="capa luz"></div><div class="capa brillo"></div></div>')

def objeto(x, y, rot, w, h, interior, z=""):
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);{z}">{interior}</div>'

def tarjeta(x, y, rot, cara, sop=.40):
    return objeto(x, y, rot, TW, TH, sombra(TW, TH, 1, 6, 9, 12, sop, 0.6, 1.2, 1.5, .40) +
                  cuerpo(f"../solo03/tarjeta_{cara}.png", TW, TH, canto=1.6, cc="#C9CED1"))

def pluma(x, y, rot, L=400):
    g = ("linear-gradient(180deg,#5A5A5C 0%,#1A1A1B 28%,#0A0A0B 52%,#202022 78%,#4A4A4C 100%)")
    plata = "linear-gradient(180deg,#F2F4F5 0%,#9FA6AA 35%,#E9ECEE 60%,#7D858A 100%)"
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{L}px;height:18px;transform:rotate({rot}deg)">'
            f'<div class="abs" style="left:26px;top:20px;width:{L-40}px;height:16px;border-radius:9px;background:rgba(25,20,15,.45);filter:blur(9px)"></div>'
            f'<div class="abs" style="left:6px;top:5px;width:{L-14}px;height:13px;border-radius:7px;background:rgba(20,18,16,.5);filter:blur(2.5px)"></div>'
            f'<div class="abs" style="left:0;top:3px;width:44px;height:12px;background:{plata};clip-path:polygon(0 50%,100% 0,100% 100%)"></div>'
            f'<div class="abs" style="left:40px;top:1px;width:{L-40}px;height:16px;border-radius:2px 8px 8px 2px;background:{g}"></div>'
            f'<div class="abs" style="left:{int(L*0.42)}px;top:1px;width:10px;height:16px;background:{plata}"></div>'
            f'<div class="abs" style="left:{L-14}px;top:1px;width:12px;height:16px;border-radius:0 8px 8px 0;background:{plata}"></div>'
            f'<div class="abs" style="left:{int(L*0.47)}px;top:-1px;width:{int(L*0.40)}px;height:4px;border-radius:2px;background:{plata};box-shadow:0 2px 2px rgba(0,0,0,.35)"></div>'
            f'</div>')

# ---------------------------------------------------------------- 1 portada en perspectiva sobre la mesa
def capa_carpeta(img, w, h, n=7):
    out = sombra(w, h, 0, 20, 30, 30, .45, 2, 3, 4, .5)
    for i in range(n):   # canto real de la cartulina y los documentos
        col = "#F7F7F5" if i in (2, 3, 4) else "#D3D8DB"
        ancho = w + (4 if i in (2, 3, 4) else 0)
        out += f'<div class="abs" style="left:0;top:{i*0.0}px;width:{ancho}px;height:{h}px;background:{col};transform:translateZ({i*1.1}px)"></div>'
    out += (f'<div class="abs" style="left:0;top:0;width:{w}px;height:{h}px;transform:translateZ({n*1.1}px);overflow:hidden;'
            f'background:url({img}) center/100% 100% no-repeat"><div class="capa luz"></div><div class="capa brillo"></div></div>')
    return out

def carpeta3d(img, x, y, rz, z0=0):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{PW}px;height:{PH}px;transform-style:preserve-3d;'
            f'transform:translateZ({z0}px) rotateZ({rz}deg)">{capa_carpeta(img, PW, PH)}</div>')

def tarjeta3d(x, y, rz, cara, z, cc):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{TW}px;height:{TH}px;transform:translateZ({z}px) rotateZ({rz}deg)">'
            f'{sombra(TW, TH, 1, 7, 10, 11, .38, .6, 1.2, 1.5, .42)}{cuerpo(f"../solo03/tarjeta_{cara}.png", TW, TH, canto=1.6, cc=cc)}</div>')

e1 = (f'<div class="abs" style="left:0;top:0;width:1500px;height:1000px;perspective:4200px;perspective-origin:50% 0%">'
      f'<div class="abs" style="left:150px;top:30px;width:1200px;height:1000px;transform-style:preserve-3d;transform:rotateX(28deg)">'
      + carpeta3d("../solo03/contraportada.png", 70, 70, -5, 0)
      + carpeta3d("../solo03/portada.png", 540, 40, 4, 10)
      + tarjeta3d(1010, 640, 20, "dorso", 20, "#0B3A4C")
      + tarjeta3d(960, 740, 6, "frente", 22, "#C9CED1")
      + f'<div class="abs" style="left:110px;top:900px;transform:translateZ(24px) rotateZ(-7deg)">{pluma(0, 0, 0, 430)}</div>'
      + '</div></div>')

# ---------------------------------------------------------------- 2 exterior abierto, plano cenital
pliegue = (f'<div class="abs" style="left:{round(214*K)}px;top:0;width:{round(17*K)}px;height:{PH}px;'
           f'background:linear-gradient(90deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.10) 40%,rgba(255,255,255,.10) 55%,rgba(0,0,0,.06) 70%,rgba(0,0,0,0) 100%)"></div>')
e2 = (objeto(150, 95, -3.5, EW, PH, sombra(EW, PH, 0, 16, 24, 28, .40) + cuerpo("../solo03/exterior.png", EW, PH, pliegue, 3)) +
      tarjeta(1130, 760, 14, "dorso") + tarjeta(1085, 805, 3, "frente") +
      pluma(60, 905, -8, 430))

# ---------------------------------------------------------------- 3 interior abierto con documentos metidos en el bolsillo
def mm(v): return round(v * K, 1)
from rotulo03 import ROTULO
exec(ROTULO)   # rotulo_jsg
def hoja(dx, dy, r):
    lineas = "".join(f'<div class="abs" style="left:{mm(16)}px;top:{mm(46+k*7.5)}px;width:{mm(160 if k % 5 != 4 else 98)}px;'
                     f'height:{mm(1.0)}px;background:#E2E6E9"></div>' for k in range(12))
    return (f'<div class="abs" style="left:{mm(225+dx)}px;top:{mm(dy)}px;width:{mm(196)}px;height:{mm(188)}px;'
            f'transform:rotate({r}deg);background:#FCFCFA;box-shadow:0 0 2px rgba(0,0,0,.22),0 1px 6px rgba(0,0,0,.08)">'
            f'<img src="logo_s.png" class="abs" style="left:{mm(170)}px;top:{mm(9)}px;width:{mm(18)}px">'
            f'<div class="abs" style="left:{mm(16)}px;top:{mm(11)}px;transform-origin:0 0;transform:scale({K * 25.4 / 96:.5f})">'
            f'{rotulo_jsg(0, 0, "Cormorant", 600, 10, 16.8, "h" + str(dx), 1.8)[0]}</div>'
            f'<div class="abs" style="left:{mm(16)}px;top:{mm(33)}px;width:{mm(70)}px;height:{mm(1.6)}px;background:#AFC3CC"></div>'
            f'{lineas}</div>')
hojas = hoja(14, 132, -1.4) + hoja(9, 124, 0.9)
bolsa = (f'<img src="../solo03/bolsillo_alfa.png" class="abs" style="left:{mm(225)}px;top:0;width:{PW}px;height:{PH}px">')
e3 = (objeto(150, 95, 2.5, EW, PH, sombra(EW, PH, 0, 16, 24, 28, .40) +
             cuerpo("../solo03/interior_base.png", EW, PH, pliegue + hojas + bolsa, 3)) +
      pluma(1080, 905, 12, 400))

for n, c in {"1_portada": e1, "2_exterior": e2, "3_interior": e3}.items():
    open(f"build/escena_{n}.html", "w", encoding="utf-8").write(BASE.replace("%s", c, 1))
    print("ok", n)

# ---------------------------------------------------------------- 1 bis: la misma escena en plano (la perspectiva se aplica luego en perspectiva.py)
def carpeta_plana(x, y, rot, img, docs=True):
    hojas_ = (f'<div class="abs" style="left:0;top:9px;width:{PW+5}px;height:{PH-16}px;background:#FBFBF9;'
              f'box-shadow:0 0 1.5px rgba(0,0,0,.35)"></div>') if docs else ""
    return objeto(x, y, rot, PW, PH, sombra(PW, PH, 0, 16, 26, 28, .42) + hojas_ + cuerpo(img, PW, PH, canto=3))
e1p = (carpeta_plana(150, 170, -6, "../solo03/contraportada.png", False) +
       carpeta_plana(660, 120, 4, "../solo03/portada.png") +
       tarjeta(1190, 790, 19, "dorso") + tarjeta(1150, 895, 5, "frente") +
       pluma(170, 1040, -6, 440))
plano = BASE.replace("width:1500px;height:1000px;overflow:hidden", "width:1600px;height:1120px;overflow:hidden", 1)
open("build/escena_1_plano.html", "w", encoding="utf-8").write(plano.replace("%s", e1p, 1))
print("ok 1_plano")
