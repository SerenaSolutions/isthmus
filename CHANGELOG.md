# Changelog

Formato: versão, data, o que mudou e o que quebra.

## 1.0.0 — 04/12/2026

Alinhamento da versão pública e guarda contra divergência.

### Corrigido
- `pyproject.toml`, `README.md` e o user-agent dos adaptadores passam a declarar
  a mesma versão do código (`isthmus.__version__`). Antes, o `pyproject` marcava
  0.1.1 enquanto o pacote dizia 1.0.0
- contagem de testes anunciada no README deixa de ser número solto e passa a ter
  piso verificado pela suíte

### Adicionado
- `tests/test_versao.py`: guarda que reprova divergência entre `pyproject`,
  código, README e CHANGELOG
- `tests/test_integracao_alvos.py`: contrato de recusa por alvo, com execução ao
  vivo somente sob opt-in explícito

### Não muda
- nenhuma função pública teve assinatura alterada
- nenhum código de recusa foi renomeado

## 0.1.1 — 17/11/2026

Correção de nomenclatura. Ver `docs/ERRATA.md`, entrada E-001.

### Corrigido
- `ISTH` é a abreviação de Isthmus; `STH` passa a ser sublinguagem derivada, com
  semântica própria, em vez de apelido da mesma CLI
- `sth decide` recusa com `ISTH-STH-NOT-ALLOWED` em vez de decidir silenciosamente

### Adicionado
- `isthmus/sth.py` com `seal`, `verify`, `chain` e `derive`
- `isthmus/sth_cli.py` e entry point `sth` separado
- 10 testes novos, 42 no total

### Quebra
- quem chamava `sth decide` passa a receber recusa. É intencional

## 0.1.0 — 17/11/2026

Primeira publicação: 14 algoritmos em três camadas, recibo com fase grossa e fase
fina, verificação de cadeia, 17 códigos de recusa, zero dependência externa.
