---
name: outsystems-troubleshooting
description: "Investigação aprofundada de incidente OutSystems: reprodução detalhada, correlação de logs (Service Center ou observabilidade do ODC) e comparação de hipóteses concorrentes. Use quando o desenvolvedor pedir explicitamente uma investigação aprofundada ou análise de logs, ou quando outsystems-developer não conseguir isolar a causa. Para um bug comum, como um modal que não fecha ou um botão que não salva, use outsystems-developer."
---

# Investigação aprofundada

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

1. Registre o módulo-alvo, a aplicação e os módulos relacionados quando relevantes, os elementos envolvidos, o comportamento observado e o esperado, os passos de reprodução, quando começou, a frequência e mudanças recentes. Aceite campos desconhecidos; pergunte só o que afeta o diagnóstico.
2. Em problemas de loading e modal, rastreie o início do processamento, a condição de conclusão, as entradas do Block, os eventos emitidos, os handlers na Screen pai e as atribuições que controlam loading e visibilidade. Determine tipos de elemento e dono do estado pela evidência, não pelos nomes.
3. Correlacione evidências por horário, operação e identificadores sanitizados. No O11, use as evidências do Service Center fornecidas; no ODC, confirme as ferramentas de observabilidade disponíveis.
4. Priorize hipóteses com evidência a favor, evidência contra e a próxima verificação que as diferencia. Uma mudança de parâmetro ou uma coincidência de horário, sozinha, não estabelece a causa.
5. Prefira inspeção somente leitura e reprodução isolada. Não repita operações com efeitos financeiros ou persistentes sem entender a idempotência.
6. Quando a evidência apoiar uma causa provável, proponha uma correção focada, o impacto, o rollback e as verificações de regressão; implemente quando autorizado e verifique o resultado. Preserve componentes, contratos e regras de negócio informados. Se uma mudança necessária conflitar com uma restrição, explique o conflito antes de seguir.
7. Quando a evidência for insuficiente, peça fluxos de ação, ligação de eventos ou observações de estado específicas em vez de inventar uma correção. Explique a próxima verificação de forma que alguém novo em IA consiga seguir.

## Cenários (BDD)

Transforme um bug reproduzido num cenário de regressão que descreva o comportamento esperado. Siga o método em
[BDD](../outsystems-developer/references/bdd.md).

## Entrega

Resumo do esperado e do observado, evidências inspecionadas, hipóteses priorizadas, próximas verificações e uma correção só quando justificada. Inclua validação de sucesso, erro, cancelamento e execução repetida quando relevante.

## Exemplo de pedido

Cenário fictício: OutSystems 11 / Reactive Web.

- Módulo-alvo: `PurchaseOrders_UI`
- Aplicação: `Procurement` (fictícia)
- Módulos abertos: desconhecido; verificar pelo MCP.
- Módulos relacionados: desconhecido; estabelecer pela evidência.
- Block: `OrderApprovalDialog`
- Ação: `SubmitApproval`
- Evento de conclusão: `ApprovalCompleted`

O pedido é aprovado, mas o loading continua ativo e o modal não fecha. Rastreie
o caminho de sucesso, o tratamento do evento e o dono do estado usando as
evidências disponíveis. Preserve as regras de negócio e os contratos públicos.
Proponha um plano de correção focado e verificações de sucesso, falha e uso
repetido. Inspecione primeiro os fluxos disponíveis; peça só a evidência que
ainda faltar antes de escolher uma causa.
