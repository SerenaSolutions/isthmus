---
title: Força motriz matemática e algorítmica do kernel Isthmus
summary: Definições formais do núcleo de decisão do ecossistema ZEPHIRUM, com domínio, codomínio, hipóteses e invariantes ancorados nos módulos reais do isthmus, e a lista explícita do que não está provado.
---

# Força motriz do kernel

O kernel não é um conjunto de funções úteis. É um operador com pré-condição, e a
pré-condição é a parte que dá sentido ao resto.

## 1. Missão em uma frase

Dado um estado de evidência, devolver um veredito trivalente acompanhado de recibo
verificável por terceiro, e recusar sempre que a evidência não sustentar veredito.

## 2. Objeto matemático

Estado de evidência: `E = (D, θ, σ)` com `D` os dados observados, `θ` os parâmetros
declarados e `σ` a incerteza associada.

Domínio do veredito: `V = {1, 0, ⊥}`, onde `⊥` é REFUSED, não erro e não zero.

Função de decisão: `δ : E → V`, com pré-condição `P(E)` e pós-condição `Q(E, δ(E))`.

`P(E)` exige: contrato tipado satisfeito, campos obrigatórios presentes, e nenhuma
violação de banda declarada. `Q` exige que o veredito venha com selo e que o selo
recalcule a partir do payload.

Se `P(E)` falha, `δ(E) = ⊥` e nenhuma execução acontece. Essa é a regra que separa
este kernel de uma biblioteca de estatística.

## 3. A força motriz: três operadores

1. *Canonização* `κ`: quociente do espaço de entradas por equivalência declarada.
   Reduz o espaço de busca antes de qualquer conta. Implementada em `canon.py`
   (`canon_v1`, `canonize`).
2. *Prova* `⊢`: tenta decidir sem medir. Quando `⊢` conclui, a execução é
   *eliminada*, não otimizada. É o sentido literal de Proof, depois Compute.
3. *Execução* `ε`: roda apenas sob `P(E)`, e produz `(veredito, recibo)`.

Regra de precedência, em uma linha: `ε` só roda quando não há prova em contrário.

## 4. Álgebra da decisão

Conjunção e disjunção seguem Kleene de três valores: `⊥ ∧ 1 = ⊥`, `⊥ ∨ 1 = 1`,
`⊥ ∧ 0 = 0`, `⊥ ∨ 0 = ⊥`. Ou seja, informação ausente contamina o que depende dela
e não contamina o que já está decidido por outro lado.

Regra de não-promoção, que é invariante e não recomendação: `⊥` nunca vira `1` nem
`0` por conveniência de fluxo. Qualquer promoção é bug, não atalho.

## 5. As operações, com domínio e hipótese

Todas existem em código; a coluna da direita é o módulo real.

| Operação | Domínio | Hipótese de validade | Módulo |
| --- | --- | --- | --- |
| canonize | entrada arbitrária | equivalência declarada | canon.py |
| fringe | pares canônicos | diferença de canonização | fringe.py |
| shutter | série de medidas | janela declarada | shutter.py |
| ramp | counts por rodada | Bernoulli independente | ramp.py |
| refase | fase acumulada | referência estável | refase.py |
| sampler | circuito e shots | amostragem iid | sampler.py |
| estimator | duas rodadas | variância finita | estimator.py |
| mitigation | leitura ruidosa | modelo de ruído declarado | mitigation.py |
| budget | alvo de erro | orçamento aditivo | budget.py |
| transpile | circuito e backend | conjunto de portas do alvo | transpile.py |
| characterize | backend | banda declarada | characterize.py |
| prepare/evolve/measure/reset/flow | estado quântico | unitariedade e medida | quantum.py |

Duas dessas hipóteses carregam matemática de verdade e merecem nome próprio:
o teste sequencial de Wald (SPRT) com razão de verossimilhança em `llr_bernoulli` e
`limites_sprt`, e o raio de Hoeffding em `raio_hoeffding`. São as únicas duas com
garantia formal de erro, e ambas estão em `ramp.py`.

## 6. Invariantes

1. *I1, selo fecha*: `verify(build(E))` devolve estado íntegro, e a alteração de um
   único campo invalida o recibo
2. *I2, recusa tem nome*: toda recusa carrega código `ISTH-*` do catálogo fechado
3. *I3, sem exceção crua*: nenhuma entrada hostil produz traceback na fronteira
4. *I4, cadeia íntegra*: `verify_chain` recusa cadeia vazia e cadeia com elo quebrado
5. *I5, determinismo*: mesma entrada, mesmas versões, mesmo selo
6. *I6, não-promoção*: `⊥` não se converte em veredito por fluxo de controle

Cada invariante tem teste. I3 e I6 são os únicos que exigem campanha hostil para
serem medidos, e não apenas caso feliz.

## 7. Refutabilidade

Um terceiro derruba o kernel de três formas, e as três são bem-vindas:

1. Achar `E` com `P(E)` verdadeira e `Q(E, δ(E))` falsa
2. Achar `E` hostil que gere exceção crua em vez de `⊥`
3. Achar dois recibos distintos com o mesmo selo

Nenhuma das três exige confiar em quem escreveu o código. É por isso que a
refutação é pública e o selo é verificável fora do repositório.

## 8. O que não está provado

1. Não há prova de que o catálogo de recusas seja exaustivo para entradas
   arbitrárias. O que existe é medição de campanha hostil com contagem de casos
2. Não há prova de equivalência entre o verificador local e o publicado no PyPI.
   Existe comparação de hash de arquivo, que é mais fraca
3. Não há garantia de erro para as operações fora de `ramp.py`. As demais são
   heurísticas declaradas, não teoremas
4. A correspondência entre camada física e camada de decisão não foi medida em
   hardware nesta versão

Tudo o que está nesta seção entra como não verificado, e é assim que deve ser lido.
