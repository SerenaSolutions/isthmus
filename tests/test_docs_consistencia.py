# -*- coding: utf-8 -*-
"""Impede que a documentacao volte a afirmar o que o codigo nao faz.

Cada teste aqui nasceu de um erro medido, nao de precaucao generica:
o README dizia que o token entrava por build-arg quando o Dockerfile ja usava
secret do BuildKit, e citava nove testes de protocolo quando o arquivo tem
dezesseis.
"""
import os, re, unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ler(nome):
    with open(os.path.join(RAIZ, nome), encoding="utf-8") as f:
        return f.read()


class DocsConsistenciaTest(unittest.TestCase):
    def test_readme_nao_afirma_build_arg(self):
        self.assertNotIn("build-arg", ler("README.md"))

    def test_readme_ensina_secret_do_buildkit(self):
        self.assertIn("--secret id=github_token", ler("README.md"))

    def test_dockerfile_nao_recebe_credencial_por_arg(self):
        d = ler("Dockerfile.quanso")
        self.assertNotIn("ARG GITHUB_TOKEN", d)
        self.assertIn("--mount=type=secret", d)

    def test_contagem_de_testes_de_protocolo_bate_com_o_arquivo(self):
        numeros = {"nove": 9, "dez": 10, "onze": 11, "doze": 12, "treze": 13,
                   "quatorze": 14, "catorze": 14, "quinze": 15, "dezesseis": 16,
                   "dezessete": 17, "dezoito": 18, "dezenove": 19, "vinte": 20}
        m = re.search(r"(\w+) testes falam o protocolo", ler("README.md"))
        self.assertIsNotNone(m, "README nao cita a contagem de testes de protocolo")
        citado = numeros.get(m.group(1).lower())
        self.assertIsNotNone(citado, f"numero por extenso nao reconhecido: {m.group(1)}")
        real = ler("tests/test_mcp.py").count("def test_")
        self.assertEqual(citado, real, f"README diz {citado}, arquivo tem {real}")


if __name__ == "__main__":
    unittest.main()
