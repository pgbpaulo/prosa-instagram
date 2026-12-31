import sys; sys.path.insert(0,sys.argv[1])
from marca.modelos import *
from marca.estilo import salvar
P=['Torresmo','Couve','Farofa','Pernil','Feijão','Arroz']
a=azulejo_suave(L,1920,'mel')
giros,lados=(1,-2,3,-3,6,-7),(-14,34,-24,60,-70,46)
cores=(CREME,ESCURO,VINHO,ESCURO,VINHO,CREME)
base=P[::-1]; peso=(186,150,138,124,118,84)
k=1075/(sum(peso)+34*6); y=1392
for i,s in enumerate(base):
    cap=round(peso[i]*k)
    q=Image.new('L',(L,cap+200)); texto(q,s,100,860,255,alt=cap)
    q=q.rotate(giros[i],Image.BICUBIC); y-=cap+36
    a.paste(Image.new('RGB',q.size,cores[i]),(lados[i],y-100+18),q)
forma(a,lambda d,s:(d.pieslice((130*s,1291*s,950*s,1541*s),0,180,fill=255),d.rounded_rectangle((80*s,1404*s,1000*s,1432*s),14*s,fill=255)),CREME)
texto(a,'Prato cheio é aqui',1602,560,VINHO,x=60)
logo(a,1566,230,VINHO,x=790)
print(y,a.size); salvar(a,'prato-story.jpg')
