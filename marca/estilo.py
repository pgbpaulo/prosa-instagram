"""Identidade visual do Prosa Mineira: cores, azulejo, letra e logo. Não mude sem o Paulo pedir."""
import math
from pathlib import Path

import cairocffi as cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).parent
LETRA = str(AQUI / "fontes" / "Anton-Regular.ttf")
LOGO = AQUI / "logo.png"
L = 1080
ALTURA = {"story": 1920, "whatsapp": 1350}


def rgb(s):
    return tuple(int(s[i : i + 2], 16) for i in (0, 2, 4))


VINHO, MEL, CREME, ESCURO = map(rgb, ("6E1230", "E3A33F", "FBF3E4", "3A0817"))
# base, claro, escuro de cada azulejo
AZULEJOS = {
    "vinho": ("6E1230", "7F1D3D", "5F0E28"),
    "mel": ("E3A33F", "EBB45C", "D8942F"),
    "azul": ("123A42", "184650", "0E3038"),  # em teste, só fim de ano
}


def azulejo(w, h, cor="vinho", lado=135):
    buf = np.zeros((h, w, 4), np.uint8)
    sup = cairo.ImageSurface.create_for_data(memoryview(buf).cast("B"), cairo.FORMAT_ARGB32, w, h, w * 4)
    g = cairo.Context(sup)
    base, claro, esc = [tuple(v / 255 for v in rgb(c)) for c in AZULEJOS[cor]]
    for r in range(h // lado + 1):
        for k in range(w // lado + 1):
            fundo, fig = [(base, claro), (esc, base), (claro, base), (base, esc)][(k + r * 3) % 4]
            tipo = "qqhqo=q"[(k * 3 + r * 5) % 7]
            g.save()
            g.rectangle(k * lado, r * lado, lado, lado)
            g.clip()
            g.set_source_rgb(*fundo)
            g.paint()
            g.translate(k * lado + lado / 2, r * lado + lado / 2)
            g.rotate(((k + 2 * r) % 4) * math.pi / 2)
            u = lado / 2 + 0.4
            g.set_source_rgb(*fig)
            if tipo == "h":
                g.arc(-u, 0, u, -math.pi / 2, math.pi / 2)
                g.fill()
            elif tipo == "o":
                g.arc(0, 0, lado * 0.34, 0, 7)
                g.fill()
            else:
                aneis = ((1, fig),) if tipo == "q" else ((1, fig), (0.72, fundo), (0.44, fig))
                for z, c in aneis:
                    g.set_source_rgb(*c)
                    g.move_to(-u, -u)
                    g.arc(-u, -u, 2 * u * z, 0, math.pi / 2)
                    g.close_path()
                    g.fill()
            g.restore()
    return Image.fromarray(buf[..., 2::-1].copy())


def azulejo_suave(w, h, cor="mel", forca=0.45):
    """Azulejo apagado, para arte em que o texto é tudo."""
    liso = Image.new("RGB", (w, h), rgb(AZULEJOS[cor][0]))
    return Image.blend(liso, azulejo(w, h, cor), forca)


def texto(img, s, y, larg, cor, x=None, alt=None):
    """Escreve em maiúsculas ocupando até `larg` (e até `alt` de altura). x=None centraliza.
    `y` é o topo das letras sem contar acento. Devolve a base das letras."""
    s = s.upper()
    p = 16
    while True:
        f = ImageFont.truetype(LETRA, p + 1)
        cap = -f.getbbox("H", anchor="ls")[1]
        if f.getlength(s) > larg or (alt and cap > alt):
            break
        p += 1
    f = ImageFont.truetype(LETRA, p)
    cap = -f.getbbox("H", anchor="ls")[1]
    cx = f.getbbox(s, anchor="ls")
    px = L / 2 - (cx[0] + cx[2]) / 2 if x is None else x - cx[0]
    ImageDraw.Draw(img).text((px, y + cap), s, font=f, fill=cor, anchor="ls")
    return y + cap


def logo(img, y, larg, cor=CREME, x=None):
    m = Image.open(LOGO).convert("RGBA")
    m = m.resize((larg, round(larg * m.height / m.width)), Image.LANCZOS)
    img.paste(Image.new("RGB", m.size, cor), (L // 2 - larg // 2 if x is None else x, y), m.getchannel("A"))
    return y + m.height


def forma(img, desenha, cor, s=3):
    """Desenha com borda lisa. `desenha(d, s)` recebe o desenho já ampliado `s` vezes."""
    q = Image.new("L", (img.width * s, img.height * s))
    desenha(ImageDraw.Draw(q), s)
    q = q.resize(img.size, Image.LANCZOS)
    img.paste(cor if isinstance(cor, Image.Image) else Image.new("RGB", img.size, cor), (0, 0), q)


def panela(img, cx, y, w, cor=MEL):
    s = 8
    q = Image.new("L", (w * s, w * s))
    d = ImageDraw.Draw(q)
    u = w * s / 100
    for x in (3, 77):
        d.rounded_rectangle((x * u, 51 * u, (x + 20) * u, 66 * u), 6 * u, outline=255, width=round(5 * u))
    d.rounded_rectangle((15 * u, 38 * u, 85 * u, 95 * u), 15 * u, fill=255)
    d.rectangle((0, 0, 100 * u, 49 * u), fill=0)
    d.pieslice((15 * u, 27 * u, 85 * u, 63 * u), 180, 360, fill=255)
    d.rectangle((0, 45 * u, 100 * u, 49 * u), fill=0)
    d.rounded_rectangle((12 * u, 40.5 * u, 88 * u, 45 * u), 2 * u, fill=255)
    d.ellipse((44 * u, 20 * u, 56 * u, 32 * u), fill=255)
    for x in (37, 50, 63):
        for k in range(241):
            a, b = (x + 2.6 * math.sin(k / 240 * 2 * math.pi)) * u, (2.5 + 13 * k / 240) * u
            d.ellipse((a - 1.9 * u, b - 1.9 * u, a + 1.9 * u, b + 1.9 * u), fill=255)
    q = q.resize((w, w), Image.LANCZOS)
    img.paste(Image.new("RGB", (w, w), cor), (cx - w // 2, y), q)


def salvar(img, caminho):
    """JPEG sem borrar cor: é o único formato que a API do Instagram aceita."""
    Path(caminho).parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(caminho, quality=95, subsampling=0)
    return caminho
