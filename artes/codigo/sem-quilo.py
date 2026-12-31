"""Tira "por quilo" do rodapé de artes já prontas, sem precisar da foto original: refaz só o pedaço
do fundo atrás da frase e escreve a nova no mesmo lugar e tamanho. Já foi aplicado em 30/12/2026.
Rode na pasta acima do repositório, com as artes antigas: python3 sem-quilo.py PASTA_ANTIGA PASTA_NOVA"""
import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
W,H=1080,1920
R=Image.new('RGB',(W,H))                                       # rascunho, só para medir
base=lambda s,y,larg,alt=None: texto(R,s,y,larg,CREME,x=60,alt=alt)
def cap(s,larg):                                               # altura que a frase antiga tinha
    return base(s,0,larg)
UMA,DUAS='Almoço por quilo, a partir das 11h','Almoço por quilo,'
def troca(nome,fundo,y,larg,cor,velha,nova,alt=None):
    global R; R=Image.new('RGB',(W,H))
    a=Image.open(f'{sys.argv[1]}/{nome}.jpg').convert('RGB')
    h=cap(velha,larg) if alt is None else base(velha,0,larg,alt)
    q=(50,y-6,60+larg+12,y+h+14)                               # +14: cobre a cedilha e a vírgula
    antes=np.asarray(a.crop((q[0],y+h+14,q[2],y+h+18))).astype(int)-np.asarray(fundo.crop((q[0],y+h+14,q[2],y+h+18)))
    a.paste(fundo.crop(q),q[:2]); texto(a,nova,y,larg,cor,x=60,alt=h)
    salvar(a,f'{sys.argv[2]}/{nome}.jpg'); print(nome,'letra',h,'diferença do fundo',abs(antes).max())
def solto(cor,livre,**k): return azulejo_solto(W,H,cor,livre,**k)
vinho=azulejo(W,H,'vinho')
troca('pia-story',vinho,1645,560,CREME,DUAS,'Almoço',50)
troca('reuniao-story',vinho,1645,560,CREME,DUAS,'Almoço',50)
g=Image.new('RGB',(W,H)); g.paste(azulejo(W,H-1500,'vinho'),(0,1500))
troca('geladeira-story',g,base('No Prosa tem.',1560,590)+34,590,CREME,UMA,'Almoço a partir das 11h')
b=base('Cliente nosso,',150,960); b=base('às 14h.',b+60+800+80,960,190); z=base('Comeu, gostou, dormiu.',b+66,600)
troca('corgi-story',solto('vinho',[(40,120,1060,400),(0,430,1080,1200),(40,1200,1060,1790)],semente=21,quantos=26),z+30,600,MEL,UMA,'Almoço a partir das 11h')
b=base('Esse sorriso',150,960); b=base('já almoçou.',b+60+740+70,960)
troca('monalisa-story',solto('mel',[(40,120,1060,410),(0,430,1080,1220),(40,1290,1060,1790)],semente=30,quantos=26,destaque=VINHO),b+72,560,ESCURO,DUAS,'Almoço',48)
b=base('Caixa cheia,',150,960); b=base('prato cheio.',b+62+740+70,960)
troca('produtor-cheia-story',solto('mel',[(40,120,1060,400),(0,430,1080,1180),(40,1200,1060,1780)],semente=15,quantos=26,destaque=VINHO),b+96,560,ESCURO,DUAS,'Almoço',48)
fresco=solto('verde',[(40,110,1060,280),(0,290,1080,1590),(40,1610,1060,1770)],semente=9,quantos=26,tam=(100,230),destaque=LIMAO,fresco=True)
troca('setas-fresco-story',fresco,1640,560,CREME,'Salada por quilo,','Salada',52)
troca('setas-fresco-cheio-story',azulejo_fresco(W,H,destaque=False),1640,560,CREME,'Salada por quilo,','Salada',52)
