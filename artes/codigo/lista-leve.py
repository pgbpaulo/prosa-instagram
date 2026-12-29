import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *; from PIL import Image,ImageDraw
a=azulejo_solto(1080,1920,'mel',[(40,230,900,1290),(900,740,1060,1290),(40,1360,1060,1720)],semente=3,quantos=22,destaque=VINHO)
L_=['Levar as crianças','Passar no banco','Entregar o pedido','Fazer almoço','Ir ao mercado','Buscar as crianças']
cap=92; passo=168; y=250
def larg(s,cap):
    p=16
    while -ImageFont.truetype(LETRA,p+1).getbbox('H',anchor='ls')[1]<=cap: p+=1
    b=ImageFont.truetype(LETRA,p).getbbox(s.upper(),anchor='ls'); return b[2]-b[0]
for i,s in enumerate(L_):
    ok=s=='Fazer almoço'
    if ok: ImageDraw.Draw(a).rectangle((0,y-46,1080,y+cap+46),fill=VINHO)
    cor=CREME if ok else ESCURO
    forma(a,lambda d,s_,y=y:d.rounded_rectangle((62*s_,(y+4)*s_,(62+84)*s_,(y+88)*s_),12*s_,outline=255,width=9*s_),MEL if ok else ESCURO)
    texto(a,s,y,880,cor,x=190,alt=cap)
    if ok:
        w=larg(s,cap)
        forma(a,lambda d,s_,y=y:d.line([(78*s_,(y+46)*s_),(100*s_,(y+68)*s_),(150*s_,(y-6)*s_)],fill=255,width=17*s_,joint='curve'),CREME)
        forma(a,lambda d,s_,y=y,w=w:d.polygon([(168*s_,(y+58)*s_),((190+w+26)*s_,(y+30)*s_),((190+w+30)*s_,(y+46)*s_),(170*s_,(y+76)*s_)],fill=255),MEL)
    y+=passo+(24 if ok or (i+1<len(L_) and L_[i+1]=='Fazer almoço') else 0)
print(y)
z=texto(a,'Esse já tá pronto.',y+84,960,VINHO,x=60); print(z)
texto(a,'Almoço por quilo, a partir das 11h',z+66,560,ESCURO,x=60); logo(a,z+36,300,VINHO,x=720)
salvar(a,'lista-leve-story.jpg')
