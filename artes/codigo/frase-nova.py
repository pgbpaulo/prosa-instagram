"""Rascunhos das artes que diziam "por quilo", com a frase nova. Parte das artes prontas, sem a foto original.
Rode na pasta acima do repositório: python3 prosa-instagram/artes/codigo/frase-nova.py PASTA_DE_SAIDA"""
import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
from marca.modelos import _etiqueta, etiqueta
P,D,S='prosa-instagram/artes/prontas/','prosa-instagram/artes/pendentes/',sys.argv[1]+'/'
ab=lambda n: Image.open(n).convert('RGB')
R="Seg a sáb · a partir das 11h · dentro do Ceasinha do Morango"
def cola(a,campos,rodape,larg,y,giro):                         # etiqueta nova em cima da antiga, no mesmo lugar
    e=_etiqueta('Tudo isso',campos,rodape).rotate(giro,Image.BICUBIC,expand=True)
    e=e.resize((larg,round(larg*e.height/e.width)),Image.LANCZOS); a.paste(e,((L-larg)//2,y),e)
C=(('Peso','Você escolhe'),('Dia','Seg a sáb'),('Horário','A partir das 11h')); CEA='Dentro do Ceasinha do Morango'
# 1 etiqueta: sai toda do código
salvar(etiqueta('Sua fome',(('Peso','O que couber'),('Validade','Até às 14h'),('Origem','Bom Repouso')),R,('Fome a gente','mata no prato.')),S+'ideia-1-etiqueta-nova.jpg')
# 2 buffet no feed: só a etiqueta
a=ab(P+'propaganda-buffet-feed.jpg'); cola(a,C,CEA,660,735,-4); salvar(a,S+'propaganda-buffet-feed-nova.jpg')
# 3 buffet no story: etiqueta e título
a=ab(P+'propaganda-buffet-story.jpg'); cola(a,C,CEA,540,1170,-4)
a.paste(azulejo(L,1920).crop((0,0,L,548)),(0,0)); y=texto(a,'Escolher um só',170,960,CREME,x=60)+58; print('título acaba em',texto(a,'é que é difícil.',y,960,MEL,x=60)); salvar(a,S+'propaganda-buffet-story-nova.jpg')
# 4 pensador: refaz as duas linhas do rodapé, porque o acento antigo entrava no vão entre elas
a=ab(P+'pensador-story.jpg'); f=azulejo(L,330,'vinho')
q=(50,1625,715,1800); a.paste(f.crop((q[0],q[1]-1590,q[2],q[3]-1590)),q[:2]); z=texto(a,'Pra que escolher?',1645,590,CREME,x=60,alt=50); texto(a,'Pegue um pouco de tudo.',z+28,590,MEL,x=60,alt=50); salvar(a,S+'pensador-nova.jpg')
# 5 picanha ou tilápia: a madeira atrás da frase vem de logo abaixo, com a luz acertada
for n in ('dupla','dupla-leve'):
    a=ab(D+n+'-story.jpg'); m=Image.new('RGB',(L,1920)); y=texto(m,'AS DUAS.',1425,560,MEL,x=60)+34; h=texto(m,'AQUI É POR QUILO.',y,560,CREME,x=60)-y
    F=np.asarray(a).astype(np.float32); y0,y1,x0,x1=y-30,y+h+22,40,650; d=y1-y0+4
    tira=F[y0+d:y1+d,x0:x1]; topo=np.median(F[y0-6:y0,x0:x1],axis=(0,1)); pe=np.median(F[y1:y1+6,x0:x1],axis=(0,1))
    k=np.linspace(0,1,y1-y0)[:,None,None]; meta=topo*(1-k)+pe*k; tira=tira-np.median(tira,axis=1,keepdims=True)+meta
    u=np.minimum(np.arange(x1-x0),np.arange(x1-x0)[::-1])/20; v=np.minimum(np.arange(y1-y0),np.arange(y1-y0)[::-1])/6
    mk=np.clip(np.minimum(u[None],v[:,None]),0,1)[...,None]; F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-mk)+tira*mk
    a=Image.fromarray(F.clip(0,255).astype(np.uint8)); texto(a,"AS DUAS.",1425,560,MEL,x=60); texto(a,'NO MESMO PRATO.',y,560,CREME,x=60,alt=h); salvar(a,S+n+'-nova-story.jpg')
