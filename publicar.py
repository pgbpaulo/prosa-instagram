"""Publica no Instagram os posts aprovados da pasta fila/.

python publicar.py conferir   -> valida a fila e, se houver chave, a conta. Não publica.
python publicar.py publicar   -> publica o que está aprovado e na hora.

Antes de publicar, o post é marcado como "publicando" e isso é gravado no GitHub. Se algo
cair no meio, ele NÃO é repetido sozinho: melhor um post a menos do que um post duplicado.
"""
import json
import os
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
SITUACOES = {"rascunho", "aprovado", "publicando", "publicado", "atrasado", "erro"}


class Falha(Exception):
    pass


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
        contas = {eu.get("username"): eu.get("user_id")}
    else:
        # A chave pode ser da Página do Facebook (o "me" é a Página) ou do login unificado.
        try:
            pagina = api("GET", "me", chave, fields="instagram_business_account{id,username}")
            lista = [pagina["instagram_business_account"]] if pagina.get("instagram_business_account") else []
            if not lista:
                print("A chave respondeu, mas sem Instagram ligado à Página.")
        except Falha as e:
            lista = []
            print(f"Primeira consulta à Meta falhou: {e}")
        if not lista:
            lista = api("GET", "me/assigned_instagram_accounts", chave, fields="id,username").get("data", [])
        contas = {c.get("username"): c.get("id") for c in lista}
    if not contas.get(CONTA):
        nomes = ", ".join(f"@{n}" for n in contas if n) or "nenhuma conta"
        raise Falha(f"a chave dá acesso a {nomes}, e não a @{CONTA}")
    return contas[CONTA]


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


def main(modo, agora=None):
    agora = agora or datetime.now(timezone.utc)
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
    if len(sys.argv) != 2 or sys.argv[1] not in ("conferir", "publicar"):
        sys.exit(__doc__)
    try:
        sys.exit(main(sys.argv[1]))
    except Falha as e:
        sys.exit(f"Falha: {e}")
