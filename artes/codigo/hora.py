import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *; from PIL import Image,ImageDraw,ImageOps
def faz(foto,fundo,c1,c2,centro=(.5,.5),corte=None):
    a=azulejo(1080,1920,fundo); m=Image.new('L',a.size)
    y=texto(m,'10',165,1000,255,x=52,alt=690); y=texto(m,'59',y+48,1000,255,x=52,alt=690)
    I=Image.open(foto).convert('RGB'); I=I.crop(corte) if corte else I; f=ImageOps.fit(I,(1080,1500),Image.LANCZOS,centering=centro); p=Image.new('RGB',a.size); p.paste(f,(0,150)); a.paste(p,(0,0),m)
    x0=m.crop((0,165,1080,855)).getbbox()[2]+42; [ImageDraw.Draw(a).rectangle((x0,q,x0+88,q+88),fill=c2) for q in (395,640)]
    x=m.crop((0,900,1080,1500)).getbbox()[2]; print(y,x)
    z=y-3*92-2*26; 
    for s in ('Falta','um','minuto'): z=texto(a,s,z,1080-x-100,c1 if s!='um' else c2,x=x+48,alt=92)+26
    texto(a,'Almoço às 11h',y+62,480,c2,x=60); logo(a,y+34,300,c1,x=720); return a
A=faz('canva/ia-saladas.jpg','vinho',CREME,MEL,(.5,.5),(700,1330,3930,5824)); B=faz('canva/ia-file.jpg','mel',ESCURO,VINHO,(.5,.5),(250,560,3750,5424))
o=Image.new('RGB',(1640,1440),(90,90,90))
for i,q in enumerate((A,B)): o.paste(q.resize((810,1440),Image.LANCZOS),(i*830,0))
o.save('z.jpg',quality=93); salvar(A,'hora-a.jpg'); salvar(B,'hora-b.jpg')
