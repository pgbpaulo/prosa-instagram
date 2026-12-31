import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent.parent))
import publicar as p

AGORA = datetime(2027, 1, 4, 13, 0, tzinfo=timezone.utc)


class Testes(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.r = Path(t.name)
        (self.r / "fila").mkdir()
        (self.r / "artes").mkdir()
        (self.r / "artes/a.jpg").write_bytes(b"\xff\xd8\xff\xe0")
        self.gits, self.chamadas, self.usuario, self.estado = [], [], "prosamineirabr", "FINISHED"
        self.pagina = "erro"
        for alvo, novo in ((mock.patch.multiple(p, RAIZ=self.r, FILA=self.r / "fila", git=self.git, api=self.api), None),
                           (mock.patch.dict("os.environ", {"IG_TOKEN": "x", "GITHUB_REPOSITORY": "a/b"}), None)):
            alvo.start()
            self.addCleanup(alvo.stop)

    def git(self, *a):
        self.gits.append(a)
        return "abc"

    def api(self, metodo, caminho, chave, **d):
        self.chamadas.append((metodo, caminho, d))
        if caminho == "me" and "instagram_business_account" in d["fields"]:
            if self.pagina == "erro":
                raise p.Falha("campo não existe")
            return {"id": "77"} | ({"instagram_business_account": {"id": "1", "username": self.usuario}} if self.pagina else {})
        if caminho == "me":
            return {"user_id": "1", "username": self.usuario}
        if caminho == "me/assigned_instagram_accounts":
            return {"data": [{"id": "9", "username": "outra"}, {"id": "1", "username": self.usuario}]}
        if caminho == "1/media":
            # a marca "publicando" já tem de estar gravada antes do primeiro envio
            self.assertEqual(self.ler()["situacao"], "publicando")
            self.assertIn(("push",), self.gits)
            return {"id": "c"}
        return {"status_code": self.estado} if caminho == "c" else {"id": "m"}

    def post(self, **k):
        d = dict(imagem="artes/a.jpg", tipo="story", quando=AGORA.isoformat(), situacao="aprovado") | k
        (self.r / "fila/x.json").write_text(json.dumps(d))

    def ler(self):
        return json.loads((self.r / "fila/x.json").read_text())

    def enviados(self):
        return [c for c in self.chamadas if c[0] == "POST"]

    def test_publica_uma_vez_so(self):
        self.post()
        self.assertEqual(p.main("publicar", AGORA), 0)
        self.assertEqual(self.ler()["situacao"], "publicado")
        self.assertEqual(self.enviados()[0][2]["media_type"], "STORIES")
        n = len(self.enviados())
        p.main("publicar", AGORA)
        self.assertEqual(len(self.enviados()), n)

    def test_nao_publica_o_que_nao_deve(self):
        casos = [dict(situacao=s) for s in ("rascunho", "publicando", "publicado", "erro", "atrasado")]
        casos += [dict(quando=(AGORA + timedelta(minutes=1)).isoformat()), dict(quando=(AGORA - timedelta(hours=3)).isoformat()),
                  dict(imagem="../fora.jpg"), dict(quando="2027-01-04T10:00:00"), dict(legenda="oi")]
        for c in casos:
            with self.subTest(c):
                self.post(**c)
                p.main("publicar", AGORA)
                self.assertEqual(self.enviados(), [])

    def test_conta_errada(self):
        self.usuario = "paulobarbosa"
        self.post()
        with self.assertRaises(p.Falha):
            p.main("publicar", AGORA)
        self.assertEqual(self.enviados(), [])
        self.assertEqual(self.ler()["situacao"], "aprovado")

    def test_login_antigo_e_novo(self):
        self.assertIn("graph.facebook.com", p.servidor("EAAx"))
        self.assertIn("graph.instagram.com", p.servidor("IGAAx"))
        for chave in ("EAAx", "IGAAx"):
            self.assertEqual(p.conta(chave), "1")

    def test_chave_da_pagina(self):
        self.pagina = "ligada"
        self.assertEqual(p.conta("EAAx"), "1")
        self.assertEqual([c[1] for c in self.chamadas], ["me"])
        self.usuario = "outra"
        with self.assertRaises(p.Falha):
            p.conta("EAAx")

    def test_avisa_imagem_de_ia(self):
        self.post(ia=True)
        p.main("publicar", AGORA)
        self.assertEqual(self.enviados()[0][2]["is_ai_generated"], "true")

    def test_erro_nao_repete(self):
        self.estado = "ERROR"
        self.post()
        self.assertEqual(p.main("publicar", AGORA), 1)
        self.assertEqual(self.ler()["situacao"], "erro")

    def test_conferir_nunca_publica(self):
        self.post()
        self.assertEqual(p.main("conferir", AGORA), 0)
        self.assertEqual(self.enviados(), [])


    # Vídeo: Reels e Stories

    def video(self, ordem=(b"ftyp", b"moov", b"mdat"), **k):
        """Põe um vídeo na fila e troca a API por uma que segue `self.estados`, um por consulta."""
        (self.r / "artes/v.mp4").write_bytes(b"".join((12).to_bytes(4, "big") + t + b"abcd" for t in ordem))
        d = dict(video="artes/v.mp4", tipo="reels", quando=AGORA.isoformat(), situacao="aprovado") | k
        (self.r / "fila/x.json").write_text(json.dumps(d))

    def meta(self, *estados):
        """Cada estado é um status_code ou uma falha; o último se repete."""
        fila = list(estados)

        def api(metodo, caminho, chave, **d):
            if caminho != "c":
                return self.api(metodo, caminho, chave, **d)
            self.chamadas.append((metodo, caminho, d))
            v = fila.pop(0) if len(fila) > 1 else fila[0]
            if isinstance(v, Exception):
                raise v
            return {"status_code": v, "status": "Error: 2207026"} if v == "ERROR" else {"status_code": v}
        pilha = contextlib.ExitStack()
        pilha.enter_context(mock.patch.object(p, "api", api))
        self.dormiu = pilha.enter_context(mock.patch.object(p.time, "sleep"))
        return pilha

    def caminhos(self):
        return [c[1] for c in self.enviados()]

    def test_reels_publica_uma_vez_depois_de_pronto(self):
        self.video(legenda="oi", capa_em=1500, ia=True)
        with self.meta("IN_PROGRESS", "IN_PROGRESS", "FINISHED"):
            self.assertEqual(p.main("publicar", AGORA), 0)
            p.main("publicar", AGORA + timedelta(minutes=15))
        self.assertEqual(self.enviados()[0][2], {
            "video_url": "https://raw.githubusercontent.com/a/b/abc/artes/v.mp4", "caption": "oi", "media_type": "REELS",
            "share_to_feed": "true", "thumb_offset": "1500", "is_ai_generated": "true"})
        self.assertEqual((self.caminhos(), self.dormiu.call_count), (["1/media", "1/media_publish"], 2))
        self.assertEqual((self.ler()["situacao"], self.ler()["id_instagram"]), ("publicado", "m"))

    def test_story_de_video(self):
        self.video(tipo="story")
        with self.meta("FINISHED"):
            self.assertEqual(p.main("publicar", AGORA), 0)
        self.assertEqual(self.enviados()[0][2], {
            "video_url": "https://raw.githubusercontent.com/a/b/abc/artes/v.mp4", "media_type": "STORIES"})
        self.assertEqual(self.ler()["situacao"], "publicado")

    def test_video_demorado_nao_publica_nem_repete(self):
        self.video()
        with self.meta("IN_PROGRESS"):
            self.assertEqual(p.main("publicar", AGORA), 1)
            p.main("publicar", AGORA + timedelta(minutes=15))
        self.assertEqual((self.caminhos(), self.dormiu.call_count), (["1/media"], 10))
        self.assertEqual((self.ler()["situacao"], self.ler()["erro"]),
                         ("erro", "o Instagram não terminou de processar o vídeo em 10 minutos"))

    def test_video_recusado(self):
        self.video()
        with self.meta("IN_PROGRESS", "ERROR"):
            self.assertEqual(p.main("publicar", AGORA), 1)
        self.assertEqual(self.caminhos(), ["1/media"])
        self.assertEqual(self.ler()["erro"], "o Instagram recusou o vídeo (ERROR: Error: 2207026)")

    def test_meta_piscou_durante_a_espera(self):
        self.video()
        with self.meta(p.Falha("sem conexão com a API: x"), TimeoutError(), p.Falha("API respondeu 503: x"), "FINISHED"):
            self.assertEqual(p.main("publicar", AGORA), 0)
        self.assertEqual((self.ler()["situacao"], self.caminhos()), ("publicado", ["1/media", "1/media_publish"]))

    def test_chave_recusada_durante_a_espera_para_na_hora(self):
        self.video()
        with self.meta(p.Falha('API respondeu 400: {"error":{"code":190}}')):
            self.assertEqual(p.main("publicar", AGORA), 1)
        self.assertEqual((self.ler()["situacao"], self.dormiu.call_count, self.caminhos()), ("erro", 0, ["1/media"]))

    def test_reels_e_story_nao_dependem_um_do_outro(self):
        for ruim, bom in (("REELS", "s"), ("STORIES", "x")):
            with self.subTest(ruim):
                self.video()
                (self.r / "fila/s.json").write_text(json.dumps(self.ler() | {"tipo": "story"}))
                foram = []

                def enviar(post, *a, **k):
                    tipo = "STORIES" if post["tipo"] == "story" else "REELS"
                    foram.append(tipo)
                    if tipo == ruim:
                        raise p.Falha("recusado")
                    return "m"
                with mock.patch.object(p, "enviar", enviar):
                    self.assertEqual(p.main("publicar", AGORA), 1)
                    p.main("publicar", AGORA + timedelta(minutes=15))
                self.assertEqual(sorted(foram), ["REELS", "STORIES"])
                self.assertEqual(json.loads((self.r / f"fila/{bom}.json").read_text())["situacao"], "publicado")

    def test_video_errado_nao_sai(self):
        casos = [dict(ordem=(b"ftyp", b"mdat", b"moov")), dict(ordem=(b"moov", b"mdat")), dict(ordem=()), dict(tipo="feed"),
                 dict(imagem="artes/a.jpg"), dict(video="artes/a.jpg"), dict(video="../v.mp4"), dict(tipo="story", legenda="oi"),
                 dict(tipo="story", capa_em=1), dict(capa_em="1"), dict(legenda="a" * 2201),
                 dict(quando=(AGORA - timedelta(hours=3)).isoformat()), dict(situacao="rascunho")]
        with self.meta("FINISHED"):
            for c in casos:
                with self.subTest(c):
                    self.video(**c)
                    p.main("publicar", AGORA)
                    self.assertEqual(self.enviados(), [])
        self.post(tipo="reels")
        self.assertTrue(p.problemas(self.ler()))

    def test_testar_video_nunca_publica_nem_grava(self):
        for situacao in ("rascunho", "aprovado"):
            for estado, codigo in (("FINISHED", 0), ("ERROR", 1), ("IN_PROGRESS", 1)):
                with self.subTest((situacao, estado)):
                    self.chamadas.clear()
                    self.video(situacao=situacao)
                    antes = self.ler()
                    # a API de teste cobra a marca "publicando"; aqui ela não pode existir
                    with self.meta(estado), mock.patch.object(p, "criar", return_value="c") as criar:
                        self.assertEqual(p.main("testar_video", AGORA), codigo)
                    self.assertEqual((criar.call_count, self.enviados()), (1, []))
                    self.assertEqual((self.ler(), self.pushes(), (self.r / "chave.json").exists()), (antes, 0, False))

    def test_testar_video_ignora_o_que_ja_saiu(self):
        for situacao in ("publicado", "publicando", "erro", "atrasado"):
            self.video(situacao=situacao)
            self.assertEqual(p.main("testar_video", AGORA), 1)
        self.post()
        self.assertEqual(p.main("testar_video", AGORA), 1)
        self.assertEqual(self.enviados(), [])

    # Teste diário da chave (chave.json)

    def chave(self):
        return json.loads((self.r / "chave.json").read_text())

    def pushes(self):
        return self.gits.count(("push",))

    def rodar_com(self, falha, agora=AGORA):
        with mock.patch.object(p, "conta", side_effect=falha, return_value="1") as c:
            p.main("publicar", agora)
        return c.call_count

    def test_chave_primeira_do_dia_valida(self):
        self.assertEqual(p.main("publicar", AGORA), 0)
        self.assertEqual(self.chave(), {"testada_em": "2027-01-04T10:00:00-03:00", "valida": True, "motivo": ""})
        self.assertEqual((self.pushes(), self.enviados()), (1, []))

    def test_chave_valida_nao_testa_de_novo_no_dia(self):
        self.assertEqual(self.rodar_com(None), 1)
        # 23h de Brasília já é dia 5 em UTC, mas ainda é o mesmo dia aqui
        self.assertEqual(self.rodar_com(None, AGORA + timedelta(hours=13)), 0)
        self.assertEqual(self.pushes(), 1)
        self.assertEqual(self.rodar_com(None, AGORA + timedelta(days=1)), 1)
        self.assertEqual(self.pushes(), 2)

    def test_chave_invalida_grava_so_quando_muda(self):
        recusa = p.Falha('API respondeu 400: {"error":{"message":"SEGREDO da conta","type":"OAuthException","code":190}}')
        for i in range(3):
            self.assertEqual(self.rodar_com(recusa, AGORA + timedelta(minutes=15 * i)), 1)
        self.assertEqual(self.pushes(), 1)
        self.assertEqual((self.chave()["valida"], self.chave()["motivo"]), (False, "chave recusada pela Meta (código 190)"))
        self.assertNotIn("SEGREDO", (self.r / "chave.json").read_text())
        self.rodar_com(None, AGORA + timedelta(hours=1))
        self.assertEqual((self.chave()["valida"], self.chave()["motivo"], self.pushes()), (True, "", 2))
        self.assertEqual(self.rodar_com(None, AGORA + timedelta(hours=2)), 0)

    # Teste da chave na hora antes de cada post. AGORA é 10h em Brasília.

    def as_(self, hora, minuto=0):
        return AGORA + timedelta(hours=hora - 10, minutes=minuto)

    def fila(self, *posts):
        for i, k in enumerate(posts):
            d = dict(imagem="artes/a.jpg", tipo="story", situacao="aprovado") | k
            (self.r / f"fila/p{i}.json").write_text(json.dumps(d | {"quando": d["quando"].isoformat()}))

    def rodadas(self, falha, de, ate):
        """Roda a cada 15 minutos, como o robô, e devolve as horas em que a chave foi testada."""
        horas, t = [], de
        while t <= ate:
            if self.rodar_com(falha, t):
                horas.append(t.astimezone(p.BRASILIA).strftime("%H:%M"))
            t += timedelta(minutes=15)
        return horas

    def test_chave_uma_vez_na_hora_antes_do_post(self):
        self.fila(dict(quando=self.as_(14)))
        self.assertEqual(self.rodadas(None, self.as_(8), self.as_(13, 45)), ["08:00", "13:00"])
        # o resultado se repetiu, mas a hora do novo teste ficou gravada
        self.assertEqual(self.chave(), {"testada_em": "2027-01-04T13:00:00-03:00", "valida": True, "motivo": ""})
        self.assertEqual((self.pushes(), self.enviados()), (2, []))

    def test_chave_rodada_atrasada_ainda_testa_antes_do_post(self):
        self.fila(dict(quando=self.as_(14)))
        self.rodar_com(None, self.as_(8))
        self.assertEqual(self.rodar_com(None, self.as_(12, 59)), 0)
        self.assertEqual(self.rodar_com(None, self.as_(13, 22)), 1)
        self.assertEqual(self.rodar_com(None, self.as_(13, 37)), 0)

    def test_chave_dois_posts_no_mesmo_dia(self):
        self.fila(dict(quando=self.as_(11)), dict(quando=self.as_(14)))
        with mock.patch.object(p, "enviar", return_value="m"):
            horas = self.rodadas(None, self.as_(8), self.as_(13, 45))
        # às 11h a chave é usada para publicar, não é teste
        self.assertEqual(horas, ["08:00", "10:00", "11:00", "13:00"])
        self.assertEqual(self.chave()["testada_em"], "2027-01-04T13:00:00-03:00")

    def test_chave_dois_posts_na_mesma_hora_um_teste_so(self):
        self.fila(dict(quando=self.as_(14)), dict(quando=self.as_(14)))
        self.assertEqual(self.rodadas(None, self.as_(8), self.as_(13, 45)), ["08:00", "13:00"])

    def test_chave_post_cedo_basta_o_teste_do_dia(self):
        self.fila(dict(quando=self.as_(8, 30)))
        self.assertEqual(self.rodadas(None, self.as_(8), self.as_(8, 15)), ["08:00"])

    def test_chave_so_post_aprovado_e_certo_pede_teste(self):
        amanha = self.as_(14) + timedelta(days=1)
        for k in (dict(situacao="rascunho"), dict(situacao="publicado"), dict(imagem="../fora.jpg"), dict(quando=amanha)):
            with self.subTest(k):
                (self.r / "chave.json").unlink(missing_ok=True)
                self.fila(dict(quando=self.as_(14)) | k)
                self.assertEqual(self.rodadas(None, self.as_(8), self.as_(13, 45)), ["08:00"])

    def test_chave_ruim_antes_do_post(self):
        self.fila(dict(quando=self.as_(14)))
        self.rodar_com(None, self.as_(8))
        recusa = p.Falha('API respondeu 400: {"error":{"message":"SEGREDO","code":190}}')
        # tenta a cada rodada, mas o resultado igual não é gravado de novo
        self.assertEqual(self.rodadas(recusa, self.as_(12, 45), self.as_(13, 45)), ["13:00", "13:15", "13:30", "13:45"])
        self.assertEqual(self.chave(), {"testada_em": "2027-01-04T13:00:00-03:00", "valida": False,
                                        "motivo": "chave recusada pela Meta (código 190)"})
        self.assertEqual(self.pushes(), 2)

    def test_chave_ruim_desde_cedo_anota_a_hora_antes_do_post(self):
        self.fila(dict(quando=self.as_(14)))
        self.rodadas(p.Falha("API respondeu 400: x"), self.as_(8), self.as_(13, 45))
        self.assertEqual((self.chave()["testada_em"], self.pushes()), ("2027-01-04T13:00:00-03:00", 2))

    def test_chave_ruim_no_teste_nao_impede_o_post(self):
        self.fila(dict(quando=self.as_(14)))
        self.rodadas(p.Falha("API respondeu 400: x"), self.as_(8), self.as_(13, 45))
        with mock.patch.object(p, "enviar", return_value="m"):
            self.rodar_com(None, self.as_(14))
        self.assertEqual(json.loads((self.r / "fila/p0.json").read_text())["situacao"], "publicado")

    def test_chave_falha_de_conexao(self):
        for erro in (p.Falha("sem conexão com a API: x"), TimeoutError("x"), p.Falha("API respondeu 503: fora"),
                     p.Falha('API respondeu 400: {"error":{"code":4}}')):
            with self.subTest(erro):
                (self.r / "chave.json").unlink(missing_ok=True)
                self.rodar_com(erro)
                self.assertFalse(self.chave()["valida"])
                self.assertTrue(self.chave()["motivo"].startswith("falha de conexão"))

    def test_chave_arquivo_estragado(self):
        (self.r / "chave.json").write_text("[]")
        p.main("publicar", AGORA)
        self.assertTrue(self.chave()["valida"])

    def test_chave_nao_atrapalha_publicacao(self):
        self.post()
        with mock.patch.object(p, "testar_chave", side_effect=AssertionError) as t:
            with mock.patch.object(p, "enviar", side_effect=lambda *a, **k: self.assertFalse(t.called) or "m"):
                with self.assertRaises(AssertionError):
                    p.main("publicar", AGORA)
        self.assertEqual(self.ler()["situacao"], "publicado")

    def test_chave_erro_ao_gravar_nao_derruba(self):
        real = p.gravar

        def gravar(caminho, *a):
            if caminho.name == "chave.json":
                raise subprocess.CalledProcessError(1, "git")
            real(caminho, *a)

        self.post()
        with mock.patch.object(p, "gravar", gravar):
            self.assertEqual(p.main("publicar", AGORA), 0)
            n = len(self.enviados())
            self.assertEqual(p.main("publicar", AGORA), 0)
        self.assertEqual((self.ler()["situacao"], len(self.enviados())), ("publicado", n))

    def test_chave_nao_testa_se_o_git_falhou_na_fila(self):
        self.post()
        with mock.patch.object(p, "gravar", side_effect=subprocess.CalledProcessError(1, "git")), \
                mock.patch.object(p, "testar_chave") as t, self.assertRaises(subprocess.CalledProcessError):
            p.main("publicar", AGORA)
        t.assert_not_called()
        self.assertEqual(self.enviados(), [])

    def test_chave_conferir_nao_grava(self):
        p.main("conferir", AGORA)
        self.assertFalse((self.r / "chave.json").exists())
        self.assertEqual(self.pushes(), 0)

    # Chave de usuário do sistema: "me" dá erro e o Instagram vem pela Página

    def com_respostas(self, **r):
        """Troca a API: cada caminho responde o que foi dado; o resto falha como na Meta."""
        def api(metodo, caminho, chave, **d):
            self.chamadas.append((metodo, caminho, d))
            v = r.get(caminho.replace("/", "_"), p.Falha('API respondeu 400: {"error":{"code":100}}'))
            if isinstance(v, Exception):
                raise v
            return v
        return mock.patch.object(p, "api", api)

    SISTEMA = {"data": [{"name": "Outra"}, {"name": "Prosa", "instagram_business_account": {"id": "1", "username": "prosamineirabr"}}]}

    def nova(self, valor="EAAnova", **r):
        saida = io.StringIO()
        with mock.patch.dict("os.environ", {"IG_TOKEN_NOVO": valor}), self.com_respostas(**r), contextlib.redirect_stdout(saida):
            codigo = p.main("conferir_nova", AGORA)
        # nunca publica, nunca grava, nunca mostra a chave
        self.assertEqual((self.enviados(), self.gits, (self.r / "chave.json").exists()), ([], [], False))
        self.assertNotIn("EAAnova", saida.getvalue())
        return codigo, saida.getvalue()

    def test_usuario_do_sistema_acha_pela_pagina(self):
        with self.com_respostas(me_accounts=self.SISTEMA):
            self.assertEqual(p.conta("EAAx"), "1")
        self.assertEqual([c[1] for c in self.chamadas], ["me", "me/accounts"])

    def test_consulta_que_falha_nao_impede_a_seguinte(self):
        atribuido = {"data": [{"id": "1", "username": "prosamineirabr"}]}
        for falha in (p.Falha("x"), TimeoutError()):
            with self.com_respostas(me=falha, me_accounts=falha, me_assigned_instagram_accounts=atribuido):
                self.assertEqual(p.conta("EAAx"), "1")

    def test_sem_conta_mostra_cada_resposta(self):
        with self.com_respostas(me_accounts={"data": [{"name": "Prosa"}]}, me_assigned_instagram_accounts={"data": []}):
            with self.assertRaises(p.Falha) as e:
                p.conta("EAAx")
        for trecho in ("me: API respondeu 400", "me/accounts: respondeu 1 item(ns), sem Instagram", "me/assigned_instagram_accounts: respondeu 0"):
            self.assertIn(trecho, str(e.exception))
        self.assertIn("não chega ao", p.motivo_da_falha(e.exception))

    def test_motivo_com_varias_consultas(self):
        caida, fora = p.Falha('API respondeu 400: {"error":{"code":190}}'), p.Falha("sem conexão com a API: x")
        for me, resto, esperado in ((caida, caida, "chave recusada pela Meta (código 190)"), (fora, caida, "falha de conexão"),
                                    (TimeoutError(), caida, "falha de conexão")):
            with self.com_respostas(me=me, me_accounts=resto, me_assigned_instagram_accounts=resto):
                with self.assertRaises(p.Falha) as e:
                    p.conta("EAAx")
            self.assertTrue(p.motivo_da_falha(e.exception).startswith(esperado))

    def test_nova_sem_secret(self):
        for vazio in ("", "  \n"):
            codigo, saida = self.nova(vazio)
            self.assertEqual(codigo, 1)
            self.assertIn("IG_TOKEN_NOVO não existe", saida)
        self.assertEqual(self.chamadas, [])

    def test_nova_aprovada(self):
        self.post()
        info = {"data": {"scopes": ["instagram_content_publish"], "expires_at": 0, "data_access_expires_at": 1806375600}}
        codigo, saida = self.nova("EAAnova\n", me_accounts=self.SISTEMA, debug_token=info)
        self.assertEqual(codigo, 0)
        self.assertIn("Vence: nunca.", saida)
        self.assertIn("Acesso aos dados vence: 30/03/2027.", saida)
        self.assertEqual(self.ler()["situacao"], "aprovado")

    def test_nova_sem_permissao_de_publicar(self):
        codigo, saida = self.nova(me_accounts=self.SISTEMA, debug_token={"data": {"scopes": ["instagram_basic"], "expires_at": 1806375600}})
        self.assertEqual(codigo, 1)
        self.assertIn("FALTA a permissão", saida)
        self.assertIn("Vence: 30/03/2027.", saida)

    def test_nova_sem_depurador_usa_permissoes(self):
        ok = {"data": [{"permission": "instagram_content_publish", "status": "granted"}]}
        codigo, saida = self.nova(me_accounts=self.SISTEMA, me_permissions=ok)
        self.assertEqual(codigo, 0)
        self.assertIn("Vence: não consegui ler", saida)
        ok["data"][0]["status"] = "declined"
        self.assertEqual(self.nova(me_accounts=self.SISTEMA, me_permissions=ok)[0], 1)


if __name__ == "__main__":
    unittest.main()
