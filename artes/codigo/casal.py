import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *; from PIL import Image,ImageDraw
a=azulejo(1080,1920,'mel')
def larg(s,cap):
    p=16
    while -ImageFont.truetype(LETRA,p+1).getbbox('H',anchor='ls')[1]<=cap: p+=1
    b=ImageFont.truetype(LETRA,p).getbbox(s.upper(),anchor='ls'); return b[2]-b[0]
C=[(0,'Quer almoçar o quê?'),(1,'Qualquer coisa'),(0,'Peixe?'),(1,'Peixe não'),(0,'Frango?'),(1,'Comi ontem'),(0,'Então o quê?'),(1,'Qualquer coisa')]
cap,ph,pv,y=56,42,31,150
for i,(lado,s) in enumerate(C):
    w=larg(s,cap)+2*ph; h=cap+2*pv+8; x=1080-60-w if lado else 60; cor,tx=(VINHO,CREME) if lado else (CREME,ESCURO)
    if i and C[i-1][0]!=lado: y+=4
    def f(d,z,x=x,y=y,w=w,h=h,lado=lado):
        d.rounded_rectangle((x*z,y*z,(x+w)*z,(y+h)*z),36*z,fill=255)
        q=x+w if lado else x; g=1 if lado else -1
        d.polygon([((q-g*46)*z,(y+h-40)*z),((q+g*24)*z,(y+h+8)*z),((q-g*60)*z,(y+h)*z)],fill=255)
    forma(a,f,cor); texto(a,s,y+pv+6,900,tx,x=x+ph,alt=cap); y+=h+16
print(y)
Y=1405; a.paste(azulejo(1080,1920-Y,'vinho'),(0,Y)); ImageDraw.Draw(a).rectangle((0,Y-6,1080,Y+6),fill=CREME)
z=texto(a,'Aqui cada um',Y+58,960,CREME,x=60,alt=86); z=texto(a,'escolhe o que quer.',z+32,960,MEL,x=60,alt=86); print(z)
z2=texto(a,'Venha almoçar com a gente',z+54,620,CREME,x=60,alt=40); texto(a,'a partir das 11h.',z2+20,620,CREME,x=60,alt=40); logo(a,z+42,270,x=750)
salvar(a,'casal-story.jpg')
