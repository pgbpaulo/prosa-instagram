import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *
S=240; T=545-S
im=Image.open('prosa-instagram/artes/prontas/fechado-mel-story.jpg').convert('RGB').crop((0,S,1080,S+1350))
bg=azulejo(1080,1920,'mel').crop((0,S,1080,S+1350))
sign=im.crop((0,T,1080,1350))
im.paste(bg.crop((0,0,1080,T-14)),(0,0))
for x0,x1 in ((262,330),(750,818)): im.paste(bg.crop((x0,T-14,x1,T)),(x0,T-14))
logo(im,38,330,VINHO)
py=228
def corda(d,s):
    for x in (280,800): d.line((540*s,py*s,x*s,(T+3)*s),fill=255,width=5*s)
forma(im,corda,ESCURO)
forma(im,lambda d,s:d.ellipse((525*s,(py-15)*s,555*s,(py+15)*s),fill=255),VINHO)
im.paste(sign,(0,T))
salvar(im,'fechado-mel-feed.jpg'); print(im.size)
