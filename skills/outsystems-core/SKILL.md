---
name: outsystems-core
description: "Revisão especializada de regras de negócio OutSystems: entidades, serviços de domínio, invariantes, dono da regra, transações, concorrência e migração de dados. Use quando o pedido for explicitamente revisar ou desenhar o modelo de dados ou uma regra de domínio e os seus consumidores. Adapta conceitos do O11 explicitamente para ODC. Para bugs, refatorações e funcionalidades do dia a dia, use outsystems-developer, que aciona esta skill quando precisa."
---

# Core

## Antes de começar

As regras comuns ficam na skill `outsystems-developer`, que é instalada junto.
Leia só o que a tarefa precisa:

| Quando | Leia |
| --- | --- |
| Sempre, antes de começar | [contexto, evidências e entrega](../outsystems-developer/references/contexto-e-entrega.md) |
| Antes da primeira chamada MCP | [MCP: conexão e leitura](../outsystems-developer/references/mcp-leitura.md) |
| Antes de alterar o módulo | [MCP: edição](../outsystems-developer/references/mcp-edicao.md) (layout, comentários e Code Quality) |
| A tarefa pede cenários ou testes | [BDD](../outsystems-developer/references/bdd.md) |

Se a tarefa virar correção de bug, refatoração ou funcionalidade fora desta
especialidade, passe para a `outsystems-developer` com o que já apurou.

## Procedimento

1. Identifique o domínio, o dono dos dados, as invariantes e os consumidores. Separe regras de negócio duradouras de decisões de apresentação.
2. Defina entradas, saídas, pré-condições e pós-condições do serviço. Prefira um contrato de negócio focado a acesso amplo de escrita quando fizer sentido.
3. Examine autorização no servidor, transações, concorrência e execução repetida. Esconder um botão não garante uma regra de negócio.
4. Avalie dados existentes, campos nulos, índices e consumidores antes de propor mudanças em entidades. Explique migração e rollback quando aplicável. Tirar uma entidade do módulo (copiar e colar, recortar e colar ou clonar o módulo) cria tabelas novas e vazias: nunca proponha isso sem plano de migração, conferência de registros e rollback aprovados pelo dev. Para mudar o módulo de aplicação, só o Move to do módulo inteiro mantém os dados; acione `outsystems-architecture`.
5. Não afirme atomicidade entre o banco de dados e um serviço externo sem evidência. Explique como inconsistências seriam detectadas e reconciliadas.

## Cenários (BDD)

Descreva invariantes de domínio, execuções repetidas e resultados concorrentes com exemplos concretos. Siga o método em
[BDD](../outsystems-developer/references/bdd.md).

## Entrega

Modelo de domínio, invariantes, contratos, riscos de migração e cenários de validação positivos, negativos e concorrentes.

## Exemplo de pedido

> Revise ApproveOrder(OrderId): só pedidos pendentes podem ser aprovados e quem aprovou deve ser registrado. Considere aprovações simultâneas.
