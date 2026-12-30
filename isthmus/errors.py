# -*- coding: utf-8 -*-
"""Codigos de recusa do Isthmus. Um codigo por motivo, e o motivo vem declarado."""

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
    "ISTH-CANON-NUMERO": "NaN ou Infinity nao pertencem ao JSON estrito (RFC 8259)",
    "ISTH-BUDGET-TIPO": "orcamento exige inteiro; bool, fracionario e texto recusam",
    "ISTH-BUDGET-VALOR": "orcamento negativo recusado antes de qualquer consumo",
    "ISTH-SAMPLER-FAIL": "backend falhou durante a amostragem",
    "ISTH-SAMPLER-FORMATO": "contagens fora do formato esperado",
    "ISTH-STH-NOT-ALLOWED": "STH nao decide: derivada so sela, verifica e encadeia",
    "ISTH-MCP-FALHA": "fronteira MCP capturou falha nao classificada",
    "ISTH-CALIB-DADOS": "calibracao: perfil de backend incompleto ou implausivel",
    "ISTH-CALIB-ORCAMENTO": "calibracao: erro estimado acima do orcamento declarado",
    "ISTH-CALIB-FILA": "calibracao: fila do backend acima do limite aceito",
}


class Refusal(Exception):
    """Recusa declarada: sempre com codigo do catalogo."""

    def __init__(self, code, detail=""):
        if code not in CODES:
            raise ValueError(f"codigo fora do catalogo: {code}")
        self.code = code
        self.detail = detail
        super().__init__(f"{code}: {detail}" if detail else code)
