# -*- coding: utf-8 -*-
"""Budget: contador de tiros e chamadas de oraculo. Recusa antes de estourar."""
from .errors import Refusal


def _inteiro(valor, nome):
    """Recusa bool, fracionario e texto: orcamento e contagem discreta."""
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise Refusal("ISTH-BUDGET-TIPO", f"{nome}={valor!r}")
    return valor


def _limite(valor, nome):
    valor = _inteiro(valor, nome)
    if valor < 0:
        raise Refusal("ISTH-BUDGET-VALOR", f"{nome}={valor}")
    return valor


def _quantidade(valor, nome):
    valor = _inteiro(valor, nome)
    if valor < 0:
        raise Refusal("ISTH-BUDGET-VALOR", f"{nome}={valor} negativo")
    return valor


class Budget:
    def __init__(self, shots, oracle_calls=1):
        self.shots_limit = _limite(shots, "shots")
        self.oracle_limit = _limite(oracle_calls, "oracle_calls")
        self.shots_used = 0
        self.oracle_used = 0

    def spend(self, shots=0, oracle=0):
        shots = _quantidade(shots, "shots")
        oracle = _quantidade(oracle, "oracle")
        if self.shots_used + shots > self.shots_limit:
            raise Refusal("ISTH-BUDGET", f"tiros {self.shots_used}+{shots} > {self.shots_limit}")
        if self.oracle_used + oracle > self.oracle_limit:
            raise Refusal("ISTH-BUDGET", f"oraculo {self.oracle_used}+{oracle} > {self.oracle_limit}")
        self.shots_used += shots
        self.oracle_used += oracle
        return self.snapshot()

    def snapshot(self):
        return {"shots_used": self.shots_used, "shots_limit": self.shots_limit,
                "oracle_used": self.oracle_used, "oracle_limit": self.oracle_limit}
