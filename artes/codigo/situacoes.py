import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
import cv2
from PIL import ImageOps,ImageFilter,ImageEnhance
W,H=1080,1920
ab=lambda n:Image.open(f'canva/s-{n}-m.png').convert('RGB')
fio=lambda a,y:ImageDraw.Draw(a).rectangle((0,y-6,W,y+6),fill=CREME)
quente=lambda f:Image.merge('RGB',[c.point(lambda v,k=k:min(255,int(v*k))) for c,k in zip(f.split(),(1.04,1.0,.95))])
# 1 pia
a=azulejo(W,H,'vinho'); b=texto(a,'A louça de hoje',150,960,CREME,x=60); b=texto(a,'é nossa.',b+74,960,MEL,x=60,alt=195); y=b+62
f=quente(ImageOps.fit(ab('pia'),(W,1590-y),Image.LANCZOS,centering=(.5,.35))); a.paste(f,(0,y)); fio(a,y); fio(a,1590)
z=texto(a,'Almoço por quilo,',1645,560,CREME,x=60,alt=50); texto(a,'a partir das 11h',z+26,560,MEL,x=60,alt=50); logo(a,1625,310,CREME,x=710); salvar(a,'pia-story.jpg')
# 2 geladeira
a=ImageOps.fit(ab('geladeira'),(W,H),Image.LANCZOS); Y=1500
texto(a,'Aqui não',475,700,VINHO,x=125,alt=140); texto(a,'tem nada.',772,620,VINHO,x=125,alt=125)
a.paste(azulejo(W,H-Y,'vinho'),(0,Y)); fio(a,Y)
z=texto(a,'No Prosa tem.',Y+60,590,MEL,x=60); texto(a,'Almoço por quilo, a partir das 11h',z+34,590,CREME,x=60); logo(a,Y+42,310,CREME,x=710); salvar(a,'geladeira-story.jpg')
# 3 cachorro
g=cv2.imread('canva/s-cao-m.png'); g=cv2.resize(g,(1500,1500),interpolation=cv2.INTER_AREA).astype(np.float32)
B,G,R=g[...,0],g[...,1],g[...,2]; k=B-np.maximum(R,G*.92)         # quanto e azul
A=1-np.clip((k-12)/60,0,1); m=(A>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m)
M=cv2.dilate((l==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((13,13))); A=A*M
fl=1-(l==1+np.argmax(st[1:,4])).astype(np.uint8); n2,l2,s2,_=cv2.connectedComponentsWithStats(fl)
for i in range(1,n2):
    if s2[i,4]<6000: A[l2==i]=1
g[...,0]=np.minimum(B,np.maximum(R,G)*.98)                              # tira o azul do pelo
ys,xs=np.where(A>.3); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); print('cao',x0,x1,y0,y1)
cao=Image.fromarray(np.dstack([g[...,::-1].clip(0,255),A*255]).astype(np.uint8)[y0:y1+1,x0:x1+1]); esc=1010/cao.width; cao=cao.resize((1010,round(cao.height*esc)),Image.LANCZOS)
a=azulejo(W,H,'mel'); Y=1500; b=texto(a,'Sua cara',150,960,VINHO,x=60,alt=150); texto(a,'às 10h59.',b+56,960,VINHO,x=60,alt=190)
a.paste(azulejo(W,H-Y,'vinho'),(0,Y)); fio(a,Y)
peito=round((1316-y0)*esc)            # altura em que o peito e cortado
py=Y-6-peito; px=(W-1010)//2
s=Image.new('L',a.size); s.paste(cao.getchannel('A'),(px,py+14)); s=s.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.4)); a.paste(Image.new('RGB',a.size,ESCURO),(0,0),s)
a.paste(cao.convert('RGB'),(px,py),cao.getchannel('A'))
z=texto(a,'Calma.',1610,590,CREME,x=60,alt=62); texto(a,'A gente abre às 11h.',z+30,590,MEL,x=60); logo(a,1605,300,CREME,x=720); salvar(a,'cachorro-story.jpg')
# 4 gato
a=azulejo_solto(W,H,'mel',[(40,120,1060,470),(0,520,1080,1600),(40,1620,1060,1790)],semente=6,quantos=24,destaque=VINHO)
b=texto(a,'Deixa ele',150,960,VINHO,x=60,alt=130); b=texto(a,'descansar.',b+46,960,VINHO,x=60,alt=175)
y=b+56; f=ImageOps.fit(ab('gato'),(W,1595-y),Image.LANCZOS,centering=(.62,0)); a.paste(quente(f),(0,y)); fio(a,y); fio(a,1595)
z=texto(a,'Hoje o almoço',1650,560,ESCURO,x=60,alt=54); texto(a,'é com a gente.',z+28,560,VINHO,x=60,alt=54); logo(a,1630,310,VINHO,x=710); salvar(a,'gato-story.jpg')
# 5 marmita
a=azulejo_solto(W,H,'vinho',[(40,1000,1060,1790)],semente=8,quantos=24); f=ab('marmita'); w,h=f.size
f=ImageOps.fit(f.crop((int(.07*w),int(.02*h),int(.93*w),int(.86*h))),(W,960),Image.LANCZOS); a.paste(f,(0,0)); fio(a,960)
b=texto(a,'De novo?',1040,960,CREME,x=60); b=texto(a,'Hoje dá pra mudar.',b+62,960,MEL,x=60)
z=texto(a,'Almoço por quilo,',b+80,560,CREME,x=60,alt=46); texto(a,'a partir das 11h',z+24,560,MEL,x=60,alt=46); logo(a,b+58,300,CREME,x=720); print('fim',z); salvar(a,'micro-ondas-story.jpg')
s=Image.new('RGB',(5*540+80,960),(40,40,40))
for i,n in enumerate(('pia','geladeira','cachorro','gato','micro-ondas')): s.paste(Image.open(n+'-story.jpg').resize((540,960),Image.LANCZOS),(i*560,0))
s.save('/tmp/s.png')
