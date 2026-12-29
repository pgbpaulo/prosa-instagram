import sys,glob; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
import cv2
from PIL import ImageOps,ImageFilter,ImageEnhance
W,H=1080,1920
def ab(n):
    i=ImageOps.exif_transpose(Image.open(glob.glob(f'banco/*{n}*')[0])).convert('RGB'); print(n,i.size); return i
fio=lambda a,y:ImageDraw.Draw(a).rectangle((0,y-6,W,y+6),fill=CREME)
def pinta(caminho,x0,y0,k,faces):
    """Cobre a face da caixa com a propria cor do papelao, com grao."""
    im=cv2.imread(caminho).astype(np.float32); S=6; rng=np.random.default_rng(3)
    for P,(sx,sy) in faces:
        q=np.zeros((160*S,270*S),np.uint8); cv2.fillPoly(q,[np.int32([(x/k*S,y/k*S) for x,y in P])],255); q=cv2.resize(q,(270,160),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255
        r=im[y0:y0+160,x0:x0+270]; c=np.median(r[int(sy/k)-2:int(sy/k)+3,int(sx/k)-2:int(sx/k)+3].reshape(-1,3),axis=0)
        r[:]=r*(1-q)+(c+rng.normal(0,3,(160,270,1)))*q
    cv2.imwrite(caminho,im.clip(0,255).astype(np.uint8),[1,96])
def tira_azul(caminho,x0,y0,x1,y1):
    im=cv2.imread(caminho); r=im[y0:y1,x0:x1].astype(int); m=np.zeros(im.shape[:2],np.uint8)
    m[y0:y1,x0:x1]=((r[...,0]>r[...,2]-18)&(r.sum(2)>260))*255; m=cv2.dilate(m,np.ones((3,3)))
    cv2.imwrite(caminho,cv2.inpaint(im,m,3,cv2.INPAINT_TELEA),[1,96])
def rodape(a,Y,cor,c1,c2,l1,l2,cl):
    a.paste(azulejo(W,H-Y,cor),(0,Y)); fio(a,Y); z=texto(a,l1,Y+58,560,c1,x=60,alt=50); texto(a,l2,z+28,560,c2,x=60,alt=50); logo(a,Y+38,310,cl,x=710)
# 1 trabalhador com a caixa: ceu estendido para o texto
f=ab('mossholder'); w,h=f.size; hh=1180; f=f.resize((round(w*hh/h),hh),Image.LANCZOS); cx=round(.575*f.width); f=f.crop((cx-540,0,cx+540,hh)); T=410
if '--caixa' in sys.argv: f.crop((330,180,720,420)).resize((1560,960)).save('/tmp/s.png'); sys.exit()
F=np.asarray(f).copy()
# apaga a marca da caixa: suaviza so as faces de papelao, guardando luz e sombra
cam=Image.open('banco/caixa-limpa.png').convert('RGB') if glob.glob('banco/caixa-limpa.png') else None
topo=cv2.GaussianBlur(F[:60].astype(np.float32),(0,0),40)[:1].repeat(T+90,0); topo+=np.random.default_rng(1).normal(0,2.2,topo.shape[:2])[...,None]
a=Image.new('RGB',(W,H)); a.paste(Image.fromarray(topo.clip(0,255).astype(np.uint8)),(0,0))
m=Image.fromarray((np.clip(np.arange(hh)/90,0,1)[:,None]*255).astype(np.uint8).repeat(W,1)); a.paste(cam or f,(0,T),m)
b=texto(a,'Quem corre assim',140,960,VINHO,x=60); b=texto(a,'merece sentar',b+34,960,VINHO,x=60,alt=112); texto(a,'pra almoçar.',b+34,960,VINHO,x=60,alt=112)
rodape(a,1590,'vinho',CREME,MEL,'Almoço por quilo,','a partir das 11h',CREME); salvar(a,'produtor-caixa-story.jpg')
pinta('produtor-caixa-story.jpg',250,600,5,[([(183,388),(445,222),(445,345),(186,512)],(480,240)),([(180,535),(425,392),(425,436),(182,578)],(480,360)),([(697,226),(1070,247),(1070,200),(1252,212),(1250,362),(1118,351),(700,319),(645,316),(680,262)],(1160,225)),([(1072,358),(1250,371),(1250,444),(1072,424)],(900,365))])
# 2 mao colhendo
f=ab('dalia'); f=ImageOps.fit(f,(W,1590),Image.LANCZOS,centering=(.62,.5)); F=np.asarray(f).astype(np.float32); g=np.clip(1-(np.arange(1590)-300)/420,0,1)[:,None,None]; F=F*(1-.62*g)
a=Image.new('RGB',(W,H)); a.paste(Image.fromarray(F.astype(np.uint8)),(0,0)); b=texto(a,'Colher é com você.',150,960,CREME,x=60); texto(a,'Cozinhar é com a gente.',b+48,960,MEL,x=60)
rodape(a,1590,'vinho',CREME,MEL,'Almoço por quilo,','a partir das 11h',CREME); salvar(a,'produtor-mao-story.jpg')
# 3 rapaz na lavoura
f=ab('jonathan'); w,h=f.size; a=azulejo(W,H,'vinho'); f=ImageOps.fit(f,(W,1030),Image.LANCZOS,centering=(.55,.4)); a.paste(f,(0,0)); fio(a,1030)
b=texto(a,'Até a roça',1105,960,CREME,x=60,alt=140); b=texto(a,'para ao meio-dia.',b+74,960,MEL,x=60)
z=texto(a,'Almoço por quilo,',b+88,560,CREME,x=60,alt=46); texto(a,'a partir das 11h',z+26,560,MEL,x=60,alt=46); logo(a,b+66,310,CREME,x=710); print(z); salvar(a,'produtor-roca-story.jpg')
tira_azul('produtor-roca-story.jpg',360,810,412,850)
# 4 caixa cheia
f=ab('hailey'); a=azulejo_solto(W,H,'mel',[(40,120,1060,400),(0,430,1080,1180),(40,1200,1060,1780)],semente=15,quantos=26,destaque=VINHO)
b=texto(a,'Caixa cheia,',150,960,VINHO,x=60); y=b+62; hh=740; a.paste(ImageOps.fit(f,(W,hh),Image.LANCZOS),(0,y)); fio(a,y); fio(a,y+hh)
b=texto(a,'prato cheio.',y+hh+70,960,VINHO,x=60); z=texto(a,'Almoço por quilo,',b+96,560,ESCURO,x=60,alt=48); texto(a,'a partir das 11h',z+26,560,VINHO,x=60,alt=48); logo(a,b+74,310,VINHO,x=710); print(z); salvar(a,'produtor-cheia-story.jpg')
s=Image.new('RGB',(3*560,960),(40,40,40))
for i,n in enumerate(('caixa','roca','cheia')): s.paste(Image.open(f'produtor-{n}-story.jpg').resize((540,960),Image.LANCZOS),(i*560,0))
s.save('/tmp/s2.png')
z=Image.new('RGB',(1350,1600)); z.paste(Image.open('produtor-caixa-story.jpg').crop((250,600,520,760)).resize((1350,800)),(0,0)); z.paste(Image.open('produtor-roca-story.jpg').crop((220,760,460,900)).resize((1350,788)),(0,805)); z.save('/tmp/s.png')
