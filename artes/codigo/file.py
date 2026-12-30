import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *; from PIL import Image,ImageDraw
F=Image.open('canva/ia-file.jpg').convert('RGB'); H=1920
a=azulejo(1080,H,'vinho'); a.paste(azulejo(135,1240,'mel'),(0,0))
w=945; f=F.resize((w,round(w*F.height/F.width)),Image.LANCZOS); hf=1240; print(f.size)
if f.height<hf: f=F.resize((round(hf*F.width/F.height),hf),Image.LANCZOS)
x=(f.width-w)//2; y=(f.height-hf)//2; a.paste(f.crop((x,y,x+w,y+hf)),(135,0))
d=ImageDraw.Draw(a); d.rectangle((0,1234,1080,1246),fill=CREME); d.rectangle((129,0,141,1234),fill=CREME)
d.rectangle((60,1160,520,1300),fill=MEL); texto(a,'Sábado tem',1190,390,ESCURO,x=95,alt=80)
y=texto(a,'Filé mignon',1370,960,CREME,x=60); print(y)
y2=texto(a,'Com catupiry e alho-poró',y+48,660,MEL,x=60); texto(a,'Almoço das 11h às 14h',y2+38,480,CREME,x=60); logo(a,y+44,250,x=770)
print(y2); salvar(a,'file-sabado-story.jpg')
b=Image.open('canva/file-32.jpg'); o=Image.new('RGB',(2020,1200)); 
for i,(q,c) in enumerate(((b,(675,900)),(F,(675,900)),(a,(675,1200)))): o.paste(q.resize(c,Image.LANCZOS),(i*672,0))
o.save('z.jpg',quality=93)
