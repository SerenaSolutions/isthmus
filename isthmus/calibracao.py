# -*- coding: utf-8 -*-
"""Decisao ciente de calibracao: recusar antes de gastar cota.

O Isthmus ja decide se uma computacao e necessaria. Este modulo acrescenta a
outra metade: se o hardware escolhido consegue responder dentro do orcamento de
erro declarado. Se nao consegue, a resposta e REFUSED com codigo, antes de
qualquer job existir.

O modelo e declarado e conservador: erros independentes, sem correcao.
  erro_esperado = 1 - (1 - e2q)^n2q * (1 - eread)^nq
Nao e predicao de fidelidade medida. E limite superior grosseiro, e esta escrito
como tal para nao virar promessa.
"""
from .errors import Refusal
from .receipt import build

CAMPOS = ("nome", "t1_us", "t2_us", "erro_porta_2q", "erro_leitura", "fila_s", "qubits")


def validar(perfil):
    """Perfil incompleto ou implausivel nao vira decisao: vira recusa."""
    faltando = [c for c in CAMPOS if c not in perfil]
    if faltando:
        raise Refusal("ISTH-CALIB-DADOS", "campos ausentes: " + ",".join(faltando))
    for c in ("t1_us", "t2_us", "erro_porta_2q", "erro_leitura", "fila_s", "qubits"):
        v = perfil[c]
        if not isinstance(v, (int, float)) or v < 0:
            raise Refusal("ISTH-CALIB-DADOS", "%s invalido: %r" % (c, v))
    if perfil["qubits"] < 1:
        raise Refusal("ISTH-CALIB-DADOS", "qubits < 1")
    if perfil["erro_porta_2q"] > 1 or perfil["erro_leitura"] > 1:
        raise Refusal("ISTH-CALIB-DADOS", "erro acima de 1")
    if perfil["t2_us"] > 2 * perfil["t1_us"]:
        raise Refusal("ISTH-CALIB-DADOS", "T2 acima do limite fisico 2*T1")
    return True


def erro_esperado(perfil, n_qubits, n_portas_2q):
    """Limite superior declarado. Sem correcao de erro, erros independentes."""
    if n_portas_2q < 0 or n_qubits < 1:
        raise Refusal("ISTH-CALIB-DADOS", "circuito invalido")
    if n_qubits > perfil["qubits"]:
        raise Refusal("ISTH-CALIB-DADOS", "circuito maior que o backend")
    p2 = 1.0 - (1.0 - perfil["erro_porta_2q"]) ** n_portas_2q
    pr = 1.0 - (1.0 - perfil["erro_leitura"]) ** n_qubits
    return 1.0 - (1.0 - p2) * (1.0 - pr)


def decidir(perfil, n_qubits, n_portas_2q, orcamento_erro, fila_max_s=None):
    """Devolve (veredito, motivo, recibo). Veredito '1' executa, '0' recusa."""
    validar(perfil)
    if orcamento_erro <= 0 or orcamento_erro >= 1:
        raise Refusal("ISTH-CALIB-ORCAMENTO", "orcamento deve estar entre 0 e 1")
    estimado = erro_esperado(perfil, n_qubits, n_portas_2q)

    if fila_max_s is not None and perfil["fila_s"] > fila_max_s:
        motivo = "fila de %.0fs acima do limite de %.0fs" % (perfil["fila_s"], fila_max_s)
        return "0", motivo, _recibo(perfil, n_qubits, n_portas_2q, orcamento_erro, estimado, "0", "ISTH-CALIB-FILA")

    if estimado > orcamento_erro:
        motivo = "erro estimado %.4f acima do orcamento %.4f" % (estimado, orcamento_erro)
        return "0", motivo, _recibo(perfil, n_qubits, n_portas_2q, orcamento_erro, estimado, "0", "ISTH-CALIB-ORCAMENTO")

    return "1", "erro estimado %.4f dentro do orcamento %.4f" % (estimado, orcamento_erro), \
        _recibo(perfil, n_qubits, n_portas_2q, orcamento_erro, estimado, "1", None)


def _recibo(perfil, n_qubits, n_portas_2q, orcamento, estimado, veredito, codigo):
    payload_extra = {
        "backend": perfil["nome"],
        "n_qubits": n_qubits,
        "n_portas_2q": n_portas_2q,
        "orcamento_erro": orcamento,
        "erro_estimado": round(estimado, 6),
        "modelo": "independente-sem-correcao-v1",
    }
    if codigo:
        payload_extra["codigo_recusa"] = codigo
    return build(verdict=veredito, p0=orcamento, n=n_portas_2q,
                 shots=n_qubits, seed=0, mode="exact",
                 error_bound=round(estimado, 6))
