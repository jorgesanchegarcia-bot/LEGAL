# Igual que perspectiva.py, para escenas enormes: sin limite de pixeles y JPEG de calidad 98 sin submuestreo de color.
import sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
ent, sal, W, H, a = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
im = Image.open(ent).convert("RGB")
Wi, Hi = im.size
k = a * Wi
dst = [(0, 0), (W, 0), (W, H), (0, H)]
src = [(0, 0), (Wi, 0), (Wi - k, Hi), (k, Hi)]
A, B = [], []
for (x, y), (u, v) in zip(dst, src):
    A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
    B += [u, v]
coef = np.linalg.solve(np.array(A, float), np.array(B, float))
out = im.transform((W, H), Image.PERSPECTIVE, tuple(coef), Image.BICUBIC)
out.save(sal, quality=98, subsampling=0, optimize=True, dpi=(300, 300))
print("ok", sal, out.size)
