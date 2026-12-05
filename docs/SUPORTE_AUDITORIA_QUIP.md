---
title: Suporte verificado à auditoria independente (Quip / ChatGPT)
summary: Fatos medidos que corrigem o inventário da auditoria externa, o mapeamento do contrato de certificado proposto contra o recibo real do Isthmus, e as lacunas já medidas que a auditoria deve considerar.
---

# Suporte verificado à auditoria externa

Este documento existe para uma coisa só: evitar que a auditoria independente
gaste trabalho medindo o que já foi medido, ou repetindo números que não
reproduzem. Tudo aqui foi medido contra a API do GitHub ou o PyPI, com data.

## 1. Correções ao inventário

| Afirmação da auditoria | Medição | Fonte |
| --- | --- | --- |
| 41 repositórios sob SerenaSolutions | **54 no total, 12 privados, 34 públicos** | `/user/repos` e `/users/SerenaSolutions/repos`, 04/12/2026 |
| PyPI em 2.5.6, talvez 2.5.7 | **2.5.10 é a versão atual** | `pypi.org/pypi/zephirum/json`, 05/12/2026 |
| `zephirum` é o núcleo | **`zephirum` é repositório-ponteiro**; o código está em `zephirum-lang` | README do ponteiro |
| Licença MIT (implícita) | **Apache-2.0** nos dois | API do GitHub |

Sobre a versão no PyPI: cuidado com ordenação lexicográfica. `sorted()` coloca
`2.5.10` antes de `2.5.3`, então uma lista truncada das últimas versões pode
esconder a mais nova. Conferir sempre `info.version`.

Os seis repositórios privados existem e não aparecem na listagem pública:
`quanso-os`, `zerone-quantum-os`, `stargate`, `zyql-servico`,
`zephirum-observatorio`, `ravi-quantum`. Acesso direto por
`/repos/SerenaSolutions/<nome>` confirma cada um.

Nomenclatura: **ISTH e STH**. STH é sublinguagem restrita a selar, verificar e
encadear; `sth decide` recusa com `ISTH-STH-NOT-ALLOWED`. Prefixo de código ISTH-.

## 2. Ler antes de auditar (para não duplicar)

1. `docs/ESCOPO.md` — critério objetivo de pertencimento ao ecossistema
2. `docs/KERNEL.md` — o núcleo como operador, com o que é teorema e o que é heurística
3. `docs/ORQUESTRACAO.md` e `docs/FILA.md` — fila viva, travas, dependências
4. `docs/ENGENHARIA_EQUIPE.md` — oito portões com evidência exigida
5. `docs/radar/` — links absorvidos, com marcação de não verificado

## 3. Contrato proposto × recibo real

A auditoria propõe `C = (H(I), H(A), V, P, B, R)`. Contra o recibo do Isthmus
(`isthmus/receipt.py`), campo por campo:

| Proposto | No recibo | Situação |
| --- | --- | --- |
| H(I) hash das entradas | não há campo dedicado; o `seal` cobre o payload inteiro | **parcial** |
| H(A) hash do artefato | ausente | **lacuna** |
| V versão do verificador | `schema`, `gramatica`, `profile` | **parcial**: identifica o contrato, não o binário |
| P prova | ausente | **lacuna** |
| B limites | `p0`, `n`, `shots` | **parcial**: orçamento de amostragem, não de hardware |
| R resultado | `verdict` mais `coarse` e `trim` | **coberto** |

Mecânica real: `canonize` aplica JSON canônico (chaves ordenadas, separadores
compactos, ASCII) e `_seal` aplica SHA3-256 sobre esses bytes. O selo cobre o
conteúdo; não cobre autoria. ML-DSA-44 é camada opcional e, como a auditoria
já aponta corretamente, não prova identidade.

Conclusão útil para o backlog: das seis obrigações propostas, **uma está
coberta, três estão parciais e duas faltam**. `H(A)` e `P` são as que exigem
decisão de arquitetura, não apenas código.

## 4. O que já está provado e o que não está

`docs/KERNEL.md` declara: apenas duas operações têm garantia formal de erro, o
teste sequencial de Wald (`llr_bernoulli`, `limites_sprt`) e o raio de
Hoeffding, ambos em `ramp.py`. As outras onze são heurísticas declaradas.
Qualquer avaliação de maturidade que trate as onze como provadas contradiz o
próprio repositório.

## 5. Lacunas já medidas (não precisa medir de novo)

1. `zephirum` 2.5.9: **768 exceções cruas em 3.200 casos hostis**, sem porta de
   admissão. Patch pronto e medido (0 exceções nos mesmos casos), não publicado.
   Estado na 2.5.10 precisa ser reverificado antes de citar.
2. `equipe-orquestracao`: CI vermelho em cinco execuções seguidas, 488 falhas
   em 10.000 por `ModuleNotFoundError: zephirum`; o workflow aponta
   `PYTHONPATH` para `../zl/src`, diretório que o runner não cria.
3. `quanso-os`: o número publicado na fila (264 passed, 37 skipped) não
   reproduz; a medição real dá 281 passed, 20 skipped.
4. `Dockerfile.quanso`: token passava por `ARG` e ia na URL do clone; corrigido
   para secret do BuildKit em 01/12, commit `18a6dd0`.

## 6. Critérios de aceitação que a auditoria pode exigir

| Propriedade | Evidência mínima aceita |
| --- | --- |
| Integridade do recibo | selo recalculado de forma independente, com o mesmo perfil de canonização |
| Recusa declarada | código ISTH-* e exit code, nunca traceback |
| Determinismo | mesma entrada, mesmo selo, duas execuções |
| Não-promoção | entrada hostil nunca produz veredito 1 |
| Cobertura real | teste novo que falha quando a correção é revertida |
| Alegação numérica | número presente em log ou saída reproduzível |

O último é o que mais reprova hoje: três dos números publicados no ecossistema
não reproduzem em clone limpo.
