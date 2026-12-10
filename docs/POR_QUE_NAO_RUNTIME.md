# Por que não apenas qiskit-ibm-runtime

Resposta técnica à pergunta feita na revisão da submissão ao ecossistema Qiskit.

## O que o runtime é

`qiskit-ibm-runtime` é o cliente oficial para executar em hardware IBM: monta a sessão,
submete primitivas, devolve contagens e metadados. Ele é a camada de execução. Para
executar, é ele que se usa, e não há substituto.

## O que ele não faz

1. Não decide. Ele executa o que foi pedido. Se o pedido é mal formado, o erro aparece
   depois, como exceção ou como número sem sentido.
2. Não recusa por contrato. Não existe veredito trivalente: existe resultado ou exceção.
3. Não sela a decisão. O resultado volta como dado, não como artefato verificável por
   quem não confia em quem emitiu.
4. Não distingue adulteração de resultado legítimo. Um JSON alterado depois do fato é
   indistinguível de um JSON original, sem um selo conferido fora do emissor.

## O que o Isthmus faz, e quanto custa

Medido em CPU, sem rede, com `benchmarks/por_que_nao_runtime.py`:

| Operação | p50 | p95 |
| --- | --- | --- |
| Selar um recibo | 7,39 µs | 7,97 µs |
| Selar e verificar | 14,28 µs | 15,00 µs |
| Verificar recibo existente | 6,96 µs | 7,36 µs |

Adulteração: 36 tentativas, campo por campo, 36 detectadas, taxa 1,0.
Recusa: campo obrigatório ausente devolve `ISTH-COARSE-SCHEMA`, selo adulterado devolve
`ISTH-FINE-SEAL`. Nunca um booleano solto.

## A distinção, em uma frase

O runtime responde "qual foi o resultado". O Isthmus responde "qual foi a decisão, com
que hipóteses declaradas antes dos dados, e este recibo ainda confere".

## O que não afirmamos

Não afirmamos substituir o runtime. Não afirmamos ser mais rápido que ele: não medimos
o runtime aqui, e número de terceiro sem medição é opinião.

A fronteira é simples: para executar em IBM, use o runtime. Para que a decisão que
autorizou a execução seja auditável por terceiro, use o Isthmus, antes e depois do runtime.
