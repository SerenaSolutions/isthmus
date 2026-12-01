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
| isthmus | (c) resolvido no commit 18a6dd0, medido agora: `Dockerfile.quanso` usa `--mount=type=secret`, zero `ARG` com credencial. Remanescente real: (d) `README.md` linha 109 afirma "token entra como build-arg", contradizendo o comando da linha 105 e o Dockerfile. Mesma afirmação errada em `docs/ENGENHARIA_EQUIPE.md` linha 34 | travado | Fabrica do Isthmus, 01/12 13:05 | medido 01/12 13:05: suite 114 testes OK (3 skipped), CI main success 12:07 |
| quanso-os | `pyproject.toml` declara 24 py-modules e 6 não existem: detectar, keep_out, registry, riser, t_cog, transformium | livre | nenhuma | medido 01/12, CI verde |
| equipe-orquestracao | CI "Exaustivo - 10.000 casos" vermelho em 3 execuções seguidas (28, 29 e 30/11), job matriz 20 aplicações + 8 domínios | livre | nenhuma | medido 01/12 |
| decision-receipt | sem dívida medida: CI verde, último commit f3b7b68 em 01/11 | livre | nenhuma | medido 01/12 |
| the-zyql-zephirum-code | README declarava 305 páginas, PDF medido em 315; portão de CI passava sem executar teste | concluido | Fabrica da Linguagem ZYQL, 01/12 09:05 (liberada) | commit 2814dae em 01/12: README corrigido para 315, `tests/test_sanidade.py` com 6 testes, suíte antes 0 e depois 6/6 verde em clone limpo |
| zeph-bridges | sem dívida medida: CI verde, último commit 2fdd021 em 20/11 | livre | nenhuma | medido 01/12 |
| pennylane-zephirum | sem dívida medida: CI verde, último commit b97735b em 20/11 | livre | nenhuma | medido 01/12 |
| zephirum | ponteiro, CI verde, último commit 7dae070 em 20/11 | livre | nenhuma | medido 01/12 |
| qsr-crypto-gate | CI verde, último commit 59f1cd7 em 21/11 | livre | nenhuma | medido 01/12 |
| imutq | CI verde, último commit 88506ec em 20/11 | livre | nenhuma | medido 01/12 |
| zq-gate | CI verde, último commit 0c73d78 em 01/11 | livre | nenhuma | medido 01/12 |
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

| isthmus | Fabrica do Isthmus | 01/12 13:05 | commit da trava na fila; expira 01/12 19:05 sem commit (R2) |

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
