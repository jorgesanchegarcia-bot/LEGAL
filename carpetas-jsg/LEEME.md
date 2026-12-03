# Carpeta corporativa JSG Abogados: 10 propuestas

Maquetas de presentación de una carpeta A4 con bolsillo (panel cerrado 220 x 310 mm, lomo 5 mm), en los colores del sello: azul, azul profundo y plata.

## Qué hay aquí

* `JSG Abogados 10 propuestas de carpeta.pdf`: 11 láminas A3 apaisadas. La primera compara las diez portadas; cada una de las siguientes enseña una propuesta con portada, exterior abierto e interior con bolsillo y ranuras para tarjeta.
* `laminas/`: las mismas láminas en PNG.
* `fuente/`: el generador, para rehacer cualquier lámina.

## Propuestas

| N.º | Nombre | Idea |
|---|---|---|
| 01 | Institucional | Blanco, marco doble en azul y plata, sello centrado |
| 02 | Azul profundo | La versión oscura, con azul en lugar de negro y plata en lugar de oro |
| 03 | Diagonales | El diseño anterior rehecho en azul y plata sobre blanco |
| 04 | Moneda partida | Plata arriba, azul con trama abajo, como el sello |
| 05 | Trama | Toda la portada con la textura del sello y doble aro plata |
| 06 | Lateral | Mucho blanco y una banda azul en el lomo |
| 07 | Ondas | Aros concéntricos que nacen del sello y cruzan el lomo |
| 08 | Lema | El lema en serif grande con una balanza de trazo al fondo |
| 09 | Editorial | Un JSG enorme en trazo fino |
| 10 | Bloques | Bloques de azul, azul claro y plata con el sello en el cruce |

## Antes de imprenta

Son maquetas de presentación, no artes finales. Para producir hace falta:

1. La plantilla de troquel de la imprenta (sangrado, lomo, bolsillo y ranuras).
2. El logo en vectorial: el que hay es una imagen con efectos metálicos y 3D, que no sirve para stamping ni para tintas planas.
3. Prueba de color en CMYK: el azul y la plata de pantalla no salen iguales en papel.

## Rehacerlo

Requisitos: Python 3, Node con Playwright y Chromium, y `pdfunite` (poppler).

```
cd fuente
python3 generar.py build/carpetas.html
node render.js build/carpetas.html <carpeta_png> - 2
sed 's/src="logo_s.png"/src="logo_s_pdf.png"/g' build/carpetas.html > build/carpetas_pdf.html
node pdfs.js build/carpetas_pdf.html <carpeta_pdf>
pdfunite <carpeta_pdf>/p*.pdf salida.pdf
```

Se genera un PDF por lámina y luego se unen porque Chromium encoge el contenido cuando imprime varias láminas A3 en un mismo documento. Las tipografías (Josefin Sans, Montserrat, Cormorant Garamond y Marcellus) son de licencia SIL OFL; sus licencias están en `fuente/build/fonts/`.
