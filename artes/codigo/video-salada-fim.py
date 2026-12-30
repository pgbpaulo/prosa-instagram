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
