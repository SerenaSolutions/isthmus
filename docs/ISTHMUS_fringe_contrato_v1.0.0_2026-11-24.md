# ISTH-FRINGE — contrato de medição de deriva entre canonizações

**Contrato:** `ISTH-FRINGE` · **Versão:** `1.0.0` · **Data:** 2026-11-24
**Implementação:** `isthmus/fringe.py` · **Teste de aceite:** `tests/test_fringe_contrato.py`
**Dependências:** nenhuma (stdlib apenas; `isthmus` mantém zero dependência externa)

---

## 1. Por que isto é um contrato e não um utilitário

O fringe nasceu como função de três linhas que respondia "os bytes batem?".
Isso basta para um teste, não basta para um juiz.

O roteador do chão de fábrica (`chao_de_fabrica/roteador.py`) declara FRINGE como
juiz das saídas de IA: *"propor_transpile — estratégia, medida depois pelo FRINGE"*.
Se o juiz devolve um dicionário de forma livre, o veredito não é auditável: não há
como distinguir "não houve deriva" de "o relatório veio sem o campo que eu esperava",
e não há código estável para gravar no recibo.

Promover o fringe a contrato de primeira classe significa fixar quatro coisas:

1. **entrada** — o que é aceito, o que é recusado, com qual código;
2. **saída** — envelope obrigatório, com invariantes verificáveis;
3. **estado e código** — vocabulário fechado de `state` e `kind`, e catálogo `ISTH-FRINGE-*`;
4. **juiz** — superfície trivalente (`1` / `0` / `REFUSED`) que o roteador consome.

O contrato é medido em bytes, nunca em texto. Comparar texto é o erro que o
dispersed fringe sensing existe para evitar: `\b` e `\u0008` são o mesmo caractere
e são bytes diferentes, e é essa diferença que precisa aparecer no relatório.

## 2. Entrada

```python
fringe(a, b, *, window=DEFAULT_WINDOW)   # DEFAULT_WINDOW = 12
```

Cada lado (`a`, `b`) é uma **canonização**. Formas aceitas, por lado:

| forma | tratamento | `profiles.<lado>` |
|---|---|---|
| `bytes` | usado como está | `None` |
| `bytearray` / `memoryview` | convertido para `bytes` | `None` |
| `str` | codificado em UTF-8 | `None` |
| `dict` com chave `"bytes"` (`bytes`/`bytearray`/`memoryview`) | usa `["bytes"]` | `["profile"]` se for `str` |
| `dict` com `"bytes"` textual ou ausente | **recusa** `ISTH-FRINGE-TIPO` | — |
| qualquer outro tipo (`int`, `None`, `list`, `float`, objeto) | **recusa** `ISTH-FRINGE-TIPO` | — |

Regras:

- **E-1** A ordem dos lados é significativa para `length` e `lengths`, não para `index` nem `kind`.
- **E-2** `profile` é **reportado, nunca inferido**: o fringe não recalcula bytes, não reescreve perfil, não normaliza.
- **E-3** A entrada não é mutada.
- **E-4** `window` é `int` (não `bool`), `0 ≤ window ≤ 4096`. Fora disso: `ISTH-FRINGE-JANELA`.
- **E-5** Nenhum outro parâmetro existe. Contrato fechado: quem quiser mais, sobe a versão.

## 3. Saída

Sempre um `dict`. Envelope obrigatório, presente nos dois estados:

| campo | tipo | significado |
|---|---|---|
| `contract` | `str` | sempre `"ISTH-FRINGE"` |
| `contract_version` | `str` | sempre `"1.0.0"` |
| `state` | `str` | `"no-drift"` ou `"drift"` |
| `length` | `int` | `len(bytes do lado esquerdo)` |
| `code` | `str` | `ISTH-FRINGE-NO-DRIFT` ou `ISTH-FRINGE-DRIFT` |
| `profiles` | `{"left": str\|None, "right": str\|None}` | perfis declarados, quando houver |
| `codes` | `list[str]` | códigos auxiliares (hoje: `ISTH-FRINGE-PERFIL`) |

Campos adicionais **somente em `state == "drift"`**:

| campo | tipo | significado |
|---|---|---|
| `index` | `int` | posição do primeiro byte divergente; `min(len)` quando um lado é prefixo do outro |
| `kind` | `str` | `control-escape`, `whitespace`, `byte` ou `length` |
| `lengths` | `{"left": int, "right": int}` | tamanho dos dois lados |
| `left` | `str` (latin-1) | contexto do lado esquerdo: 8 bytes antes do `index` + `window` bytes a partir dele |
| `right` | `str` (latin-1) | idem, lado direito |

`latin-1` é deliberado: é o único mapeamento byte↔caractere sem perda e sem
exceção, então o contexto nunca falha ao decodificar bytes hostis.

### Invariantes (verificadas por `verify_report`)

- **S-1** `length == lengths.left` em drift; `length == len(bytes)` em no-drift.
- **S-2** `0 ≤ index ≤ min(lengths.left, lengths.right)`.
- **S-3** `state == "no-drift"` ⇔ `code == "ISTH-FRINGE-NO-DRIFT"`; `state == "drift"` ⇔ `code == "ISTH-FRINGE-DRIFT"`.
- **S-4** `kind` pertence a `KINDS`; `index`, `lengths`, `left`, `right` existem em drift e **não existem** em no-drift.
- **S-5** `codes` é subconjunto do catálogo `ISTH-FRINGE-*`.
- **S-6** `left` e `right` são `str`; `len(left) ≤ 8 + window` e `len(right) ≤ 8 + window`.
- **S-7** Determinismo: mesma entrada, mesmo relatório, byte a byte. Simetria: `fringe(a,b)["index"] == fringe(b,a)["index"]` e o `kind` também.

## 4. Estados, códigos e tipos de deriva

Dois estados, quatro tipos de deriva, nenhum outro.

| `state` | `code` | `kind` | quando |
|---|---|---|---|
| `no-drift` | `ISTH-FRINGE-NO-DRIFT` | — | bytes idênticos |
| `drift` | `ISTH-FRINGE-DRIFT` | `control-escape` | a divergência está imediatamente depois de `\` (0x5C) em qualquer lado |
| `drift` | `ISTH-FRINGE-DRIFT` | `whitespace` | o byte divergente é espaço, tab, LF ou CR em qualquer lado |
| `drift` | `ISTH-FRINGE-DRIFT` | `byte` | divergência de conteúdo |
| `drift` | `ISTH-FRINGE-DRIFT` | `length` | um lado é prefixo do outro; `index == min(len)` |

Precedência declarada: `length` > `control-escape` > `whitespace` > `byte`.
A ordem importa: sem ela, um `\b` vs `\u0008` seguido de espaço poderia ser
classificado como `whitespace` e esconder o escape, que é o achado que interessa.

### Catálogo `ISTH-FRINGE-*`

| código | natureza | motivo |
|---|---|---|
| `ISTH-FRINGE-NO-DRIFT` | estado | bytes canônicos idênticos |
| `ISTH-FRINGE-DRIFT` | estado | bytes canônicos divergentes |
| `ISTH-FRINGE-PERFIL` | aviso em `codes` | os dois lados declaram perfis de canonização diferentes |
| `ISTH-FRINGE-TIPO` | recusa | entrada não é `bytes`, `str` nem canonização com `bytes` |
| `ISTH-FRINGE-JANELA` | recusa | `window` fora de `0..4096` ou não é `int` |
| `ISTH-FRINGE-CONTRATO` | recusa | relatório fora do envelope ou violando S-1..S-6 |
| `ISTH-FRINGE-VERSAO` | recusa | `contract_version` desconhecida em `verify_report` |

`ISTH-FRINGE-PERFIL` é **aviso, não recusa**: perfis diferentes podem produzir os
mesmos bytes (payload sem caractere de controle sob `canon-v1` e `canon-u0008`).
Nesse caso o estado continua `no-drift` — o fringe mede bytes, não intenção — e o
aviso fica registrado para a auditoria do recibo.

## 5. Superfície de juiz

```python
judge(proposal, reference, *, window=DEFAULT_WINDOW)
```

| campo | valor |
|---|---|
| `veredito` | `"1"` (no-drift) · `"0"` (drift) · `"REFUSED"` (entrada fora do contrato) |
| `contract`, `contract_version` | identidade do contrato |
| `codigo` | código de estado, ou o código da recusa em `REFUSED` |
| `motivo` | texto do catálogo |
| `kind`, `index` | conveniência; `None` em no-drift e em `REFUSED` |
| `report` | relatório completo; `None` em `REFUSED` |

**O juiz nunca levanta exceção.** É a diferença entre `fringe` (instrumento, que
recusa alto) e `judge` (juiz, que devolve veredito). Um backend hostil não pode
derrubar o roteador por passar um tipo errado — mesma regra de `Roteador.executar`.

### Regra de operação com o roteador

1. Toda proposta de LLM é canonizada com `isthmus.canonize(payload, profile)` — **não** com a serialização local do roteador (ver H-1).
2. A proposta é medida com `judge(proposta, canonica)`.
3. Veredito `"1"` → pode virar recibo, com `code = ISTH-FRINGE-NO-DRIFT` no payload.
4. Veredito `"0"` → **não vira recibo aceito**; o recibo registra `veredito = 0`, `index`, `kind` e o relatório, para que a deriva seja auditável depois.
5. Veredito `"REFUSED"` → recusa declarada, com o código `ISTH-FRINGE-*` no recibo; nunca silêncio.

O fringe é instrumento de medição, não de correção: ele diz **onde** e **de que tipo**
é a deriva. Corrigir é do emissor.

## 6. Compatibilidade

A promoção é aditiva para tudo que já funcionava:

| comportamento | antes | agora |
|---|---|---|
| `fringe(a, a)["state"]` | `"no-drift"` | `"no-drift"` (idêntico) |
| `fringe(bytes, str)` | comparação direta | idêntico |
| `fringe(dict_do_canonize, ...)` | usava `["bytes"]` | idêntico |
| `fringe` com `dict` sem `"bytes"` | `KeyError` cru | `Refusal ISTH-FRINGE-TIPO` |
| `fringe` com `int`/`None` | comparava objetos arbitrários | `Refusal ISTH-FRINGE-TIPO` |
| chaves do relatório | `state`, `length`, `index`, `kind`, `left`, `right` | as mesmas + `contract`, `contract_version`, `code`, `profiles`, `codes`, `lengths` |
| `kind` em `\b` vs `\u0008` | `"control-escape"` | `"control-escape"`, `index == 8` |

Nenhuma chave foi removida e nenhum valor existente mudou. Quem lê só `state` e
`kind` não percebe a mudança; quem precisa auditar, agora tem envelope.

## 7. Armadilhas medidas

**H-1 — a canonização do roteador não é a canônica.**
`roteador.canonico()` usa `ensure_ascii=False`; `isthmus.canonize` usa `ensure_ascii=True`.
Para `{"s": "ação", "n": 1}`:

| lado | bytes | tamanho |
|---|---|---|
| roteador | `{"n":1,"s":"a\xc3\xa7\xc3\xa3o"}` | 20 |
| isthmus | `{"n":1,"s":"a\u00e7\u00e3o"}` | 28 |

`fringe` reporta `kind = "byte"`, `index = 13`. Consequência prática: se o roteador
medir a proposta contra a própria serialização, **todo payload não-ASCII vira deriva
falsa**. O juiz tem de ser alimentado com a forma canônica do isthmus.

**H-2 — perfis diferentes, mesmos bytes.** `{"a": 1}` sob `canon-v1` e `canon-u0008`
produz bytes idênticos; o relatório traz `state = "no-drift"` e `codes = ["ISTH-FRINGE-PERFIL"]`.
Quem só olha `state` perde o aviso de que a auditoria mudou de perfil.

**H-3 — `length` é o lado esquerdo.** `fringe(b"abcd", b"ab")["length"] == 4`. O tamanho
do outro lado está em `lengths.right`. Ler `length` como "tamanho da deriva" é erro de leitura.

**H-4 — `window` corta o contexto, não a medição.** `window=0` devolve só os 8 bytes
anteriores ao ponto. `index` e `kind` não dependem de `window`: a classificação é
sempre feita sobre os bytes completos.

## 8. Teste de aceite

`tests/test_fringe_contrato.py`, 28 testes, um por cláusula:

| classe | cláusulas | testes |
|---|---|---|
| `IdentidadeDoContratoTest` | versão, estados, `kind`, catálogo | 3 |
| `EnvelopeTest` | S-1, S-4, E-3 | 4 |
| `CoercaoTest` | §2 inteira, E-1 | 3 |
| `TiposDeDerivaTest` | §4 (precedência e `index`), S-7, H-2 | 6 |
| `JanelaTest` | E-4, S-6, H-4 | 3 |
| `VerificacaoDoRelatorioTest` | S-1..S-6, `ISTH-FRINGE-VERSAO` | 4 |
| `JuizTest` | §5 (trivalente, nunca levanta) | 4 |
| `ArmadilhaH1Test` | H-1 | 1 |

Comando:

```bash
python -m pytest -q -p no:cacheprovider
```

## 9. Evidência

| medição | antes | depois |
|---|---|---|
| testes coletados | 114 | 142 |
| passaram | 111 | 139 |
| pulados | 3 | 3 |
| falharam | 0 | 0 |

Os 3 pulados são os mesmos de antes: 2 rodadas ao vivo desligadas
(`ISTHMUS_LIVE=1` não definido) e 1 por `cudaq` ausente. Nenhum teste antigo foi
alterado ou removido; os 28 novos são todos do contrato.

## 10. O que este contrato não faz

- Não corrige a proposta: mede e reporta.
- Não canoniza: recebe canonização pronta (ou `str`/`bytes`) e não reescreve perfil.
- Não decide sozinho: `judge` devolve veredito, quem grava recibo é o roteador.
- Não promete estabilidade de `left`/`right` entre versões menores do contrato: o
  contexto é diagnóstico, `index` e `kind` são o contrato. Mudança em qualquer um
  dos quatro `kind` sobe a versão para `2.0.0`.
