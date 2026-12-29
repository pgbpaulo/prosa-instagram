"""Modelos de arte. São pontos de partida: em cada post mantenha o estilo e varie a composição."""
from PIL import Image, ImageDraw, ImageFilter, ImageOps

from .estilo import ALTURA, CREME, ESCURO, L, MEL, VINHO, azulejo, forma, logo, panela, texto


def _foto(caminho, w, h, centro=(0.5, 0.5)):
    im = ImageOps.exif_transpose(Image.open(caminho)).convert("RGB")
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=centro)


def aviso_dia(titulo, dia, data, detalhe, fecho=None, formato="story"):
    """Aviso de funcionamento. O dia e a data são sempre os maiores elementos. APROVADO."""
    st = formato == "story"
    h = ALTURA[formato]
    a = azulejo(L, h)
    logo(a, *((150, 560) if st else (46, 400)))
    texto(a, titulo, 440 if st else 243, 860 if st else 730, CREME, alt=100 if st else 84)
    y0, y1, m = (582, 808, 60) if st else (352, 536, 115)

    def placa(d, s):
        d.rectangle((m * s, y0 * s, (L - m) * s, y1 * s), fill=255)
        for x in (m, L - m):
            for y in (y0, y1):
                d.ellipse(((x - 26) * s, (y - 26) * s, (x + 26) * s, (y + 26) * s), fill=0)

    forma(a, placa, azulejo(L, h, "mel"))
    texto(a, dia, y0 + (36 if st else 28), L - 2 * m - 100, ESCURO, alt=152 if st else 132)
    texto(a, data, 852 if st else 570, 860 if st else 720, CREME, alt=336 if st else 252)
    yp, w = (1225, 170) if st else (846, 130)
    panela(a, L // 2, yp, w)
    d, yl = ImageDraw.Draw(a), yp + int(w * 0.64)
    for x in (L // 2 - w // 2 - 330, L // 2 + w // 2 + 30):
        d.rounded_rectangle((x, yl - 4, x + 300, yl + 4), 4, fill=MEL)
    texto(a, detalhe, 1455 if st else 1023, 900 if st else 800, MEL, alt=106 if st else 94)
    if fecho:
        texto(a, fecho, 1652 if st else 1197, 560 if st else 470, CREME, alt=72 if st else 60)
    return a


def aviso_placa(titulo, data, volta, fecho=None, formato="story", cores="mel"):
    """Plaquinha de porta pendurada, para dia fechado. EM TESTE: falta o Paulo escolher a cor."""
    st = formato == "story"
    h = ALTURA[formato]
    a = azulejo(L, h, cores)
    if cores == "azul":
        fundo, c_logo, c1, c2, c3, c4, aro = "mel", CREME, ESCURO, VINHO, CREME, MEL, ESCURO
    else:
        fundo, c_logo, c1, c2, c3, c4, aro = "vinho", VINHO, CREME, MEL, ESCURO, VINHO, MEL
    logo(a, *((150, 350) if st else (38, 280)), cor=c_logo)
    prego, y0, y1, m = (395, 545, 1015, 75) if st else (212, 330, 740, 95)
    furos = (m + 150, L - m - 150)

    def fio(d, s):
        for x in furos:
            d.line((L // 2 * s, prego * s, x * s, (y0 + 34) * s), fill=255, width=5 * s)

    forma(a, fio, c3)
    sombra = Image.new("L", a.size)
    ImageDraw.Draw(sombra).rounded_rectangle((m, y0 + 12, L - m, y1 + 12), 30, fill=110)
    a.paste(Image.new("RGB", a.size, (10, 10, 10)), (0, 0), sombra.filter(ImageFilter.GaussianBlur(14)))
    forma(a, lambda d, s: d.rounded_rectangle((m * s, y0 * s, (L - m) * s, y1 * s), 30 * s, fill=255), azulejo(L, h, fundo))
    b = m + 18
    forma(a, lambda d, s: d.rounded_rectangle((b * s, (y0 + 18) * s, (L - b) * s, (y1 - 18) * s), 18 * s, outline=255, width=3 * s), aro)
    for x in furos:
        forma(a, lambda d, s: d.ellipse(((x - 10) * s, (y0 + 30) * s, (x + 10) * s, (y0 + 50) * s), fill=255), aro)
    forma(a, lambda d, s: d.ellipse((524 * s, (prego - 16) * s, 556 * s, (prego + 16) * s), fill=255), c4)
    larg = 770 if st else 730
    texto(a, titulo, y0 + (105 if st else 88), larg, c1, alt=90)
    texto(a, data, y0 + (235 if st else 200), larg, c2, alt=140)
    texto(a, volta, 1095 if st else 805, 780 if st else 700, c3, alt=62)
    if fecho:
        yf = 1290 if st else 985
        d = ImageDraw.Draw(a)
        d.rectangle((L // 2 - 180, yf, L // 2 + 180, yf + 4), fill=c4)
        texto(a, fecho, yf + 70, 470, c4, alt=62)
    return a


def prato_topo(foto, prato, complemento, centro=(0.5, 0.5), selo="Hoje tem"):
    """Fundo mel com o nome em cima e a foto embaixo (arte da salada). APROVADO."""
    h = ALTURA["story"]
    a = Image.new("RGB", (L, h))
    a.paste(azulejo(L, 810, "mel"), (0, 0))
    a.paste(_foto(foto, L, h - 810, centro), (0, 810))
    ImageDraw.Draw(a).rectangle((60, 190, 460, 316), fill=VINHO)
    texto(a, selo, 212, 330, CREME, x=95, alt=82)
    y = texto(a, prato, 352, 960, ESCURO, x=60, alt=300)
    texto(a, complemento, y + 44, 960, VINHO, x=60, alt=100)
    a.paste(azulejo(405, 270), (L - 405, h - 270))
    logo(a, h - 228, 315, x=L - 360)
    return a


def prato_cartao(foto, linhas, complemento=None, centro=(0.5, 0.5), selo="Hoje tem"):
    """Foto na tela toda com cartão vinho de canto redondo (arte do medalhão). APROVADO."""
    h = ALTURA["story"]
    a = _foto(foto, L, h, centro)
    w = 864

    def cartao(d, s):
        d.pieslice(((w - 540) * s, 1130 * s, w * s, 1670 * s), 270, 360, fill=255)
        d.rectangle((0, 1130 * s, (w - 270) * s, h * s), fill=255)
        d.rectangle((0, 1400 * s, w * s, h * s), fill=255)

    forma(a, cartao, azulejo(L, h))
    ImageDraw.Draw(a).rectangle((60, 1067, 460, 1193), fill=MEL)
    texto(a, selo, 1089, 330, ESCURO, x=95, alt=82)
    y = 1208
    for s in linhas:
        y = texto(a, s, y + 28, 660, CREME, x=60, alt=150)
    if complemento:
        texto(a, complemento, y + 34, 660, MEL, x=60, alt=80)
    logo(a, 1712, 270, x=60)
    return a
