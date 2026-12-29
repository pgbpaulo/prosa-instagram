import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
import cv2,glob
from PIL import ImageFilter,ImageOps,ImageEnhance
import pillow_heif; pillow_heif.register_heif_opener()
def recorta(g,larg,tol=9):
    h,w=g.shape[:2]; mk=np.zeros((h+2,w+2),np.uint8); b=cv2.GaussianBlur(g,(3,3),0)
    b=cv2.copyMakeBorder(b,1,1,1,1,cv2.BORDER_CONSTANT,value=(255,255,255)); mk=np.zeros((h+4,w+4),np.uint8)
    cv2.floodFill(b,mk,(0,0),0,(tol,)*3,(tol,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE)
    A=255-mk[2:-2,2:-2]; n,l,st,_=cv2.connectedComponentsWithStats(A); 
    A=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8); A=cv2.erode(A,np.ones((3,3)),iterations=2); A=cv2.GaussianBlur(A,(0,0),1.2)
    ys,xs=np.where(A>20); s=slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)
    im=Image.fromarray(np.dstack([g[...,::-1],A])[s].copy()); return im.resize((larg,round(larg*im.height/im.width)),Image.LANCZOS)
g=cv2.imread('canva/ingredientes.jpg'); g=cv2.resize(g,(2000,3000),interpolation=cv2.INTER_AREA)
rep=recorta(g[60:1090,400:1580],390); mac=recorta(g[1120:1980,380:1660],440)
p=cv2.imread('canva/palha.jpg'); p=cv2.resize(p,(1800,round(1800*p.shape[0]/p.shape[1])),interpolation=cv2.INTER_AREA); 
lab=cv2.cvtColor(p.astype(np.float32)/255,cv2.COLOR_BGR2LAB); q=cv2.GaussianBlur(lab[...,2],(0,0),1); A=((q>21)*255).astype(np.uint8)   # amarelo da batata separa da sombra cinza
A=cv2.morphologyEx(A,cv2.MORPH_CLOSE,np.ones((3,3))); n,l,st,_=cv2.connectedComponentsWithStats(A); A=np.where(np.isin(l,[i for i in range(1,n) if st[i,4]>900]),255,0).astype(np.uint8)
A=cv2.GaussianBlur(cv2.erode(A,np.ones((3,3))),(0,0),1); ys,xs=np.where(A>20); c=slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)
pal=Image.fromarray(np.dstack([p[...,::-1],A])[c].copy()); pal=pal.resize((455,round(455*pal.height/pal.width)),Image.LANCZOS)
print(rep.size,mac.size,pal.size)
W,H=1080,1920; Y=[0,440,745,1050,1590]
a=Image.new('RGB',(W,H)); 
def faixa(k,img): a.paste(img,(0,Y[k]))
faixa(0,azulejo(W,Y[1],'mel')); faixa(1,azulejo(W,Y[2]-Y[1],'vinho')); faixa(2,azulejo_fresco(W,Y[3]-Y[2],destaque=False))
f=Image.open('canva/salada-reta.jpg').convert('RGB'); print(f.size); f=ImageOps.fit(f,(W,Y[4]-Y[3]),Image.LANCZOS); faixa(3,f)
faixa(4,azulejo(W,H-Y[4],'vinho'))
def poe(im,cx,cy):
    m=Image.new('L',a.size); m.paste(im.getchannel('A'),(cx-im.width//2,cy-im.height//2+16)); m=m.filter(ImageFilter.GaussianBlur(12)).point(lambda v:int(v*.45))
    a.paste(Image.new('RGB',a.size,ESCURO),(0,0),m); a.paste(im.convert('RGB'),(cx-im.width//2,cy-im.height//2),im.getchannel('A'))
d=ImageDraw.Draw(a)
for y in Y[1:]: d.rectangle((0,y-6,W,y+6),fill=CREME)
poe(rep,285,250); poe(mac,790,593); poe(pal,285,897)
texto(a,'Repolho',205,480,VINHO,x=560,alt=110)
texto(a,'Maçã',540,400,CREME,x=60,alt=125)
b=texto(a,'Batata',800,440,CREME,x=600,alt=92); texto(a,'palha',b+26,440,CREME,x=600,alt=92)
def sinal(y,t):
    x=540; r=52
    forma(a,lambda d,s:d.ellipse(((x-r)*s,(y-r)*s,(x+r)*s,(y+r)*s),fill=255),CREME)
    u,e=26,7
    L_=[(x-u,y-e,x+u,y+e),(x-e,y-u,x+e,y+u)] if t=='+' else [(x-u,y-19,x+u,y-6),(x-u,y+6,x+u,y+19)]
    forma(a,lambda d,s:[d.rounded_rectangle([v*s for v in q],3*s,fill=255) for q in L_],VINHO)
sinal(Y[1],'+'); sinal(Y[2],'+'); sinal(Y[3],'=')
b=texto(a,'Salada crocante.',Y[4]+52,600,MEL,x=60); texto(a,'No buffet, a partir das 11h',b+26,600,CREME,x=60,alt=42)
logo(a,Y[4]+36,300,CREME,x=720)
salvar(a,'soma-story.jpg')
