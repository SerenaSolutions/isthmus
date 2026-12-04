# -*- coding: utf-8 -*-
"""Teste de aceite do contrato ISTH-FRINGE v1.0.0.

Cada teste corresponde a uma clausula da spec
`docs/ISTHMUS_fringe_contrato_v1.0.0_2026-11-24.md`.
Zero dependencia externa: so stdlib e o proprio isthmus.
"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import isthmus as I
from isthmus.errors import Refusal

CONTRATO = "ISTH-FRINGE"
VERSAO = "1.0.0"
ENVELOPE = ("contract", "contract_version", "state", "length", "code", "profiles", "codes")
CAMPOS_DE_DRIFT = ("index", "kind", "lengths", "left", "right")


def roteador_canonico(obj):
    """Forma canonica do roteador do chao de fabrica: ensure_ascii=False.

    Copia local, so para provar a armadilha H-1: nao e a forma canonica do
    isthmus, e o fringe mede a diferenca.
    """
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


class IdentidadeDoContratoTest(unittest.TestCase):
    def test_contrato_e_versao(self):
        self.assertEqual(I.FRINGE_CONTRACT, CONTRATO)
        self.assertEqual(I.FRINGE_VERSION, VERSAO)

    def test_estados_e_tipos_declarados(self):
        self.assertEqual(I.FRINGE_STATES, ("no-drift", "drift"))
        self.assertEqual(I.FRINGE_KINDS, ("control-escape", "whitespace", "byte", "length"))

    def test_codigos_no_catalogo(self):
        for codigo in ("ISTH-FRINGE-NO-DRIFT", "ISTH-FRINGE-DRIFT", "ISTH-FRINGE-TIPO",
                       "ISTH-FRINGE-JANELA", "ISTH-FRINGE-CONTRATO", "ISTH-FRINGE-VERSAO",
                       "ISTH-FRINGE-PERFIL"):
            self.assertIn(codigo, I.CODES)
            self.assertEqual(I.FRINGE_CODES[codigo], I.CODES[codigo])


class EnvelopeTest(unittest.TestCase):
    def test_envelope_completo_sem_deriva(self):
        a = I.canonize({"a": 1})
        rep = I.fringe(a, a)
        for k in ENVELOPE:
            self.assertIn(k, rep)
        self.assertEqual(rep["state"], "no-drift")
        self.assertEqual(rep["code"], "ISTH-FRINGE-NO-DRIFT")
        self.assertEqual(rep["codes"], [])
        self.assertNotIn("index", rep)
        self.assertEqual(I.fringe_verify_report(rep)["stage"], "fringe-contract")

    def test_envelope_completo_com_deriva(self):
        rep = I.fringe(b"abc", b"abd")
        for k in ENVELOPE + CAMPOS_DE_DRIFT:
            self.assertIn(k, rep)
        self.assertEqual(rep["code"], "ISTH-FRINGE-DRIFT")
        self.assertEqual(I.fringe_verify_report(rep)["state"], "ok")

    def test_length_e_o_tamanho_do_lado_esquerdo(self):
        self.assertEqual(I.fringe(b"abcd", b"ab")["length"], 4)
        self.assertEqual(I.fringe(b"ab", b"abcd")["length"], 2)

    def test_entrada_nao_e_mutada(self):
        a = I.canonize({"a": 1})
        antes = dict(a)
        I.fringe(a, I.canonize({"a": 2}))
        self.assertEqual(a, antes)


class CoercaoTest(unittest.TestCase):
    def test_bytes_str_e_dict_concordam(self):
        a = I.canonize({"s": "ação"})
        self.assertEqual(I.fringe(a, a["bytes"])["state"], "no-drift")
        self.assertEqual(I.fringe(a["bytes"], a["bytes"].decode("utf-8"))["state"], "no-drift")

    def test_bytes_e_bytearray_concordam(self):
        self.assertEqual(I.fringe(bytearray(b"xy"), b"xy")["state"], "no-drift")

    def test_tipo_fora_do_contrato_recusa(self):
        for ruim in (1, None, 3.5, ["a"], {"sem": "bytes"}, {"bytes": "texto"}):
            with self.assertRaises(Refusal) as ctx:
                I.fringe(ruim, b"a")
            self.assertEqual(ctx.exception.code, "ISTH-FRINGE-TIPO")
            with self.assertRaises(Refusal) as ctx2:
                I.fringe(b"a", ruim)
            self.assertEqual(ctx2.exception.code, "ISTH-FRINGE-TIPO")


class TiposDeDerivaTest(unittest.TestCase):
    def test_escape_de_controle(self):
        a = I.canonize({"s": "x\by"}, "canon-v1")
        b = I.canonize({"s": "x\by"}, "canon-u0008")
        rep = I.fringe(a, b)
        self.assertEqual(rep["state"], "drift")
        self.assertEqual(rep["kind"], "control-escape")
        self.assertEqual(rep["index"], 8)
        self.assertEqual(rep["lengths"], {"left": 12, "right": 16})
        self.assertIn("ISTH-FRINGE-PERFIL", rep["codes"])

    def test_espaco(self):
        rep = I.fringe(b'{"a": 1}', b'{"a":1}')
        self.assertEqual(rep["kind"], "whitespace")
        self.assertEqual(rep["index"], 5)

    def test_byte(self):
        rep = I.fringe(b"abc", b"abd")
        self.assertEqual(rep["kind"], "byte")
        self.assertEqual(rep["index"], 2)

    def test_tamanho(self):
        rep = I.fringe(b"abc", b"abcdef")
        self.assertEqual(rep["kind"], "length")
        self.assertEqual(rep["index"], 3)
        self.assertEqual(rep["lengths"], {"left": 3, "right": 6})

    def test_index_e_kind_simetricos(self):
        x, y = b'{"a": 1,"b":2}', b'{"a":1,"b":3}'
        d1, d2 = I.fringe(x, y), I.fringe(y, x)
        self.assertEqual(d1["index"], d2["index"])
        self.assertEqual(d1["kind"], d2["kind"])

    def test_perfil_divergente_nao_muda_o_estado(self):
        # sem caractere de controle, os dois perfis produzem os mesmos bytes
        a = I.canonize({"a": 1}, "canon-v1")
        b = I.canonize({"a": 1}, "canon-u0008")
        rep = I.fringe(a, b)
        self.assertEqual(rep["state"], "no-drift")
        self.assertEqual(rep["profiles"], {"left": "canon-v1", "right": "canon-u0008"})
        self.assertEqual(rep["codes"], ["ISTH-FRINGE-PERFIL"])


class JanelaTest(unittest.TestCase):
    def test_janela_padrao_limita_contexto(self):
        rep = I.fringe(b"x" * 40 + b"a" + b"y" * 40, b"x" * 40 + b"b" + b"y" * 40)
        self.assertEqual(len(rep["left"]), 8 + 12)
        self.assertEqual(len(rep["right"]), 8 + 12)

    def test_janela_zero_corta_depois_do_ponto(self):
        rep = I.fringe(b"abcdef", b"abcXef", window=0)
        self.assertEqual(rep["left"], "abc")
        self.assertEqual(rep["right"], "abc")

    def test_janela_fora_do_contrato_recusa(self):
        for ruim in (-1, 4097, "12", 1.5, True):
            with self.assertRaises(Refusal) as ctx:
                I.fringe(b"a", b"a", window=ruim)
            self.assertEqual(ctx.exception.code, "ISTH-FRINGE-JANELA")


class VerificacaoDoRelatorioTest(unittest.TestCase):
    def test_relatorio_adulterado_recusa(self):
        rep = I.fringe(b"abc", b"abd")
        for campo, valor in (("code", "ISTH-FRINGE-NO-DRIFT"), ("state", "quase"),
                             ("kind", "cosmico"), ("index", None)):
            copia = json.loads(json.dumps(rep))
            copia[campo] = valor
            with self.assertRaises(Refusal) as ctx:
                I.fringe_verify_report(copia)
            self.assertEqual(ctx.exception.code, "ISTH-FRINGE-CONTRATO")

    def test_versao_desconhecida_recusa(self):
        rep = I.fringe(b"a", b"a")
        rep["contract_version"] = "9.9.9"
        with self.assertRaises(Refusal) as ctx:
            I.fringe_verify_report(rep)
        self.assertEqual(ctx.exception.code, "ISTH-FRINGE-VERSAO")

    def test_relatorio_sem_campo_recusa(self):
        rep = I.fringe(b"a", b"b")
        del rep["lengths"]
        with self.assertRaises(Refusal) as ctx:
            I.fringe_verify_report(rep)
        self.assertEqual(ctx.exception.code, "ISTH-FRINGE-CONTRATO")

    def test_nao_e_objeto_recusa(self):
        with self.assertRaises(Refusal) as ctx:
            I.fringe_verify_report([1, 2])
        self.assertEqual(ctx.exception.code, "ISTH-FRINGE-CONTRATO")


class JuizTest(unittest.TestCase):
    def test_veredito_um(self):
        a = I.canonize({"a": 1})
        j = I.fringe_judge(a, a)
        self.assertEqual(j["veredito"], "1")
        self.assertEqual(j["codigo"], "ISTH-FRINGE-NO-DRIFT")
        self.assertIsNone(j["kind"])
        self.assertEqual(j["report"]["state"], "no-drift")

    def test_veredito_zero(self):
        j = I.fringe_judge(I.canonize({"a": 1}), I.canonize({"a": 2}))
        self.assertEqual(j["veredito"], "0")
        self.assertEqual(j["codigo"], "ISTH-FRINGE-DRIFT")
        self.assertEqual(j["kind"], "byte")
        self.assertIsInstance(j["index"], int)

    def test_veredito_recusado_nao_levanta(self):
        j = I.fringe_judge(object(), b"a")
        self.assertEqual(j["veredito"], "REFUSED")
        self.assertEqual(j["codigo"], "ISTH-FRINGE-TIPO")
        self.assertIsNone(j["report"])

    def test_juiz_leva_o_envelope_do_contrato(self):
        j = I.fringe_judge(b"a", b"a")
        self.assertEqual(j["contract"], CONTRATO)
        self.assertEqual(j["contract_version"], VERSAO)


class ArmadilhaH1Test(unittest.TestCase):
    def test_canonizacao_do_roteador_nao_e_a_canonica(self):
        """H-1: ensure_ascii=False do roteador nao e a forma canonica do isthmus."""
        payload = {"s": "ação", "n": 1}
        canonica = I.canonize(payload)["bytes"]
        do_roteador = roteador_canonico(payload)
        self.assertNotEqual(canonica, do_roteador)
        rep = I.fringe(do_roteador, canonica)
        self.assertEqual(rep["state"], "drift")
        self.assertEqual(rep["kind"], "byte")
        self.assertEqual(rep["index"], 13)
        self.assertEqual(rep["lengths"], {"left": 20, "right": 28})
        # a proposta so vira recibo depois de medida contra a forma canonica
        self.assertEqual(I.fringe_judge(do_roteador, canonica)["veredito"], "0")
        self.assertEqual(I.fringe_judge(canonica, canonica)["veredito"], "1")


if __name__ == "__main__":
    unittest.main(verbosity=2)
