import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
import cv2
from PIL import ImageFilter
K=1.6   # coordenadas medidas numa largura de 750; aqui trabalho em 1200
def abre(n): i=Image.open(f'banco/{n}.jpg').convert('RGB'); return np.asarray(i.resize((1200,round(i.height*.5)),Image.LANCZOS)).copy()
def recorta(g,pol,marg=9):
    p=(np.array(pol)*K).astype(np.int32); h,w=g.shape[:2]; P=np.zeros((h,w),np.uint8); cv2.fillPoly(P,[p],1)
    k=np.ones((2*marg+1,)*2,np.uint8); fora=1-cv2.dilate(P,k); dentro=cv2.erode(P,k)
    m=np.full((h,w),cv2.GC_PR_FGD,np.uint8); m[P==0]=cv2.GC_PR_BGD; m[fora==1]=cv2.GC_BGD; m[dentro==1]=cv2.GC_FGD
    cv2.grabCut(cv2.cvtColor(g,cv2.COLOR_RGB2BGR),m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    r=((m==1)|(m==3)).astype(np.uint8); r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((9,9))); r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((9,9)))
    return r
G=abre('copo'); O=abre('aberta')
garr=[(229,192),(326,192),(327,215),(322,232),(325,290),(340,374),(358,440),(368,520),(375,630),(368,720),(372,820),(376,960),(368,979),(184,979),(174,960),(180,820),(186,740),(178,640),(184,540),(200,450),(217,374),(233,290),(236,232),(229,215)]
copo=[(350,250),(380,242),(470,239),(560,242),(592,250),(604,330),(606,400),(600,500),(582,620),(570,720),(572,820),(584,960),(580,978),(378,978),(372,900),(372,700),(366,500),(345,390),(341,330)]
canudo=[(588,51),(606,55),(552,243),(536,240)]
MG=recorta(G,garr); MG[:int(376*K)]=0
P=np.zeros(MG.shape,np.uint8); cv2.fillPoly(P,[(np.array(garr)*K).astype(np.int32)],1); 
MC=recorta(G,copo); MS=np.zeros_like(MC); cv2.fillPoly(MS,[(np.array(canudo)*K).astype(np.int32)],1)
# gargalo aberto da outra foto, encaixado no nível do líquido
gar=[(1220-750,128),(1262-750,124),(1312-750,128),(1317-750,185),(1310-750,196),(1312-750,240),(1338-750,337),(1204-750,337),(1222-750,240),(1224-750,196),(1218-750,185)]
MO=recorta(O,gar,5); MO[int(338*K):]=0
liq=lambda m,y: (np.where(m[int(y*K)])[0].min(),np.where(m[int(y*K)])[0].max())
a0,a1=liq(MO,332); PG=recorta(G,garr); b0,b1=liq(PG,374); e=(b1-b0+3)/(a1-a0); print(e)
M=np.float32([[e,0,b0-1-e*a0],[0,e,(375-e*333)*K]]); h,w=G.shape[:2]
On=cv2.warpAffine(O,M,(w,h),flags=cv2.INTER_AREA); MO=cv2.warpAffine(MO*255,M,(w,h)).astype(np.float32)/255
suave=lambda m: cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))).astype(np.float32),(0,0),1.1)
MG,MC,MS=suave(MG),suave(MC),suave(MS)
Y=np.arange(h)[:,None]/K; X=np.arange(w)[None]/K
fg=G.astype(np.float32)/255
lim=np.where(Y>900,383,396); vao=((X>362)&(X<lim)&(Y>560)&(Y<985)); br=np.clip((cv2.GaussianBlur(fg,(0,0),.8).min(2)-.42)/.2,0,1)*vao
br=cv2.GaussianBlur(cv2.dilate(br.astype(np.float32),np.ones((3,3))),(0,0),.8); MG=MG*(1-br); MC=MC*(1-br)
on=On.astype(np.float32)/255
W,H=1080,1920; T=1600
a=azulejo(W,H,'mel'); 
esc=1085/((979-51)*K); nw,nh=round(w*esc),round(h*esc); ox,oy=round(W/2-(391*K*esc)),round(T-979*K*esc)+2
def tela(m): r=cv2.resize(m.astype(np.float32),(nw,nh),interpolation=cv2.INTER_AREA); t=np.zeros((H,W)+m.shape[2:],np.float32); y0,x0=max(oy,0),max(ox,0); y1,x1=min(oy+nh,H),min(ox+nw,W); t[y0:y1,x0:x1]=r[y0-oy:y1-oy,x0-ox:x1-ox]; return t
A=np.asarray(a).astype(np.float32)/255
tG,tC,tS,tO=[tela(m)[...,None] for m in (MG,MC,MS,MO)]; F=tela(fg); N=tela(on)
tot=np.clip(tG+tC+tS+tO,0,1)
sm=np.roll(cv2.GaussianBlur(tot[...,0],(0,0),22),(14,20),(0,1))[...,None]; A=A*(1-.38*sm)+np.float32(ESCURO)/255*.38*sm
def vidro(A,I,m,ganho=1.0):
    l=I.mean(2,keepdims=True)*ganho; return A*(1-m)+m*np.clip(A*np.clip(l,0,1.05)**1.25+.20*np.clip((l-.88)/.12,0,1),0,1)
yy=(np.arange(H)[:,None,None]-oy)/esc/K
claro=np.clip((358-yy)/7,0,1)
A0=A; A=vidro(A,F,tC*claro,1.12); q=.38*tC*claro; A=A*(1-q)+F*q; A=A*(1-tC*(1-claro))+F*tC*(1-claro)
A=A*(1-tS)+F*tS
A=vidro(A,N,np.clip(tO,0,1),1.08)
A=A*(1-tG)+F*tG
a=Image.fromarray((A.clip(0,1)*255).astype(np.uint8))
b=texto(a,'Prato, garfo, faca',190,940,VINHO); texto(a,'e isso aqui.',b+34,940,ESCURO,alt=230) if False else None
d=ImageDraw.Draw(a); a.paste(azulejo(W,H-T,'vinho'),(0,T)); d.rectangle((0,T-6,W,T+6),fill=CREME)
b=texto(a,'e isso aqui.',b+36,640,ESCURO); print(b)
texto(a,'Almoço com Coca gelada.',T+124,590,CREME,x=60); logo(a,T+60,330,CREME,x=690)
salvar(a,'ks-almoco-story.jpg'); a.crop((230,1000,850,1620)).resize((930,930)).save('/tmp/z.png')
