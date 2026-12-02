# -*- coding: utf-8 -*-
"""Fronteira: entrada hostil recebe recusa com codigo, nunca excecao crua (invariante I3)."""
import unittest
from isthmus.errors import Refusal
from isthmus import sth, receipt

HOSTIS = [None, {}, [], "", 0, -1, 1.5, True, {"payload": None}, [None], [1], ["x"]]

class TestFronteiraSelo(unittest.TestCase):
    def test_seal_recusa_sem_excecao_crua(self):
        """Objeto sem verdict recusa por STH; nao-objeto recusa por esquema."""
        for e in HOSTIS:
            if isinstance(e, dict) and "verdict" in e:
                continue
            with self.subTest(entrada=repr(e)[:20]):
                with self.assertRaises(Refusal) as ctx:
                    sth.seal(e)
                esperado = "ISTH-COARSE-SCHEMA" if not isinstance(e, dict) else "ISTH-STH-NOT-ALLOWED"
                self.assertEqual(ctx.exception.code, esperado)

class TestFronteiraCadeia(unittest.TestCase):
    def test_chain_recusa_nao_lista(self):
        for e in [None, {}, "", 0, -1, True, 1.5]:
            with self.subTest(entrada=repr(e)[:20]):
                with self.assertRaises(Refusal) as ctx:
                    sth.chain(e)
                self.assertEqual(ctx.exception.code, "ISTH-COARSE-SCHEMA")

    def test_chain_recusa_elo_nao_objeto(self):
        for e in [[None], [1], ["x"], [{}]]:
            with self.subTest(entrada=repr(e)[:20]):
                with self.assertRaises(Refusal):
                    receipt.verify_chain(e)

    def test_chain_vazia_continua_ok(self):
        self.assertEqual(receipt.verify_chain([])["links"], 0)

if __name__ == "__main__":
    unittest.main()

class TestFronteiraDecisao(unittest.TestCase):
    """Pre-condicao vale antes da conta: probabilidade impossivel nao decide."""

    def test_p0_fora_do_intervalo_recusa(self):
        from isthmus.ramp import decidir_dos_counts
        for p0 in (2, -0.1, 0, 1, None, "0.9", True):
            with self.subTest(p0=repr(p0)[:12]):
                with self.assertRaises(Refusal) as ctx:
                    decidir_dos_counts({"1": 9, "0": 1}, p0=p0, p1=0.95)
                self.assertEqual(ctx.exception.code, "ISTH-SHUTTER")

    def test_p0_maior_que_p1_recusa(self):
        from isthmus.ramp import decidir_dos_counts
        with self.assertRaises(Refusal) as ctx:
            decidir_dos_counts({"1": 9, "0": 1}, p0=0.9, p1=0.5)
        self.assertEqual(ctx.exception.code, "ISTH-SHUTTER")

    def test_contagens_vazias_recusa_com_codigo(self):
        from isthmus.ramp import decidir_dos_counts
        with self.assertRaises(Refusal) as ctx:
            decidir_dos_counts({}, p0=0.9, p1=0.95)
        self.assertEqual(ctx.exception.code, "ISTH-RAMP-SHORT")

    def test_contagens_nao_objeto_recusa(self):
        from isthmus.ramp import decidir_dos_counts
        for e in (None, [], "", 0):
            with self.subTest(entrada=repr(e)[:12]):
                with self.assertRaises(Refusal) as ctx:
                    decidir_dos_counts(e, p0=0.9, p1=0.95)
                self.assertEqual(ctx.exception.code, "ISTH-SHUTTER")

    def test_caso_valido_continua_decidindo(self):
        from isthmus.ramp import decidir_dos_counts
        r = decidir_dos_counts({"1": 95, "0": 5}, p0=0.85, p1=0.95)
        self.assertIn("verdict", r)
        self.assertEqual(r["shots_declarados"], 100)
