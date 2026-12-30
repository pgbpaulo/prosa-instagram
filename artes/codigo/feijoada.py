src=open('marm_ia.py').read(); exec(src[:src.index("fe,pe=bowl")])
import sys; sys.path.insert(0,'prosa-instagram')
from marca.estilo import azulejo,texto,logo as lg,forma,salvar,VINHO,MEL,CREME,ESCURO
fe=bowl('feijoada')
def faz(H,out,y0,y1,yc,larg,yd,ya,yb,yl,wl):
    a=azulejo(1080,H,'mel'); im=a
    forma(a,lambda d,s:d.polygon([(0,(yd+110)*s),(1080*s,yd*s),(1080*s,H*s),(0,H*s)],fill=255),CREME)
    forma(a,lambda d,s:d.polygon([(0,(yd+134)*s),(1080*s,(yd+24)*s),(1080*s,H*s),(0,H*s)],fill=255),azulejo(1080,H,'vinho'))
    d=ImageDraw.Draw(a); d.rectangle((60,y0-14,60+430,y0+130),fill=VINHO); texto(a,'Terça tem',y0+16,360,CREME,x=95,alt=80)
    b=texto(a,'Feijoada',y1,960,ESCURO,x=60)
    q=fe.resize((larg,round(fe.height*larg/fe.width)),Image.LANCZOS); lay=Image.new('RGBA',a.size); lay.paste(q,(540-larg//2,yc-q.height//2)); al=np.asarray(lay.getchannel('A')).astype(np.float32)/255
    for dy,sg,o in ((36,30,.55),(8,8,.45)): a.paste(Image.new('RGB',a.size,(18,2,8)),(0,0),Image.fromarray((cv2.GaussianBlur(np.roll(al,dy,0),(0,0),sg)*o*255).astype(np.uint8)))
    a.paste(lay,(0,0),lay)
    e=texto(a,'Com couve, farofa e torresmo',ya,960,CREME,x=60); f=texto(a,'Almoço das 11h às 14h30',yb,560,MEL,x=60)
    lg(a,yl,wl,x=1080-60-wl); print(out,b,yc-q.height//2,yc+q.height//2,ya,e,yb,f); salvar(a,out)
faz(1920,'feijoada-terca-story.jpg',170,330,1010,860,1000,1500,1620,1610,290)
