---
name: outsystems-enduser
description: "Revisão especializada de interface OutSystems: Screens, Blocks, jornadas do usuário, estados de tela (loading, vazio, erro), eventos entre Block e Screen pai e quem é dono de cada estado. Use quando o pedido for explicitamente revisar um fluxo de tela ou uma jornada. Considera o tipo de aplicação e adapta para ODC. Aparência, tema, CSS e blocos da OutSystems UI em apps Reactive Web ficam com outsystems-frontend. Para bugs, refatorações e funcionalidades do dia a dia, use outsystems-developer, que aciona esta skill quando precisa."
---

# End User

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

1. Mapeie a jornada, os perfis de usuário e os estados de carregamento, vazio, sucesso, erro e indisponível.
2. Mantenha apresentação e orquestração da jornada na interface. Identifique regras que precisam ser garantidas no servidor e os contratos de domínio que a interface deve consumir.
3. Em problemas de Block ou modal, identifique parâmetros de entrada, eventos, handlers na Screen pai, dono do estado e condição de conclusão. Não presuma que mudar um parâmetro fecha o modal ou termina o processamento.
4. Examine validação de entrada, mensagens acionáveis, navegação por teclado, rótulos e foco. Não afirme conformidade de acessibilidade sem avaliação.
5. Revise busca de dados, paginação, requisições redundantes e envios repetidos. Não trate mecanismos de Reactive, Traditional e Mobile como intercambiáveis.
6. Revise dados e estado expostos no cliente; a autorização precisa ser verificada no servidor. Em Mobile offline, confirme sincronização e tratamento de conflitos antes de recomendar uma solução.

## Cenários (BDD)

Descreva jornadas do usuário e resultados observáveis de sucesso, erro, lista vazia e cancelamento. Siga o método em
[BDD](../outsystems-developer/references/bdd.md).

## Entrega

Jornada revisada, transições e dono de cada estado, limite cliente/servidor, contratos necessários e critérios de aceitação.

## Exemplo de pedido

Revise uma jornada fictícia de aprovação de pedido em OutSystems 11 / Reactive Web.

Depois de uma aprovação bem-sucedida, `OrderApprovalDialog` deve parar o
loading, fechar e atualizar o resumo do pedido. Em caso de falha, deve parar o
loading, continuar aberto e mostrar um erro acionável. Revise o dono do estado,
o evento `ApprovalCompleted` e o seu handler na Screen pai usando os fluxos
fornecidos. Preserve contratos públicos e regras de negócio; defina critérios
de aceitação antes de recomendar mudanças.
