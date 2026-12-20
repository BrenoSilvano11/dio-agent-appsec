"""Valida que a injeção de SQL funciona na versão vulnerável e é barrada na corrigida.

Uso (na raiz do projeto):
    python lab/testes/test_login.py
"""
import importlib.util
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent


def carregar(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


vulneravel = carregar("app_vulneravel", LAB / "vulneravel" / "app.py")
corrigido = carregar("app_corrigido", LAB / "corrigido" / "app.py")

ENTRADAS_MALICIOSAS = [
    ("admin' --", "qualquer-coisa"),
    ("x", "' OR '1'='1"),
]


class VersaoVulneravel(unittest.TestCase):
    def setUp(self):
        self.conn = vulneravel.criar_banco()

    def test_login_legitimo_funciona(self):
        self.assertEqual(vulneravel.login(self.conn, "ana", "ana-lab-123"), ("ana", "aluno"))

    def test_injecao_burla_o_login(self):
        for usuario, senha in ENTRADAS_MALICIOSAS:
            with self.subTest(usuario=usuario, senha=senha):
                self.assertIsNotNone(
                    vulneravel.login(self.conn, usuario, senha),
                    "A falha deveria existir na versão vulnerável",
                )


class VersaoCorrigida(unittest.TestCase):
    def setUp(self):
        self.conn = corrigido.criar_banco()

    def test_login_legitimo_funciona(self):
        self.assertEqual(corrigido.login(self.conn, "ana", "ana-lab-123"), ("ana", "aluno"))

    def test_senha_errada_e_recusada(self):
        self.assertIsNone(corrigido.login(self.conn, "ana", "senha-errada"))

    def test_injecao_e_barrada(self):
        for usuario, senha in ENTRADAS_MALICIOSAS:
            with self.subTest(usuario=usuario, senha=senha):
                self.assertIsNone(corrigido.login(self.conn, usuario, senha))

    def test_senha_nao_fica_em_texto_puro(self):
        senhas = [linha[0] for linha in self.conn.execute("SELECT senha_hash FROM usuarios")]
        for valor in senhas:
            self.assertNotIn(b"ana-lab-123", valor)
            self.assertNotIn(b"S3nh4-Lab!", valor)


if __name__ == "__main__":
    unittest.main(verbosity=2)
