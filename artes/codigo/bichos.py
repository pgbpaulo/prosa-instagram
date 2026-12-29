import sys,glob; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
from PIL import ImageOps
W,H=1080,1920
def ab(n):
    i=ImageOps.exif_transpose(Image.open(glob.glob(f'banco/*{n}*')[0])).convert('RGB'); print(n,i.size); return i
def corte(i,cx,cy,larg,w,h):   # cx,cy,larg em fracao da foto
    lw=larg*i.width; lh=lw*h/w; x=min(max(cx*i.width-lw/2,0),i.width-lw); y=min(max(cy*i.height-lh/2,0),i.height-lh)
    return i.crop((int(x),int(y),int(x+lw),int(y+lh))).resize((w,h),Image.LANCZOS)
fio=lambda a,y:ImageDraw.Draw(a).rectangle((0,y-6,W,y+6),fill=CREME)
def escurece(f,y0,y1,q):
    F=np.asarray(f).astype(np.float32); g=np.clip(1-(np.arange(f.height)-y0)/(y1-y0),0,1)[:,None,None]; return Image.fromarray((F*(1-q*g)).astype(np.uint8))
def pe(a,Y,l1,l2,c1=CREME,c2=MEL,cl=CREME):
    z=texto(a,l1,Y+55,560,c1,x=60,alt=50); texto(a,l2,z+28,560,c2,x=60,alt=50); logo(a,Y+36,310,cl,x=710)
# galo
a=azulejo(W,H,'vinho'); f=corte(ab('ozkan'),.52,.5,.62,W,1060); a.paste(f,(0,0)); fio(a,1060)
b=texto(a,'“Vai de carne.”',1135,960,CREME,x=60); b=texto(a,'Ele é suspeito pra falar.',b+58,960,MEL,x=60); pe(a,b+20,'Almoço por quilo,','a partir das 11h'); salvar(a,'galo-story.jpg'); print(b)
# chefe
a=azulejo(W,H,'vinho'); f=corte(ab('ben-moreland'),.5,.45,1.0,W,1590); a.paste(escurece(f,380,640,.60),(0,0)); fio(a,1590)
b=texto(a,'Essa reunião podia',140,960,CREME,x=60); texto(a,'ser um almoço.',b+50,960,MEL,x=60); pe(a,1590,'Almoço por quilo,','a partir das 11h'); salvar(a,'reuniao-story.jpg')
# esquilo
a=azulejo(W,H,'mel'); f=corte(ab('benjamin'),.60,.50,.62,W,1590); a.paste(f,(0,0)); fio(a,1590)
b=texto(a,'“Peguei só',140,960,VINHO,x=60,alt=140); texto(a,'um pouquinho.”',b+50,960,VINHO,x=60); pe(a,1590,'Almoço por quilo,','a partir das 11h',ESCURO,VINHO,VINHO); salvar(a,'esquilo-story.jpg')
# corgi
a=azulejo_solto(W,H,'vinho',[(40,120,1060,400),(0,430,1080,1200),(40,1200,1060,1790)],semente=21,quantos=26)
b=texto(a,'Cliente nosso,',150,960,CREME,x=60); y=b+60; hh=800; a.paste(corte(ab('alvan'),.42,.5,.82,W,hh),(0,y)); fio(a,y); fio(a,y+hh)
b=texto(a,'às 14h.',y+hh+80,960,MEL,x=60,alt=190); z=texto(a,'Comeu, gostou, dormiu.',b+66,600,CREME,x=60); texto(a,'Almoço por quilo, a partir das 11h',z+30,600,MEL,x=60); logo(a,b+48,300,CREME,x=720); print(z); salvar(a,'corgi-story.jpg')
s=Image.new('RGB',(4*560,960),(40,40,40))
for i,n in enumerate(('galo','reuniao','esquilo','corgi')): s.paste(Image.open(n+'-story.jpg').resize((540,960),Image.LANCZOS),(i*560,0))
s.save('/tmp/s.png')
