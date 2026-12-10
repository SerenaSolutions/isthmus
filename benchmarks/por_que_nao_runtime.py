# -*- coding: utf-8 -*-
"""Quanto custa o recibo, e o que ele entrega que a camada de execucao nao entrega.

Mede tres coisas, todas reproduziveis em CPU e sem rede:
1. Custo do selo e da verificacao no caminho de decisao.
2. Deteccao de adulteracao em cada campo do payload.
3. Recusa declarada quando o contrato e violado.

Nao mede qiskit-ibm-runtime: isso exigiria token e rede, e numero de terceiro
sem medicao seria opiniao. O que este arquivo mostra e o custo do que a camada
de execucao nao faz: selar, verificar e recusar.
"""
import copy
import json
import statistics
import time

import isthmus as I
from isthmus.errors import Refusal
from isthmus.receipt import REQUIRED, build, verify

BASE = dict(verdict="1", p0=0.5, n=1000, shots=1000, seed=0,
            mode="exact", error_bound=0.0247)


def _us(fn, repeticoes=2000):
    amostras = []
    for _ in range(repeticoes):
        t0 = time.perf_counter()
        fn()
        amostras.append((time.perf_counter() - t0) * 1e6)
    amostras.sort()
    return {"p50": round(statistics.median(amostras), 2),
            "p95": round(amostras[int(len(amostras) * 0.95)], 2)}


def custo():
    r = build(**BASE)
    return {
        "selo_apenas": _us(lambda: build(**BASE)),
        "selo_e_verificacao": _us(lambda: verify(build(**BASE))),
        "verificacao_de_recibo_existente": _us(lambda: verify(r)),
    }


def adulteracao():
    r = build(**BASE)
    tentativas = 0
    detectadas = 0
    for campo in REQUIRED:
        for valor in ("X", 999, None):
            ruim = copy.deepcopy(r)
            ruim["payload"][campo] = valor
            tentativas += 1
            try:
                verify(ruim)
            except Refusal:
                detectadas += 1
    return {"tentativas": tentativas, "detectadas": detectadas,
            "taxa": round(detectadas / tentativas, 4)}


def recusa():
    casos = [
        ("campo obrigatorio ausente", lambda: verify({"payload": {"verdict": "1"}, "seal": "0" * 64})),
        ("selo adulterado", lambda: verify({"payload": build(**BASE)["payload"], "seal": "0" * 64})),
    ]
    saida = {}
    for nome, fn in casos:
        try:
            fn()
            saida[nome] = "PASSOU (falha)"
        except Refusal as erro:
            saida[nome] = erro.code
    return saida


if __name__ == "__main__":
    print(json.dumps({"custo_microssegundos": custo(),
                      "adulteracao": adulteracao(),
                      "recusa": recusa()}, ensure_ascii=False, indent=2))
