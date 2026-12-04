---
title: Fila de trabalho das fábricas
summary: Quadro vivo de itens por repositório, com prioridade medida, estado, dono da trava e evidência, editado por commit conforme docs/ORQUESTRACAO.md.
---

# Fila

Medição de 03/12/2026, 07:0x, pela API do GitHub e por suíte executada em clone
limpo do remoto. Nenhum número estimado.
Universo medido: 25 repositórios do escopo, 24 com CI verde e 1 vermelho.

## Mudanças desta rodada

1. `equipe-orquestracao` mantém a prioridade 1, agora com *causa medida* e não com
   sintoma. O job "10.000 casos pela matriz" falha com 488 falhas em 10.000, todas
   `ModuleNotFoundError: No module named 'zephirum'`, no alvo L2-01. A causa é o
   `PYTHONPATH: ".:../zl/src"` do workflow, que aponta para um diretório que o
   runner nunca cria: o `zephirum-lang` não é checado out como `zl`. A suíte do
   repositório passa (146 passed, 12 skipped), então o defeito é do workflow, não
   do código
2. `quanso-os` teve o número publicado corrigido: a fila citava 264 passed e 37
   skipped; a medição de hoje dá *281 passed, 20 skipped, 37 subtests*. A ressalva
   do auditor fica resolvida pela medição, e o estado é melhor que o relatado
3. `isthmus` teve a contagem corrigida: a fila citava 127 OK; a medição de hoje dá
   *124 passed, 3 skipped, 34 subtests*. O efeito protetor continua provado pela
   mutação da auditoria, o número é que estava inflado em 3
4. `imutq` recebeu o PR #4 (merge 4435b20): estados de assinatura, escape de campos
   e acessibilidade. CI success, suíte 38 passed e 11 skipped, igual ao medido antes
   do merge
5. `zephirum-lang` recebeu a246094 (mapa de infraestrutura e pacotes de deploy),
   CI success. Sem dívida
6. Entraram no quadro os quatro repositórios do escopo que a tabela não listava:
   `ediptec-tasks`, `serena-quantum-safe-readiness`, `serenasolutions` e
   `serenasolutions.github.io`. Os quatro com CI verde e sem dívida medida
7. Nenhuma trava estava registrada, portanto nenhuma expirou por R2

| Repositório | Prioridade medida | Estado | Trava | Evidência |
| --- | --- | --- | --- | --- |
| equipe-orquestracao | workflow "Exaustivo - 10.000 casos" vermelho em *5 execuções seguidas* no sha d58ec26 (28/11, 29/11, 30/11, 02/12, 03/12 06:05). Causa: 488/10.000 falhas por `ModuleNotFoundError: zephirum`, PYTHONPATH `../zl/src` inexistente no runner | livre | nenhuma | log do job 144050597319 lido na API em 03/12; suíte local 146 passed + 12 skipped |
| zephirum-lang | sem dívida medida: CI success em a246094 (02/12 12:45) | concluido | Fabrica da Linguagem, liberada | suíte não coleta em clone limpo: 4 erros de import (`zephirum_core`, `cudaq_backend`). Item auditado era a publicação, que confere |
| the-zyql-zephirum-code | sem dívida medida: CI success em 7e3a5ec | concluido | Fabrica da Linguagem, liberada | suíte 9 passed + 13 subtests em clone limpo |
| isthmus | sem dívida medida: CI success em 420f325 (03/12 01:05). Próximo medido continua sendo a heurística `abs(p0-0.5) > banda` no `_decide` do MCP, sem SPRT | concluido | Fabrica do Isthmus, liberada | suíte *124 passed, 3 skipped, 34 subtests* (corrigido de 127) |
| quanso-os | sem dívida medida: CI success em 12b6a4c | concluido | Fabrica do QuanSo, liberada | suíte *281 passed, 20 skipped, 37 subtests* (corrigido de 264/37) |
| imutq | sem dívida medida: CI success em 4435b20 (03/12 00:00), merge do PR #4 | concluido | Fabrica de Aplicacoes Derivadas, liberada | suíte 38 passed + 11 skipped em clone limpo; 11 skips declarados: binário Rust e Intel SDK ausentes |
| zq-gate | sem dívida medida: CI success em 5af316a | concluido | Fabrica de Aplicacoes Derivadas, liberada | auditoria de 02/12: mutação derruba 3 testes |
| decision-receipt | fronteira hostil provada por teste: 45 chamadas invalidas em 5 funcoes, 0 excecoes cruas | concluido | Fabrica do Isthmus, liberada | suite 15 passed em clone limpo (antes 9), commit 71f0201 |
| zeph-bridges | *falso verde medido*: CI era success porque o workflow declarava tipo=nenhum (sem pyproject nem setup.py), então a suíte nunca rodava. Corrigido em 4fe667c | concluido | Fabrica da Linguagem, liberada | suíte 5 passed + 1 skipped em clone limpo, antes 1 failed + 5 passed; o skip é o cirq ausente, declarado por importorskip | CI success 20/11 13:28, commit 2fdd021 |
| pennylane-zephirum | sem dívida medida | livre | nenhuma | CI success 20/11 13:28, commit b97735b |
| zephirum | ponteiro para o repositório canônico | livre | nenhuma | CI success 20/11 13:28, commit 7dae070 |
| qsr-crypto-gate | *defeito medido e corrigido*: `INPUT_FAIL_ON` fora do catalogo aprovava o repositorio (exit 0, veredito 1) | concluido | Fabrica de Aplicacoes Derivadas, liberada | commit 24a2442; suíte *1 failed + 6 passed antes* (teste novo expondo o defeito) e *7 passed depois*, em clone do remoto |
| zq-ir | sem dívida medida | livre | nenhuma | CI success 10/11 14:45, commit a9e09e1 |
| zqea-guardian | sem dívida medida | livre | nenhuma | CI success 01/11 01:54, commit 1b3935b |
| zqea-seal | sem dívida medida: as duas falhas do histórico são de 23 e 24/10, anteriores ao estado atual | livre | nenhuma | CI success 01/11 01:51, commit 9f8cbab |
| zqea-verify | sem dívida medida | livre | nenhuma | CI success 16/11 01:31, commit fedc85d |
| zy-ai-rag | sem dívida medida | livre | nenhuma | CI success 10/11 13:59, commit 180f742 |
| z-anyon-lab | sem dívida medida | livre | nenhuma | CI success 01/11 01:54, commit 67d4f08 |
| quantum-poc | sem dívida medida | livre | nenhuma | CI success 20/11 13:28, commit 70350aa |
| zyql-quantum-vulnerability | sem dívida medida: a falha de 10/11 é do workflow manual "Publicar no PyPI", seguida de success no mesmo sha | livre | nenhuma | CI success 10/11 14:46, commit 7770941 |
| ravi-quantuno | sem dívida medida | livre | nenhuma | CI success 01/11 01:51, commit 23e2969 |
| ediptec-tasks | sem dívida medida | livre | nenhuma | CI success 24/10 03:12, commit cb3312d |
| serena-quantum-safe-readiness | sem dívida medida | livre | nenhuma | CI success 23/11 11:08, commit 3c33c14 |
| serenasolutions | sem dívida medida | livre | nenhuma | CI success 20/11 13:28, commit 6c2f2ce |
| serenasolutions.github.io | sem dívida medida | livre | nenhuma | CI success 20/11 13:28, commit cd6553b |

## Travas

Nenhuma ativa. `qsr-crypto-gate` foi liberada com o item concluido em 03/12. Nenhuma expirada por R2, porque não havia trava registrada.

## Ordem do dia

1. *Próximo da fila*: `equipe-orquestracao`. Único item com dívida medida e único
   CI vermelho do escopo, cinco execuções seguidas. A correção é de infraestrutura
   de CI: ou o workflow checa out o `zephirum-lang` em `zl`, ou instala o pacote
   publicado e remove o `PYTHONPATH` relativo
2. *Travados*: nenhum
3. *Bloqueado esperando a mantenedora*: nenhum
4. *Dependência*: a cadeia linguagem, Isthmus, QuanSo e aplicações está verde nos
   quatro elos, então nada fica bloqueado por R4 nesta rodada

## Fora do escopo do ecossistema

1. method-craft-cloud e gen-forge-nexus: Aigro-Solutions, infraestrutura da empresa
2. AigroQuantumFintech: package.json sem pasta src, fora até decisão da mantenedora
3. AgroSolutions: cooperativa de terceiro, sem leitura, workflow, PR ou issue nossa
4. quantasaip: chave do Gemini removida do código em 01/12 (commit 525452c), mas
   *revogação no provedor não confirmada*. Fora do escopo da fila; registrado porque
   credencial vazada não deixa de valer por estar fora do quadro

## Auditoria independente, 02/12/2026 22:1x

Auditor não escreveu o código auditado e não usou relatório de fábrica como
evidência. Cada item foi medido em clone limpo do remoto, por commit.

| Item | Commit na fonte | Suíte no clone limpo | Mutação | Número citado | Veredito |
| --- | --- | --- | --- | --- | --- |
| isthmus | 972c27a existe | Ran 127, OK, 3 skipped | reverte código, mantém teste: 7 failures + 23 errors | 127 OK bate | verificado |
| the-zyql-zephirum-code | 7e3a5ec existe | 9 passed, 13 subtests | não refeita nesta auditoria | 9+13 bate | verificado |
| quanso-os | 12b6a4c existe | 281 passed, 20 skipped, 37 subtests | não aplicável ao item | citado 264 passed / 37 skipped: *não reproduz* | verificado com número divergente |
| imutq | 9f875af existe | 38 passed, 11 skipped | reversão de pyproject não derruba o portão; portão está no workflow | 38+11 bate | verificado na suíte, portão não mutado |
| zq-gate | 5af316a existe | 3 passed | reverte src/battery_ci.py: 3 failed | sem número no relatório | verificado |
| zephirum-lang | 85ffa53 existe | não coleta sem dependências instaladas | não aplicável | pyproject 2.5.10 = PyPI 2.5.10, upload 01/12 23:31 | verificado |

Resultado: 6 verificados, 0 contraditos, 0 não verificados. Nenhum item volta para
livre.

Ressalvas registradas:

1. `quanso-os` relata 264 passed e 37 skipped; a medição de 03/12 dá 281 passed e
   20 skipped, confirmando a auditoria. O número publicado fica corrigido nesta fila
2. `isthmus` relata 105 chamadas hostis na biblioteca e 10 no MCP. A contagem exata
   não reproduz por grep. O que está provado é o efeito: revertendo o código e
   mantendo o teste, a suíte falha em 30 pontos
3. `zephirum-lang` não roda a suíte em clone limpo sem instalar dependências
   (`zephirum_core` ausente, import de `cudaq_backend`). O item auditado era a
   publicação no PyPI, que confere

## Auditoria independente, 03/12/2026 22:0x

Auditor não escreveu o código auditado. Nenhum relatório de fábrica foi usado como
evidência: cada linha vem de clone do remoto e de suíte executada. Janela: commits
de 02/12 22:00 a 03/12 22:00 (BRT).

| Item | Commit na fonte | Suíte no clone limpo | Mutação (código revertido, teste mantido) | Número citado | Veredito |
| --- | --- | --- | --- | --- | --- |
| qsr-crypto-gate | 24a2442d existe | 7 passed em 0,39 s | reverte `gate.py`: 1 failed (test_fail_on_invalido_recusa) | 7 passed bate | verificado |
| decision-receipt | 71f0201 existe | 15 passed em 0,49 s | não aplicável: o commit é só de teste, não há código para reverter | 15 passed bate | verificado |
| zeph-bridges | 4fe667c2 existe | 5 passed, 1 skipped em 0,15 s | reverte o portão: falha por `ModuleNotFoundError: cirq`, que é ausência de ambiente e não regressão | 5+1 bate | verificado, mutação inconclusiva por ambiente |
| imutq | 4435b20 existe | 38 passed, 11 skipped em 0,31 s | não aplicável ao merge de PR | 38+11 bate | verificado |
| .env fora do versionamento | 890dbe4, 3aab676, 1f92812, 72de152 existem | n/a | varredura por árvore da API: 0 `.env` versionados em 40 repositórios, era 4 | n/a | verificado |
| isthmus (atualização de fila) | a3d2d48b existe | 124 passed, 3 skipped, 34 subtests em 2,44 s | n/a (commit de documentação) | 124/3/34 bate | verificado |

Resultado: *6 verificados, 0 contraditos, 0 não verificados*. Nenhum item volta
para livre nesta rodada.

Ressalvas registradas:

1. `decision-receipt` afirma 45 chamadas inválidas em 5 funções. O efeito está
   provado pela suíte, mas a contagem de 45 não foi conferida por inspeção
   individual: fica como número não reproduzido
2. `zeph-bridges` tem o skip do cirq como declarado, mas a mutação não isola a
   correção do portão, porque o ambiente do auditor não tem `cirq` instalado
3. `quantasaip` não tem suíte (`no tests ran`): o item de segurança de 02/12 não
   pode ser auditado por teste, só por inspeção de árvore, que deu limpa
