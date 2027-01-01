---
title: Fila de trabalho das fábricas
summary: Quadro vivo com apenas itens acionáveis, medidos pela API do GitHub e por suíte em clone limpo. Concluídos saem do quadro ativo e ficam no registro final.
---

# Fila

Medição de 01/01/2027, 07:0x, pela API do GitHub e por suíte executada em clone
limpo do remoto. Nenhum número estimado.
Universo medido: 25 repositórios do escopo, todos com CI success no branch default.

## Mudanças desta rodada

1. *`zephirum-lang` saiu do quadro ativo*: o item da porta de admissão foi
   concluído em e00e5c2 (05/12 12:06). Suíte de hoje em clone limpo *não coleta*:
   3 erros de coleta, `ModuleNotFoundError: No module named 'zephirum_core'`.
   Não verificado se instalação padrão resolve. Último commit ba91e38 (15/12
   12:07, bumps de dependência). CI success em 31/12 15:09
2. *`zephirum-lang` volta ao quadro por dívida medida*: a suíte não coleta em
   clone limpo. Existe o PR #192 aberto desde 26/12 com o mesmo tema, e ele está
   *bloqueado* esperando aval (R6). Check `deploy preview` em failure, os demais
   success. Estado: bloqueado, não é oferecido a fábrica
3. *`isthmus` entrou no quadro*: dois PRs abertos com conflito de merge
   (`mergeable: false`, estado `dirty`), #11 (3 commits, atualizado 15/12) e #7
   (1 commit, atualizado 02/12). Merge exige aval (R6). Suíte de hoje: *145
   passed, 7 skipped, 34 subtests*. Último commit 7a2710c (01/01 01:07, auditoria
   de 31/12). CI success. Antes do quadro, recebeu 7a85b2b e ca55791 (15/12 12:06)
4. *`zq-ir` saiu da dívida*: PR #3 mergeado em 26/12 02:39 (a4e7a76), corrige o
   oráculo de paridade zero (issue #2) e a monotonicidade da recusa. Suíte de hoje:
   *20 passed, 6 skipped*. CI success
5. *`imutq` continua sem dívida de código*, mas tem dois PRs abertos, #3 e #2,
   ambos `mergeable: clean` e checks success, esperando aval (R6)
6. *`equipe-orquestracao` tem o PR #3 aberto desde 12/11, `mergeable: clean`*,
   esperando aval (R6)
7. *PR Qiskit/ecosystem #1470 saiu do bloqueado*: foi mergeado em 03/12 19:47
   UTC, merge commit 216dc0e1bc28. O registro anterior estava desatualizado
8. *Nenhuma trava estava ativa*, portanto nenhuma expirou por R2
9. *`feat/calibracao` no isthmus* (30389fd, 30/12 13:34) é branch sem PR aberto e
   não altera docs/FILA.md. Registrada como observação, não como item

## Quadro ativo

| Repositório | Prioridade medida | Estado | Trava | Evidência |
| --- | --- | --- | --- | --- |
| zephirum-lang | prioridade 1 por dependência: suíte não coleta em clone limpo (3 erros, `ModuleNotFoundError: zephirum_core`); PR #192 aberto desde 26/12 com o mesmo tema | bloqueado (espera aval) | nenhuma | ba91e38, 15/12 12:07; CI success em 31/12 15:09; PR #192 com deploy preview em failure |
| isthmus | PRs #11 e #7 com conflito de merge (`dirty`); suíte 145 passed / 7 skipped / 34 subtests | bloqueado (espera aval) | nenhuma | 7a2710c, 01/01 01:07; CI success; #11 em 15/12, #7 em 02/12 |
| zq-ir | sem dívida medida: PR #3 mergeado em 26/12 | livre | nenhuma | a4e7a76, 26/12 02:39; suíte 20 passed / 6 skipped; CI success |
| zephirum | ponteiro para o repositório canônico, sem CI por desenho | livre | nenhuma | 7dae070, 20/11 19:30 |
| pennylane-zephirum | sem dívida medida | livre | nenhuma | b97735b, 20/11 13:28, CI success |
| zyql-quantum-vulnerability | sem dívida medida | livre | nenhuma | 7770941, 10/11 14:15 |
| ravi-quantuno | sem dívida medida | livre | nenhuma | 23e2969, 01/11 01:51 |
| quantum-poc | sem dívida medida | livre | nenhuma | 70350aa, 20/11 13:28 |
| zqea-guardian | sem dívida medida | livre | nenhuma | 1b3935b, 01/11 01:54 |
| zqea-seal | sem dívida medida | livre | nenhuma | 9f8cbab, 01/11 01:51 |
| zy-ai-rag | sem dívida medida | livre | nenhuma | 180f742, 10/11 13:55 |
| z-anyon-lab | sem dívida medida | livre | nenhuma | 67d4f08, 01/11 01:54 |
| ediptec-tasks | sem dívida medida | livre | nenhuma | cb3312d, 24/10 03:12 |
| serena-quantum-safe-readiness | sem dívida medida | livre | nenhuma | 3c33c14, 23/11 11:08 |
| serenasolutions | sem dívida medida | livre | nenhuma | 6c2f2ce, 20/11 13:28 |
| serenasolutions.github.io | sem dívida medida | livre | nenhuma | cd6553b, 20/11 13:28 |

## Auditoria independente de 04/12

Escopo: itens marcados concluidos nas 24 horas anteriores, conferidos na fonte e nao
no relatorio de fabrica. Metodo: commit conferido na API do GitHub, clone limpo,
suite rodada, e reversao seletiva (codigo revertido, testes mantidos) para provar que
o teste novo depende da correcao.

1. *qsr-crypto-gate*, 24a2442: *verificado*. Commit existe em 03/12 23:07. Suite 7
   passed em clone limpo. Codigo revertido com teste mantido: 1 failed
2. *zqea-verify*, 39b4e71: *verificado*. Commit existe em 04/12 23:09. Suite 4
   passed no pai e 6 no commit, reproduzindo o numero publicado. Codigo revertido
   com testes mantidos: 2 failed

Contraditos: 0. Nao verificados: 0.

Dois achados de registro, sem efeito sobre o codigo:

1. `zqea-verify` estava com texto de concluido e estado `livre` na coluna. Corrigido
2. `zqea-verify` versiona `__pycache__/*.pyc`, inclusive .pyc de teste. O revert
   falhou na primeira tentativa por isso. Nao invalida a correcao, mas suja o diff
   e pode mascarar resultado

## Bloqueado, esperando a mantenedora

PRs abertos, todos dependendo de aval para merge (R6):

1. `zephirum-lang` #192: suíte não aborta por dependência opcional, 26/12. Check `deploy preview` em failure
2. `isthmus` #11: guarda do CHANGELOG contra versão pública sem nota, 3 commits, atualizado 15/12. Com conflito
3. `isthmus` #7: contrato ISTH-FRINGE v1.0.0, 02/12. Com conflito
4. `imutq` #3: publica na Edge Add-ons quando a versão do manifest muda, 02/12. Limpo
5. `imutq` #2: gate de pytest, 22/11. Limpo
6. `equipe-orquestracao` #3: organização do estado no workflow, 12 commits, 12/11. Limpo

Decisões de escopo ainda abertas:

7. *Documento ZSKC*: depende de decisão de escopo e ambição da mantenedora
8. *Cadência das rotinas*: depende de decisão dela

## Registro final, fora do quadro

Saíram por estarem concluídos e medidos, com commit e suíte:

| Repositório | Commit | Suíte medida |
| --- | --- | --- |
| zephirum-lang | e00e5c2, 05/12 12:06 | porta de admissão: 263 passed / 2 skipped na entrega; hoje não coleta em clone limpo (ModuleNotFoundError zephirum_core) |
| the-zyql-zephirum-code | 7e3a5ec, 02/12 12:10 | 9 passed + 13 subtests |
| zeph-bridges | 4fe667c, 03/12 12:07 | 5 passed + 1 skipped, após corrigir falso verde |
| isthmus | 6de82a6, 04/12 01:04 | 124 passed, 3 skipped, 34 subtests |
| decision-receipt | 71f0201, 03/12 16:04 | 15 passed, fronteira hostil |
| quanso-os | 12b6a4c, 01/12 20:06 | 281 passed, 20 skipped, 37 subtests |
| imutq | 4435b20, 03/12 00:00 | 38 passed + 11 skipped |
| qsr-crypto-gate | 24a2442, 03/12 23:07 | 7 passed, após expor o defeito com teste. AUDITADO 04/12 |
| zqea-verify | 39b4e71, 04/12 23:09 | 6 passed em clone limpo; AUDITADO 04/12 |
| zq-gate | 5af316a, 01/12 23:06 | mutação derruba 3 testes |
| equipe-orquestracao | 3cb98dd, 04/12 14:10 | 146 passed, 12 skipped; exaustivo success |
| imutq | a5c6611, 04/12 16:22 | 38 passed, 11 skipped |
| isthmus | 510a139, 05/12 02:45 | 135 passed, 3 skipped; corrige BUDGET-001 e CANON-001 |
| zq-ir | 8c5eac0, 05/12 02:45 | 13 passed, 6 skipped; corrige MATH-001 |
| zq-ir | a4e7a76, 26/12 02:39 | 20 passed, 6 skipped; PR #3, oráculo de paridade zero |
| isthmus | 7a2710c, 01/01 01:07 | 145 passed, 7 skipped, 34 subtests; auditoria de 31/12 |

