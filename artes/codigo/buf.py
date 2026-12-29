import sys; sys.path.insert(0,'/home/claude/prosa-instagram')
from marca.modelos import *; from marca.estilo import salvar
F='/home/claude/canva/ia-quentes.jpg'; C=(('Peso','Você escolhe'),('Dia','Seg a sáb'),('Horário','A partir das 11h')); R='Dentro do Ceasinha do Morango'
a=etiqueta('Tudo isso',C,R,foto=F,alt_foto=807,larg=660,y=735,giro=-4)
b=etiqueta('Tudo isso',C,R,('Fome a gente','mata por quilo'),foto=F,formato='story',alt_foto=700,y_foto=548,larg=540,y=1170,giro=-4)
salvar(a,'/home/claude/propaganda-buffet-feed.jpg'); salvar(b,'/home/claude/propaganda-buffet-story.jpg')
o=Image.new('RGB',(1640,1440),(90,90,90)); o.paste(a.resize((810,1012),Image.LANCZOS),(0,0)); o.paste(b.resize((810,1440),Image.LANCZOS),(830,0)); o.save('/home/claude/z.jpg',quality=92)
