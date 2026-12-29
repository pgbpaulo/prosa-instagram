"""Identidade visual do Prosa Mineira: cores, azulejo, letra e logo. Não mude sem o Paulo pedir."""
import math
from pathlib import Path

import cairocffi as cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).parent
LETRA = str(AQUI / "fontes" / "Anton-Regular.ttf")
MAO = str(AQUI / "fontes" / "CaveatBrush-Regular.ttf")  # só para anotação em cima de foto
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
    "verde": ("2C7A3C", "3A914B", "226631"),  # só para salada e calor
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


LIMAO, VERDE_SETA = map(rgb, ("B9DE4B", "7AC92E"))  # destaques da versão fresca


def _folha(g, u):
    g.new_sub_path()
    g.arc(-u, -u, 2 * u, 0, math.pi / 2)
    g.arc(u, u, 2 * u, math.pi, 1.5 * math.pi)
    g.close_path()


def _gota(g, u):
    g.move_to(0, -u)
    g.curve_to(u * 0.35, -u * 0.35, u * 0.68, 0, u * 0.68, u * 0.32)
    g.arc(0, u * 0.32, u * 0.68, 0, math.pi)
    g.curve_to(-u * 0.68, 0, -u * 0.35, -u * 0.35, 0, -u)
    g.close_path()


def _gomos(g, u, n=8):
    """Gomos da rodela de limão."""
    for i in range(n):
        g.save()
        g.rotate(i * 2 * math.pi / n)
        a = math.pi / n * 0.74
        g.move_to(u * 0.14, 0)
        g.line_to(u * 0.7 * math.cos(-a), u * 0.7 * math.sin(-a))
        g.arc(0, 0, u * 0.7, -a, a)
        g.close_path()
        g.restore()


def azulejo_fresco(w, h, lado=135, destaque=True):
    """Azulejo cheio da linha fresca: folha, gota e rodela de limão. Só para salada e calor."""
    buf = np.zeros((h, w, 4), np.uint8)
    sup = cairo.ImageSurface.create_for_data(memoryview(buf).cast("B"), cairo.FORMAT_ARGB32, w, h, w * 4)
    g = cairo.Context(sup)
    base, claro, esc = [tuple(v / 255 for v in rgb(c)) for c in AZULEJOS["verde"]]
    limao = tuple(v / 255 for v in LIMAO)
    for r in range(h // lado + 1):
        for k in range(w // lado + 1):
            fundo, fig = [(base, claro), (esc, base), (claro, base), (base, esc)][(k + r * 3) % 4]
            tipo = "fqrfgqfr"[(k * 3 + r * 5) % 8]
            if destaque and (k * 5 + r * 3) % 13 == 4:
                fig = limao
            u = lado / 2 + 0.4
            g.save()
            g.rectangle(k * lado, r * lado, lado, lado)
            g.clip()
            g.set_source_rgb(*fundo)
            g.paint()
            g.translate(k * lado + lado / 2, r * lado + lado / 2)
            g.set_source_rgb(*fig)
            if tipo != "g":
                g.rotate(((k + 2 * r) % 4) * math.pi / 2)
            if tipo == "f":
                _folha(g, u)
                g.fill()
                g.set_source_rgb(*fundo)
                g.set_line_width(4)
                g.move_to(-u * 0.6, u * 0.6)
                g.line_to(u * 0.5, -u * 0.5)
                g.stroke()
            elif tipo == "q":
                g.move_to(-u, -u)
                g.arc(-u, -u, 2 * u, 0, math.pi / 2)
                g.close_path()
                g.fill()
            elif tipo == "g":
                _gota(g, u * 0.72)
                g.fill()
            else:
                g.arc(0, 0, u * 0.84, 0, 7)
                g.fill()
                g.set_source_rgb(*fundo)
                _gomos(g, u * 0.98)
                g.fill()
            g.restore()
    return Image.fromarray(buf[..., 2::-1].copy())


def azulejo_solto(w, h, cor="vinho", livre=(), semente=1, quantos=20, tam=(110, 250), destaque=MEL, fresco=False):
    """Peças do azulejo soltas, em traço fino e com respiro: a versão leve do fundo.
    `livre` são os retângulos (x0, y0, x1, y1) de texto e desenho, onde nada encosta.
    `fresco=True` troca as peças por folha, gota e rodela de limão (use com cor="verde" e destaque=LIMAO).
    `destaque` é a cor de poucas peças; as outras ficam no tom do fundo."""
    base, claro, esc = [tuple(v / 255 for v in rgb(c)) for c in AZULEJOS[cor]]
    forte = tuple(v / 255 for v in destaque)
    claro = tuple(min(1, b + (c - b) * 1.6) for b, c in zip(base, claro))  # traço fino pede mais contraste
    sorte = np.random.default_rng(semente)
    buf = np.zeros((h, w, 4), np.uint8)
    sup = cairo.ImageSurface.create_for_data(memoryview(buf).cast("B"), cairo.FORMAT_ARGB32, w, h, w * 4)
    g = cairo.Context(sup)
    g.set_source_rgb(*base)
    g.paint()
    g.set_line_cap(cairo.LINE_CAP_ROUND)
    postas = []
    tipos = ["arcos", "folha", "quarto", "vapor", "anel", "meia", "pontos"]
    if fresco:
        tipos = ["folha", "rodela", "gota", "arcos", "folha", "gota", "pontos"]
    tentativa = 0
    while len(postas) < quantos and tentativa < 6000:
        tentativa += 1
        # as maiores primeiro; depois as pequenas ocupam o que sobrou
        t = tam[1] - (tam[1] - tam[0]) * min(1, tentativa / 2500)
        x, y = sorte.uniform(-t * 0.2, w + t * 0.2), sorte.uniform(-t * 0.2, h + t * 0.2)
        r = t * 0.62
        if any(math.hypot(x - a, y - b) < r + c + 22 for a, b, c in postas):
            continue
        if any(a - r < x < c + r and b - r < y < d + r for a, b, c, d in livre):
            continue
        n = len(postas)
        postas.append((x, y, r))
        tipo, u = tipos[n % len(tipos)], t / 2
        vivo = n % 4 == 1
        g.save()
        g.translate(x, y)
        g.rotate(sorte.integers(0, 4) * math.pi / 2 + sorte.uniform(-0.25, 0.25))
        g.set_source_rgb(*(forte if vivo else claro))
        g.set_line_width(5 if vivo else 7)
        if tipo == "arcos":
            for z in (1, 0.7, 0.4):
                g.new_sub_path()
                g.arc(-u, -u, 2 * u * z, 0, math.pi / 2)
            g.stroke()
        elif tipo == "folha":
            g.arc(-u, -u, 2 * u, 0, math.pi / 2)
            g.arc(u, u, 2 * u, math.pi, 1.5 * math.pi)
            g.close_path()
            g.stroke()
            g.move_to(-u * 0.62, u * 0.62)
            g.line_to(u * 0.45, -u * 0.45)
            g.stroke()
        elif tipo == "gota":
            g.rotate(-math.pi / 2 * round(math.atan2(g.get_matrix().yx, g.get_matrix().xx) / (math.pi / 2)))
            _gota(g, u * 0.62)
            g.stroke()
        elif tipo == "rodela":
            g.arc(0, 0, u * 0.92, 0, 7)
            g.stroke()
            _gomos(g, u)
            g.fill()
        elif tipo == "quarto":
            if not vivo:
                g.set_source_rgb(*esc)
            g.move_to(-u, -u)
            g.arc(-u, -u, 2 * u, 0, math.pi / 2)
            g.close_path()
            g.stroke() if vivo else g.fill()
        elif tipo == "vapor":
            for k in (-0.55, 0, 0.55):
                for i in range(41):
                    a, b = k * u + 0.13 * u * math.sin(i / 40 * 2 * math.pi), -0.75 * u + 1.5 * u * i / 40
                    g.line_to(a, b) if i else g.move_to(a, b)
                g.stroke()
        elif tipo == "anel":
            g.arc(0, 0, u * 0.7, 0, 7)
            g.stroke()
            g.arc(0, 0, u * 0.26, 0, 7)
            g.fill()
        elif tipo == "meia":
            g.arc(0, 0, u * 0.85, 0, math.pi)
            g.close_path()
            g.stroke()
        else:
            for i in range(9):
                g.arc((i % 3 - 1) * u * 0.55, (i // 3 - 1) * u * 0.55, u * 0.085, 0, 7)
                g.fill()
        g.restore()
    return Image.fromarray(buf[..., 2::-1].copy())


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
