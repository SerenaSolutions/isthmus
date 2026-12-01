# -*- coding: utf-8 -*-
"""Fringe: mede a diferenca entre duas canonizacoes, sem comparar texto.

Contrato ISTH-FRINGE v1.0.0, ver docs/ISTHMUS_fringe_contrato_v1.0.0_2026-11-24.md.

Entrada: duas canonizacoes. Cada lado aceita bytes, str (UTF-8) ou o dict
devolvido por `canonize` (usa a chave "bytes"; a chave "profile", quando
presente, e reportada, nunca inferida).

Saida: sempre um relatorio com envelope fixo
    contract, contract_version, state, length, code, profiles, codes
e, em drift, tambem
    index, kind, lengths, left, right

Nao compara texto: compara bytes e reporta onde e de que tipo e a divergencia.
Zero dependencia externa; so stdlib.
"""
from .errors import CODES as _CODES, Refusal

CONTRACT = "ISTH-FRINGE"
CONTRACT_VERSION = "1.0.0"

STATES = ("no-drift", "drift")
KINDS = ("control-escape", "whitespace", "byte", "length")

DEFAULT_WINDOW = 12
MAX_WINDOW = 4096
CONTEXT_BEFORE = 8

# codigos do contrato (subconjunto do catalogo em errors.CODES)
CODES = {k: v for k, v in _CODES.items() if k.startswith("ISTH-FRINGE-")}

NO_DRIFT = "ISTH-FRINGE-NO-DRIFT"
DRIFT = "ISTH-FRINGE-DRIFT"
PERFIL_DIVERGENTE = "ISTH-FRINGE-PERFIL"

REQUIRED = ("contract", "contract_version", "state", "length", "code", "profiles", "codes")
REQUIRED_DRIFT = ("index", "kind", "lengths", "left", "right")


def _bytes_of(x, side):
    """Coage um lado do par para bytes, ou recusa com ISTH-FRINGE-TIPO."""
    if isinstance(x, (bytes, bytearray, memoryview)):
        return bytes(x)
    if isinstance(x, str):
        return x.encode("utf-8")
    if isinstance(x, dict):
        raw = x.get("bytes")
        if isinstance(raw, (bytes, bytearray, memoryview)):
            return bytes(raw)
    raise Refusal("ISTH-FRINGE-TIPO", f"{side}: {type(x).__name__}")


def _profile_of(x):
    p = x.get("profile") if isinstance(x, dict) else None
    return p if isinstance(p, str) else None


def _window_of(w):
    if isinstance(w, bool) or not isinstance(w, int) or not 0 <= w <= MAX_WINDOW:
        raise Refusal("ISTH-FRINGE-JANELA", repr(w))
    return w


def fringe(a, b, *, window=DEFAULT_WINDOW):
    """Mede a divergencia entre as canonizacoes a e b.

    Devolve relatorio do contrato ISTH-FRINGE v1.0.0. Levanta Refusal com
    ISTH-FRINGE-TIPO (entrada fora do contrato) ou ISTH-FRINGE-JANELA
    (parametro window invalido).
    """
    pa, pb = _profile_of(a), _profile_of(b)
    a, b = _bytes_of(a, "left"), _bytes_of(b, "right")
    w = _window_of(window)

    rep = {
        "contract": CONTRACT,
        "contract_version": CONTRACT_VERSION,
        "state": "no-drift",
        "length": len(a),
        "code": NO_DRIFT,
        "profiles": {"left": pa, "right": pb},
        "codes": [],
    }
    if pa and pb and pa != pb:
        rep["codes"].append(PERFIL_DIVERGENTE)

    if a == b:
        return rep

    lim = min(len(a), len(b))
    i = next((k for k in range(lim) if a[k] != b[k]), lim)
    if i >= lim:
        kind = "length"
    elif i and (a[i - 1] == 0x5C or b[i - 1] == 0x5C):
        kind = "control-escape"
    elif a[i] in b" \t\n\r" or b[i] in b" \t\n\r":
        kind = "whitespace"
    else:
        kind = "byte"

    rep.update({
        "state": "drift",
        "code": DRIFT,
        "index": i,
        "kind": kind,
        "lengths": {"left": len(a), "right": len(b)},
        "left": a[max(0, i - CONTEXT_BEFORE):i + w].decode("latin-1"),
        "right": b[max(0, i - CONTEXT_BEFORE):i + w].decode("latin-1"),
    })
    return rep


def verify_report(rep):
    """Confere um relatorio contra o contrato. E a fase grossa do fringe."""
    if not isinstance(rep, dict):
        raise Refusal("ISTH-FRINGE-CONTRATO", "relatorio nao e objeto")
    if rep.get("contract") != CONTRACT:
        raise Refusal("ISTH-FRINGE-CONTRATO", f"contrato {rep.get('contract')!r}")
    if rep.get("contract_version") != CONTRACT_VERSION:
        raise Refusal("ISTH-FRINGE-VERSAO", str(rep.get("contract_version")))
    for k in REQUIRED:
        if k not in rep:
            raise Refusal("ISTH-FRINGE-CONTRATO", f"campo ausente: {k}")
    if rep["state"] not in STATES:
        raise Refusal("ISTH-FRINGE-CONTRATO", f"state {rep['state']!r}")
    if not isinstance(rep["codes"], list) or any(c not in CODES for c in rep["codes"]):
        raise Refusal("ISTH-FRINGE-CONTRATO", f"codes {rep['codes']!r}")
    if rep["state"] == "drift":
        for k in REQUIRED_DRIFT:
            if k not in rep:
                raise Refusal("ISTH-FRINGE-CONTRATO", f"campo ausente: {k}")
        if rep["kind"] not in KINDS:
            raise Refusal("ISTH-FRINGE-CONTRATO", f"kind {rep['kind']!r}")
        if rep["code"] != DRIFT:
            raise Refusal("ISTH-FRINGE-CONTRATO", f"state drift com code {rep['code']!r}")
        if not isinstance(rep["index"], int) or isinstance(rep["index"], bool) or rep["index"] < 0:
            raise Refusal("ISTH-FRINGE-CONTRATO", f"index {rep['index']!r}")
        if not isinstance(rep["left"], str) or not isinstance(rep["right"], str):
            raise Refusal("ISTH-FRINGE-CONTRATO", "contexto nao e texto")
        lens = rep["lengths"]
        if not isinstance(lens, dict) or set(lens) != {"left", "right"}:
            raise Refusal("ISTH-FRINGE-CONTRATO", f"lengths {lens!r}")
        if rep["length"] != lens["left"]:
            raise Refusal("ISTH-FRINGE-CONTRATO", "length diverge de lengths.left")
        if rep["index"] > min(lens["left"], lens["right"]):
            raise Refusal("ISTH-FRINGE-CONTRATO", f"index {rep['index']} alem do menor lado")
    elif rep["code"] != NO_DRIFT:
        raise Refusal("ISTH-FRINGE-CONTRATO", f"state no-drift com code {rep['code']!r}")
    return {"state": "ok", "stage": "fringe-contract",
            "contract": CONTRACT, "contract_version": CONTRACT_VERSION}


def judge(proposal, reference, *, window=DEFAULT_WINDOW):
    """Veredito trivalente do fringe: '1' identico, '0' deriva, 'REFUSED' fora do contrato.

    E a superficie que o roteador do chao de fabrica usa para medir proposta de
    LLM contra a forma canonica antes de virar recibo.
    """
    try:
        rep = fringe(proposal, reference, window=window)
    except Refusal as e:
        return {"veredito": "REFUSED", "contract": CONTRACT,
                "contract_version": CONTRACT_VERSION,
                "codigo": e.code, "motivo": e.detail,
                "kind": None, "index": None, "report": None}
    return {"veredito": "1" if rep["state"] == "no-drift" else "0",
            "contract": CONTRACT, "contract_version": CONTRACT_VERSION,
            "codigo": rep["code"], "motivo": CODES[rep["code"]],
            "kind": rep.get("kind"), "index": rep.get("index"),
            "report": rep}
