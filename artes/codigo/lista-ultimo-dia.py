"""Lista do último dia do ano (31/12/2026): a `lista` em vinho, com a frase escolhida pelo Paulo."""
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "marca"))
from estilo import *

ITENS = ["Gelar o espumante", "Separar a roupa branca", "Fazer almoço", "Preparar a ceia", "Pular sete ondas", "Achar o mar em Minas"]
RISCADO = "Fazer almoço"


def larg(s, alt):
    p = 16
    while -ImageFont.truetype(LETRA, p + 1).getbbox("H", anchor="ls")[1] <= alt:
        p += 1
    b = ImageFont.truetype(LETRA, p).getbbox(s.upper(), anchor="ls")
    return b[2] - b[0]


a = azulejo_suave(1080, 1920, "vinho", 0.6)
cap = 84
while max(larg(s, cap) for s in ITENS) > 836:
    cap -= 1
print("altura da letra", cap)
texto(a, "Último dia do ano:", 165, 960, MEL, x=62, alt=58)
y, passo = 274, 127
for i, s in enumerate(ITENS):
    ok = s == RISCADO
    if ok:
        ImageDraw.Draw(a).rectangle((0, y - 34, 1080, y + cap + 34), fill=MEL)
    t = y + cap / 2  # meio da linha
    forma(a, lambda d, k: d.rounded_rectangle((62 * k, (t - 39) * k, 140 * k, (t + 39) * k), 11 * k, outline=255, width=8 * k), VINHO if ok else MEL)
    texto(a, s, y, 860, ESCURO if ok else CREME, x=184, alt=cap)
    if ok:
        w = larg(s, cap)
        forma(a, lambda d, k: d.line([(77 * k, t * k), (98 * k, (t + 21) * k), (146 * k, (t - 49) * k)], fill=255, width=16 * k, joint="curve"), ESCURO)
        forma(a, lambda d, k: d.polygon([(162 * k, (t + 10) * k), ((184 + w + 26) * k, (t - 16) * k), ((184 + w + 30) * k, (t - 1) * k), (164 * k, (t + 27) * k)], fill=255), CREME)
    y += passo + (14 if ok or ITENS[min(i + 1, len(ITENS) - 1)] == RISCADO else 0)

z = texto(a, "Risque o almoço", y + 24, 960, MEL, x=60, alt=112)
z = texto(a, "da lista!", z + 42, 960, MEL, x=60, alt=112)
z = texto(a, "Deixa que o Prosa Mineira prepara.", z + 40, 960, CREME, x=60, alt=62)
print("fim da frase", z)
z = texto(a, "Hoje, das 11h às 14h", 1552, 590, MEL, x=60, alt=50)
texto(a, "Venha almoçar com a gente", z + 24, 590, CREME, x=60, alt=42)
logo(a, 1534, 310, CREME, x=710)
salvar(a, sys.argv[1])
