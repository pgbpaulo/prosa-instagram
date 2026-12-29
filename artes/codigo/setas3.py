import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
SEM=9; Y0,PY=290,250
VERDE=rgb('7AC92E')  # excecao pedida pelo Paulo: frescor, so nas setas de salada
a=azulejo_solto(1080,1920,'verde',[(40,110,1060,280),(0,290,1080,1590),(40,1610,1060,1770)],semente=SEM,quantos=26,tam=(100,230),destaque=LIMAO,fresco=True)
f=Image.open('canva/buffet-foco-1080.png').convert('RGB'); F=np.asarray(f).astype(np.float32)
yy,xx=np.mgrid[0:F.shape[0],0:1080]
# escurece so o que esta fora das travessas, para os nomes lerem bem
esq=430-(yy-190)*.505; dr=808+(yy-190)*.215
fora=np.clip(np.maximum(esq-xx,xx-dr)/40,0,1)*np.clip((yy-30)/200,0,1)
F=F*(1-.45*fora[...,None]); f=Image.fromarray(F.clip(0,255).astype(np.uint8))
a.paste(f.crop((0,Y0-PY,1080,1339)),(0,Y0))
d=ImageDraw.Draw(a); d.rectangle((0,Y0-6,1080,Y0+6),fill=CREME); d.rectangle((0,PY+1333,1080,PY+1345),fill=CREME)
texto(a,'O que vai no seu prato?',150,960,CREME,x=60)
def cobra(p0,c,p1,ondas=2.5,amp=11):
    """Seta de cobrinha: curva suave com ondas, reta perto da ponta."""
    P=[]; n=160
    for i in range(n+1):
        t=i/n; x=(1-t)**2*p0[0]+2*t*(1-t)*c[0]+t*t*p1[0]; y=(1-t)**2*p0[1]+2*t*(1-t)*c[1]+t*t*p1[1]
        dx=2*(1-t)*(c[0]-p0[0])+2*t*(p1[0]-c[0]); dy=2*(1-t)*(c[1]-p0[1])+2*t*(p1[1]-c[1]); k=math.hypot(dx,dy) or 1
        e=amp*math.sin(2*math.pi*ondas*t)*min(1,(1-t)/.22)
        P.append((x-dy/k*e,y+dx/k*e))
    ang=math.atan2(p1[1]-P[-14][1],p1[0]-P[-14][0]); h=27
    pont=[(p1[0]-h*math.cos(ang+s),p1[1]-h*math.sin(ang+s)) for s in (.62,-.62)]
    def des(larg):
        def f(d,s):
            for q in (P,[pont[0],p1,pont[1]]):
                fino=[(u[0]+(v[0]-u[0])*k/12,u[1]+(v[1]-u[1])*k/12) for u,v in zip(q,q[1:]) for k in range(13)]
                for x,y in fino: d.ellipse([(x-larg/2)*s,(y-larg/2)*s,(x+larg/2)*s,(y+larg/2)*s],fill=255)
        return f
    forma(a,des(9),VERDE)
MAO=ImageFont.truetype('fontes-teste/caveat-brush.ttf',45)
def nome(ls,x,y):
    for l in ls: ImageDraw.Draw(a).text((x,y+33),l.upper(),font=MAO,fill=(255,255,255),anchor='ls'); y+=45
E_=[ # nome, x, y, saida (no prato), curva, ponta (no nome)
 (['Repolho','crocante'],20,262,(450,320),(330,340),(228,296)),
 (['Batata','palha'],24,440,(390,475),(270,490),(180,470)),
 (['Brócolis'],16,585,(340,570),(250,625),(192,602)),
 (['Ovo','cozido'],14,690,(240,830),(130,860),(78,792)),
 (['Tomatinho'],22,1286,(300,1130),(350,1260),(250,1304)),
 (['Alface'],900,120,(740,225),(810,130),(886,136)),
 (['Beterraba'],874,268,(740,288),(800,335),(860,290)),
 (['Ovo de','codorna'],904,425,(780,590),(890,560),(955,528)),
 (['Caesar'],932,640,(800,790),(930,790),(1000,688)),
 (['Manga'],952,762,(830,1060),(1010,1040),(1014,812)),
 (['Abacaxi'],458,1294,(780,1200),(770,1310),(625,1310)),
]
for n,x,y,p,c,q in E_:
    m=lambda t:(t[0],t[1]+PY)
    cobra(m(p),m(c),m(q)); nome(n,x,y+PY)
z=texto(a,'Salada por quilo,',1640,560,CREME,x=60,alt=52)
texto(a,'a partir das 11h',z+26,560,LIMAO,x=60,alt=52); logo(a,1618,320,CREME,x=700)
salvar(a,'setas-fresco-story.jpg')
