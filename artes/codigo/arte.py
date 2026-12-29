import sys,glob; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
from PIL import ImageOps
W,H=1080,1920
def ab(n):
    i=ImageOps.exif_transpose(Image.open(glob.glob(f'banco/*{n}*')[0])).convert('RGB'); print(n,i.size); return i
def corte(i,cx,cy,larg,w,h):
    lw=larg*i.width; lh=lw*h/w; x=min(max(cx*i.width-lw/2,0),i.width-lw); y=min(max(cy*i.height-lh/2,0),i.height-lh)
    return i.crop((int(x),int(y),int(x+lw),int(y+lh))).resize((w,h),Image.LANCZOS)
fio=lambda a,y:ImageDraw.Draw(a).rectangle((0,y-6,W,y+6),fill=CREME)
def pe(a,Y,l1,l2,c1=CREME,c2=MEL,cl=CREME):
    z=texto(a,l1,Y+55,590,c1,x=60,alt=50); texto(a,l2,z+28,590,c2,x=60,alt=50); logo(a,Y+36,300,cl,x=720)
# pensador
a=azulejo(W,H,'vinho'); f=corte(ab('valentin'),.5,.5,1.0,W,1590); T=250; ceu=ImageOps.flip(f.crop((0,0,W,T))); a.paste(ceu,(0,0)); a.paste(f,(0,T)); a.paste(azulejo(W,H-1590,'vinho'),(0,1590)); fio(a,1590)
b=texto(a,'Pensando no almoço',140,960,VINHO,x=60); texto(a,'desde 1904.',b+42,960,VINHO,x=60,alt=150); pe(a,1590,'Pra que escolher?','Aqui é por quilo.'); salvar(a,'pensador-story.jpg')
# grito: gravura nas cores do Prosa
f=corte(ab('art-institute'),.5,.62,.94,W,950); g=np.asarray(ImageOps.autocontrast(f.convert('L'),cutoff=3)).astype(np.float32)/255; g=np.clip((g-.12)/.76,0,1)[...,None]
f=Image.fromarray((np.float32(ESCURO)*(1-g)+np.float32(MEL)*g).astype(np.uint8))
a=azulejo(W,H,'vinho'); b=texto(a,'14h29.',140,960,CREME,x=60); y=b+58; a.paste(f,(0,y)); fio(a,y); fio(a,y+950)
b=texto(a,'E eu ainda não almocei.',y+950+58,960,MEL,x=60); texto(a,'Segunda a sexta, até às 14h30',b+48,590,CREME,x=60); logo(a,b+30,280,CREME,x=740); print('fim',b); salvar(a,'grito-story.jpg')
# mona lisa
a=azulejo_solto(W,H,'mel',[(40,120,1060,410),(0,430,1080,1220),(40,1290,1060,1790)],semente=30,quantos=26,destaque=VINHO)
b=texto(a,'Esse sorriso',150,960,VINHO,x=60); y=b+60; hh=740; a.paste(corte(ab('free-birds'),.578,.33,.54,W,810).crop((0,0,W,hh)),(0,y)); fio(a,y); fio(a,y+hh)
b=texto(a,'já almoçou.',y+hh+70,960,VINHO,x=60); z=texto(a,'Almoço por quilo,',b+72,560,ESCURO,x=60,alt=48); texto(a,'a partir das 11h',z+26,560,VINHO,x=60,alt=48); logo(a,b+52,300,VINHO,x=720); print(z); salvar(a,'monalisa-story.jpg')
s=Image.new('RGB',(3*560,960),(40,40,40))
for i,n in enumerate(('pensador','grito','monalisa')): s.paste(Image.open(n+'-story.jpg').resize((540,960),Image.LANCZOS),(i*560,0))
s.save('/tmp/s.png')
