---
title: Fila de trabalho das fábricas
summary: Quadro vivo com apenas itens acionáveis, medidos pela API do GitHub e por suíte em clone limpo. Concluídos saem do quadro ativo e ficam no registro final.
---

# Fila

Medição de 05/12/2026, 07:0x, pela API do GitHub e por suíte executada em clone
limpo do remoto. Nenhum número estimado.
Universo medido: 25 repositórios do escopo, todos com CI verde no branch default.

## Mudanças desta rodada

1. *`equipe-orquestracao` saiu do quadro ativo*: a única dívida medida do
   ecossistema foi fechada em 3cb98dd (04/12 14:10), que remove o `PYTHONPATH`
   fantasma e instala `requirements-ci.txt`. O workflow "Exaustivo - 10.000
   casos" passou a *success* em 04/12 14:10 e 14:14. Suíte medida hoje em clone
   limpo: *146 passed, 12 skipped*
2. *`zephirum-lang` assume a prioridade 1*, por ordem de dependência: é a
   linguagem, e a dívida é dela. Medição de hoje no sha a246094: *nenhum* código
   de admissão ou recusa `ISTH-*` no repositório (busca por `admissao`,
   `admission` e `ISTH-` em todo o Python, resultado vazio). A campanha hostil de
   02/12 mediu 768 exceções cruas em 3.200 casos e *não foi remedida hoje*: o
   número é herdado, com data, e o fato novo é a ausência da porta no remoto
3. `isthmus` recebeu 510a139 (05/12 02:45), que corrige BUDGET-001 e CANON-001
   da auditoria externa. CI success. Suíte hoje: *135 passed, 3 skipped*
4. `zq-ir` recebeu 8c5eac0 (05/12 02:45), que corrige MATH-001: a margem de
   Bonferroni crescia ao contrário. CI success. Suíte hoje: *13 passed, 6 skipped*
5. `imutq` recebeu a5c6611 (04/12 16:22), extensão 0.2.1. Sanidade success.
   Suíte hoje: *38 passed, 11 skipped*
6. *Nenhuma trava estava registrada*, portanto nenhuma expirou por R2
7. Nenhum item novo entrou no quadro ativo nesta rodada

## Quadro ativo

| Repositório | Prioridade medida | Estado | Trava | Evidência |
| --- | --- | --- | --- | --- |
| zephirum-lang | *prioridade 1 fechada*: porta de admissao implementada em e00e5c2. Campanha propria de 3.200 casos, semente 20261205: *1.201 excecoes cruas sem porta, 0 com porta* (630 admitidos, 2.570 recusas com codigo). Suíte 258 passed / 2 skipped antes, *263 passed / 2 skipped depois*. Numero de 02/12 (768) nao e comparavel: gerador diferente | concluido | liberada 05/12 09:40 | e00e5c2, 05/12 09:38, push aceito; campanha e testes em tests/test_admissao_hostil.py | a246094, 02/12 12:45; CI success; import 2.5.10 ok em clone limpo |
| zephirum | ponteiro para o repositório canônico, sem CI por desenho | livre | nenhuma | 7dae070, 20/11 19:30 |
| pennylane-zephirum | sem dívida medida | livre | nenhuma | b97735b, 20/11 13:28, CI success |
| zyql-quantum-vulnerability | sem dívida: falha apenas no workflow manual de publicação, com success posterior no mesmo sha | livre | nenhuma | 7770941, 10/11 14:15 |
| ravi-quantuno | sem dívida: cancels são duplicata de Pages | livre | nenhuma | 23e2969, 01/11 01:51, self-test success |
| quantum-poc | sem dívida medida | livre | nenhuma | 70350aa, 20/11 13:28, CI success |
| zq-ir | sem dívida medida | livre | nenhuma | a9e09e1, 10/11 14:45, CI success |
| zqea-guardian | sem dívida medida | livre | nenhuma | 1b3935b, 01/11 01:54, CI success |
| zqea-seal | sem dívida medida | livre | nenhuma | 9f8cbab, 01/11 01:51, CI success |
| zy-ai-rag | sem dívida medida | livre | nenhuma | 180f742, 10/11 13:55, CI success |
| z-anyon-lab | sem dívida medida | livre | nenhuma | 67d4f08, 01/11 01:54, CI success |
| ediptec-tasks | sem dívida medida | livre | nenhuma | cb3312d, 24/10 03:12, CI success |
| serena-quantum-safe-readiness | sem dívida medida | livre | nenhuma | 3c33c14, 23/11 11:08, CI success |
| serenasolutions | sem dívida medida | livre | nenhuma | 6c2f2ce, 20/11 13:28, CI success |
| serenasolutions.github.io | sem dívida medida | livre | nenhuma | cd6553b, 20/11 13:28, CI success |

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

1. *PR externo Qiskit #1470* (`isthmus`): pronto, sem rebase feito, e agora *6 commits atrás* da main (a main avançou para 510a139). R6 exige aval da mantenedora para atualizar PR externo. Não é oferecido a fábrica
2. *Documento ZSKC*: depende de decisão de escopo e ambição da mantenedora
3. *Cadência das rotinas*: depende de decisão dela

## Registro final, fora do quadro

Saíram por estarem concluídos e medidos, com commit e suíte:

| Repositório | Commit | Suíte medida |
| --- | --- | --- |
| zephirum-lang | a246094, 02/12 12:45 | publicação conferida; suíte não coleta em clone limpo por import de `zephirum_core` |
| the-zyql-zephirum-code | 7e3a5ec, 02/12 12:10 | 9 passed + 13 subtests |
| zeph-bridges | 4fe667c, 03/12 12:07 | 5 passed + 1 skipped, após corrigir falso verde |
| isthmus | 6de82a6, 04/12 01:04 | 124 passed, 3 skipped, 34 subtests |
| decision-receipt | 71f0201, 03/12 16:04 | 15 passed, fronteira hostil |
| quanso-os | 12b6a4c, 01/12 20:06 | 281 passed, 20 skipped, 37 subtests |
| imutq | 4435b20, 03/12 00:00 | 38 passed + 11 skipped |
| qsr-crypto-gate | 24a2442, 03/12 23:07 | 7 passed, após expor o defeito com teste. AUDITADO 04/12: 7 passed em clone limpo, e com o codigo revertido e o teste mantido 1 failed |
| zqea-verify | 39b4e71, 04/12 23:09 | 4 passed no pai, 6 passed no commit, 6 em clone limpo; codigo revertido com testes mantidos: 2 failed |
| zq-gate | 5af316a, 01/12 23:06 | mutação derruba 3 testes |
| equipe-orquestracao | 3cb98dd, 04/12 14:10 | 146 passed, 12 skipped; exaustivo success |
| imutq | a5c6611, 04/12 16:22 | 38 passed, 11 skipped |
| isthmus | 510a139, 05/12 02:45 | 135 passed, 3 skipped; corrige BUDGET-001 e CANON-001 |
| zq-ir | 8c5eac0, 05/12 02:45 | 13 passed, 6 skipped; corrige MATH-001 |

## Auditoria independente de 31/12

Escopo: itens marcados como concluidos nas 24 horas anteriores (30/12 22:01 a
31/12 22:01, America/Sao_Paulo), conferidos na fonte e nao no relatorio de fabrica.
Metodo: leitura do docs/FILA.md no remoto, commits e branches pela API do GitHub.

Nenhum item. Verificados: 0. Contraditos: 0. Nao verificados: 0.

A ultima atualizacao deste arquivo e de 05/12. O push mais recente no isthmus e a
branch feat/calibracao (30389fd, 30/12 13:34 UTC, cerca de 35 h antes desta
auditoria), que nao altera docs/FILA.md e nao foi marcada como concluida.
