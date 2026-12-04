# Changelog

Formato: versão, data, o que mudou e o que quebra.

## Não publicado — 24/11/2026

### Adicionado
- Contrato `ISTH-FRINGE` v1.0.0: `fringe` passa a devolver envelope fixo
  (`contract`, `contract_version`, `state`, `length`, `code`, `profiles`, `codes`)
  e, em deriva, `index`, `kind`, `lengths`, `left`, `right`
- `fringe.verify_report` (confere relatório contra o contrato) e `fringe.judge`
  (veredito trivalente `1` / `0` / `REFUSED`, nunca levanta)
- 7 códigos `ISTH-FRINGE-*` no catálogo; 2 deles são estado, não recusa
- `docs/ISTHMUS_fringe_contrato_v1.0.0_2026-11-24.md` com a spec versionada
- `tests/test_fringe_contrato.py`: 28 testes, um por cláusula (114 → 142 coletados)

### Quebra
- `fringe` com entrada fora do contrato (`int`, `None`, `dict` sem `"bytes"`)
  recusa com `ISTH-FRINGE-TIPO` em vez de estourar `KeyError` ou comparar objetos
  arbitrários. É intencional: instrumento que aceita qualquer coisa não mede nada
- nenhuma chave do relatório foi removida e nenhum valor existente mudou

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
