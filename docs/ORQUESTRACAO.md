---
title: Orquestração das equipes de agente do ecossistema ZEPHIRUM
summary: Regras de convivência entre as rotinas: fila única, trava por repositório, ordem de dependência e auditoria independente, com o quadro em docs/FILA.md.
---

# Orquestração

## O problema que isto resolve

Há seis rotinas ativas e nenhuma enxerga as outras. Três defeitos concretos:

1. Duas fábricas podem escolher o mesmo repositório no mesmo dia e uma sobrescrever a outra
2. Nada impede uma aplicação derivada de avançar sobre uma linguagem que ainda está quebrada
3. O agente que escreve também se declara bem-sucedido, o que não é auditoria

## Papéis

| Papel | Quem | Pode |
| --- | --- | --- |
| Mantenedora | Clara | Decide escopo, aprova merge, publica |
| Orquestrador | Chão de Fábrica Zephirum | Mantém a fila, concede e revoga trava |
| Fábricas | Linguagem, Isthmus, QuanSo, Aplicações | Executam só o item travado para elas |
| Auditor | rotina de auditoria | Confere o que a fábrica afirmou |

## Regras

R1. Só trabalha no repositório quem tem a trava registrada na fila.
R2. Trava sem commit em 6 horas expira e volta para a fila.
R3. Fábrica só pega item da sua faixa de escopo, conforme docs/ESCOPO.md.
R4. Ordem de dependência: linguagem antes de Isthmus, Isthmus antes de QuanSo, núcleo antes de aplicações. Item bloqueado não é escolhido.
R5. Todo resultado passa pelo auditor. Sem evidência, o estado é UNKNOWN, nunca concluído.
R6. Publicar, abrir PR externo e merge exigem aval da mantenedora.
R7. Uma mensagem por ciclo. Relatório longo não é entrega.

## O quadro

docs/FILA.md é a fonte de verdade e se edita por commit. Cada linha traz repositório, prioridade medida, estado, dono da trava e evidência.

Estados possíveis: livre, travado, bloqueado, concluido, nao_verificado.

## Como saber se melhorou

1. Colisões por semana: meta zero
2. Itens concluídos por semana, contados por commit com teste verde
3. Tempo entre item travado e CI verde
4. Contradições do auditor contra a fábrica: cada uma é defeito de processo
