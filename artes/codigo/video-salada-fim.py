# Tela final do vídeo do buffet de saladas (linha fresca)
import sys; sys.path.insert(0,'.')
from marca.estilo import *
W,H=1080,1920
a=azulejo_fresco(W,H); a.paste(azulejo_fresco(W,H,destaque=False).crop((0,675,W,1215)),(0,675))  # sem limão atrás da logo
logo(a,690,760,CREME,x=None)
texto(a,'Almoço a partir das 11h.',1130,620,LIMAO)
a.convert('RGB').save('artes/pendentes/video-salada-fim.png')
