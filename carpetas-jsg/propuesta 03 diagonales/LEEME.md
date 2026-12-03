# Propuesta 03 Diagonales

La propuesta elegida, sola y en alta calidad.

* `Montaje realista 1, 2 y 3`: fotos de presentación de 6000 x 4000 px, en JPEG de calidad 95. Muestran la carpeta cerrada por delante y por detrás con las tarjetas, el exterior abierto y el interior con documentos en el bolsillo. Sirven para enseñarla, para la web o para redes.
* `arte final/`: el diseño en PDF vectorial (portada 220 x 310 mm, exterior e interior abiertos de 445 x 310 mm) y en PNG a 384 ppp, más la tarjeta de visita a juego (85 x 55 mm), por las dos caras.

Los montajes son composiciones, no fotografías de una carpeta impresa. El texto y el logo son exactos porque salen del arte final, no de una IA.

Para imprenta siguen haciendo falta la plantilla de troquel de la imprenta, el logo en vectorial y una prueba de color en CMYK.

## Rehacerlo

Copiar el contenido de `fuente/` en `../fuente/` (junto a `generar.py`), y `ruido.png` en `../fuente/build/`. Después:

```
python3 solo03.py && mkdir -p solo03 && node solo03.js solo03 4
python3 tarjetas.py && node piezas.js 8 build/tarjeta_frente.html solo03/tarjeta_frente.png build/tarjeta_dorso.html solo03/tarjeta_dorso.png
python3 piezas03.py && node piezas.js 4 build/solo03_contraportada.html solo03/contraportada.png build/solo03_interior_base.html solo03/interior_base.png build/solo03_bolsillo_alfa.html solo03/bolsillo_alfa.png
python3 escenas.py && node piezas.js 4 build/escena_1_plano.html e1p.png build/escena_2_exterior.html e2.png build/escena_3_interior.html e3.png
python3 perspectiva.py e1p.png e1.jpg 6000 4000 0.09
```

## Imprenta

En `imprenta/` van los dos archivos para la imprenta, uno por cara del pliego:

* `JSG carpeta 03 ANVERSO cara exterior imprenta.pdf`: contraportada, lomo y portada, y debajo de la contraportada la solapa del bolsillo. La solapa va impresa girada 180 grados porque se dobla hacia dentro por el pliegue y así queda derecha.
* `JSG carpeta 03 REVERSO cara interior imprenta.pdf`: el interior. Solo lleva las bandas suaves del interior izquierdo; el resto va en blanco a propósito.
* `JSG carpeta 03 PORTADA delante imprenta.pdf` y `JSG carpeta 03 CONTRAPORTADA detras imprenta.pdf`: cada tapa suelta, de 220 x 310 mm con 3 mm de sangrado en los cuatro lados y marcas de corte. Sirven a la imprenta que monta el arte sobre su propia plantilla de troquel; si no, el pliego de arriba es el archivo que manda.

Medidas: pliego abierto de 445 x 422 mm (dos tapas de 220 x 310 mm, lomo de 5 mm y solapa de 112 mm), sangrado de 3 mm en los bordes exteriores y página de 475 x 452 mm con marcas de corte. Las líneas discontinuas de los márgenes marcan los pliegues. Texto vectorial con las fuentes incrustadas y logo a más de 650 ppp.

El corte, el hendido, las pestañas de pegado, la forma del bolsillo y las ranuras de la tarjeta los pone el troquel de la imprenta. El PDF va en RGB: la imprenta lo pasa a CMYK y conviene pedir prueba de color. El plateado sale gris si no se imprime con estampación metalizada.

Para rehacerlo, con lo de `fuente/` junto a `generar.py`: `python3 imprenta03.py && mkdir -p imprenta && node imprenta.js imprenta`.

## Rótulo JSG

Desde el 03/12/2026 el «JSG» de la portada va en Cormorant Garamond SemiBold con degradado azul, una sombra plateada fina, un filete plateado con rombo azul y «ABOGADOS» en Montserrat justificado al mismo ancho. Es vectorial. Lo define `fuente/rotulo03.py`, que lo aplica a la portada, a la tarjeta y al folio de los montajes sin tocar `generar.py`, de modo que el catálogo de las 10 propuestas sigue como se entregó.

## Montaje en resolución máxima

`Montaje realista 1 portada y contraportada MAXIMA 12000x8000.jpg`: el mismo montaje 1 a 12000 x 8000 px (96 megapíxeles, JPEG de calidad 98 sin submuestreo de color, 300 ppp). No es una ampliación del de 6000 px: se regenera la escena entera con las tapas a 4992 x 7032 px, la tarjeta a 2576 px, el sello a 1984 px y un grano de papel propio, así que el detalle es real. Pesa unos 23 MB; para web o redes basta el de 6000 px.

Para rehacerlo, junto a `generar.py`: `python3 piezas03.py && node piezas.js 6 build/solo03_portada.html solo03_hd/portada.png build/solo03_contraportada.html solo03_hd/contraportada.png`, copiar `tarjeta_frente.png` y `tarjeta_dorso.png` a `solo03_hd/`, generar un grano `build/ruido_hd.png` de 2048 px, apuntar `escena_1_plano.html` a `solo03_hd/` y `ruido_hd.png`, y después `node piezas_hd.js 8 build/escena_1_plano_hd.html e1p.png && python3 perspectiva_hd.py e1p.png e1_max.jpg 12000 8000 0.09`.

## Versiones ligeras del montaje

`versiones ligeras/`: el montaje 1 en cuatro tamaños para webs que limitan el peso del archivo (0,4 MB a 2400 px, 1,1 MB a 4000 px, 2,3 MB a 6000 px y 3,9 MB a 8000 px). JPEG de calidad 92 sin submuestreo de color, reducidos desde el de 12000 px.
