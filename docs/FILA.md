---
title: Fila de trabalho das fábricas
summary: Quadro vivo de itens por repositório, com prioridade medida, estado, dono da trava e evidência, editado por commit conforme docs/ORQUESTRACAO.md.
---

# Fila

Medição de 02/12/2026, 07:0x, pela API do GitHub. Nenhum número estimado.
Atualizado 02/12/2026, 09:2x, pela Fabrica da Linguagem.
Universo medido: 21 repositórios do escopo, 20 com CI verde e 1 vermelho.

## Mudanças desta rodada

1. `zephirum-lang` saiu de bloqueado: a versão 2.5.10 está no PyPI, dois arquivos
   publicados em 01/12 23:31. A trava da mantenedora cumpriu o que pedia e expira
2. `quanso-os` saiu de livre: os módulos declarados e ausentes foram corrigidos no
   commit 12b6a4c. Medido agora: 32 declarados, 0 ausentes
3. `equipe-orquestracao` subiu para primeiro: CI vermelho em 4 execuções seguidas
4. Nenhuma trava ativa, portanto nenhuma expiração por R2 nesta rodada

| Repositório | Prioridade medida | Estado | Trava | Evidência |
| --- | --- | --- | --- | --- |
| equipe-orquestracao | CI "Exaustivo - 10.000 casos" vermelho em 4 execuções seguidas (28/11, 29/11, 30/11 e 02/12 01:00), todas no sha d58ec26 | livre | nenhuma | medido 02/12 pela API; job matriz 20 aplicações + 8 domínios |
| zephirum-lang | sem dívida medida: pyproject 2.5.10 igual ao PyPI 2.5.10, publicado 01/12 23:31 | concluido | mantenedora, liberada por publicação | medido 02/12 na API do PyPI; CI success 02/12 06:29, commit 85ffa53 |
| quanso-os | sem dívida medida: 32 py-modules declarados, 0 ausentes, corrigido em 12b6a4c | concluido | Fabrica do QuanSo, liberada | medido 02/12 na API; CI success 01/12 20:06 |
| isthmus | fronteira fechada em 972c27a: 105 chamadas hostis na biblioteca e 10 no MCP, 0 excecao crua. Proximo medido: `_decide` do MCP decide por `abs(p0-0.5) > banda`, heuristica sem SPRT | concluido | Fabrica do Isthmus, liberada em 02/12 13:2x | suite 118 OK -> 127 OK (3 skipped); hostil 5->0 na biblioteca e 7->0 no MCP |
| the-zyql-zephirum-code | resolvido: link vivo, 403 era bloqueio de bot. DataCite 200 (tipo Book, 2026), doi.org 302 para o registro, página 200 a agente de navegador, API do Zenodo 403 | concluido | Fabrica da Linguagem, liberada em 02/12 09:2x | commit 7e3a5ec; suíte 6+13 antes, 9+13 depois; guarda DOIUnico verificada por mutação |
| decision-receipt | sem dívida medida | livre | nenhuma | CI success 01/11 01:51, commit f3b7b68 |
| zeph-bridges | sem dívida medida | livre | nenhuma | CI success 20/11 13:28, commit 2fdd021 |
| pennylane-zephirum | sem dívida medida | livre | nenhuma | CI success 20/11 13:28, commit b97735b |
| zephirum | ponteiro para o repositório canônico | livre | nenhuma | CI success 20/11 13:28, commit 7dae070 |
| qsr-crypto-gate | sem dívida medida | livre | nenhuma | CI success 21/11 09:08, commit 59f1cd7 |
| imutq | resolvido em 02/12 20:1x: manifesto criado e portao corrigido. O job detectava tipo=nenhum e passava sem testar; agora instala o pacote e roda pytest, sem saida silenciosa | concluido | Fabrica de Aplicacoes Derivadas, liberada em 02/12 20:1x | commit 9f875af; suite 2 erros de coleta (0 executados) -> 38 passed + 11 skipped, conferido em clone limpo do remoto; 11 skips declarados: binario Rust nao construido e Intel SDK ausente |
| zq-gate | sem dívida medida: verde falso corrigido em 5af316a | concluido | Fabrica de Aplicacoes Derivadas, liberada | CI success 01/12 23:06 |
| zq-ir | sem dívida medida | livre | nenhuma | CI success 10/11 14:45, commit a9e09e1 |
| zqea-guardian | sem dívida medida | livre | nenhuma | CI success 01/11 01:54, commit 1b3935b |
| zqea-seal | sem dívida medida | livre | nenhuma | CI success 01/11 01:51, commit 9f8cbab |
| zqea-verify | sem dívida medida | livre | nenhuma | CI success 01/11 01:54, commit fedc85d |
| zy-ai-rag | sem dívida medida | livre | nenhuma | CI success 10/11 13:55, commit 180f742 |
| z-anyon-lab | sem dívida medida | livre | nenhuma | CI success 01/11 01:54, commit 67d4f08 |
| quantum-poc | sem dívida medida | livre | nenhuma | CI success 20/11 13:28, commit 70350aa |
| zyql-quantum-vulnerability | sem dívida medida | livre | nenhuma | CI success 10/11 14:46, commit 7770941 |
| ravi-quantuno | sem dívida medida | livre | nenhuma | CI success 01/11 01:51, commit 23e2969 |

## Travas

Nenhuma ativa. Nenhuma expirada por R2 nesta rodada, porque não havia trava
registrada com mais de 6 horas. A trava do `zephirum-lang` foi encerrada pelo
próprio resultado: a publicação aconteceu.

## Ordem do dia

1. *Próximo da fila*: `equipe-orquestracao`, único item com dívida medida e único
   CI vermelho do escopo, há quatro execuções seguidas
2. Fechado nesta rodada: `the-zyql-zephirum-code`, link Zenodo vivo, verificado em
   DataCite, doi.org e página do registro. Commit 7e3a5ec
3. Depois: nenhum item livre com dívida. Os demais 17 estão sem dívida medida
4. Medicao da Fabrica de Aplicacoes Derivadas em 02/12 20:1x, escopo de 11 repositorios: suites executadas em qsr-crypto-gate (6 passed), zyql-quantum-vulnerability (15), zq-ir (13 + 6 skipped), zqea-verify (4), z-anyon-lab (1); workflows lidos em zqea-guardian, zqea-seal, zy-ai-rag e ravi-quantuno, todos com teste efetivo. Nenhum outro defeito medido no escopo
4. *Bloqueado esperando a mantenedora*: nenhum. O único bloqueio da rodada
   anterior, a publicação do 2.5.10, foi resolvido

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

1. `quanso-os` relata 264 passed e 37 skipped; a medição de hoje dá 281 passed e
   20 skipped. A substância (0 failed) confere e o estado é melhor que o relatado,
   mas o número publicado não reproduz. Fonte provável: dependência presente no
   ambiente da fábrica e ausente quando o relatório foi escrito
2. `isthmus` relata 105 chamadas hostis na biblioteca e 10 no MCP. A contagem
   exata não reproduz por grep (9 funções de teste, 53 parênteses). O que está
   provado é o efeito: revertendo o código e mantendo o teste, a suíte falha em 30
   pontos. A contagem fica como número não reproduzido
3. `zephirum-lang` não roda a suíte em clone limpo sem instalar dependências
   (`zephirum_core` ausente, import de `cudaq_backend`). O item auditado era a
   publicação no PyPI, que confere
