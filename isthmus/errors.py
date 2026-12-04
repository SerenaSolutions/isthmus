# -*- coding: utf-8 -*-
"""Codigos do Isthmus. Um codigo por motivo, e o motivo vem declarado.

Todo codigo de recusa comeca com ISTH-. Os codigos ISTH-FRINGE-NO-DRIFT e
ISTH-FRINGE-DRIFT nomeiam estado do contrato ISTH-FRINGE, nao recusa.
"""

CODES = {
    "ISTH-PROFILE": "perfil de canonizacao desconhecido",
    "ISTH-SHUTTER": "campo, tipo ou tamanho fora do contrato",
    "ISTH-RAMP-SHORT": "serie insuficiente para ajuste de rampa",
    "ISTH-RAMP-BREAK": "serie nao monotona: rampa quebrada",
    "ISTH-REFASE-BAND": "deslocamento de fase acima da banda declarada",
    "ISTH-BUDGET": "orcamento de tiros ou chamadas esgotado",
    "ISTH-SHOTS": "tiros executados diferentes dos declarados",
    "ISTH-ALIGNMENT-DRIFT": "duas rodadas de alinhamento divergem alem da banda",
    "ISTH-MITIG-UNDECLARED": "mitigacao aplicada sem declaracao",
    "ISTH-TRANSPILE-LOSS": "perda na ida e volta do circuito",
    "ISTH-FLOW": "sequencia de ciclo invalida",
    "ISTH-BAND-OPTIMISM": "banda declarada mais estreita que o ruido medido",
    "ISTH-COARSE-SCHEMA": "fase grossa: esquema invalido",
    "ISTH-COARSE-GRAMATICA": "fase grossa: versao de gramatica invalida",
    "ISTH-COARSE-CAMPO": "fase grossa: campo obrigatorio ausente",
    "ISTH-FINE-SEAL": "fase fina: selo nao confere",
    "ISTH-CHAIN-SHOWER": "cadeia rompida: dano distribuido",
    "ISTH-CANON-TIPO": "payload nao serializavel em JSON canonico",
    "ISTH-FRINGE-TIPO": "entrada do fringe fora do contrato: nao e bytes, str nem canonizacao com bytes",
    "ISTH-FRINGE-JANELA": "janela de contexto do fringe fora do contrato",
    "ISTH-FRINGE-CONTRATO": "relatorio do fringe fora do contrato ISTH-FRINGE",
    "ISTH-FRINGE-VERSAO": "versao do contrato ISTH-FRINGE desconhecida",
    "ISTH-FRINGE-PERFIL": "perfis de canonizacao declarados divergem entre os dois lados",
    "ISTH-FRINGE-NO-DRIFT": "bytes canonicos identicos",
    "ISTH-FRINGE-DRIFT": "bytes canonicos divergentes",
    "ISTH-SAMPLER-FAIL": "backend falhou durante a amostragem",
    "ISTH-SAMPLER-FORMATO": "contagens fora do formato esperado",
    "ISTH-STH-NOT-ALLOWED": "STH nao decide: derivada so sela, verifica e encadeia",
    "ISTH-MCP-FALHA": "fronteira MCP capturou falha nao classificada",
}


class Refusal(Exception):
    """Recusa declarada: sempre com codigo do catalogo."""

    def __init__(self, code, detail=""):
        if code not in CODES:
            raise ValueError(f"codigo fora do catalogo: {code}")
        self.code = code
        self.detail = detail
        super().__init__(f"{code}: {detail}" if detail else code)
