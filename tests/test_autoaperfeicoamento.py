# -*- coding: utf-8 -*-
"""Autoaperfeicoamento recursivo: so passa o que prova, encolhe e sela."""
import unittest

from isthmus import autoaperfeicoamento as A
from isthmus.errors import Refusal
from isthmus.receipt import build

REGRA = ("and", ("lt", ("limiar",), ("p",)),
         ("and", ("const", True), ("lt", ("limiar",), ("p",))))


class TestCiclo(unittest.TestCase):
    def test_reduz_e_prova_equivalencia(self):
        r = A.ciclo(REGRA)
        self.assertEqual(r.estado, "ponto_fixo")
        self.assertLess(A.tamanho(r.regra), A.tamanho(REGRA))
        self.assertTrue(A.equivalente(REGRA, r.regra))

    def test_cada_passo_encolhe_e_sela(self):
        r = A.ciclo(REGRA)
        self.assertTrue(r.passos)
        anterior = A.tamanho(REGRA)
        for p in r.passos:
            self.assertLess(p.nos_depois, p.nos_antes)
            self.assertEqual(p.nos_antes, anterior)
            self.assertEqual(len(p.selo), 64)
            anterior = p.nos_depois

    def test_ponto_fixo_e_idempotente(self):
        r1 = A.ciclo(REGRA)
        r2 = A.ciclo(r1.regra)
        self.assertEqual(r2.estado, "ponto_fixo")
        self.assertEqual(r2.regra, r1.regra)
        self.assertEqual(r2.passos, [])

    def test_transformacao_divergente_recusa(self):
        """A guarda e testada com uma transformacao deliberadamente errada.

        As transformacoes reais sao todas corretas por construcao, entao a unica
        forma honesta de provar que o portao fecha e injetar uma falsa: ela
        encolhe a regra e muda o comportamento, e o ciclo tem de recusar.
        """
        guardadas = A.TRANSFORMACOES
        A.TRANSFORMACOES = (("falsa", lambda r: ("const", True) if r[0] == "and" else None),)
        try:
            with self.assertRaises(Refusal) as ctx:
                A.ciclo(("and", ("p",), ("limiar",)))
            self.assertEqual(ctx.exception.code, "ISTH-AUTO-DIVERGE")
        finally:
            A.TRANSFORMACOES = guardadas

    def test_sem_dominio_nao_ha_prova(self):
        with self.assertRaises(Refusal) as ctx:
            A.equivalente(("p",), ("p",), ambientes=[])
        self.assertEqual(ctx.exception.code, "ISTH-AUTO-SEM-DOMINIO")

    def test_forma_desconhecida(self):
        with self.assertRaises(Refusal) as ctx:
            A.avaliar(("magia",), {"p": 0.5})
        self.assertEqual(ctx.exception.code, "ISTH-AUTO-FORMA")

    def test_orcamento_esgotado_declara(self):
        r = A.ciclo(REGRA, orcamento=1)
        self.assertIn(r.estado, ("orcamento_esgotado", "ponto_fixo"))
        if r.estado == "orcamento_esgotado":
            self.assertIn("tentativas", r.motivo)

    def test_profundidade_maxima_declara(self):
        r = A.ciclo(REGRA, profundidade_max=1)
        self.assertIn(r.estado, ("profundidade_maxima", "ponto_fixo"))

    def test_recibo_do_resultado_sela(self):
        r = A.ciclo(REGRA)
        rec = r.recibo()
        self.assertEqual(len(rec["seal"]), 64)
        self.assertEqual(rec["payload"]["verdict"], "1")

    def test_selo_do_passo_reproduz(self):
        r = A.ciclo(REGRA)
        p = r.passos[0]
        esperado = build(verdict="1", p0=0.0, n=p.nos_depois, shots=p.nos_antes,
                         seed=p.profundidade, mode="exact", error_bound=0.0)["seal"]
        self.assertEqual(p.selo, esperado)

    def test_absorcao_reduz(self):
        regra = ("or", ("p",), ("and", ("p",), ("limiar",)))
        r = A.ciclo(regra)
        self.assertEqual(r.regra, ("p",))


if __name__ == "__main__":
    unittest.main(verbosity=2)
