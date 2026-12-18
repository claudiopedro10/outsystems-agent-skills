# Primeiro uso

## O que é uma skill?

Um **prompt** é o pedido que você manda para um assistente de IA. Uma **skill**
é um conjunto de instruções reutilizáveis que orienta como o assistente trata
um tipo de pedido. Um **agente** é um aplicativo que, além de conversar, pode ler
arquivos ou usar ferramentas, como o MCP do Service Studio.

A skill traz o jeito de trabalhar, não o conhecimento da sua aplicação. O
assistente ainda precisa saber o módulo, a lógica envolvida, o comportamento
esperado e as evidências.

## Passo 1: preparar

Siga o [README](../README.md): prepare o Service Studio e clone o repositório
ou instale as skills no seu projeto. Para usar num chat sem MCP, veja o
[método manual](agents.md#método-manual-chats-sem-skills).

## Passo 2: mandar a demanda

Na maioria dos casos, basta o módulo, a ação ou tela e o que precisa ser feito:

```text
Módulo: PurchaseOrders_UI
Tela e ação: OrderDetails / SubmitApproval
O que fazer: depois de aprovar, o modal não fecha e o loading continua.
```

O agente escolhe a skill e o fluxo sozinho. Você também pode dizer qual quer:

| Fluxo | Pedido fictício |
| --- | --- |
| Investigar | “Depois de Salvar, o registro existe, mas o spinner não para. Rastreia o fluxo e me dá um plano de correção.” |
| Refatorar | “As duas ações verificam o mesmo limite de crédito. Extrai a regra e preserva os dois contratos públicos.” |
| Implementar | “Adiciona um filtro de pedidos pendentes. Limpar o filtro deve mostrar todos os pedidos que eu posso ver.” |

“Implementa a correção do spinner” começa pelo diagnóstico. Um pedido como
“arruma meu modal” não diz qual lógica nem qual a regra de conclusão; o
[exemplo do modal de aprovação](../examples/loading-and-modal.md) mostra como
deixar esse pedido claro.

### Como escrever um pedido

Para um pedido maior, copie e mantenha só os campos que afetam a próxima
decisão. Se um campo for desconhecido, diga isso em vez de chutar.

```text
Fluxo (opcional): [Investigar / Refatorar / Implementar]

Contexto
- Plataforma: [OutSystems 11 ou ODC]
- Tipo de aplicação: [O11: Reactive Web, Traditional Web ou Mobile; ODC: tipo real]
- Camada da arquitetura: [Foundation, Core, End User, Não sei ou Não se aplica]
- Módulo-alvo: [módulo principal a investigar ou alterar]
- Módulos abertos: [Desconhecido até o agente verificar pelo MCP]
- Aplicação e módulos relacionados: [se souber; opcional]
- Elementos relacionados: [nome e papel de cada elemento relevante]

Objetivo
[A falha, a estrutura a melhorar ou o comportamento a adicionar.]

Comportamento atual (para bug ou refatoração)
[O sintoma ou o comportamento que deve ser preservado.]

Critérios de aceitação
[O resultado pretendido, ou a equivalência de antes e depois numa refatoração.]

Passos para reproduzir (para bug, se souber)
1. [Estado inicial]
2. [Ação do usuário]
3. [Resultado observado]

Evidências disponíveis
[Prints, fluxos de ação, logs ou contratos.]

Restrições
[Componentes, interfaces e regras que devem ser preservados.]

Confirmações que só eu posso dar (opcional)
[O que o MCP não mostra e você já sabe: versão publicada no Service Center,
comportamento em execução, módulos que você abriu e salvou.]

Entrega pedida
[Análise, plano de correção ou alteração autorizada, e como validar.]
```

**Módulo-alvo** é o escopo da tarefa, mesmo que ainda inacessível. **Módulos
abertos** são só os que o agente confirmou pelo MCP: uma aba que você abriu vai
em Evidências até ele verificar. Aplicação e módulos relacionados são contexto,
não prova de acesso nem de dependência. Não deduza a camada só pelo nome ou
sufixo do módulo; no ODC, use **Não se aplica** e descreva a aplicação ou library
real.

## Passo 3: deixar o agente ler o módulo

No O11, o agente lê o módulo aberto pelas ferramentas MCP do Service Studio,
nunca por PowerShell ou terminal. Se o MCP falhar, ele pede para você conferir
o servidor; veja o [guia do MCP](service-studio-mcp.md). Do 11.55.91 ao
11.55.98, abra e salve antes o módulo-alvo e os produtores que ele usa.

Sem MCP, mande as evidências à mão. Em problemas de tela: entradas do Block,
eventos e handlers, a ação que inicia o processamento, o caminho de conclusão e
os valores que controlam o loading e a visibilidade do modal. Em integrações: o
contrato sanitizado, o status da resposta, o tempo e os logs. Em arquitetura:
responsabilidades e direções de dependência. Identifique cada print ou trecho
com o nome do elemento. Esta biblioteca não lê arquivos OML/OAP.

## Passo 4: revisar a resposta

Uma boa resposta:

- resume corretamente o comportamento esperado e o observado;
- diz quais evidências foram realmente inspecionadas;
- separa fatos VERIFICADOS, explicações INFERIDAS e informações DESCONHECIDAS;
- explica a próxima verificação ou uma mudança justificada;
- descreve o efeito em componentes e contratos existentes;
- traz passos de validação.

Espere uma pergunta objetiva quando uma regra de negócio ou a identidade do
alvo mudar a correção; uma tarefa clara não deve pedir confirmação a cada
passo. Se a resposta inventar uma ação ou presumir a sua plataforma, peça para
corrigir a suposição antes de seguir.

## Passo 5: aplicar e validar com cuidado

Se você pediu só análise, revise a recomendação antes de pedir a implementação.
Depois de edições pelo MCP, espere uma leitura de confirmação e a separação
entre o que ficou preparado (staged), o que entrou no módulo (merge) e o que foi
testado em execução. Confira as mudanças no Compare and Merge antes de aceitar.
Uma explicação confiante não é prova: confira em desenvolvimento o caminho de
sucesso, o de erro e a execução repetida. Veja a
[avaliação](manutencao/evaluation.md) para casos e limites.

## Fluxo bagunçado: pedir para reorganizar

Se um fluxo ficou com nós sobrepostos, ramos empilhados numa coluna só ou linhas
cruzando o caminho principal, peça só a reorganização do layout:

```text
Módulo: Pedidos_CS
Action: ImportarPlanilha (Server Action)
O que fazer: reorganizar o layout do fluxo. Está com nós sobrepostos, ramos
empilhados numa coluna só e linhas cruzando o caminho principal.
Não mudar a lógica: só as posições dos nós. Use a passada completa de layout
da skill e me mostre a conferência (sobreposições, setas subindo e handler na
faixa principal) antes e depois do merge.
```

O agente mexe só nas posições, confere que as ligações continuam as mesmas e
faz uma action por vez. O layout manual que existia é substituído pelo padrão do
Service Studio, e os comentários são completados até o mínimo da skill.

## Perguntas úteis de acompanhamento

```text
Quais afirmações estão confirmadas pela evidência que eu mandei?
Qual é o menor print ou fluxo de ação adicional de que você precisa?
Explica a mudança proposta em termos do Service Studio para um iniciante.
Como verifico isso sem mudar um contrato existente?
Lista as verificações de regressão antes de eu aplicar a mudança.
```

## Dados e idioma

Remova senhas, tokens, cookies de sessão, dados pessoais e detalhes
confidenciais de clientes. Use identificadores fictícios quando fizer sentido.
O repositório está em português do Brasil, com os nomes técnicos do OutSystems
em inglês. Você pode escrever em outro idioma e pedir a resposta nele.
