import sys,glob; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *; from PIL import Image,ImageDraw,ImageOps,ImageEnhance
import pillow_heif; pillow_heif.register_heif_opener()
def wd(s,cap):
    p=16
    while -ImageFont.truetype(LETRA,p+1).getbbox('H',anchor='ls')[1]<=cap: p+=1
    b=ImageFont.truetype(LETRA,p).getbbox(s.upper(),anchor='ls'); return b[2]-b[0]
def faz(n,crop,out):
    a=azulejo(1080,1920,'vinho'); d=ImageDraw.Draw(a); y=150; c=54
    for s in ('Segunda','Terça','Quarta','Quinta'):
        texto(a,s,y,500,MEL,x=60,alt=c); w=wd('trabalho',c); texto(a,'trabalho',y,500,CREME,x=1020-w,alt=c); x0=60+wd(s,c)+28; d.rectangle((x0,y+c//2-2,1020-w-28,y+c//2+2),fill=rgb('A8506A')); y+=c+42
    y=texto(a,'Sexta',y+20,960,CREME,x=60); 
    im=ImageOps.exif_transpose(Image.open(glob.glob(f'a/{n}.*')[0])).convert('RGB'); W_,H_=im.size; im=im.crop((int(crop[0]*W_),int(crop[1]*H_),int(crop[2]*W_),int(crop[3]*H_)))
    h=580; im=ImageOps.fit(im,(1080,h),Image.LANCZOS); im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.0)).enhance(1.0); y0=y+42; a.paste(im,(0,y0)); y=y0+h
    texto(a,'Hoje você merece.',y+52,600,MEL,x=60); texto(a,'Almoço das 11h às 14h30',y+158,460,CREME,x=60); logo(a,y+48,290,x=730); print(out,y0,y,y+210); salvar(a,out); return a
v=[faz(902,(.143,.077,.985,.704),'sexta-story.jpg')]
o=Image.new('RGB',(2190,960),(90,90,90))
for i,q in enumerate(v): o.paste(q.resize((540,960),Image.LANCZOS),(i*550,0))
o.save('z.jpg',quality=93)
