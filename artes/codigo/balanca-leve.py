import sys,math; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *; from PIL import Image,ImageDraw
CLARO=rgb('F3C877'); QUE=rgb('B9762A')
a=azulejo_solto(1080,1920,'vinho',[(40,150,1060,470),(240,600,840,1200),(130,1200,950,1650),(40,1640,1060,1800)],semente=5,quantos=26)
y=texto(a,'“Hoje vou pegar',185,960,MEL,x=60,alt=100); y=texto(a,'só um pouquinho”',y+40,960,CREME,x=60); print(y)
def el(cx,cy,rx,ry,cor,g=0):
    P=[]
    for k in range(120):
        t=k*math.pi/60; X,Y=rx*math.cos(t),ry*math.sin(t); c,s=math.cos(math.radians(g)),math.sin(math.radians(g)); P.append((cx+X*c-Y*s,cy+X*s+Y*c))
    forma(a,lambda d,z:d.polygon([(x*z,q*z) for x,q in P],fill=255),cor)
def barra(cx,cy,w,h,cor,g=0,r=None):
    n=4; q=Image.new('L',(1080*2,1920*2)); lay=Image.new('L',(int(w*n+40),int(h*n+40))); ImageDraw.Draw(lay).rounded_rectangle((20,20,w*n+20,h*n+20),(r if r is not None else min(w,h)/2)*n,fill=255); lay=lay.rotate(g,Image.BICUBIC,expand=True).resize((1,1)) if 0 else lay.rotate(g,Image.BICUBIC,expand=True)
    lay=lay.resize((max(1,lay.width//n),max(1,lay.height//n)),Image.LANCZOS); a.paste(Image.new('RGB',lay.size,cor),(int(cx-lay.width/2),int(cy-lay.height/2)),lay)
B=1240 # borda do prato
# batatas atras
for x,yy,g in ((330,800,24),(378,770,12),(428,752,3),(700,775,-10),(748,800,-20),(655,752,-3),(478,742,-6),(604,742,6)): barra(x,yy+28,36,320,MEL if (x//10)%2 else CLARO,g,7)
# arroz (monte)
forma(a,lambda d,z:d.pieslice((250*z,(B-300)*z,830*z,(B+300)*z),180,360,fill=255),CREME)
# feijao
for i,(x,yy) in enumerate(((330,1175),(372,1130),(395,1190),(430,1090),(446,1150),(470,1205),(505,1120),(350,1210),(410,1050),(520,1185))): el(x,yy,25,17,ESCURO,(i*47)%180)
# bife
el(655,1115,168,92,ESCURO,-14); el(650,1103,160,82,QUE,-14)
for k in (-70,0,70): barra(650+k,1103-k*.25,14,118,ESCURO,-32)
# linguica
barra(420,985,250,74,ESCURO,18); barra(418,977,244,66,QUE,18)
for k in (-70,-10,50): barra(418+k,977-k*.32,8,40,ESCURO,-10)
# ovo
OV=((600,930,150,84),(520,945,80,60),(690,950,86,58))
for cx,cy,rx,ry in OV: el(cx,cy+13,rx+3,ry+2,ESCURO)
for cx,cy,rx,ry in OV: el(cx,cy,rx,ry,CREME)
el(604,918,54,48,MEL); el(588,902,14,9,CLARO,-30)
# coxinha de frango no topo
barra(560,790,26,120,CREME,-32); el(592,742,24,20,CREME); el(612,752,20,20,CREME); el(515,838,86,66,ESCURO,-40); el(513,832,80,60,QUE,-40)
# prato
forma(a,lambda d,z:d.rounded_rectangle((236*z,(B-20)*z,844*z,(B+4)*z),8*z,fill=255),ESCURO)
forma(a,lambda d,z:(d.pieslice((190*z,(B-95)*z,890*z,(B+110)*z),0,180,fill=255),d.rounded_rectangle((150*z,(B-4)*z,930*z,(B+26)*z),15*z,fill=255)),CREME)
# balanca
forma(a,lambda d,z:(d.rounded_rectangle((210*z,(B+112)*z,870*z,(B+146)*z),14*z,fill=255),d.rectangle((500*z,(B+140)*z,580*z,(B+175)*z),fill=255),d.polygon([(250*z,(B+172)*z),(830*z,(B+172)*z),(890*z,(B+395)*z),(190*z,(B+395)*z)],fill=255)),MEL)
forma(a,lambda d,z:d.rounded_rectangle((295*z,(B+202)*z,785*z,(B+362)*z),18*z,fill=255),ESCURO)
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
def dig(ch,x,yy,w,h,e,cor):
    m=h/2; R=dict(a=(x+e,yy,x+w-e,yy+e),d=(x+e,yy+h-e,x+w-e,yy+h),g=(x+e,yy+m-e/2,x+w-e,yy+m+e/2),f=(x,yy+e,x+e,yy+m-e/3),b=(x+w-e,yy+e,x+w,yy+m-e/3),e=(x,yy+m+e/3,x+e,yy+h-e),c=(x+w-e,yy+m+e/3,x+w,yy+h-e))
    forma(a,lambda d,z:[d.rounded_rectangle([v*z for v in R[s]],4*z,fill=255) for s in SEG[ch]],cor)
x=330; yy=B+228
for i,ch in enumerate('1387'):
    dig(ch,x,yy,62,108,14,CREME); x+=62+18
    if i==0: forma(a,lambda d,z,x=x:d.rounded_rectangle(((x-8)*z,(yy+94)*z,(x+8)*z,(yy+112)*z),4*z,fill=255),CREME); x+=20
texto(a,'kg',yy+52,80,MEL,x=x+8,alt=56)
texto(a,'Almoço por quilo, a partir das 11h',1712,560,MEL,x=60); logo(a,1665,280,x=740)
salvar(a,'pouquinho-leve-story.jpg')
