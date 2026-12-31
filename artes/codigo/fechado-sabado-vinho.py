"""Aviso de sábado fechado (01/01): fundo vinho e placa mel, para não parecer o aviso de 31/12."""
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "marca"))
from estilo import *
from PIL import ImageFilter

im = azulejo(1080, 1920, "vinho")
logo(im, 150, 350, CREME)
b = texto(im, "Estaremos fechados", 400, 800, CREME)

# placa: sombra, azulejo mel apagado e filete vinho
x0, y0, x1, y1 = 90, 560, 990, 1270
s = Image.new("L", im.size)
ImageDraw.Draw(s).rounded_rectangle((x0, y0 + 14, x1, y1 + 14), 34, fill=150)
im.paste(Image.new("RGB", im.size, ESCURO), (0, 0), s.filter(ImageFilter.GaussianBlur(18)))
forma(im, lambda d, z: d.rounded_rectangle([v * z for v in (x0, y0, x1, y1)], 34 * z, fill=255), azulejo_suave(1080, 1920, "mel"))
forma(im, lambda d, z: d.rounded_rectangle([v * z for v in (x0 + 20, y0 + 20, x1 - 20, y1 - 20)], 20 * z, outline=255, width=4 * z), VINHO)
b = texto(im, "Sábado", 680, 740, VINHO, alt=270)
texto(im, "02/01", b + 45, 740, ESCURO, alt=215)

b = texto(im, "Voltamos na segunda, 04/01", 1350, 860, MEL)
texto(im, "Feliz Ano Novo!", b + 75, 380, CREME)
salvar(im, sys.argv[1])
