---
name: outsystems-foundation
description: "Desenho ou revisão especializada de integrações OutSystems com sistemas externos (REST, SOAP, ERP) e de capacidades técnicas reutilizáveis: contrato externo, autenticação, timeouts, retries, idempotência, pedidos duplicados e credenciais. Use quando o pedido for sobre o contrato ou as falhas de uma integração. Adapta orientações do O11 explicitamente para ODC. Para bugs, refatorações e funcionalidades do dia a dia, use outsystems-developer, que aciona esta skill quando precisa."
---

# Foundation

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

1. Mapeie o sistema externo, a operação, o contrato, a autenticação, os limites, timeouts, retries e quem é dono de cada erro.
2. Separe a adaptação técnica das decisões de negócio. Não leve aprovação, preço ou política de domínio para o adaptador por conveniência.
3. Examine idempotência, pedidos duplicados, paginação, indisponibilidade e mudanças de contrato. Recomende retry automático só para falhas transitórias e operações seguras de repetir.
4. Identifique onde as credenciais são resolvidas e quem tem acesso a elas. Mantenha segredos fora de URLs, respostas e logs.
5. Defina um contrato público mínimo, o mapeamento de erros e o impacto nos consumidores. Confirme configurações específicas da plataforma na documentação oficial antes de citá-las.

## Cenários (BDD)

Descreva os resultados da integração, inclusive timeouts com resultado desconhecido, retries e pedidos duplicados. Siga o método em
[BDD](../outsystems-developer/references/bdd.md).

## Entrega

Contrato proposto, responsabilidades, tratamento de falhas, impacto nos consumidores e cenários de validação.

## Exemplo de pedido

> Revise uma integração de criação de pedido no ERP que dá timeout depois de enviar. Não sabemos se o ERP criou o pedido. Investigue como evitar duplicidade.
