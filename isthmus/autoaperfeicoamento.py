# -*- coding: utf-8 -*-
"""Autoaperfeicoamento recursivo das regras de decisao, com prova e selo.

O ciclo e estreito de proposito: ele reescreve a REPRESENTACAO da regra, nao o
motor. Cada passo so entra se (a) a equivalencia for provada por avaliacao
exaustiva num dominio declarado, (b) o custo cair, e (c) o passo for selado.
Sem prova, recusa. Sem ganho, ponto fixo. Sem orcamento, para e declara.

Isto nao e uma IA que se reescreve. E uma busca gulosa por regras menores,
com prova no lugar de confianca.
"""
from dataclasses import dataclass, field

from .errors import Refusal
from .receipt import build, verify

# --- representacao da regra ------------------------------------------------
# expr: ("p",) | ("limiar",) | ("eps",) | ("const", bool)
# regra: expr booleana sobre as expressoes acima


def avaliar(regra, env):
    """Avalia a regra num ambiente {'p':..,'limiar':..,'eps':..}."""
    tipo = regra[0]
    if tipo == "const":
        return regra[1]
    if tipo in ("p", "limiar", "eps"):
        return env[tipo]
    if tipo == "lt":
        return avaliar(regra[1], env) < avaliar(regra[2], env)
    if tipo == "and":
        return avaliar(regra[1], env) and avaliar(regra[2], env)
    if tipo == "or":
        return avaliar(regra[1], env) or avaliar(regra[2], env)
    if tipo == "not":
        return not avaliar(regra[1], env)
    raise Refusal("ISTH-AUTO-FORMA", str(tipo))


def tamanho(regra):
    """Numero de nos: a metrica que o ciclo minimiza."""
    if regra[0] in ("const", "p", "limiar", "eps"):
        return 1
    if regra[0] == "lt":
        return 1 + tamanho(regra[1]) + tamanho(regra[2])
    if regra[0] in ("and", "or"):
        return 1 + tamanho(regra[1]) + tamanho(regra[2])
    if regra[0] == "not":
        return 1 + tamanho(regra[1])
    return 1


# --- transformacoes --------------------------------------------------------

def _dobra_constante(regra):
    if regra[0] not in ("and", "or"):
        return None
    a, b = regra[1], regra[2]
    if regra[0] == "and":
        if a == ("const", False) or b == ("const", False):
            return ("const", False)
        if a == ("const", True):
            return b
        if b == ("const", True):
            return a
    else:
        if a == ("const", True) or b == ("const", True):
            return ("const", True)
        if a == ("const", False):
            return b
        if b == ("const", False):
            return a
    return None


def _idempotencia(regra):
    if regra[0] in ("and", "or") and regra[1] == regra[2]:
        return regra[1]
    return None


def _absorcao(regra):
    if regra[0] == "or" and regra[2][0] == "and" and regra[2][1] == regra[1]:
        return regra[1]
    if regra[0] == "and" and regra[2][0] == "or" and regra[2][1] == regra[1]:
        return regra[1]
    return None


def _dupla_negacao(regra):
    if regra[0] == "not" and regra[1][0] == "not":
        return regra[1][1]
    return None


TRANSFORMACOES = (
    ("dobra_constante", _dobra_constante),
    ("idempotencia", _idempotencia),
    ("absorcao", _absorcao),
    ("dupla_negacao", _dupla_negacao),
)


def _reescrever(regra, transformacao):
    """Aplica a transformacao na raiz ou em qualquer subarvore."""
    nova = transformacao(regra)
    if nova is not None:
        return nova
    if regra[0] == "lt":
        for i in (1, 2):
            filho = _reescrever(regra[i], transformacao)
            if filho != regra[i]:
                return (regra[0], filho, regra[2]) if i == 1 else (regra[0], regra[1], filho)
    elif regra[0] in ("and", "or"):
        for i in (1, 2):
            filho = _reescrever(regra[i], transformacao)
            if filho != regra[i]:
                return (regra[0], filho, regra[2]) if i == 1 else (regra[0], regra[1], filho)
    elif regra[0] == "not":
        filho = _reescrever(regra[1], transformacao)
        if filho != regra[1]:
            return ("not", filho)
    return regra


# --- dominio e prova -------------------------------------------------------

def dominio(passos=7, limiares=(0.0, 0.25, 0.5, 0.75, 1.0)):
    """Grade finita e declarada sobre a qual a equivalencia e provada."""
    saida = []
    for i in range(passos + 1):
        p = round(i / passos, 4)
        for lim in limiares:
            for eps in (0.0, 0.05, 0.15, 0.3):
                saida.append({"p": p, "limiar": lim, "eps": eps})
    return saida


def equivalente(a, b, ambientes=None):
    """Prova por exaustao no dominio. Fora do dominio, nao ha prova."""
    ambientes = dominio() if ambientes is None else ambientes
    if not ambientes:
        raise Refusal("ISTH-AUTO-SEM-DOMINIO", "dominio vazio")
    for env in ambientes:
        if avaliar(a, env) != avaliar(b, env):
            return False
    return True


# --- ciclo -----------------------------------------------------------------

@dataclass
class Passo:
    profundidade: int
    transformacao: str
    antes: tuple
    depois: tuple
    nos_antes: int
    nos_depois: int
    selo: str = ""


@dataclass
class Resultado:
    regra: tuple
    passos: list = field(default_factory=list)
    estado: str = ""
    motivo: str = ""

    def recibo(self):
        return build(verdict="1" if self.estado == "ponto_fixo" else "0",
                     p0=0.0, n=len(self.passos), shots=len(self.passos), seed=0,
                     mode="exact", error_bound=0.0)


def ciclo(regra, profundidade_max=6, orcamento=64, ambientes=None):
    """Recursao limitada: cada volta so aceita passo provado e mais barato."""
    ambientes = dominio() if ambientes is None else ambientes
    atual = regra
    passos = []
    tentativas = 0

    for profundidade in range(1, profundidade_max + 1):
        melhorou = False
        for nome, transformacao in TRANSFORMACOES:
            if tentativas >= orcamento:
                return Resultado(atual, passos, "orcamento_esgotado",
                                 "parou em %d tentativas" % tentativas)
            tentativas += 1
            candidata = _reescrever(atual, transformacao)
            if candidata == atual:
                continue
            if tamanho(candidata) >= tamanho(atual):
                continue
            if not equivalente(atual, candidata, ambientes):
                raise Refusal("ISTH-AUTO-DIVERGE", nome)
            passo = Passo(profundidade, nome, atual, candidata,
                          tamanho(atual), tamanho(candidata))
            passo.selo = build(verdict="1", p0=0.0, n=tamanho(candidata),
                               shots=tamanho(atual), seed=profundidade,
                               mode="exact", error_bound=0.0)["seal"]
            passos.append(passo)
            atual = candidata
            melhorou = True
            break
        if not melhorou:
            return Resultado(atual, passos, "ponto_fixo",
                             "nenhuma transformacao provada e mais barata")

    return Resultado(atual, passos, "profundidade_maxima",
                     "parou no limite de %d niveis" % profundidade_max)
