import sys; sys.path.insert(0,'/home/claude/prosa-instagram')
from marca.modelos import *; from marca.estilo import salvar
R='Seg a sáb · a partir das 11h · dentro do Ceasinha do Morango'
a=etiqueta('Sua fome',(('Peso','O que couber'),('Validade','Até às 14h'),('Origem','Bom Repouso')),R,('Fome a gente','mata por quilo'))
b=prato_palavras(['Torresmo','Couve','Farofa','Maminha','Feijão','Arroz'])
c=etiqueta('Filé mignon',(('Peso','Você escolhe'),('Dia','Sábado'),('Horário','11h às 14h')),'Dentro do Ceasinha do Morango',foto='/home/claude/canva/ia-file.jpg',formato='story',larg=640,y=1165,giro=-4,alt_foto=1330)
salvar(c,'/home/claude/file-etiqueta-story.jpg')
o=Image.new('RGB',(1900,1000),(90,90,90))
for i,(q,w) in enumerate(((a,650),(b,650),(c,562))): o.paste(q.resize((w,round(w*q.height/q.width)),Image.LANCZOS),(i*664,0))
o.save('/home/claude/z.jpg',quality=92)
salvar(a,'/home/claude/ideia-1-etiqueta.jpg'); salvar(b,'/home/claude/ideia-2-prato.jpg')
