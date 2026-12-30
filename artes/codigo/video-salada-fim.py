# Tela final do vídeo do buffet de saladas (linha fresca)
import sys; sys.path.insert(0,'.')
from marca.estilo import *
W,H=1080,1920
a=azulejo_fresco(W,H); a.paste(azulejo_fresco(W,H,destaque=False).crop((0,675,W,1215)),(0,675))  # sem limão atrás da logo
logo(a,690,760,CREME,x=None)
texto(a,'Almoço a partir das 11h.',1130,620,LIMAO)
a.convert('RGB').save('artes/pendentes/video-salada-fim.png')
# Frases do vídeo, em PNG transparente, na letra da marca
from PIL import ImageFont
F='marca/fontes/Anton-Regular.ttf'
for nome,s,larg,cor in (('a1','HOJE EU VOU',640,CREME),('a2','SÓ DE SALADA.',900,LIMAO),('b1','DIFÍCIL É',480,CREME),('b2','ESCOLHER QUAL.',900,LIMAO)):
    f=ImageFont.truetype(F,300); x0,y0,x1,y1=f.getbbox(s); t=300*larg/(x1-x0); f=ImageFont.truetype(F,round(t)); x0,y0,x1,y1=f.getbbox(s)
    im=Image.new('RGBA',(x1-x0+4,y1-y0+4),tuple(cor)[:3]+(0,)); ImageDraw.Draw(im).text((2-x0,2-y0),s,font=f,fill=tuple(cor)[:3]+(255,)); print(nome,im.size)
    im.save(f'artes/pendentes/video-salada-{nome}.png')
# Logo e horário em PNG transparente, para a tela final animada
im=Image.new('RGBA',(1080,560),CREME+(0,)); m=Image.open('marca/logo.png').convert('RGBA'); m=m.resize((760,round(760*m.height/m.width)),Image.LANCZOS)
lg=Image.new('RGBA',m.size,CREME+(255,)); lg.putalpha(m.getchannel('A')); lg.save('artes/pendentes/video-salada-logo.png'); print('logo',lg.size,LIMAO)
s='ALMOÇO A PARTIR DAS 11H.'; f=ImageFont.truetype(F,300); b=f.getbbox(s); f=ImageFont.truetype(F,round(300*660/(b[2]-b[0]))); b=f.getbbox(s)
t=Image.new('RGBA',(b[2]-b[0]+4,b[3]-b[1]+4),tuple(LIMAO)[:3]+(0,)); ImageDraw.Draw(t).text((2-b[0],2-b[1]),s,font=f,fill=tuple(LIMAO)[:3]+(255,)); t.save('artes/pendentes/video-salada-hora.png'); print('hora',t.size)
