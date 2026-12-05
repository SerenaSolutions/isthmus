---
title: Fila de trabalho das fábricas
summary: Quadro vivo com apenas itens acionáveis, medidos pela API do GitHub e por suíte em clone limpo. Concluídos saem do quadro ativo e ficam no registro final.
---

# Fila

Medição de 04/12/2026, 07:0x, pela API do GitHub e por suíte executada em clone
limpo do remoto. Nenhum número estimado.
Universo medido: 25 repositórios do escopo, 24 com CI verde e 1 vermelho.

## Mudanças desta rodada

1. `equipe-orquestracao` mantém a prioridade 1 e é a *única dívida medida* do
   ecossistema. O workflow "Exaustivo - 10.000 casos pela matriz" falhou em *5
   execuções seguidas* no sha d58ec26 (28/11, 29/11, 30/11, 02/12, 03/12 06:05).
   Não houve execução em 01/12 nem até as 07:00 de 04/12. A suíte do repositório
   passa em clone limpo (*146 passed, 12 skipped*), então o defeito é do workflow:
   `PYTHONPATH: ".:../zl/src"` aponta para um diretório que o runner nunca cria,
   porque `zephirum-lang` não é checado out como `zl`
2. `isthmus` recebeu 6de82a6 (04/12 01:04, auditoria de 03/12). CI success. Suíte
   medida hoje: *124 passed, 3 skipped, 34 subtests*
3. `zeph-bridges` recebeu 4fe667c (03/12 12:07), que corrige o falso verde do
   portão. CI success, sem dívida
4. `zyql-quantum-vulnerability` reconfirmado como *não dívida*: o `failure` que
   aparece nos check-runs do sha 7770941 é o workflow manual "Publicar no PyPI" de
   10/11 14:41, com *success* às 14:46 no mesmo sha. O CI de código é verde
5. `ravi-quantuno` reconfirmado como *não dívida*: os `cancelled` são duplicatas do
   `pages build and deployment` no mesmo sha. `ravi-quantuno self-test` é success
6. *Nove itens concluídos saíram do quadro ativo*, conforme ordem da mantenedora.
   Ficam no registro final deste documento, não na fila
7. *Nenhuma trava estava registrada*, portanto nenhuma expirou por R2

## Quadro ativo

| Repositório | Prioridade medida | Estado | Trava | Evidência |
| --- | --- | --- | --- | --- |
| equipe-orquestracao | workflow "Exaustivo - 10.000 casos" vermelho em *5 execuções seguidas* no sha d58ec26, a última em 03/12 06:05. Causa: 488/10.000 falhas por `ModuleNotFoundError: zephirum`, PYTHONPATH `../zl/src` inexistente no runner | livre | nenhuma | suíte local *146 passed, 12 skipped* em 04/12; defeito é do workflow, não do código |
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

1. *PR externo Qiskit #1470* (`isthmus`): pronto, sem rebase feito. R6 exige aval
   da mantenedora para abrir ou atualizar PR externo. Não é oferecido a fábrica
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
