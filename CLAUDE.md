# Instagram do Prosa Mineira (@prosamineirabr)

Este repositório é PÚBLICO. Nunca guarde aqui chaves, dados de clientes ou funcionários, valores do
restaurante nem conversas. A chave do Instagram fica só em Settings > Secrets, com o nome `IG_TOKEN`.

## Regra principal
Nada é publicado sem o Paulo aprovar aquela arte. Só mude um post para `aprovado` depois do ok dele.

## Aceite do post
Todo post passa por esta conferência antes de ir para o Paulo. Se não seguir as regras deste arquivo,
corrija ou recuse, mesmo que o pedido seja dele: diga qual regra falhou e o que fazer. A palavra final é dele.

1. **Vale para todo post:** se a foto não serve (escura, tremida, cortada, com pegador na frente,
   travessa vazia), peça para tirar outra e explique como. Se a IA resolver sem mudar o prato, pode usar.
2. **Vale só para post de prato:** se o prato não é instagramável, não peça foto nova dele. Peça para
   criar o post com outro prato e sugira qual, de preferência do mesmo dia.
   - É instagramável quando dá para reconhecer em um segundo, o ingrediente principal aparece e tem cor
     e contraste. Prato coberto de molho ou todo bege não é.
3. **Post que não é de prato** (aviso, marmita, clima, equipe, data comemorativa): a regra 2 não se aplica.
   Se tiver foto, a regra 1 continua valendo.

## O que nunca muda
- Nunca escreva "por quilo" em publicação nenhuma, nem na arte nem na legenda. Regra do Paulo, de 30/12/2026.
  O desenho da balança continua liberado. No rodapé, use "Almoço a partir das 11h".
- Letra Anton, em maiúsculas. Cores: vinho, mel e creme. Logo do Prosa.
- Fundo sempre com grafismo do azulejo, nunca liso. São três pesos, e eles devem se alternar para não cansar:
  - `azulejo`: cheio. Para arte com pouco elemento ou aviso que precisa de força.
  - `azulejo_suave`: cheio e apagado. Para quando o texto é tudo.
  - `azulejo_solto`: peças soltas em traço fino, com respiro. Para foto, desenho grande ou muito texto.
  - Não use o mesmo peso em três posts seguidos. No solto, informe em `livre` onde ficam texto e desenho.
- Linha fresca (`azulejo_fresco`, ou `azulejo_solto` com `cor="verde", destaque=LIMAO, fresco=True`): verde, com folha,
  gota e limão. Só em post de salada, fruta, suco ou calor, e no máximo um por semana, para o vinho seguir sendo a marca.
- Letra à mão (`MAO`, em maiúsculas): só para anotação em cima de foto, como nome de prato com setinha. Nunca no título.
- Tudo isso está em `marca/estilo.py`. Outra cor só como exceção, e perguntando antes.

## Como criar: uma ideia por post
O Paulo recusou arte com cara de IA e de panfleto (foto perfeita, chamada, telefone, horário e endereço juntos).
- Cada post tem uma ideia só, que se entende em um segundo. O resto vai na legenda.
- Procure o que só o Prosa tem: balança, plaquinha escrita à mão, fartura do buffet.
- Assine sempre com o nome ou a logo: a marca ainda não é conhecida a ponto de se esconder.
- Ideias aprovadas: **etiqueta de balança** (`etiqueta`, parada até ele aprovar frase nova) e **prato de palavras** (`prato_palavras`).
- Também aprovada: **buffet anotado**. Foto real do buffet, com seta de cobrinha saindo de cada prato até o nome dele.
  Setas verdes e nomes brancos, sem borda; o que não é do buffet fica desfocado. Só escreva nome de prato confirmado.
- Também aprovada: **situação do dia a dia**. Imagem de algo que todo mundo vive (pia cheia, geladeira vazia, cachorro com
  fome, gato no fogão) e o Prosa como solução. A imagem pode ser de IA ou de banco, porque não é comida nossa: comida, só a
  do restaurante. No máximo uma por semana.
- **Guarde toda arte que o Paulo aprovar, na hora**, em `artes/prontas/` (ou `artes/pendentes/`, se faltar confirmar algo),
  com o código em `artes/codigo/` e uma linha em `artes/LEIA-ME.md`. Só vão para a fila quando ele escolher o dia.
- Também aprovada: **obra de arte com fome** (O Grito, Mona Lisa, O Pensador). Só obra em domínio público e muito conhecida,
  com frase curta. Uma a cada duas ou três semanas.
- Outras ideias aprovadas: pergunta com dois pratos ("As duas.", com a segunda frase ainda por aprovar), termômetro com comida por temperatura e
  soma de ingredientes (repolho + maçã + batata palha). A soma espera uma foto boa do prato: a que temos não serviu.
- Não faça piada com morango. Ideia descartada pelo Paulo.

## A cara do post (o tradicional)
- Frase grande em duas partes, em cores diferentes: a primeira prepara, a segunda resolve ("A louça de hoje / é nossa.").
- Uma imagem só mandando na arte. Foto e cor separadas por uma linha creme.
- Rodapé discreto: uma informação útil à esquerda, logo à direita. Varie ou tire a informação quando não fizer falta.
- Humor de situação que o cliente vive, com frase curta e seca. Melhor quando a piada é sobre ele.

## Fora do tradicional, para variar
De vez em quando (cerca de um em cada quatro posts) saia da receita de propósito. O Paulo pediu essa variação.
- Linha fresca verde. Texto direto em cima da foto, com ela na tela toda. Letra à mão com setinha. Só desenho. Só texto.
- Outras saídas são bem-vindas, mas a primeira de cada tipo vai como teste: avise que é diferente e espere a aprovação.
- Mesmo fora da receita ficam três coisas: letra Anton no título, a logo e pelo menos uma cor da marca.
- Texto sobre foto: escureça só a área do texto e nunca cubra o rosto ou a parte principal da imagem.

## O que muda em cada post
- A composição. Mantenha o estilo, mas não repita o mesmo desenho trocando só as palavras.
- Os modelos de `marca/modelos.py` são ponto de partida.

## O que o Paulo já recusou
- Copiar a letra de uma arte de referência: dela se tira a ideia, nunca a letra nem as cores.
- Círculo grande como peça principal e talheres em volta. Arte espalhafatosa.
- Prato com cara de IA, cenário escuro e misterioso, foto com muito zoom.
- Frases com "jeito mineiro" ("uai", "ô trem bão"): soam falsas.
- Cara de bistrô, de praça de alimentação ou visual muito claro e clean.
- Marmita triste no micro-ondas ("De novo?").
- Foto de banco com gente trabalhando na lavoura ("Quem corre assim..." e "Até a roça para ao meio-dia"). A aprovada mostra
  o morango no pé, sem ninguém em destaque.
- Galo ("Vai de carne") e esquilo ("Peguei só um pouquinho").
- Excesso de bicho. Já há quatro artes (caramelo, gato, mastim e corgi): não crie outras sem ele pedir e poste no máximo uma por mês.
- Vídeo com voz de IA robótica. Vídeo em si está liberado: ele gostou do buffet de saladas (cortes rápidos, frases na letra da marca,
  azulejo se mexendo no fim, narração natural e música). Só crie outro quando ele pedir.

## Avisos de horário e feriado
- O maior elemento é o dia. A informação principal vem primeiro; felicitação vai pequena, no fim.
- Só grafismo, sem foto. Confira se o dia da semana bate com a data.
- Escreva "até às 14h", com crase.
- Funcionamento: segunda a sexta, 11h às 14h30; sábado, 11h às 14h; domingo fechado.

## Fotos de comida
- Originais no Google Drive, pasta "Prosa Mineira". Não suba originais para cá.
- Foto e redesenho por IA (Canva) são liberados onde ajudarem, partindo sempre da foto real do prato.
  O cliente tem de receber o que viu: não troque o prato nem acrescente ingrediente.
  Compare com a original e avise o que mudou.
- Prato que não é instagramável não vira arte (ver "Aceite do post"). Pode ser citado na legenda.

## Foto de banco
- Sem o notebook: ache a foto no Unsplash pela busca da web, abra a página dela com a leitura de páginas, pegue o endereço
  em `images.unsplash.com` e baixe direto. Só serve a que diz "Unsplash License"; "Unsplash+" é paga.
- Com o notebook ligado, o navegador do Paulo deixa ver as fotos antes de escolher (Unsplash e Pexels). É melhor para humor,
  que depende da expressão na foto. As duas licenças são gratuitas para uso comercial.
- Anote o fotógrafo em `artes/LEIA-ME.md`.
- Apague marca que apareça. Não use foto em que alguém pareça criança trabalhando.
- Nunca para comida: comida, só a do restaurante.

## Rotina diária (substitui a lista de sábado)
O Paulo não manda lista. Todo dia, na véspera, proponha **um** post para o dia seguinte e pergunte se ele aprova.
1. Veja `CALENDARIO.md`. Se o dia seguinte tem arte, confira a condição (previsão, prato, dia da semana). Se não tem ou a
   condição falhou, use outra de `artes/prontas/` que não saiu nos últimos 45 dias, ou crie uma nova.
2. Domingo e dia fechado não têm post. Não pergunte nada para esses dias.
3. Mande a imagem com uma pergunta curta: a arte, a hora sugerida e, se houver, um único cuidado. Sem relatório.
4. Se o post depende de um prato, pergunte na mesma mensagem se ele vai ter amanhã. Nunca suponha o cardápio.
5. Aprovou: marque `aprovada` no calendário e ponha na fila como `aprovado`. A chave já existe e o robô está ligado: olha a fila
   a cada 15 minutos, de segunda a sábado, das 8h às 19h. Confira também se o post anterior saiu (`publicado`) e avise se deu erro.
6. Recusou: marque `recusada`, anote o motivo em "O que o Paulo já recusou" se for de gosto e ofereça uma troca, só uma.
7. Não respondeu: não sai. Não cobre; no dia seguinte, pergunte só sobre o próximo.
8. Aviso de horário ou feriado não conta no limite de um: proponha todos os avisos do dia na mesma mensagem, cada um com sua hora.
   Em dia com aviso, a arte comum é opcional.
9. Marque hora só entre 8h e 19h. Antes disso o robô não roda, e o que passa de 2 horas de atraso é descartado.
10. Mantenha pelo menos uma semana planejada à frente. Varie tipo, fundo e peso do azulejo.

## Chave do Instagram
- É a chave da Página antiga do Facebook (a que tem a logo), ligada ao @prosamineirabr. Não vence, mas a Meta pode cancelar.
- Se der erro de acesso, veja se o Paulo ainda administra essa Página e se o Instagram segue ligado a ela.
- Para testar sem publicar, rode o workflow em `conferir`.
- Para trocar a chave sem risco, salve a nova no secret `IG_TOKEN_NOVO` e rode o workflow em `conferir_nova`: só lê, não publica
  nem grava. Diz se ela chega ao @prosamineirabr, se pode publicar e quando vence. Só depois troque o `IG_TOKEN`.
- Teste da chave: a primeira rodada do dia e a primeira da hora que antecede cada post `aprovado` testam a chave, sem publicar, e
  anotam em `chave.json` (`testada_em`, `valida`, `motivo`). O teste antes do post grava a hora mesmo com resultado igual.
  Válida: não testa de novo fora disso. Com problema: testa a cada rodada e só grava quando o resultado muda.
  Motivo "falha de conexão" não quer dizer que a chave caiu. Quem escreve esse arquivo é o robô; não edite à mão.

## Fila
Um arquivo por post em `fila/`, por exemplo `2027-01-04-segunda.json`:

    {"imagem": "artes/2027-01-04.jpg", "tipo": "story", "quando": "2027-01-04T10:00:00-03:00", "situacao": "rascunho"}

- `tipo`: `story` (1080x1920, sem legenda), `feed` (1080x1350, aceita `legenda`) ou `reels` (só vídeo, aceita `legenda`).
- Vídeo: troque `imagem` por `video`, com um MP4 dentro de `artes/videos/`. Serve para `reels` e `story`. `capa_em` (só reels) é o
  momento da capa, em milésimos de segundo. Para sair nos dois lugares, faça dois arquivos de fila: um não segura o outro.
- Antes de aprovar um vídeo, rode o workflow em `testar_video`: a Meta recebe e processa o arquivo, e o robô para antes de publicar.
- `ia`: ponha `true` quando a imagem principal parece foto mas foi gerada por IA (pia, geladeira, cachorro, gato). O Instagram marca como tal.
  Ponha também em vídeo com narração de voz de IA: a regra da Meta pede o aviso nesse caso.
- `situacao`: rascunho, aprovado, publicando, publicado, atrasado ou erro.
- Post parado em `publicando`: veja no Instagram se saiu antes de mexer.
- Mais de 2 horas atrasado não é publicado.

## A fazer
- Montar a primeira grade do feed (1080x1350) com cerca de nove artes aprovadas. O Paulo quer, mas ainda não agora.

## Comandos
- `pip install -r requirements.txt`
- `python3 publicar.py conferir` e `python3 -m unittest discover -s tests`
- Nunca rode `publicar` por conta própria.
