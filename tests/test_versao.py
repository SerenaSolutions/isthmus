# SPDX-License-Identifier: Apache-2.0
"""Guarda de versao: o pyproject nao pode divergir do codigo nem do README.

Motivo: em 02/12/2026 o pyproject marcava 0.1.1 enquanto __version__ dizia
1.0.0, e o README anunciava 42 testes quando a suite ja tinha 142. Numero
publico que diverge do codigo e erro de credibilidade, nao de digitacao.
"""
import pathlib
import re
try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10
    import tomli as tomllib
import unittest

import isthmus

RAIZ = pathlib.Path(__file__).resolve().parents[1]


class TestVersao(unittest.TestCase):
    def test_pyproject_igual_ao_codigo(self):
        dados = tomllib.loads((RAIZ / "pyproject.toml").read_text())
        self.assertEqual(dados["project"]["version"], isthmus.__version__)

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


if __name__ == "__main__":
    unittest.main()
