"""Publica no Instagram os posts aprovados da pasta fila/.

python publicar.py conferir   -> valida a fila e, se houver chave, a conta. Não publica.
python publicar.py conferir_nova -> testa a chave IG_TOKEN_NOVO, sem publicar nem gravar nada.
python publicar.py publicar   -> publica o que está aprovado e na hora. Testa a chave na primeira
                             rodada do dia e na hora que antecede cada post (chave.json).

Antes de publicar, o post é marcado como "publicando" e isso é gravado no GitHub. Se algo
cair no meio, ele NÃO é repetido sozinho: melhor um post a menos do que um post duplicado.
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).parent
FILA = RAIZ / "fila"
# A chave da Página ou do login unificado começa com EAA; a do login antigo do Instagram, com IG.
API_UNIFICADO = "https://graph.facebook.com/v26.0"
API_INSTAGRAM = "https://graph.instagram.com/v25.0"
CONTA = "prosamineirabr"
ATRASO_MAXIMO = timedelta(hours=2)
ANTES_DO_POST = timedelta(hours=1)  # a chave é testada de novo quando falta até isso para um post
BRASILIA = timezone(timedelta(hours=-3))
# Códigos em que a Meta está fora do ar ou limitando o uso: não dizem nada sobre a chave.
META_OCUPADA = {1, 2, 4, 17, 32, 341, 613}
SITUACOES = {"rascunho", "aprovado", "publicando", "publicado", "atrasado", "erro"}


class Falha(Exception):
    pass


class SemConta(Falha):
    """Nenhuma consulta achou a conta. Guarda as que falharam e se alguma chegou a responder."""

    def __init__(self, texto, falhas, respondeu):
        super().__init__(texto)
        self.falhas, self.respondeu = falhas, respondeu


def servidor(chave):
    return API_INSTAGRAM if chave.startswith("IG") else API_UNIFICADO


def api(metodo, caminho, chave, **dados):
    corpo = urllib.parse.urlencode(dados)
    url = f"{servidor(chave)}/{caminho}" + (f"?{corpo}" if metodo == "GET" and corpo else "")
    req = urllib.request.Request(url, method=metodo, data=corpo.encode() if metodo == "POST" else None)
    req.add_header("Authorization", f"Bearer {chave}")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise Falha(f"API respondeu {e.code}: {e.read().decode(errors='replace').replace(chave, '***')[:400]}") from None
    except urllib.error.URLError as e:
        raise Falha(f"sem conexão com a API: {e.reason}") from None


def ler_fila():
    return [(p, json.loads(p.read_text("utf-8"))) for p in sorted(FILA.glob("*.json"))]


def problemas(post):
    e = []
    if post.get("situacao") not in SITUACOES:
        e.append(f"situação inválida: {post.get('situacao')}")
    if post.get("tipo") not in ("story", "feed"):
        e.append("tipo precisa ser story ou feed")
    try:
        if datetime.fromisoformat(post["quando"]).tzinfo is None:
            e.append("quando precisa ter fuso, ex.: 2027-01-04T10:00:00-03:00")
    except (KeyError, TypeError, ValueError):
        e.append("quando inválido")
    img = (RAIZ / str(post.get("imagem", ""))).resolve()
    if RAIZ.resolve() / "artes" not in img.parents or not img.is_file():
        e.append("imagem precisa existir dentro de artes/")
    elif img.read_bytes()[:3] != b"\xff\xd8\xff":
        e.append("imagem precisa ser JPEG")
    if post.get("tipo") == "story" and post.get("legenda"):
        e.append("story não leva legenda")
    return e


def decidir(post, agora):
    if post["situacao"] != "aprovado":
        return "ignorar"
    quando = datetime.fromisoformat(post["quando"])
    if agora < quando:
        return "esperar"
    return "atrasado" if agora - quando > ATRASO_MAXIMO else "publicar"


def git(*args):
    return subprocess.run(["git", *args], cwd=RAIZ, check=True, capture_output=True, text=True).stdout.strip()


def gravar(caminho, post, recado):
    caminho.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", "utf-8")
    git("add", str(caminho))
    git("commit", "-m", recado)
    git("push")


def endereco(imagem):
    repo = os.environ["GITHUB_REPOSITORY"]
    return f"https://raw.githubusercontent.com/{repo}/{git('rev-parse', 'HEAD')}/{urllib.parse.quote(imagem)}"


def conta(chave):
    if servidor(chave) == API_INSTAGRAM:
        eu = api("GET", "me", chave, fields="user_id,username")
        if eu.get("username") == CONTA and eu.get("user_id"):
            return eu["user_id"]
        raise Falha(f"a chave dá acesso a @{eu.get('username')}, e não a @{CONTA}")
    # Cada tipo de chave acha o Instagram por um caminho: a da Página, no próprio "me"; a de usuário ou de
    # usuário do sistema, nas Páginas dela; e, se o Instagram foi atribuído direto, na última consulta.
    ligado = "instagram_business_account{id,username}"
    consultas = (("me", ligado, lambda r: [r]),
                 ("me/accounts", f"name,{ligado}", lambda r: r.get("data", [])),
                 ("me/assigned_instagram_accounts", "id,username",
                  lambda r: [{"instagram_business_account": c} for c in r.get("data", [])]))
    respostas, falhas = [], []
    for caminho, campos, itens in consultas:
        try:
            achados = itens(api("GET", caminho, chave, fields=campos))
        except (Falha, OSError) as e:
            falhas.append(e)
            respostas.append(f"{caminho}: {e if isinstance(e, Falha) else 'sem conexão com a API'}")
            continue
        contas = {c.get("username"): c.get("id") for c in (i.get("instagram_business_account") for i in achados) if c}
        if contas.get(CONTA):
            return contas[CONTA]
        nomes = ", ".join(f"@{n}" for n in contas if n)
        respostas.append(f"{caminho}: respondeu {len(achados)} item(ns), " + (f"com {nomes}" if nomes else "sem Instagram"))
    raise SemConta(f"nenhuma consulta achou @{CONTA}\n  " + "\n  ".join(respostas), falhas, len(falhas) < len(consultas))


def data(segundos):
    return datetime.fromtimestamp(segundos, BRASILIA).strftime("%d/%m/%Y") if segundos else "nunca"


def conferir_nova():
    """Testa a chave IG_TOKEN_NOVO só com leitura. Não olha a fila, não publica e não grava nada."""
    chave = os.environ.get("IG_TOKEN_NOVO", "").strip()
    if not chave:
        print("O secret IG_TOKEN_NOVO não existe no GitHub ou está vazio. Nada foi testado.")
        return 1
    conta(chave)
    print(f"Chave nova chega ao @{CONTA}.")
    if servidor(chave) == API_INSTAGRAM:
        print("É uma chave do login do Instagram: não dá para ler as permissões e o vencimento por aqui.")
        return 1
    try:
        info = api("GET", "debug_token", chave, input_token=chave).get("data", {})
        permissoes = info.get("scopes")
        if "expires_at" in info:
            print(f"Vence: {data(info['expires_at'])}.")
        else:
            print("Vence: a Meta não informou.")
        if info.get("data_access_expires_at"):
            print(f"Acesso aos dados vence: {data(info['data_access_expires_at'])}.")
    except (Falha, OSError) as e:
        print(f"Vence: não consegui ler ({e if isinstance(e, Falha) else 'sem conexão com a API'}).")
        permissoes = None
    if permissoes is None:
        try:
            permissoes = [i.get("permission") for i in api("GET", "me/permissions", chave).get("data", [])
                          if i.get("status") == "granted"]
        except (Falha, OSError) as e:
            print(f"Permissões: não consegui ler ({e if isinstance(e, Falha) else 'sem conexão com a API'}).")
            return 1
    if "instagram_content_publish" not in permissoes:
        print("FALTA a permissão instagram_content_publish: com esta chave o robô não publica.")
        return 1
    print("Tem a permissão instagram_content_publish. Chave nova aprovada no teste.")
    return 0


def enviar(post, chave, ig, url, pausa=60):
    dados = {"image_url": url}
    if post["tipo"] == "story":
        dados["media_type"] = "STORIES"
    elif post.get("legenda"):
        dados["caption"] = post["legenda"]
    if post.get("ia"):
        dados["is_ai_generated"] = "true"
    caixa = api("POST", f"{ig}/media", chave, **dados)["id"]
    for tentativa in range(6):
        estado = api("GET", caixa, chave, fields="status_code").get("status_code")
        if estado == "FINISHED":
            return api("POST", f"{ig}/media_publish", chave, creation_id=caixa)["id"]
        if estado in ("ERROR", "EXPIRED"):
            raise Falha(f"o Instagram recusou a imagem ({estado})")
        if tentativa < 5:
            time.sleep(pausa)
    raise Falha("o Instagram não terminou de processar a imagem em 5 minutos")


def motivo_da_falha(erro):
    """Frase curta e segura para o repositório público: nunca leva a chave nem o texto da Meta."""
    if isinstance(erro, SemConta):
        motivos = [motivo_da_falha(f) for f in erro.falhas]
        conexao = next((m for m in motivos if m.startswith("falha de conexão")), None)
        return conexao or (f"a chave funciona, mas não chega ao @{CONTA}" if erro.respondeu else motivos[0])
    texto = str(erro)
    http = re.match(r"API respondeu (\d+)", texto)
    if http:
        codigo = re.search(r'"code":\s*(\d+)', texto)
        qual = f"código {codigo[1]}" if codigo else f"HTTP {http[1]}"
        if int(http[1]) >= 500 or (codigo and int(codigo[1]) in META_OCUPADA):
            return f"falha de conexão: a Meta não atendeu ({qual}); não indica problema na chave"
        return f"chave recusada pela Meta ({qual})"
    if isinstance(erro, Falha) and texto.startswith("a chave dá acesso"):
        return f"a chave funciona, mas não chega ao @{CONTA}"
    return "falha de conexão: não consegui falar com a Meta; não indica problema na chave"


def post_chegando(agora, testada):
    """Há post aprovado para a próxima hora, e o último teste da chave foi antes dessa hora começar?"""
    for _, post in ler_fila():
        if post.get("situacao") == "aprovado" and not problemas(post):
            quando = datetime.fromisoformat(post["quando"])
            if testada < quando - ANTES_DO_POST <= agora < quando:
                return True
    return False


def testar_chave(agora):
    """Testa a chave na primeira rodada do dia e na hora antes de cada post, e anota em chave.json.
    Não publica e nunca derruba a rodada."""
    try:
        arquivo, hoje = RAIZ / "chave.json", agora.astimezone(BRASILIA)
        try:
            antes = json.loads(arquivo.read_text("utf-8"))
            testada = datetime.fromisoformat(antes["testada_em"]).astimezone(BRASILIA)
            if testada.date() != hoje.date():
                antes = {}
        except (OSError, ValueError, KeyError, TypeError):
            antes = {}
        chegando = bool(antes) and post_chegando(hoje, testada)
        if antes.get("valida") is True and not chegando:
            return
        chave, motivo = os.environ.get("IG_TOKEN", ""), ""
        if not chave:
            motivo = "falta a chave IG_TOKEN no GitHub"
        else:
            try:
                conta(chave)
            except Exception as e:
                motivo = motivo_da_falha(e)
        agora_ficou = {"valida": not motivo, "motivo": motivo}
        print(f"Teste da chave: {motivo or 'válida'}.")
        # Resultado repetido só é gravado antes de um post: a hora anotada mostra que o teste rodou.
        if antes and not chegando and {k: antes.get(k) for k in agora_ficou} == agora_ficou:
            return
        gravar(arquivo, {"testada_em": hoje.isoformat(timespec="seconds")} | agora_ficou,
               f"Teste da chave: {'válida' if not motivo else 'com problema'}")
    except Exception as e:
        print(f"Não consegui anotar o teste da chave ({type(e).__name__}). Tento na próxima rodada.")


def main(modo, agora=None):
    agora = agora or datetime.now(timezone.utc)
    if modo == "conferir_nova":
        return conferir_nova()
    if modo != "publicar":
        return rodar(modo, agora)
    # O teste vem sempre depois da fila, para não atrapalhar um post. Se o git falhar no meio da fila,
    # não há teste: um novo envio poderia levar junto uma marca "publicando" que não chegou ao GitHub.
    try:
        saida = rodar(modo, agora)
    except Falha:
        testar_chave(agora)
        raise
    testar_chave(agora)
    return saida


def rodar(modo, agora):
    chave = os.environ.get("IG_TOKEN", "")
    fila, ruim = ler_fila(), False
    for p, post in fila:
        for e in problemas(post):
            ruim = True
            print(f"{p.name}: {e}")
        if post.get("situacao") == "publicando":
            ruim = True
            print(f"{p.name}: parou no meio. Veja no Instagram se saiu antes de mexer.")
    if modo == "conferir":
        print(f"{len(fila)} post(s) na fila.")
        if chave:
            conta(chave)
            print(f"Chave válida para @{CONTA}.")
        else:
            print("Ainda sem chave do Instagram.")
        return 1 if ruim else 0

    ig = None
    for p, post in fila:
        if problemas(post):
            continue
        acao = decidir(post, agora)
        if acao == "atrasado":
            post["situacao"] = "atrasado"
            gravar(p, post, f"Post atrasado, não publicado: {p.stem}")
            print(f"{p.name}: passou da hora, não publiquei.")
            ruim = True
        elif acao == "publicar":
            ig = ig or conta(chave)
            post["situacao"] = "publicando"
            gravar(p, post, f"Publicando: {p.stem}")
            try:
                post["id_instagram"] = enviar(post, chave, ig, endereco(post["imagem"]))
                post["situacao"] = "publicado"
            except Falha as e:
                post["situacao"], post["erro"] = "erro", str(e)
                ruim = True
            gravar(p, post, f"{post['situacao'].capitalize()}: {p.stem}")
            print(f"{p.name}: {post['situacao']} {post.get('erro', '')}")
    return 1 if ruim else 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("conferir", "conferir_nova", "publicar"):
        sys.exit(__doc__)
    try:
        sys.exit(main(sys.argv[1]))
    except Falha as e:
        sys.exit(f"Falha: {e}")
