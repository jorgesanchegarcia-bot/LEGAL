# Inclina una escena plana como si la cámara mirase la mesa en ángulo: python3 perspectiva.py entrada.png salida.png ancho alto recorte
import sys
import numpy as np
from PIL import Image
ent, sal, W, H, a = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
im = Image.open(ent).convert("RGB")
Wi, Hi = im.size
k = a * Wi
dst = [(0, 0), (W, 0), (W, H), (0, H)]                 # esquinas de la salida
src = [(0, 0), (Wi, 0), (Wi - k, Hi), (k, Hi)]          # arriba se ve entero (lejos), abajo se amplía (cerca)
A, B = [], []
for (x, y), (u, v) in zip(dst, src):
    A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
    B += [u, v]
coef = np.linalg.solve(np.array(A, float), np.array(B, float))
out = im.transform((W, H), Image.PERSPECTIVE, tuple(coef), Image.BICUBIC)
out.save(sal, quality=95, subsampling=0, optimize=True)
print("ok", sal, out.size)
