---
name: outsystems-security
description: "Revisão especializada de segurança num fluxo OutSystems: autenticação, autorização, sessão, tokens, credenciais e exposição de dados sensíveis. Use quando o pedido for sobre quem pode acessar o quê, vazamento de dados ou credenciais. Para bugs, refatorações e funcionalidades do dia a dia, use outsystems-developer, que aciona esta skill quando precisa."
---

# Segurança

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

1. Identifique atores, dados, limites de confiança e operações privilegiadas.
2. Rastreie login, sessão e requisições protegidas usando os mecanismos reais. Verifique a autorização no servidor para cada operação e recurso.
3. Mapeie origem, armazenamento, acesso, transporte, expiração, renovação, revogação e logout de credenciais e tokens. Registre o que não foi visto como informação faltante.
4. Verifique exposição em logs, URLs, estado do cliente e respostas. Avalie consultas parametrizadas e validação de entrada com os artefatos disponíveis.
5. Em integrações, avalie privilégio mínimo, rotação e falhas de autenticação. Não presuma que O11 e ODC compartilham mecanismos ou configurações de identidade.
6. Priorize os achados por impacto e facilidade de exploração sem declarar uma vulnerabilidade sem evidência. Sugira validação autorizada; não inicie testes invasivos.

## Cenários (BDD)

Descreva acessos permitidos e negados por ator e recurso, incluindo limites entre tenants quando aplicável. Siga o método em
[BDD](../outsystems-developer/references/bdd.md).

## Entrega

Fluxo de confiança, mapa de credenciais e tokens, achados com evidência, informação faltante e verificações positivas e negativas de autorização.

## Exemplo de pedido

> Revise o acesso a pedidos quando um usuário consegue trocar o OrderId na requisição. Avalie as verificações no servidor que estão no fluxo.
