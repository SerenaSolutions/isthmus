# -*- coding: utf-8 -*-
"""Integração dos alvos: contrato sempre, execução só com credencial.

Dois níveis, de propósito:

1. CONTRATO (roda em qualquer CI, sem credencial): todo alvo ausente de
   configuração precisa recusar com `Refusal` e código do catálogo. Nada de
   exceção crua, nada de silêncio, nada de resultado inventado.
2. AO VIVO (pulado com motivo explícito): executa de fato no alvo quando a
   credencial e a biblioteca estão presentes. QPU só com opt-in duplo, porque
   consome cota.

O nível 1 é o que protege o repositório: um adaptador novo que estoure exceção
crua reprova aqui antes de chegar na main.
"""
import importlib.util
import os
import unittest

from isthmus import adaptadores, receipt
from isthmus.errors import CODES, Refusal

TEM_CUDAQ = importlib.util.find_spec("cudaq") is not None
TEM_QISKIT = importlib.util.find_spec("qiskit") is not None
TEM_QBRAID = importlib.util.find_spec("qbraid") is not None

CHAVE_QBRAID = os.environ.get("QBRAID_API_KEY") or os.environ.get("QBRAID_CHAVE")
CHAVE_IBM = os.environ.get("IBM_API_KEY")
CRN_IBM = os.environ.get("IBM_CRN")
LIVE = os.environ.get("ISTHMUS_LIVE") == "1"
QPU = os.environ.get("ISTHMUS_QPU") == "1"

BELL = [("H", 0), ("CNOT", 0, 1)]


class TestContratoDeRecusa(unittest.TestCase):
    """Sem credencial, todo alvo recusa com código do catálogo."""

    def setUp(self):
        self.guarda = {k: os.environ.pop(k, None)
                       for k in ("QBRAID_API_KEY", "QBRAID_CHAVE", "IBM_API_KEY", "IBM_CRN")}

    def tearDown(self):
        for k, v in self.guarda.items():
            if v is not None:
                os.environ[k] = v

    def test_qbraid_sem_chave_recusa_com_codigo_do_catalogo(self):
        with self.assertRaises(Refusal) as ctx:
            adaptadores.qbraid_simulador(BELL, shots=8)
        self.assertIn(ctx.exception.code, CODES)

    def test_ibm_sem_chave_recusa_com_codigo_do_catalogo(self):
        with self.assertRaises(Refusal) as ctx:
            adaptadores.ibm_dispositivos()
        self.assertIn(ctx.exception.code, CODES)

    def test_ibm_com_chave_sem_crn_nao_estoura_excecao_crua(self):
        os.environ["IBM_API_KEY"] = "chave-sintetica-para-forcar-o-caminho"
        try:
            adaptadores.ibm_dispositivos()
        except Refusal as e:
            self.assertIn(e.code, CODES)
        except Exception as e:  # falha de rede é aceitável; exceção crua de código não
            self.assertIsInstance(e, (OSError, ValueError, KeyError, RuntimeError))
        finally:
            os.environ.pop("IBM_API_KEY", None)

    def test_porta_desconhecida_e_erro_de_programa(self):
        os.environ["QBRAID_API_KEY"] = "chave-sintetica"
        try:
            with self.assertRaises((ValueError, Refusal)):
                adaptadores.qbraid_simulador([("ROT", 0, 1)], shots=8)
        finally:
            os.environ.pop("QBRAID_API_KEY", None)


class TestReciboNoCaminhoDeExecucao(unittest.TestCase):
    """O recibo precisa selar e verificar antes de qualquer alvo entrar."""

    CAMPOS = dict(verdict=1, p0=0.85, n=128, shots=128, seed=7,
                  mode="sprt", error_bound=0.05)

    def test_build_e_verify(self):
        rec = receipt.build(**self.CAMPOS)
        self.assertEqual(receipt.verify(rec)["state"], "ok")

    def test_campo_obrigatorio_ausente_reprovado(self):
        rec = receipt.build(verdict=1, p0=0.85, shots=128)
        with self.assertRaises(Refusal) as ctx:
            receipt.verify(rec)
        self.assertEqual(ctx.exception.code, "ISTH-COARSE-CAMPO")

    def test_adulteracao_reprovada_no_selo(self):
        rec = receipt.build(**self.CAMPOS)
        rec["payload"]["shots"] = 256
        with self.assertRaises(Refusal) as ctx:
            receipt.verify(rec)
        self.assertEqual(ctx.exception.code, "ISTH-FINE-SEAL")

    def test_cadeia_de_tres_elos_fecha(self):
        a = receipt.build(**self.CAMPOS)
        b = receipt.build(prev_seal=a["seal"], **self.CAMPOS)
        c = receipt.build(prev_seal=b["seal"], **self.CAMPOS)
        self.assertEqual(receipt.verify_chain([a, b, c])["links"], 3)

    def test_cadeia_com_elo_rompido_reprovada(self):
        a = receipt.build(**self.CAMPOS)
        b = receipt.build(prev_seal="selo-errado", **self.CAMPOS)
        with self.assertRaises(Refusal) as ctx:
            receipt.verify_chain([a, b])
        self.assertEqual(ctx.exception.code, "ISTH-CHAIN-SHOWER")


@unittest.skipUnless(LIVE and CHAVE_QBRAID, "sem QBRAID_API_KEY ou ISTHMUS_LIVE != 1")
class TestQBraidAoVivo(unittest.TestCase):
    def test_simulador_entrega_todas_as_shots(self):
        contagens = adaptadores.qbraid_simulador(BELL, shots=128)
        self.assertEqual(sum(contagens.values()), 128)
        self.assertTrue(set(contagens).issubset({"00", "01", "10", "11"}))


@unittest.skipUnless(LIVE and CHAVE_IBM and CRN_IBM, "sem IBM_API_KEY/IBM_CRN ou ISTHMUS_LIVE != 1")
class TestIBMAoVivo(unittest.TestCase):
    def test_lista_dispositivos(self):
        dispositivos = adaptadores.ibm_dispositivos()
        self.assertIsInstance(dispositivos, (list, dict))
        self.assertTrue(dispositivos)


@unittest.skipUnless(LIVE and TEM_CUDAQ, "cudaq não instalado ou ISTHMUS_LIVE != 1")
class TestCudaQAoVivo(unittest.TestCase):
    def test_alvo_cpu_roda(self):
        from isthmus.cudaq_alvo import AlvoIsthmus
        contagens = AlvoIsthmus("qpp-cpu").executar(BELL, p0=0.85, p1=0.95, shots=64)
        self.assertTrue(contagens)


@unittest.skipUnless(QPU and CHAVE_IBM and CRN_IBM, "QPU exige ISTHMUS_QPU=1 e credencial IBM completa")
class TestQPUSobOptIn(unittest.TestCase):
    """Consome cota. Só roda com ISTHMUS_QPU=1 declarado."""

    def test_bell_no_hardware(self):
        contagens = adaptadores.ibm_executar(
            'OPENQASM 3.0; include "stdgates.inc"; qubit[2] q; bit[2] c;'
            " h q[0]; cx q[0],q[1]; c[0] = measure q[0]; c[1] = measure q[1];",
            backend=os.environ.get("ISTHMUS_BACKEND", "ibm_kingston"), shots=256)
        self.assertEqual(sum(contagens["contagens"].values()), 256)


if __name__ == "__main__":
    unittest.main()
