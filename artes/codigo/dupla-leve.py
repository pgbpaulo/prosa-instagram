import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
import numpy as np
W,H=1080,1920
f=Image.open('canva/dupla-real.png').convert('RGB')
# parede: o azulejo de verdade da marca no lugar do refeito pela IA
wall=azulejo_solto(W,700,'vinho',[(40,140,680,330),(40,330,915,550)],semente=11,quantos=16,tam=(90,230))
a=np.asarray(f).astype(np.float32); base=a.copy()
xx=np.arange(W); lim=583-xx*(583-556)/W   # linha da mesa
yy=np.arange(H)[:,None]; m=np.clip((lim[None]-yy)/2.5+.5,0,1)[...,None]
w=np.zeros_like(a); w[:700]=np.asarray(wall); w*=(1.06-.22*np.abs(xx/W-.3))[None,:,None]
s=np.clip(1-(lim[None]-yy)/70,0,1)[...,None]; w*=1-.35*s*(yy[...,None]<600)
a=a*(1-m)+w*m
# mesa um pouco mais escura embaixo, para o texto
g=np.clip((yy-1330)/300,0,1)[...,None]; a=a*(1-.52*g)+np.float32(ESCURO)*.25*g
f=Image.fromarray(a.clip(0,255).astype(np.uint8))
b=texto(f,'PICANHA',150,960,CREME,x=60,alt=165)
texto(f,'OU TILÁPIA?',b+52,960,CREME,x=60,alt=165)
b=texto(f,'AS DUAS.',1425,560,MEL,x=60)
texto(f,'AQUI É POR QUILO.',b+34,560,CREME,x=60)
logo(f,1475,320,CREME,x=700)
salvar(f,'dupla-leve-story.jpg')
