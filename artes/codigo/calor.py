import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
W,H=1080,1920
a=azulejo(W,H,'mel')
def blob(cx,cy,R,am,fase=0,n=240):
    P=[]
    for i in range(n):
        t=2*math.pi*i/n
        r=R*(1+am*(.55*math.sin(3*t+fase)+.35*math.sin(5*t+1.3+fase)+.25*math.sin(2*t+.6)))
        P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return P
def pol(P,cor,dx=0,dy=0): forma(a,lambda d,s:d.polygon([((x+dx)*s,(y+dy)*s) for x,y in P],fill=255),cor)
def eli(x,y,rx,ry,cor): forma(a,lambda d,s:d.ellipse([(x-rx)*s,(y-ry)*s,(x+rx)*s,(y+ry)*s],fill=255),cor)
cx,cy=690,520
clara=blob(cx,cy,405,.13,.5)
pol(clara,rgb('B9741F'),16,24)          # sombra chapada
pol(clara,CREME)
eli(cx+12,cy+6,196,190,rgb('D98A1E')); eli(cx,cy-6,190,184,rgb('F0A92B'))
eli(cx-70,cy-78,46,30,rgb('FAD27A'))
b=texto(a,'O sol hoje tá',1060,960,VINHO,x=60,alt=120)
b=texto(a,'de fritar ovo.',b+48,960,VINHO,x=60)
d=ImageDraw.Draw(a); y=b+70
a.paste(azulejo(W,H-y,'vinho'),(0,y)); d.rectangle((0,y-6,W,y+6),fill=CREME)
z=texto(a,'Deixa o fogão',y+66,560,CREME,x=60); z=texto(a,'com a gente.',z+36,560,MEL,x=60)
logo(a,y+80,320,CREME,x=700); print(y,z)
salvar(a,'calor-story.jpg')
