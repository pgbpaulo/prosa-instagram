import cv2,numpy as np
k=1800/1659
r=cv2.imread('canva/r50.jpg'); g=cv2.imread('canva/dupla-1080.jpg')
P=[((640,1500),(5,1060)),((1230,1830),(462,1228)),((1630,1440),(640,1030)),((1659,1250),(590,905)),((1140,870),(235,668)),((985,1275),(190,905)),((1340,950),(362,705)),((1659,1130),(535,815)),((890,1690),(140,1185))]
H,_=cv2.findHomography(np.float32([a for a,b in P])*k,np.float32([b for a,b in P]),0)
T=np.float32([[1.05,0,-14],[0,1.08,-108],[0,0,1]]); H=T@H
# recorte da carne (coordenadas da foto)
pol=np.int32(np.float32([(1015,1030),(1035,985),(1100,930),(1170,872),(1212,860),(1250,905),(1265,960),(1325,935),(1345,945),(1420,965),(1500,1030),(1560,1100),(1659,1200),(1659,1395),(1635,1450),(1540,1520),(1470,1520),(1475,1590),(1440,1655),(1370,1660),(1355,1720),(1270,1755),(1270,1810),(1190,1840),(1110,1838),(1010,1760),(935,1660),(925,1690),(860,1700),(760,1665),(700,1600),(650,1530),(640,1470),(655,1430),(630,1320),(628,1250),(655,1195),(712,1180),(714,1120),(780,1075),(870,1045),(905,1100),(912,1140),(990,1125),(975,1090)])*k)
m0=np.zeros(r.shape[:2],np.uint8); cv2.fillPoly(m0,[pol],255)
# refina: grabcut na borda
gc=np.full(m0.shape,cv2.GC_BGD,np.uint8)
gc[m0>0]=cv2.GC_PR_FGD; gc[cv2.erode(m0,np.ones((61,61)))>0]=cv2.GC_FGD
x,y=600,900; w=slice(y,2050),slice(x,1800)
s=gc[w].copy(); cv2.grabCut(r[w].copy(),s,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
m=np.zeros_like(m0); m[w]=np.where((s==1)|(s==3),255,0); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25)))
m=cv2.bitwise_and(m,m0); m=cv2.erode(m,np.ones((3,3)))
S=2; HS=np.diag([S,S,1.])@H; dim=(1080*S,1920*S)
W=cv2.resize(cv2.warpPerspective(r,HS,dim,flags=cv2.INTER_AREA),(1080,1920),interpolation=cv2.INTER_AREA).astype(np.float32)/255
A=cv2.resize(cv2.warpPerspective(m,HS,dim),(1080,1920),interpolation=cv2.INTER_AREA).astype(np.float32)/255
A=cv2.GaussianBlur(A,(0,0),.9)
# luz da cena: mais quente e com mais contraste
L=cv2.cvtColor(W,cv2.COLOR_BGR2LAB); l=L[...,0]/100
b=cv2.GaussianBlur(l,(0,0),8); l=np.clip((b**.88)*1.10+(l-b)*1.15,0,.97)
L[...,0]=l*100; L[...,1]=L[...,1]*1.14+1.5; L[...,2]=L[...,2]*1.15+3
W=cv2.cvtColor(L,cv2.COLOR_LAB2BGR).clip(0,1)
o=g.astype(np.float32)/255
# limpa o fundo da travessa
ip=np.int32([(-60,700),(60,690),(395,655),(425,668),(450,690),(712,1118),(712,1150),(690,1165),(60,1295),(35,1285),(20,1262),(-60,1080)])
I=np.zeros((1920,1080),np.uint8); cv2.fillPoly(I,[ip],255); I=cv2.GaussianBlur(I,(0,0),2.2).astype(np.float32)[...,None]/255
rx=np.clip((np.arange(1080)-430)/20,0,1)[None]; A=A*(1-rx+rx*I[...,0])
yy=np.linspace(0,1,1920)[:,None]; rng=np.random.default_rng(2)
D=np.ones((1920,1080,3),np.float32)*np.float32([.062,.066,.078])*(0.75+.5*yy[...,None])+rng.normal(0,.008,(1920,1080,1))
fl=np.zeros((1920,1080),np.uint8); cv2.fillPoly(fl,[np.int32([(-60,745),(60,738),(378,704),(400,716),(655,1118),(640,1132),(75,1248),(-60,1100)])],255)
fl=cv2.GaussianBlur(fl,(0,0),5).astype(np.float32)[...,None]/255
D=D*(fl*.62+(1-fl)*1.75)
br=cv2.GaussianBlur(np.roll(W*A[...,None],(26,0),(0,1)),(0,0),20)   # reflexo da carne no oleo
n=cv2.GaussianBlur(rng.normal(0,1,(1920,1080)).astype(np.float32),(0,0),7); n=np.clip(n/n.std()-.5,0,2)[...,None]
D=D+br*.30*fl+n*np.float32([.02,.03,.045])*fl
o=o*(1-I)+D*I
sh=cv2.GaussianBlur(np.roll(A,(10,8),(0,1)),(0,0),9)[...,None]*I; o=o*(1-.7*sh)
o=o*(1-A[...,None])+W*A[...,None]
cv2.imwrite('canva/dupla-real.png',(o.clip(0,1)*255).astype(np.uint8)); cv2.imwrite('canva/w.jpg',(o.clip(0,1)*255).astype(np.uint8)[520:1420])
