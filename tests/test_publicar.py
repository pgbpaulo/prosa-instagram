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


if __name__ == "__main__":
    unittest.main()
