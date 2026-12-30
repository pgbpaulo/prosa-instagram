src=open('aviso_c.py').read(); exec(src[:src.index('def faz(')])
def panela(im,cx,y,w,cor):
    s=8; q=Image.new('L',(w*s,w*s)); d=ImageDraw.Draw(q); u=w*s/100
    for x in (3,77): d.rounded_rectangle((x*u,51*u,(x+20)*u,66*u),6*u,outline=255,width=round(5*u))
    d.rounded_rectangle((15*u,38*u,85*u,95*u),15*u,fill=255); d.rectangle((0,0,100*u,49*u),fill=0)
    d.pieslice((15*u,27*u,85*u,63*u),180,360,fill=255); d.rectangle((0,45*u,100*u,49*u),fill=0); d.rounded_rectangle((12*u,40.5*u,88*u,45*u),2*u,fill=255); d.ellipse((44*u,20*u,56*u,32*u),fill=255)
    for x in (37,50,63):
        for k in range(241): X=(x+2.6*math.sin(k/240*2*math.pi))*u; Y=(2.5+13*k/240)*u; d.ellipse((X-1.9*u,Y-1.9*u,X+1.9*u,Y+1.9*u),fill=255)
    q=q.resize((w,w),Image.LANCZOS); im.paste(Image.new('RGB',(w,w),cor),(cx-w//2,y),q)
def ta(im,s,w,y,cor): return t(im,s,w,540,y,cor,True)
def faz(H,out,yl,lw,y1,w1,yp,hp,wp,pp,yd,wd,yv,pw,ya,wa,ye,we):
    a=azul(W,H,'vinho'); d=ImageDraw.Draw(a)
    l=LH.resize((lw,round(lw*LH.height/LH.width)),Image.LANCZOS); a.paste(Image.new('RGB',l.size,CR),(540-lw//2,yl),l.getchannel('A'))
    e=ta(a,'ESTAREMOS ABERTOS',w1,y1,CR)
    q=Image.new('L',(W*2,H*2)); D=ImageDraw.Draw(q); x0,x1=540-wp//2-50,540+wp//2+50; D.rectangle((x0*2,yp*2,x1*2,(yp+hp)*2),fill=255)
    for X in (x0,x1):
        for Y in (yp,yp+hp): D.ellipse(((X-26)*2,(Y-26)*2,(X+26)*2,(Y+26)*2),fill=0)
    a.paste(azul(W,H,'mel'),(0,0),q.resize((W,H),Image.LANCZOS)); b=ta(a,'QUINTA-FEIRA',wp,yp+pp,DK)
    f=ta(a,'31/12',wd,yd,CR); panela(a,540,yv,pw,HO); yy=yv+int(pw*.64)
    for x in (540-pw//2-330,540+pw//2+30): d.rounded_rectangle((x,yy-4,x+300,yy+4),4,fill=HO)
    g=ta(a,'ALMOÇO ATÉ ÀS 14H',wa,ya,HO); h=ta(a,'ESPERAMOS VOCÊ!',we,ye,CR); print('esp',ye,h); print(out,'logo',yl+l.height,'ab',y1,e,'placa',yp,b,yp+hp,'data',yd,f,'pan',yv,yv+pw,'alm',ya,g,H); a.save(out,quality=97,subsampling=0)
faz(1920,'aviso-quinta-nosso-story.jpg',150,560,440,860,582,226,860,36,852,800,1225,170,1425,900,1632,560)
faz(1350,'aviso-quinta-nosso-whatsapp.jpg',46,400,243,730,352,184,750,28,570,600,846,130,996,800,1180,470)
o=Image.new('RGB',(1640,1440),(90,90,90)); o.paste(Image.open('aviso-quinta-nosso-story.jpg').resize((810,1440),Image.LANCZOS),(0,0)); o.paste(Image.open('aviso-quinta-nosso-whatsapp.jpg').resize((810,1012),Image.LANCZOS),(830,0)); o.save('duas.jpg',quality=93)
