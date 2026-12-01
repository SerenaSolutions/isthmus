---
title: Fila de trabalho das fábricas
summary: Quadro vivo de itens por repositório, com prioridade medida, estado, dono da trava e evidência, editado por commit conforme docs/ORQUESTRACAO.md.
---

# Fila

Medição de 01/12/2026, 07:05, pela API do GitHub. Nenhum número estimado.
Universo medido: 21 repositórios do escopo, 20 com CI verde e 1 vermelho.

| Repositório | Prioridade medida | Estado | Trava | Evidência |
| --- | --- | --- | --- | --- |
| zephirum-lang | pyproject em 2.5.10, PyPI (pacote `zephirum`) em 2.5.9: publicação pendente de aval | bloqueado | mantenedora | medido 01/12, CI verde, último commit d862cd4 em 01/12 02:21 |
| isthmus | sem dívida medida nesta rodada: (c) já estava resolvido no commit 18a6dd0 e (d) corrigido agora. README:96 dizia nove testes de protocolo, medido dezesseis; README:109 e ENGENHARIA_EQUIPE:34 diziam build-arg, medido `--mount=type=secret`. Guarda: `tests/test_docs_consistencia.py` | concluido | Fabrica do Isthmus, 01/12 13:05 (liberada) | commit f13c475 em 01/12: suíte antes 114 OK (3 skipped), depois 118 OK (3 skipped) em clone limpo; CI main success 12:07 antes da mudança |
| quanso-os | `pyproject.toml` declara 24 py-modules e 6 não existem: detectar, keep_out, registry, riser, t_cog, transformium | livre | nenhuma | medido 01/12, CI verde |
| equipe-orquestracao | CI "Exaustivo - 10.000 casos" vermelho em 3 execuções seguidas (28, 29 e 30/11), job matriz 20 aplicações + 8 domínios | livre | nenhuma | medido 01/12 |
| decision-receipt | sem dívida medida: CI verde, último commit f3b7b68 em 01/11 | livre | nenhuma | medido 01/12 |
| the-zyql-zephirum-code | README declarava 305 páginas, PDF medido em 315; portão de CI passava sem executar teste | concluido | Fabrica da Linguagem ZYQL, 01/12 09:05 (liberada) | commit 2814dae em 01/12: README corrigido para 315, `tests/test_sanidade.py` com 6 testes, suíte antes 0 e depois 6/6 verde em clone limpo |
| zeph-bridges | sem dívida medida: CI verde, último commit 2fdd021 em 20/11 | livre | nenhuma | medido 01/12 |
| pennylane-zephirum | sem dívida medida: CI verde, último commit b97735b em 20/11 | livre | nenhuma | medido 01/12 |
| zephirum | ponteiro, CI verde, último commit 7dae070 em 20/11 | livre | nenhuma | medido 01/12 |
| qsr-crypto-gate | CI verde, último commit 59f1cd7 em 21/11 | livre | nenhuma | medido 01/12 |
| imutq | CI verde, último commit 88506ec em 20/11 | livre | nenhuma | medido 01/12 |
| zq-gate | `ZQG_MODE=verify-receipts` sem pasta `experiments/` imprime ALL PASS e sai 0; modo desconhecido (`xyz`) tambem sai 0. Verde falso medido 01/12 20:0x | travado | Fabrica de Aplicacoes Derivadas, 01/12 20:05 | medido 01/12: `ZQG_MODE=xyz python3 src/battery_ci.py` -> exit 0 com 'ALL PASS'; recibo real em `poc/` nunca verificado |
| zq-ir | CI verde, último commit a9e09e1 em 10/11 | livre | nenhuma | medido 01/12 |
| zqea-guardian | CI verde, último commit 1b3935b em 01/11 | livre | nenhuma | medido 01/12 |
| zqea-seal | CI verde, último commit 9f8cbab em 01/11 | livre | nenhuma | medido 01/12 |
| zqea-verify | CI verde, último commit fedc85d em 01/11 | livre | nenhuma | medido 01/12 |
| zy-ai-rag | CI verde, último commit 180f742 em 10/11 | livre | nenhuma | medido 01/12 |
| z-anyon-lab | CI verde, último commit 67d4f08 em 01/11 | livre | nenhuma | medido 01/12 |
| quantum-poc | CI verde, último commit 70350aa em 20/11 | livre | nenhuma | medido 01/12 |
| zyql-quantum-vulnerability | CI verde, último commit 7770941 em 10/11 | livre | nenhuma | medido 01/12 |
| ravi-quantuno | CI verde, último commit 23e2969 em 01/11 | livre | nenhuma | medido 01/12 |

## Travas

zq-gate: Fabrica de Aplicacoes Derivadas desde 01/12 20:05, item: verde falso em `verify-receipts` e em modo desconhecido. Expira em 02/12 02:05 (R2). A trava do isthmus foi liberada no commit da fila de 01/12 13:1x, com item concluído.

## Ordem do dia

1. *Próximo da fila*: `isthmus`, credencial no `Dockerfile.quanso`. Segurança antes de
   funcionalidade, e a frente da linguagem não oferece item livre agora
2. Em seguida: `quanso-os`, seis módulos declarados e ausentes quebram instalação limpa
3. Depois: `equipe-orquestracao`, exaustivo vermelho há três dias
4. *Bloqueado esperando a mantenedora*: `zephirum-lang`, publicar 2.5.10 no PyPI. Nenhuma
   fábrica pode resolver isso sozinha, por R6

## Fora do escopo do ecossistema

Registrados para não voltarem como tarefa por engano:

1. method-craft-cloud e gen-forge-nexus: pertencem à Aigro-Solutions, infraestrutura da empresa
2. AigroQuantumFintech: package.json sem pasta src, fora até decisão da mantenedora
3. AgroSolutions: cooperativa de terceiro, sem leitura, workflow, PR ou issue nossa

## Observações da fábrica (não verificado)

1. `the-zyql-zephirum-code`: o link do Zenodo `https://zenodo.org/records/23676737`
   respondeu HTTP 500 em 01/12 09:1x. Não foi alterado no repositório porque o
   destino é externo e o erro pode ser transitório. Fica registrado como não
   verificado até nova medição.
