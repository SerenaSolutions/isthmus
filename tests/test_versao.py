# SPDX-License-Identifier: Apache-2.0
"""Guarda de versao: o pyproject nao pode divergir do codigo nem do README.

Motivo: em 02/12/2026 o pyproject marcava 0.1.1 enquanto __version__ dizia
1.0.0, e o README anunciava 42 testes quando a suite ja tinha 142. Numero
publico que diverge do codigo e erro de credibilidade, nao de digitacao.
"""
import pathlib
import re
import unittest

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10: tomllib so entra na stdlib no 3.11
    tomllib = None

import isthmus

RAIZ = pathlib.Path(__file__).resolve().parents[1]


def _versao_do_pyproject(texto):
    """Le project.version sem depender de tomllib no 3.10.

    No 3.11+ usa o parser de verdade. No 3.10 le apenas a chave que interessa,
    dentro da secao [project], que e tudo que esta guarda precisa conferir.
    """
    if tomllib is not None:
        return tomllib.loads(texto)["project"]["version"]
    secao = texto.split("[project]", 1)[1]
    achado = re.search(r'^version\s*=\s*"([^"]+)"', secao, re.M)
    if achado is None:
        raise AssertionError("pyproject sem project.version")
    return achado.group(1)


class TestVersao(unittest.TestCase):
    def test_pyproject_igual_ao_codigo(self):
        versao = _versao_do_pyproject((RAIZ / "pyproject.toml").read_text())
        self.assertEqual(versao, isthmus.__version__)

    def test_readme_anuncia_a_versao_correta(self):
        texto = (RAIZ / "README.md").read_text()
        achado = re.search(r"Versão\s+([0-9]+\.[0-9]+\.[0-9]+)", texto)
        self.assertIsNotNone(achado, "README sem linha de versao")
        self.assertEqual(achado.group(1), isthmus.__version__)

    def test_user_agent_usa_a_versao(self):
        fonte = (RAIZ / "isthmus" / "adaptadores.py").read_text()
        self.assertIn("isthmus/%s" % isthmus.__version__, fonte)

    def test_contagem_de_testes_do_readme_nao_e_absurda(self):
        texto = (RAIZ / "README.md").read_text()
        achado = re.search(r"(\d+)\s+testes", texto)
        self.assertIsNotNone(achado, "README sem contagem de testes")
        self.assertGreaterEqual(int(achado.group(1)), 100)


class TestFallbackDoTomllib(unittest.TestCase):
    def test_caminho_3_10_concorda_com_o_parser(self):
        texto = (RAIZ / "pyproject.toml").read_text()
        global tomllib
        guardado = tomllib
        try:
            tomllib = None
            pela_regex = _versao_do_pyproject(texto)
        finally:
            tomllib = guardado
        self.assertEqual(pela_regex, isthmus.__version__)


class TestChangelogAcompanhaAVersao(unittest.TestCase):
    """O CHANGELOG nao pode ficar para tras da versao publica.

    Motivo: em 04/12/2026 o pacote anunciava 1.0.0 e o CHANGELOG parava em 0.1.1.
    Versao publica sem entrada no CHANGELOG e a mesma divergencia de credibilidade
    que a guarda de README ja combate, so que na fonte que o usuario le primeiro.
    """

    def test_changelog_tem_entrada_para_a_versao_atual(self):
        texto = (RAIZ / "CHANGELOG.md").read_text()
        versao = isthmus.__version__
        tem_entrada = re.search(r"^##\s+" + re.escape(versao) + r"\b", texto, re.MULTILINE)
        tem_nao_publicado = re.search(r"^##\s+N[ãa]o publicado", texto, re.MULTILINE | re.IGNORECASE)
        self.assertTrue(
            tem_entrada or tem_nao_publicado,
            f"CHANGELOG sem entrada para {versao} e sem secao 'Nao publicado'. "
            "Publique a entrada antes de anunciar a versao.",
        )

    def test_changelog_comeca_pela_entrada_mais_nova(self):
        texto = (RAIZ / "CHANGELOG.md").read_text()
        titulos = re.findall(r"^##\s+(.+)$", texto, re.MULTILINE)
        self.assertTrue(titulos, "CHANGELOG sem titulos de versao")
        primeiro = titulos[0].lower()
        versao = isthmus.__version__
        self.assertTrue(
            versao in titulos[0] or "não publicado" in primeiro or "nao publicado" in primeiro,
            f"primeira entrada do CHANGELOG e '{titulos[0]}', nao {versao} nem 'Nao publicado'",
        )


if __name__ == "__main__":
    unittest.main()
