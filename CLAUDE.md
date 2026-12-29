# Instagram do Prosa Mineira (@prosamineirabr)

Este repositório é PÚBLICO. Nunca guarde aqui chaves, dados de clientes ou funcionários, valores do
restaurante nem conversas. A chave do Instagram fica só em Settings > Secrets, com o nome `IG_TOKEN`.

## Regra principal
Nada é publicado sem o Paulo aprovar aquela arte. Só mude um post para `aprovado` depois do ok dele.

## O que nunca muda
- Letra Anton, em maiúsculas. Cores: vinho, mel e creme. Fundo de azulejo. Logo do Prosa.
- Tudo isso está em `marca/estilo.py`. Outra cor só como exceção, e perguntando antes.

## O que muda em cada post
- A composição. Mantenha o estilo, mas não repita o mesmo desenho trocando só as palavras.
- Os modelos de `marca/modelos.py` são ponto de partida.

## O que o Paulo já recusou
- Copiar a letra de uma arte de referência: dela se tira a ideia, nunca a letra nem as cores.
- Círculo grande como peça principal e talheres em volta. Arte espalhafatosa.
- Prato com cara de IA, cenário escuro e misterioso, foto com muito zoom.
- Frases com "jeito mineiro" ("uai", "ô trem bão"): soam falsas.
- Cara de bistrô, de praça de alimentação ou visual muito claro e clean.
- Vídeo, por enquanto.

## Avisos de horário e feriado
- O maior elemento é o dia. A informação principal vem primeiro; felicitação vai pequena, no fim.
- Só grafismo, sem foto. Confira se o dia da semana bate com a data.
- Escreva "até às 14h", com crase.
- Funcionamento: segunda a sexta, 11h às 14h30; sábado, 11h às 14h; domingo fechado.

## Fotos de comida
- Originais no Google Drive, pasta "Prosa Mineira". Não suba originais para cá.
- IA (Canva) só para retocar a foto real: luz, fundo, tirar pegadores. Não trocar nem inventar comida.
  Compare sempre com a original e avise o que mudou.
- Prato coberto de molho, todo bege ou difícil de reconhecer não vira arte: vai só na legenda.

## Rotina de sábado
1. O Paulo manda de 3 a 4 pratos por dia da semana seguinte.
2. Responda cada um: pronto, foto nova (com o motivo), sem foto ou só legenda.
3. Faltando foto boa, sugira outro prato do mesmo dia.
4. Varie com posts gerais: marmita, clima (confira a previsão), equipe, avisos.
5. Mande as artes para aprovar e só então ponha na fila.

## Fila
Um arquivo por post em `fila/`, por exemplo `2027-01-04-segunda.json`:

    {"imagem": "artes/2027-01-04.jpg", "tipo": "story", "quando": "2027-01-04T10:00:00-03:00", "situacao": "rascunho"}

- `tipo`: `story` (1080x1920, sem legenda) ou `feed` (1080x1350, aceita `legenda`).
- `situacao`: rascunho, aprovado, publicando, publicado, atrasado ou erro.
- Post parado em `publicando`: veja no Instagram se saiu antes de mexer.
- Mais de 2 horas atrasado não é publicado.

## Comandos
- `pip install -r requirements.txt`
- `python3 publicar.py conferir` e `python3 -m unittest discover -s tests`
- Nunca rode `publicar` por conta própria.
