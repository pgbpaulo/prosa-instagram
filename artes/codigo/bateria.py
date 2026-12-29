import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *; from PIL import Image,ImageDraw,ImageOps
Image.MAX_IMAGE_PIXELS=None
a=azulejo(1080,1920,'vinho')
y=texto(a,'Trabalhou a manhã toda?',185,960,MEL,x=60); y=texto(a,'Recarrega aqui.',y+44,960,CREME,x=60); print(y)
x0,x1,y0,y1=230,850,585,1545
forma(a,lambda d,s:(d.rounded_rectangle((430*s,(y0-46)*s,650*s,(y0+30)*s),20*s,fill=255),d.rounded_rectangle((x0*s,y0*s,x1*s,y1*s),74*s,fill=255)),CREME)
forma(a,lambda d,s:d.rounded_rectangle(((x0+22)*s,(y0+22)*s,(x1-22)*s,(y1-22)*s),54*s,fill=255),VINHO)
F=[('canva/ia-saladas.jpg',(.02,.70,.98,.90)),('canva/ia-file.jpg',(.10,.42,.84,.74)),('canva/ia-quentes.jpg',(.17,.13,.72,.47)),('canva/ia-feijoada.png',(.10,.22,.96,.60))]
bx0,bx1=x0+44,x1-44; g=18; h=((y1-44)-(y0+44)-3*g)//4
for i,(f,c) in enumerate(F):
    im=Image.open(f).convert('RGB'); w_,h_=im.size; im=im.crop((int(c[0]*w_),int(c[1]*h_),int(c[2]*w_),int(c[3]*h_))); p=ImageOps.fit(im,(bx1-bx0,h),Image.LANCZOS); lay=Image.new('RGB',a.size); yy=y0+44+i*(h+g); lay.paste(p,(bx0,yy))
    r=[14]*4
    forma(a,lambda d,s,yy=yy,i=i:(d.rounded_rectangle((bx0*s,yy*s,bx1*s,(yy+h)*s),14*s,fill=255) if i in(1,2) else (d.rounded_rectangle((bx0*s,yy*s,bx1*s,(yy+h)*s),36*s,fill=255),d.rounded_rectangle((bx0*s,(yy+(h//2 if i==0 else 0))*s,bx1*s,(yy+(h if i==0 else h//2))*s),14*s,fill=255))),lay)
texto(a,'Almoço a partir das 11h',1640,540,MEL,x=60); logo(a,1600,300,x=720)
salvar(a,'bateria-story.jpg')
