import sys,math; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *; from PIL import Image,ImageDraw
Z=4; T=216; QUE=rgb('B9762A'); CL=rgb('F3C877'); V2=rgb('8E2A4A')
def bez(p0,p1,p2,p3,n=30): return [tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3)) for t in [k/n for k in range(n+1)]]
class Q:
    def __init__(s,f): s.im=Image.new('RGB',(T*Z,T*Z),f); s.d=ImageDraw.Draw(s.im)
    def p(s,P,c): s.d.polygon([(x*Z*T/100,y*Z*T/100) for x,y in P],fill=c)
    def e(s,x,y,rx,ry,c,g=0): s.p([(x+rx*math.cos(t)*math.cos(g)-ry*math.sin(t)*math.sin(g),y+rx*math.cos(t)*math.sin(g)+ry*math.sin(t)*math.cos(g)) for t in [k*math.pi/40 for k in range(80)]],c)
    def r(s,x0,y0,x1,y1,r,c): s.d.rounded_rectangle([v*Z*T/100 for v in (x0,y0,x1,y1)],r*Z*T/100,fill=c)
    def fim(s): return s.im.resize((T,T),Image.LANCZOS)
def folha(q,x,y,g,c,w,cor):
    l=bez((0,0),(w,-c*.3),(w*.75,-c*.8),(0,-c)); P=l+[(-a,b) for a,b in reversed(l)]; co,se=math.cos(g),math.sin(g); q.p([(x+a*co-b*se,y+a*se+b*co) for a,b in P],cor)
def morango(f,c,sem,fo):
    q=Q(f); d=bez((50,30),(62,20),(88,24),(86,44))+bez((86,44),(84,66),(63,88),(50,90)); q.p(d+[(100-x,y) for x,y in reversed(d)],c)
    for x,y in ((36,45),(50,50),(64,45),(29,56),(43,62),(57,62),(71,56),(38,73),(50,76),(62,73)): q.e(x,y,1.7,3,sem)
    for g in (-100,-138,180,138,100): folha(q,50,29,math.radians(g),25,7,fo)
    q.r(47.6,10,52.4,30,2.4,fo); return q.fim()
def flor(f,c,mi):
    q=Q(f)
    for k in range(5): a=math.radians(-90+72*k); q.e(50+20*math.cos(a),50+20*math.sin(a),17,15,c,a)
    q.e(50,50,11,11,mi); return q.fim()
def trifolio(f,c,n):
    q=Q(f)
    q.r(48,55,52,94,2,c)
    for g,l in ((0,50),(-78,42),(78,42)): folha(q,50,60,math.radians(g),l,22,c)
    for g,l in ((0,40),(-78,33),(78,33)):
        a=math.radians(g); x,y=50+l*math.sin(a),60-l*math.cos(a); q.d.line([(50*Z*T/100,60*Z*T/100),(x*Z*T/100,y*Z*T/100)],fill=n,width=int(1.6*Z*T/100))
    return q.fim()
def ovo(f):
    q=Q(f); [q.e(x,y,a,b,CREME) for x,y,a,b in ((48,50,34,26),(64,58,24,22),(34,60,20,17))]; q.e(50,50,14,13,MEL); q.e(46,46,4,2.6,CL,-.5); return q.fim()
def bife(f):
    q=Q(f); q.e(51,55,37,25,ESCURO,-.3); q.e(50,51,36,24,QUE,-.3)
    for k in (-16,0,16): q.p([(50+k-9,51-k*.3+13),(50+k-5,51-k*.3+14),(50+k+9,51-k*.3-13),(50+k+5,51-k*.3-14)],ESCURO)
    return q.fim()
def arroz(f):
    q=Q(f); q.p([(20+60*k/40,54-30*math.sin(math.pi*k/40)) for k in range(41)],CREME)
    for x,y in ((38,44),(48,34),(58,42),(47,48),(66,48),(30,50)): q.e(x,y,3.6,2.4,ESCURO,x)
    q.p([(14,54)]+[(50-36*math.cos(math.pi*k/40),54+30*math.sin(math.pi*k/40)) for k in range(41)]+[(86,54)],MEL); q.r(11,51,89,57,3,MEL); return q.fim()
def batata(f):
    q=Q(f)
    for x,g,c in ((32,-.22,MEL),(42,-.1,CL),(51,.02,MEL),(60,.1,CL),(69,.22,MEL)):
        co,se=math.cos(g),math.sin(g); q.p([(x+a*co-b*se,58+a*se+b*co) for a,b in ((-4,0),(4,0),(4,-44),(-4,-44))],c)
    q.p([(22,48),(78,48),(70,88),(30,88)],CREME); q.p([(22,48),(50,56),(78,48),(76.6,55),(50,63),(23.4,55)],VINHO); return q.fim()
def pan(f,c):
    im=Image.new('RGB',(T,T),f); panela(im,T//2,28,160,c); return im
def arco(f,c1,c2,g):
    q=Q(f)
    for z,c in ((100,c1),(72,f),(44,c2)): q.p([(0,0)]+[(z*math.cos(math.pi/2*k/40),z*math.sin(math.pi/2*k/40)) for k in range(41)],c)
    return q.fim().rotate(90*g)
a=azulejo(1080,1920,'vinho')
topo=[morango(MEL,VINHO,CL,ESCURO),trifolio(ESCURO,MEL,ESCURO),flor(VINHO,CREME,MEL),morango(CREME,VINHO,MEL,ESCURO),arco(MEL,VINHO,ESCURO,0),
 flor(V2,CREME,MEL),morango(CREME,VINHO,MEL,ESCURO),arco(ESCURO,MEL,CREME,2),trifolio(MEL,VINHO,MEL),morango(ESCURO,V2,CL,MEL),
 arco(VINHO,MEL,CREME,1),trifolio(V2,CREME,V2),morango(MEL,VINHO,CL,ESCURO),flor(ESCURO,CREME,MEL),morango(CREME,VINHO,MEL,ESCURO)]
base=[ovo(VINHO),pan(MEL,VINHO),bife(CREME),arroz(ESCURO),batata(V2), arroz(V2),bife(CREME),batata(ESCURO),ovo(MEL),pan(CREME,VINHO)]
for i,q in enumerate(topo): a.paste(q,((i%5)*T,(i//5)*T))
Y=3*T; H=462; a.paste(azulejo(1080,H,'vinho'),(0,Y)); y=texto(a,'Você cuida do morango.',Y+62,960,MEL,x=60); y=texto(a,'A gente cuida',y+38,700,CREME,x=60,alt=106) ; print(y)
a2=y
y=texto(a,'do almoço.',y+26,700,CREME,x=60,alt=106); print(y,Y+H)
Y2=Y+H+30
for i,q in enumerate(base): a.paste(q,((i%5)*T,Y2+(i//5)*T))
d=ImageDraw.Draw(a); [d.rectangle((0,k-6,1080,k+6),fill=CREME) for k in (Y,Y2,Y2+2*T)]
F=Y2+2*T; texto(a,'Almoço a partir das 11h',F+66,520,MEL,x=60); logo(a,F+32,280,x=730); print(F)
salvar(a,'produtor-story.jpg')
