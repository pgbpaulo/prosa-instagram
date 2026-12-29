import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
W,H=1080,1920
a=azulejo_solto(W,H,'vinho',[(40,130,1060,470),(40,520,1060,1610),(40,1650,1060,1790)],semente=12,quantos=22)
def F(f,cor): forma(a,f,cor)
def rr(x0,y0,x1,y1,r,cor): F(lambda d,s:d.rounded_rectangle((x0*s,y0*s,x1*s,y1*s),r*s,fill=255),cor)
def el(x,y,rx,ry,cor): F(lambda d,s:d.ellipse(((x-rx)*s,(y-ry)*s,(x+rx)*s,(y+ry)*s),fill=255),cor)
def pg(P,cor): F(lambda d,s:d.polygon([(x*s,y*s) for x,y in P],fill=255),cor)
def ln(P,w,cor):
    def f(d,s):
        d.line([(x*s,y*s) for x,y in P],fill=255,width=round(w*s),joint='curve')
        for x,y in (P[0],P[-1]): d.ellipse(((x-w/2)*s,(y-w/2)*s,(x+w/2)*s,(y+w/2)*s),fill=255)
    F(f,cor)
b=texto(a,'Hoje tá calor',150,960,CREME,x=60,alt=118)
texto(a,'de salada.',b+44,960,MEL,x=60,alt=165)
ys={30:640,25:905,20:1140,15:1375}
VERDE=rgb('5FA83A'); VESC=rgb('3E7F2A'); MARROM=rgb('B8742A')
# faixa do dia, atras do termometro
d=ImageDraw.Draw(a); d.rectangle((0,ys[30]-112,W,ys[30]+112),fill=MEL)
# termometro
X=160
rr(X-56,520,X+56,1500,56,CREME); el(X,1500,100,100,CREME)
rr(X-36,540,X+36,1500,36,ESCURO); el(X,1500,80,80,ESCURO)
VIVO=rgb('D8482B')
rr(X-24,ys[30],X+24,1500,24,VIVO); el(X,1500,68,68,VIVO); el(X-24,1476,15,15,rgb('F08A6E'))
for t,y in ys.items():
    ln([(X+74,y),(X+112,y)],9,ESCURO if t==30 else CREME)
for y in (790,1022,1257): ln([(X+74,y),(X+94,y)],6,rgb('A8506A'))
# nomes
def linha(t,nome_,y,c1,c2,cap,x2):
    texto(a,f'{t}°',y-cap//2,300,c1,x=300,alt=cap); L2=400 if t==30 else 470; k=cap if t!=30 else 66; texto(a,nome_,y-k//2,L2,c2,x=x2,alt=k)
linha(30,'Salada e fruta',ys[30],VINHO,ESCURO,66,440)
linha(25,'Grelhado',ys[25],MEL,CREME,66,440); linha(20,'Massa',ys[20],MEL,CREME,66,440); linha(15,'Feijoada',ys[15],MEL,CREME,66,440)
# salada: tigela com folhas, tomate e manga
x,y=965,ys[30]+14
for ang,c in ((-62,VESC),(-40,VERDE),(-18,VESC),(4,VERDE),(26,VESC),(46,VERDE),(64,VESC)):
    q=math.radians(ang); ux,uy=math.sin(q),-math.cos(q); L_=98
    P=[]
    for i in range(41):
        k=i/40; w=19*math.sin(math.pi*k); P.append((x+ux*L_*k-uy*w,y+4+uy*L_*k+ux*w))
    for i in range(40,-1,-1):
        k=i/40; w=19*math.sin(math.pi*k); P.append((x+ux*L_*k+uy*w,y+4+uy*L_*k-ux*w))
    pg(P,c)
el(x-34,y-8,22,22,VIVO); el(x+30,y-6,24,24,VIVO); el(x-2,y-10,20,18,rgb('FFD36B'))
F(lambda d,s:d.pieslice(((x-84)*s,(y-76)*s,(x+84)*s,(y+76)*s),0,180,fill=255),CREME); rr(x-90,y-8,x+90,y+8,8,CREME)
# grelhado
x,y=950,ys[25]
def rot(P,g):
    g=math.radians(g); return [(x+u*math.cos(g)-v*math.sin(g),y+u*math.sin(g)+v*math.cos(g)) for u,v in P]
el_=lambda rx,ry:[(rx*math.cos(t/30*math.pi),ry*math.sin(t/30*math.pi)*(1+.12*math.cos(t/30*math.pi))) for t in range(60)]
pg([(u,v+10) for u,v in rot(el_(84,52),-14)],ESCURO); pg(rot(el_(84,52),-14),MARROM)
for k in (-36,0,36): ln(rot([(k+10,-28),(k-10,28)],-14),10,ESCURO)
# massa: tigela com fios
x,y=950,ys[20]+12
for k in range(5):
    P=[(x-66+k*8+t/40*(116-k*8)*1.0,y-6-k*9-20*math.sin(t/40*math.pi)*(1+.12*k)+4*math.sin(t/40*math.pi*5+k)) for t in range(41)]
    ln(P,9,MEL if k%2 else rgb('F3C878'))
el(x+6,y-58,20,15,VIVO); el(x-14,y-50,16,12,VIVO)
F(lambda d,s:d.pieslice(((x-80)*s,(y-62)*s,(x+80)*s,(y+62)*s),0,180,fill=255),CREME); rr(x-86,y-8,x+86,y+7,7,CREME)
panela(a,950,ys[15]-96,170,MEL)
z=texto(a,'Almoço por quilo,',1665,560,CREME,x=60,alt=48); texto(a,'a partir das 11h',z+24,560,MEL,x=60,alt=48)
logo(a,1640,310,CREME,x=710)
salvar(a,'termometro-story.jpg')
