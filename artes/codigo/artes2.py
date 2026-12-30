import cv2,numpy as np,cairocffi as C,math
from PIL import Image,ImageDraw,ImageFont,ImageOps
import pillow_heif; pillow_heif.register_heif_opener()
W,H=1080,1920; AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
rgb=lambda s:tuple(int(s[i:i+2],16) for i in (0,2,4)); VI,HO,CR,DK=map(rgb,('6E1230','E3A33F','FBF3E4','3A0817'))
PAL=dict(vinho=('6E1230','7F1D3D','5F0E28'),mel=('E3A33F','EBB45C','D8942F'),terra=('B4553A','C2674B','A2492F'))
def foto(p,cx,cy,larg,w,h,sat=1.06,con=.04,q=1.01):
    im=np.asarray(ImageOps.exif_transpose(Image.open(p)).convert('RGB'))[...,::-1]; hh,ww=im.shape[:2]; a=int(larg*ww); b=int(a*h/w)
    if b>hh: b=hh; a=int(b*w/h)
    x=min(max(int(cx*ww-a/2),0),ww-a); y=min(max(int(cy*hh-b/2),0),hh-b); f=cv2.resize(im[y:y+b,x:x+a],(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    L=cv2.cvtColor(f,cv2.COLOR_BGR2LAB); l=np.clip(L[...,0]/100,0,1); L[...,0]=np.clip(l-con*np.sin(2*np.pi*l),0,1)*100; L[...,1:]*=sat
    f=(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*np.array([2-q,1,q],np.float32)).clip(0,1); return Image.fromarray((f*255).astype(np.uint8)[...,::-1])
def azul(w,h,pal,U=135):
    a=np.zeros((h,w,4),np.uint8); g=C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,w,h,w*4)); B,Hh,Ll=[tuple(v/255 for v in rgb(c)) for c in PAL[pal]]
    for r in range(h//U+1):
        for k in range(w//U+1):
            bg,fg=[(B,Hh),(Ll,B),(Hh,B),(B,Ll)][(k+r*3)%4]; kd='qqhqo=q'[(k*3+r*5)%7]; g.save(); g.rectangle(k*U,r*U,U,U); g.clip(); g.set_source_rgb(*bg); g.paint(); g.translate(k*U+U/2,r*U+U/2); g.rotate(((k+2*r)%4)*math.pi/2); u=U/2+.4; g.set_source_rgb(*fg)
            if kd=='q': g.move_to(-u,-u); g.arc(-u,-u,2*u,0,math.pi/2); g.close_path(); g.fill()
            elif kd=='h': g.arc(-u,0,u,-math.pi/2,math.pi/2); g.fill()
            elif kd=='o': g.arc(0,0,U*.34,0,7); g.fill()
            else:
                for z,c in ((1,fg),(.72,bg),(.44,fg)): g.set_source_rgb(*c); g.move_to(-u,-u); g.arc(-u,-u,2*u*z,0,math.pi/2); g.close_path(); g.fill()
            g.restore()
    return Image.fromarray(a[...,2::-1].copy())
def t(im,s,w,x,y,cor,centro=False):
    p=20
    while ImageFont.truetype(AN,p+2).getlength(s)<w: p+=2
    F=ImageFont.truetype(AN,p); b=F.getbbox(s,anchor='ls'); xx=x-(b[2]-b[0])/2 if centro else x; ImageDraw.Draw(im).text((xx-b[0],y-b[1]),s,font=F,fill=cor,anchor='ls'); return y+b[3]-b[1]
def tag(im,x,y,bg,fg,w=330,centro=False):
    x=x-(w+70)//2 if centro else x; ImageDraw.Draw(im).rectangle((x,y,x+w+70,y+126),fill=bg); t(im,'HOJE TEM',w,x+35,y+22,fg)
def mask(w,h,f): m=Image.new('L',(w*3,h*3)); f(ImageDraw.Draw(m)); return m.resize((w,h),Image.LANCZOS)
LG=Image.open('logo_branca.png').convert('RGBA')
def logo(im,x,y,w,cor=None):
    l=LG.resize((w,round(w*LG.height/LG.width)),Image.LANCZOS)
    if cor: l=Image.merge('RGBA',[Image.new('L',l.size,v) for v in cor]+[l.getchannel('A')])
    im.paste(l,(x,y),l)
# 1. salada: texto em cima, fundo mel
a=Image.new('RGB',(W,H)); a.paste(azul(W,810,'mel'),(0,0)); a.paste(Image.open('p46.png'),(0,810))
tag(a,60,190,VI,CR); y=t(a,'SALADA',960,60,352,DK) ; print(y); t(a,'DE REPOLHO CROCANTE',960,60,y+34,VI)
a.paste(azul(405,270,'vinho'),(W-405,H-270)); logo(a,W-360,H-228,315); a.save('arte-1-salada.jpg',quality=94)
# 2. medalhao: foto na tela toda, cartao vinho
a=Image.open('p80.png'); cw,ch=864,790; c=azul(cw,ch,'vinho'); m=mask(cw,ch,lambda d:(d.rectangle((0,0,cw*3-810,ch*3),fill=255),d.rectangle((0,810,cw*3,ch*3),fill=255),d.pieslice((cw*3-1620,0,cw*3,1620),270,360,fill=255)))
a.paste(c,(0,1130),m); tag(a,60,1067,HO,DK); y=t(a,'MEDALHÃO',600,60,1236,CR); y=t(a,'DE FRANGO',600,60,y+28,CR); y=t(a,'COM BACON E QUEIJO',600,60,y+30,HO); print(y); logo(a,60,1712,270); a.save('arte-2-medalhao.jpg',quality=94)
o=Image.new('RGB',(1640,1440),(90,90,90)); [o.paste(Image.open(f).resize((810,1440),Image.LANCZOS),(i*830,0)) for i,f in enumerate(('arte-1-salada.jpg','arte-2-medalhao.jpg'))]; o.save('duas.jpg',quality=93)
