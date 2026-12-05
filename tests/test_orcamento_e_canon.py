# -*- coding: utf-8 -*-
"""Fronteira de orcamento e canonizacao estrita: achados BUDGET-001 e CANON-001."""
import unittest
from isthmus.budget import Budget
from isthmus.canon import canonize
from isthmus.errors import Refusal


class TestOrcamento(unittest.TestCase):
    def test_consumo_negativo_recusa(self):
        b = Budget(shots=1000)
        with self.assertRaises(Refusal) as ctx:
            b.spend(shots=-500)
        self.assertEqual(ctx.exception.code, "ISTH-BUDGET-VALOR")
        self.assertEqual(b.shots_used, 0)

    def test_oraculo_negativo_recusa(self):
        b = Budget(shots=1000, oracle_calls=5)
        with self.assertRaises(Refusal):
            b.spend(oracle=-3)

    def test_bool_e_fracionario_recusam(self):
        b = Budget(shots=1000)
        for valor in (True, 1.5, "10"):
            with self.assertRaises(Refusal) as ctx:
                b.spend(shots=valor)
            self.assertEqual(ctx.exception.code, "ISTH-BUDGET-TIPO")

    def test_limite_negativo_recusa_no_construtor(self):
        with self.assertRaises(Refusal):
            Budget(shots=-1)

    def test_consumo_valido_continua(self):
        b = Budget(shots=1000)
        b.spend(shots=400)
        self.assertEqual(b.snapshot()["shots_used"], 400)
        with self.assertRaises(Refusal):
            b.spend(shots=700)


class TestCanonEstrito(unittest.TestCase):
    def test_nan_recusa(self):
        with self.assertRaises(Refusal) as ctx:
            canonize({"p0": float("nan")})
        self.assertEqual(ctx.exception.code, "ISTH-CANON-NUMERO")

    def test_infinito_recusa(self):
        with self.assertRaises(Refusal):
            canonize({"p0": float("inf")})

    def test_json_normal_passa(self):
        out = canonize({"b": 2, "a": 1})
        self.assertEqual(out["bytes"], b'{"a":1,"b":2}')


if __name__ == "__main__":
    unittest.main()
