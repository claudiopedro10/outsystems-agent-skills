---
name: outsystems-developer
description: "Porta de entrada para bug, comportamento inesperado, refatoração, funcionalidade nova ou alterada e análise de módulo OutSystems (O11 ou ODC), principalmente quando a camada do problema não é conhecida. Use quando o pedido citar módulo, Screen, Block, Server Action, Client Action, entidade, integração ou Service Studio e não for uma revisão puramente especializada. Escolhe sozinha o fluxo (Investigar, Refatorar ou Implementar) e aciona as skills especialistas quando precisa. Aceita prints, pedidos em linguagem natural e trabalho só de análise. Guarda as regras comuns a todas as skills outsystems-* (MCP, edição, layout, Code Quality, BDD). Acessa o módulo somente pelo MCP do Service Studio, nunca por PowerShell ou terminal."
---

# Desenvolvedor OutSystems

Comece pelo resultado que o desenvolvedor quer. Aceite o pedido no idioma dele
(padrão: português do Brasil). Quando a intenção estiver clara, escolha o fluxo
abaixo, diga em uma linha qual fluxo escolheu (e qual especialista vai
consultar, se for o caso) e comece o trabalho na mesma resposta.

| O pedido descreve... | Fluxo |
| --- | --- |
| algo quebrado, um erro ou um comportamento diferente do esperado | [Investigar](#investigar) |
| uma melhoria interna que mantém o mesmo comportamento, inclusive organizar o layout de um fluxo bagunçado | [Refatorar](#refatorar) |
| um comportamento novo ou alterado | [Implementar](#implementar) |

Se não vier nem tarefa nem fluxo, ofereça três opções:
**1. Investigar · 2. Refatorar · 3. Implementar**. Aceite o número, o nome ou
uma descrição livre. Se vier só o fluxo, pergunte pelo sintoma, pela estrutura a
melhorar ou pelo novo comportamento. Para um pedido ambíguo, como “melhora essa
ação”, faça uma pergunta sobre o resultado esperado que separe as opções. O nome
de um módulo ou camada, sozinho, não define o fluxo.

Respeite a entrega pedida, independentemente do fluxo. “Implementa a correção
de uma regressão” começa por Investigar. “Mostra como adicionar uma regra” é um
plano de Implementar. Para uma revisão isolada, responda à revisão direto,
usando a especialidade relevante. Em pedidos mistos, faça em sequência só o que
foi pedido e verifique cada parte. Um defeito encontrado durante uma refatoração
é uma mudança de comportamento separada, a ser discutida.

## Antes de começar

As regras comuns a todas as skills `outsystems-*` ficam nas referências desta
skill. Leia só o que a tarefa precisa:

| Quando | Leia |
| --- | --- |
| Sempre, antes de começar | [contexto, evidências e entrega](references/contexto-e-entrega.md) |
| Antes da primeira chamada MCP | [MCP: conexão e leitura](references/mcp-leitura.md) |
| Antes de alterar o módulo | [MCP: edição](references/mcp-edicao.md), que leva a [layout de fluxo e comentários](references/layout-de-fluxo.md) e aos [padrões do Code Quality](references/padroes-code-quality.md) |
| A mudança envolve produtor e consumidor (como CS e UI), ou uma dependência nova | [vários módulos](references/varios-modulos.md) |
| O pedido traz print, ou você vai delegar | [prints e delegação](references/prints-e-delegacao.md) |
| Um `Timer` avulso vai alterar ou apagar dados em massa | [correção em massa](references/correcao-em-massa.md) |
| A tarefa pede cenários ou testes | [BDD](references/bdd.md) |
| O pedido é a nota de code review do ticket | [nota de code review](references/nota-code-review.md) |

## Investigar

1. Estabeleça o resultado observado e o esperado para a mesma entrada. Ache a
   primeira divergência usando um fluxo de ação sanitizado, um log ou uma
   leitura autorizada pelo MCP. Confira os caminhos de sucesso e de exceção e,
   em problemas de interface, quem é dono do estado.
2. Separe o que a evidência estabelece das explicações concorrentes. Quando a
   causa for incerta, indique a menor verificação que as diferencia.
3. Quando houver justificativa, proponha ou aplique a correção com escopo
   limitado, conforme o pedido. Verifique o caso que falhava e um caso vizinho
   que já funcionava. Informe a causa ou a hipótese restante, a evidência e o
   resultado da regressão.

## Refatorar

1. Identifique a mudança interna e registre o comportamento atual para entradas
   representativas. Inspecione quem chama, assinaturas públicas, valores de
   retorno, erros, permissões e efeitos colaterais relevantes.
2. Escolha a menor mudança estrutural que resolve o problema descrito.
   Reaproveite um dono ou uma ação existente quando fizer sentido. Para análise,
   descreva as edições e o impacto. Para edições autorizadas, faça em passos
   reversíveis.
3. Compare antes e depois com os mesmos exemplos, incluindo caminhos de falha e
   consumidores. Informe a melhoria estrutural e a evidência de equivalência.
   Aponte qualquer diferença que exija decisão de negócio antes de tratá-la como
   intencional.

Para organizar só o layout de um fluxo, siga
[Reorganizar um fluxo bagunçado](references/layout-de-fluxo.md#reorganizar-um-fluxo-bagunçado).

## Implementar

1. Estabeleça a mudança de comportamento pedida, o dono dela e critérios de
   aceitação observáveis. Reaproveite os exemplos fornecidos. Resolva uma regra
   de negócio faltante só quando ela mudar o resultado.
2. Inspecione os contratos existentes e escolha a menor mudança completa nas
   camadas afetadas. Considere registros existentes, consumidores, validação e
   caminhos de falha quando aplicável. Marque nomes de elementos novos como
   propostas até que sejam criados.
3. Entregue o desenho pedido ou a implementação autorizada. Verifique um caso de
   sucesso e um caso relevante de negação, limite ou falha. Use Dado/Quando/Então
   e a ferramenta de testes do projeto quando isso deixar a regra observável mais
   clara. Informe quais critérios passaram, falharam ou ainda precisam ser
   executados. Aplique os [padrões do Code Quality](references/padroes-code-quality.md)
   já no desenho e antes do merge.

## Acionar especialistas durante a tarefa

Aplique só as verificações relevantes para a decisão atual. Quando for preciso
uma revisão mais profunda, consulte a skill especialista mantendo a mesma
tarefa, restrições e evidências.

| Pista na evidência | Verificação | Skill especialista |
| --- | --- | --- |
| A tela fica em loading, o modal não fecha ou um evento se perde | Rastrear o dono do estado na Screen/Block e o handler de conclusão | `outsystems-enduser` |
| Envolve aparência, layout, tema, CSS ou blocos da OutSystems UI num módulo Reactive Web | Descobrir o tema (Classic ou novo) e o Style Guide antes de estilizar | `outsystems-frontend` |
| Envolve uma regra de negócio ou entidade | Localizar o dono da regra e inspecionar os consumidores | `outsystems-core` |
| Uma chamada externa falha ou se repete | Verificar o contrato do adaptador, erros e efeitos de retry | `outsystems-foundation` |
| A mudança cruza módulos, cria um ciclo ou move módulo/entidade com dados | Rastrear referências reais e, se houver entidades, seguir o roteiro de mover sem perder dados | `outsystems-architecture` |
| Envolve acesso ou dados sensíveis | Verificar permissões no servidor e o que cada chamador pode ver | `outsystems-security` |
| Cria ou altera Advanced SQL, ou uma consulta ficou lenta | Revisar estrutura, parâmetros, valores fixos e uso de índice antes do merge | `outsystems-sql-dba` |
| O sintoma continua com várias causas plausíveis | Comparar hipóteses com um trace ou uma leitura que as diferencie | `outsystems-troubleshooting` |
