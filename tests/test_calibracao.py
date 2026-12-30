# -*- coding: utf-8 -*-
"""Decisao ciente de calibracao: recusar antes de gastar cota."""
import copy
import unittest

from isthmus import calibracao as C
from isthmus.errors import Refusal
from isthmus.receipt import verify

PERFIL = {"nome": "ibm_marrakesh", "t1_us": 180.0, "t2_us": 120.0,
          "erro_porta_2q": 0.008, "erro_leitura": 0.012, "fila_s": 40, "qubits": 127}


class TestValidacao(unittest.TestCase):
    def test_perfil_completo_passa(self):
        self.assertTrue(C.validar(PERFIL))

    def test_campo_ausente_recusa(self):
        for campo in C.CAMPOS:
            ruim = copy.deepcopy(PERFIL); ruim.pop(campo)
            with self.assertRaises(Refusal) as ctx:
                C.validar(ruim)
            self.assertEqual(ctx.exception.code, "ISTH-CALIB-DADOS")

    def test_valores_implausiveis_recusam(self):
        casos = [("t1_us", -1), ("erro_porta_2q", 1.5), ("qubits", 0)]
        for campo, valor in casos:
            ruim = copy.deepcopy(PERFIL); ruim[campo] = valor
            with self.assertRaises(Refusal) as ctx:
                C.validar(ruim)
            self.assertEqual(ctx.exception.code, "ISTH-CALIB-DADOS")

    def test_t2_acima_do_limite_fisico_recusa(self):
        ruim = copy.deepcopy(PERFIL); ruim["t2_us"] = 400.0
        with self.assertRaises(Refusal) as ctx:
            C.validar(ruim)
        self.assertEqual(ctx.exception.code, "ISTH-CALIB-DADOS")


class TestModeloDeErro(unittest.TestCase):
    def test_so_leitura_sem_portas_2q(self):
        esperado = 1 - (1 - 0.012) ** 10
        self.assertAlmostEqual(C.erro_esperado(PERFIL, 10, 0), esperado, places=9)

    def test_mais_portas_aumenta_o_erro(self):
        valores = [C.erro_esperado(PERFIL, 10, n) for n in (0, 5, 20, 100)]
        self.assertEqual(valores, sorted(valores))
        self.assertLess(valores[0], valores[-1])

    def test_circuito_maior_que_o_backend_recusa(self):
        with self.assertRaises(Refusal) as ctx:
            C.erro_esperado(PERFIL, 200, 10)
        self.assertEqual(ctx.exception.code, "ISTH-CALIB-DADOS")


class TestDecisao(unittest.TestCase):
    def test_executa_quando_cabe_no_orcamento(self):
        v, motivo, rec = C.decidir(PERFIL, 10, 20, 0.30)
        self.assertEqual(v, "1")
        self.assertIn("dentro do orcamento", motivo)
        self.assertEqual(rec["payload"]["verdict"], "1")

    def test_recusa_quando_nao_cabe(self):
        v, motivo, rec = C.decidir(PERFIL, 10, 20, 0.10)
        self.assertEqual(v, "0")
        self.assertIn("acima do orcamento", motivo)
        self.assertEqual(rec["payload"]["verdict"], "0")

    def test_recusa_por_fila(self):
        v, motivo, _ = C.decidir(PERFIL, 10, 20, 0.90, fila_max_s=30)
        self.assertEqual(v, "0")
        self.assertIn("fila", motivo)

    def test_recusa_por_fila_vem_antes_do_orcamento(self):
        """Fila e orcamento recusariam; a fila e a razao declarada, e ela e a mais barata."""
        v, motivo, _ = C.decidir(PERFIL, 10, 20, 0.01, fila_max_s=10)
        self.assertEqual(v, "0")
        self.assertIn("fila", motivo)

    def test_recibo_selado_e_verificavel(self):
        _, _, rec = C.decidir(PERFIL, 10, 20, 0.30)
        self.assertEqual(verify(rec)["state"], "ok")
        self.assertEqual(len(rec["seal"]), 64)

    def test_orcamento_fora_da_faixa_recusa(self):
        for orc in (0, 1, -0.1, 2):
            with self.assertRaises(Refusal) as ctx:
                C.decidir(PERFIL, 10, 20, orc)
            self.assertEqual(ctx.exception.code, "ISTH-CALIB-ORCAMENTO")

    def test_decisao_e_deterministica(self):
        a = C.decidir(PERFIL, 10, 20, 0.30)[2]["seal"]
        b = C.decidir(PERFIL, 10, 20, 0.30)[2]["seal"]
        self.assertEqual(a, b)

    def test_backend_melhor_muda_a_decisao(self):
        bom = dict(PERFIL, erro_porta_2q=0.0005, erro_leitura=0.002)
        self.assertEqual(C.decidir(PERFIL, 10, 40, 0.20)[0], "0")
        self.assertEqual(C.decidir(bom, 10, 40, 0.20)[0], "1")


if __name__ == "__main__":
    unittest.main(verbosity=2)
