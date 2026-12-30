from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageChops
R=str(Path(__file__).resolve().parents[2])+'/'
def rgb(s): return tuple(int(s[i:i+2],16) for i in (0,2,4))
MEL=rgb('E3A33F')
def azul(w,h,lado=135,s=4):
    base,claro,esc=map(rgb,('6E1230','7F1D3D','5F0E28'))
    im=Image.new('RGB',(w,h))
    for r in range(h//lado+1):
        for k in range(w//lado+1):
            fundo,fig=[(base,claro),(esc,base),(claro,base),(base,esc)][(k+r*3)%4]
            tipo='qqhqo=q'[(k*3+r*5)%7]
            n=lado*s; t=Image.new('RGB',(n,n),fundo); d=ImageDraw.Draw(t)
            if tipo=='h': d.ellipse((-n/2,0,n/2,n),fill=fig)
            elif tipo=='o': q=n*.34; d.ellipse((n/2-q,n/2-q,n/2+q,n/2+q),fill=fig)
            else:
                for z,c in (((1,fig),) if tipo=='q' else ((1,fig),(.72,fundo),(.44,fig))):
                    d.ellipse((-n*z,-n*z,n*z,n*z),fill=c)
            t=t.rotate(-90*((k+2*r)%4)).resize((lado,lado),Image.LANCZOS)
            im.paste(t,(k*lado,r*lado))
    return im
im=Image.open(R+'artes/prontas/fechado-mel-story.jpg').convert('RGB')
az=azul(*im.size)
# confere se o fundo refeito bate com o original numa faixa sem texto
b=(110,920,970,985); e=ImageChops.difference(im.crop(b),az.crop(b)); print('dif max',e.getextrema())
cx=(110,740,970,985); im.paste(az.crop(cx),cx[:2])
s='SÁBADO, 02/01'; y,larg,sp=775,762,4
p=20
def lar(f): return sum(f.getlength(c) for c in s)+sp*(len(s)-1)
F=lambda p:ImageFont.truetype(R+'marca/fontes/Anton-Regular.ttf',p)
while lar(F(p+1))<=larg: p+=1
f=F(p); cap=-f.getbbox('H',anchor='ls')[1]; x=540-lar(f)/2; d=ImageDraw.Draw(im)
yb=790+cap
for c in s: d.text((x,yb),c,font=f,fill=MEL,anchor='ls'); x+=f.getlength(c)+sp
print(p,cap,yb)
im.save(R+'artes/prontas/fechado-sabado-story.jpg',quality=95,subsampling=0)
