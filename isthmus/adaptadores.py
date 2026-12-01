# -*- coding: utf-8 -*-
"""Adaptadores de execucao: a ponte que o Isthmus opera.

Dois lados, cada um com codigo de recusa proprio e nenhum silencio:
- qBraid: simulador gratuito (qir-sv), util como segundo lado do Alignment Two;
- IBM: QPU real pela API v1 da plataforma, com sampler V2.

Regra que vale para os dois: credencial ausente, saldo zero ou dispositivo offline
viram recusa declarada, nunca excecao crua e nunca resultado inventado.
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request

from .errors import Refusal

IBM_BASE = "https://quantum.cloud.ibm.com/api/v1"
# CRN da instancia de quantum-computing; pode ser sobrescrito por IBM_CRN
# User-Agent honesto: identifica o cliente e o projeto. Falsificar navegador
# nao e necessario para a API e esconde de quem e a chamada.
IBM_UA = "isthmus/0.1.1 (+https://github.com/SerenaSolutions/isthmus)"


def _http(metodo, url, cabecalhos, corpo=None, timeout=90):
    """HTTP por urllib. Cabecalhos e segredo ficam na requisicao, nunca em argv."""
    dados = json.dumps(corpo).encode("utf-8") if corpo is not None else None
    req = urllib.request.Request(url, data=dados, method=metodo)
    for k, v in cabecalhos.items():
        req.add_header(k, v)
    if dados is not None:
        req.add_header("content-type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            texto, codigo = r.read().decode("utf-8", "replace"), r.status
    except urllib.error.HTTPError as e:
        texto, codigo = e.read().decode("utf-8", "replace"), e.code
    except Exception as e:
        return 0, {"bruto": f"{type(e).__name__}: {e}"}
    try:
        return codigo, json.loads(texto or "{}")
    except json.JSONDecodeError:
        return codigo, {"bruto": texto[:300]}


# ----------------------------------------------------------------- qBraid
def qbraid_simulador(portoes, shots=1024, dispositivo="qbraid:qbraid:sim:qir-sv"):
    """Executa no simulador gratuito do qBraid. Sem credito, recusa ISTH-BUDGET."""
    chave = os.environ.get("QBRAID_API_KEY") or os.environ.get("QBRAID_CHAVE")
    if not chave:
        raise Refusal("ISTH-BUDGET", "QBRAID_API_KEY ausente")
    try:
        from qbraid.runtime import QbraidProvider
    except ImportError:
        raise Refusal("ISTH-BUDGET", "SDK do qBraid ausente")
    from qiskit import QuantumCircuit
    n = 1 + max(max(p[1:]) for p in portoes)
    qc = QuantumCircuit(n, n)
    for porta in portoes:
        nome = porta[0].upper()
        if nome == "H":
            qc.h(porta[1])
        elif nome == "X":
            qc.x(porta[1])
        elif nome == "CNOT":
            qc.cx(porta[1], porta[2])
        else:
            raise ValueError(f"porta fora do conjunto: {nome}")
    qc.measure(range(n), range(n))
    try:
        alvo = QbraidProvider(api_key=chave).get_device(dispositivo)
        resultado = alvo.run(qc, shots=shots).result()
    except Exception as e:
        texto = str(e)
        if "Insufficient qBraid credits" in texto:
            raise Refusal("ISTH-BUDGET", "saldo qBraid em zero")
        raise Refusal("ISTH-BUDGET", f"qbraid: {texto[:120]}")
    contagens = resultado.data.get_counts()
    return {k.replace(" ", ""): int(v) for k, v in contagens.items()}


# ----------------------------------------------------------------- IBM
def _ibm_token():
    chave = os.environ.get("IBM_API_KEY")
    if not chave:
        raise Refusal("ISTH-BUDGET", "IBM_API_KEY ausente")
    corpo = urllib.parse.urlencode({
        "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
        "apikey": chave,
        "response_type": "cloud_iam",
    }).encode("utf-8")
    req = urllib.request.Request("https://iam.cloud.ibm.com/identity/token",
                                 data=corpo, method="POST")
    req.add_header("content-type", "application/x-www-form-urlencoded")
    req.add_header("Accept", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            token = json.loads(r.read().decode("utf-8"))["access_token"]
    except Exception:
        raise Refusal("ISTH-BUDGET", "credencial IBM recusada pelo IAM") from None
    return token


def _ibm(caminho, metodo="GET", corpo=None):
    token = _ibm_token()
    crn = os.environ.get("IBM_CRN")
    if not crn:
        raise Refusal("ISTH-BUDGET",
                      "IBM_CRN ausente: a instancia do operador precisa ser declarada")
    return _http(metodo, f"{IBM_BASE}{caminho}",
                 {"Authorization": f"Bearer {token}", "Service-CRN": crn,
                  "IBM-API-Version": "2025-05-01", "Accept": "application/json",
                  "User-Agent": IBM_UA}, corpo)


def ibm_dispositivos():
    codigo, dados = _ibm("/backends")
    if codigo != 200:
        raise Refusal("ISTH-BUDGET", f"listagem IBM falhou: {codigo}")
    return [d["name"] for d in dados.get("devices", [])
            if d.get("status", {}).get("name") == "online"]


def ibm_executar(qasm, backend="ibm_kingston", shots=1024, timeout=600):
    """Submete um circuito OpenQASM 3 ao QPU real e devolve as contagens."""
    codigo, resp = _ibm("/jobs", "POST", {"program_id": "sampler", "backend": backend,
                                          "params": {"version": 2, "pubs": [[qasm, None, shots]]}})
    if codigo != 200 or "id" not in resp:
        raise Refusal("ISTH-BUDGET", f"submissao recusada: {codigo} {str(resp)[:120]}")
    job = resp["id"]
    import time
    for _ in range(max(1, timeout // 10)):
        _, st = _ibm(f"/jobs/{job}")
        estado = st.get("state") or st.get("status") or {}
        if isinstance(estado, dict):
            estado = estado.get("name") or estado.get("status")
        if str(estado).lower() == "completed":
            _, res = _ibm(f"/jobs/{job}/results")
            amostras = res["results"][0]["data"]["c"]["samples"]
            n = int(res["results"][0]["data"]["c"].get("num_bits", 0)) or _bits(qasm)
            contagens = {}
            for s in amostras:
                k = format(int(s, 16), f"0{n}b")
                contagens[k] = contagens.get(k, 0) + 1
            return {"job": job, "backend": backend, "contagens": contagens}
        if str(estado).lower() in ("failed", "error", "cancelled"):
            raise Refusal("ISTH-BUDGET", f"job {job} terminou em {estado}")
        time.sleep(10)
    raise Refusal("ISTH-BUDGET", f"job {job} nao terminou em {timeout}s")


def ibm_executar_circuito(circuito, backend="ibm_kingston", shots=1024, timeout=600):
    """Recebe um QuantumCircuit, transpila para os portoes nativos do alvo e executa."""
    from qiskit import transpile, qasm3
    codigo, conf = _ibm(f"/backends/{backend}/configuration")
    if codigo != 200:
        raise Refusal("ISTH-BUDGET", f"configuracao de {backend} indisponivel")
    base = [g for g in conf["basis_gates"] if g != "xslow"]   # xslow nao e portao padrao do Qiskit
    pronto = transpile(circuito, basis_gates=base, coupling_map=conf["coupling_map"],
                       optimization_level=1, seed_transpiler=17)
    return ibm_executar(qasm3.dumps(pronto), backend=backend, shots=shots, timeout=timeout)


def _bits(qasm):
    for linha in qasm.splitlines():
        if linha.strip().startswith("bit["):
            return int(linha.split("[")[1].split("]")[0])
    return 0
