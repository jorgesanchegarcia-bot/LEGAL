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
