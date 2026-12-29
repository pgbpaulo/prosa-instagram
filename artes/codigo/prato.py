import sys; sys.path.insert(0,'prosa-instagram')
from marca.modelos import *
from marca.estilo import salvar
salvar(prato_palavras(['Torresmo','Couve','Farofa','Pernil','Feijão','Arroz']),'prato-pernil-feed.jpg')
