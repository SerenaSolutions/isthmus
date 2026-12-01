---
title: Fila de trabalho das fábricas
summary: Quadro vivo de itens por repositório, com prioridade medida, estado, dono da trava e evidência, editado por commit conforme docs/ORQUESTRACAO.md.
---

# Fila

Atualizado em 01/12/2026. Estado medido pela API do GitHub, não estimado.

| Repositório | Prioridade medida | Estado | Trava | Evidência |
| --- | --- | --- | --- | --- |
| zephirum-lang | CI vermelho por versão divergente, 2.5.10 no repo e 2.5.9 no PyPI | bloqueado | mantenedora | exige aval para publicar |
| quanso-os | pyproject declara módulos inexistentes e quebra instalação limpa | livre | nenhuma | medido em 30/11 |
| isthmus | Dockerfile.quanso usa ARG e expõe token no histórico da imagem | livre | nenhuma | medido em 20/11 |
| decision-receipt | sem item medido nesta rodada | livre | nenhuma | pendente de medição |
| the-zyql-zephirum-code | sem item medido nesta rodada | livre | nenhuma | pendente de medição |
| zeph-bridges | sem item medido nesta rodada | livre | nenhuma | pendente de medição |
| qsr-crypto-gate | sem item medido nesta rodada | livre | nenhuma | pendente de medição |
| imutq | sem item medido nesta rodada | livre | nenhuma | pendente de medição |

## Fora do escopo do ecossistema

Registrados para não voltarem como tarefa por engano:

1. method-craft-cloud e gen-forge-nexus: CI vermelho, mas pertencem à Aigro-Solutions, infraestrutura da empresa
2. AigroQuantumFintech: package.json sem pasta src, fora até decisão da mantenedora
