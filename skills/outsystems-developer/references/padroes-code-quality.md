# Padrões oficiais do Code Quality (OutSystems 11)

Inventário de referência dos 68 padrões oficiais do **Code Quality** (antigo
AI Mentor Studio) no OutSystems 11: 18 de Arquitetura, 27 de Desempenho,
12 de Segurança e 11 de Manutenção.

Fonte oficial:
[Code analysis patterns — OutSystems 11](https://success.outsystems.com/documentation/11/monitoring_and_troubleshooting_apps/manage_technical_debt/code_analysis_patterns/)
(conferida em 10/12/2026; última atualização registrada na página oficial:
25/08/2026).

**Escopo de plataforma:** este catálogo cobre o OutSystems 11. No **ODC**,
consulte a documentação de arquitetura e qualidade do ODC e não transfira
automaticamente regras exclusivas de O11 (como ViewState de Traditional Web ou
classificação no Discovery do O11).

Este arquivo é um inventário para desenho, criação, refatoração e revisão, e
**não** substitui o motor do Code Quality: o MCP do Service Studio lê apenas o
modelo aberto e não lê o resultado das análises publicadas. Itens marcados como
`Code Quality (pós-publicação)` só fecham quando o desenvolvedor confere o
painel do Code Quality depois do publish.

## Regra do valor fixo (número mágico)

Todo valor literal numérico ou texto comparado em expressão (condição, filtro
de Aggregate, `Assign`, argumento, `Max. Records`, `AddMinutes`/`AddDays`,
`Substr`, timeout ou limite), **exceto `0` e `1`**, precisa ter origem clara na
especificação ou decisão explícita do responsável. Sem essa origem, é um
**achado**. Vale também para `Advanced SQL`.

- **Origem nomeada:** parâmetro com nome claro, `Static Entity` ou função de
  biblioteca. Se o valor parecer de `Site Property` (muda por ambiente, é
  segredo ou configuração), não crie nem altere a propriedade: pergunte ao
  desenvolvedor como ele quer resolver e explique o porquê
  ([Site Property](mcp-edicao.md#site-property)). Um comentário explicando o
  número **não** substitui a origem.
- **Constante, deslocamento (offset) ou limite sem decisão:** **pare e pergunte**
  ao responsável antes de usar o valor, mostrando as opções e a recomendação.
  Enquanto não houver resposta, não grave o valor no código e registre a
  pendência na entrega.
- **`Max. Records`:** pergunte ao desenvolvedor como limitar a consulta (o
  limite de exibição da tela, outro valor ou sem limite) e diga por quê. Sem
  limite só com decisão dele, documentada na `Description`.
- **Pedido explícito não recebe margem por conta própria:** se o responsável
  pediu para usar uma função ou propriedade específica (por exemplo, um limite
  de tempo retornado por uma biblioteca), não adicione deslocamento, margem ou
  arredondamento (como `+ 2` minutos) sem nova autorização explícita: explique
  o risco e pergunte antes.
- **Em revisões**, liste os valores fixos encontrados (elemento, nó ou
  expressão, valor e origem ou pendência), cobrindo também textos fixos
  comparados em condição/filtro, limites em propriedades do modelo (como
  timeout de timer, `Length` e agenda) e literais em `Advanced SQL` e filtros
  de `Aggregate`.

## Como usar numa tarefa

1. **Filtre o subconjunto aplicável:** use o `moduleType` (`listOpenModules` ou
   `searchApps`) e os tipos de elementos tocados na tarefa (`Aggregate`,
   `Advanced SQL`, `Screen`, `Block`, `Timer`, `Site Property`, elemento
   público, dependência). O que não se aplica ao tipo de módulo ou não foi
   tocado pode ser resumido como `N/A` por grupo, com o motivo.
2. **Use os padrões já no desenho:** não escolha uma alternativa que evita um
   risco caindo em um padrão oficial (por exemplo, encadear Aggregates
   dependentes para fugir de um `OR` num join). Liste as alternativas —
   incluindo a recomendação oficial do padrão — e indique qual padrão cada uma
   dispara. Se nenhuma alternativa atender sem disparar padrão, peça decisão
   explícita do responsável com escopo (módulo, elemento, achado, justificativa
   e condição de reavaliação) antes de editar.
3. **Classifique cada padrão aplicável com evidência:**
   - **VERIFICADO (OK):** conferido no modelo aberto pelo MCP (ou no painel do
     Code Quality após publicar), com a evidência concreta;
   - **ACHADO:** o padrão foi disparado e precisa de correção;
   - **EXCEÇÃO ACEITA:** decisão explícita do responsável com escopo específico
     (módulo, elemento, achado, justificativa e quando reavaliar); nunca use
     exceção genérica sem alinhamento;
   - **PENDENTE:** depende de verificação externa no painel do Code Quality após
     publicar ou de leitura que não pôde ser feita pelo MCP. Nunca marque como
     OK por suposição.
4. **Separe achados novos de preexistentes:**
   - **Novo:** introduzido pela mudança atual (corrigir antes de encerrar);
   - **Preexistente em elemento tocado:** alinhar com o responsável se corrige
     agora ou registra exceção;
   - **Preexistente em elemento não tocado:** informar à parte como melhoria
     futura, sem misturar no escopo atual. Exceção: actions não públicas e
     referências sem uso podem ser removidas em todo o módulo.
5. **Conferência pós-publicação:** oriente o desenvolvedor a conferir no painel
   do Code Quality que a análise cobre o módulo, o ambiente e a versão
   publicada. Para padrões marcados com `(probes 4.0+)`, a ausência de alerta só
   é conclusiva se o ambiente usar probes 4.0 ou mais recentes.

## Consulta encadeada e prova de equivalência

Em toda action que cria ou altera `Aggregate` ou `Advanced SQL`, verifique o
padrão *Sequence of connected Aggregates* montando uma tabela curta de
dependência de dados:

| Consulta | Filtro, join, sort ou parâmetro | Identificador usado | Origem real |
| --- | --- | --- | --- |
| `GetOrderItems` | `OrderItem.OrderId = CurrentOrderId` | `CurrentOrderId` | Saída de `GetActiveOrder.List.Current.Order.Id` (mesma action) |

Siga cada identificador para trás por `Assign`, variável local, saída de
sub-action e ramos `If`/`Switch`. Se a origem vier do resultado de outra
consulta da mesma action (direta ou indiretamente), trata-se de um **ACHADO**.

Ao propor consolidar consultas (por exemplo, um único `Aggregate` com join,
anti-join ou `Advanced SQL`), **não trate a reescrita como receita pronta**.
Apresente antes a prova de equivalência no caso concreto:

- **Cardinalidade:** um join 1:N pode duplicar linhas ou alterar o efeito de
  `Max. Records`?
- **Nulos e lista vazia:** `LEFT JOIN`, `NullIdentifier()`, `NullDate()` e
  resultado vazio se comportam igual?
- **Filtros efetivos e ordenação:** critérios de desempate e "último registro"
  (`Sort` + `Max. Records = 1`) continuam idênticos?
- **Verificação funcional:** indique os cenários de borda que devem ser testados
  em execução depois da mudança.

## Legenda das colunas

- **Tipo de módulo:** `Todos` (a documentação não restringe; filtre pelos tipos
  de elemento presentes no módulo), `TW` (Traditional Web), `R+M` (Reactive Web
  e Mobile), `MOB` (Mobile), `Web` (Traditional e Reactive).
- **Verificação:**
  - `MCP (leitura direta)` — conferível diretamente no modelo aberto pelas
    ferramentas MCP (`getServerAction`, `getDataModel`, `getScreenTraditional`,
    `getReferrers`, `getDataExposure`, `getTimers`, `getSettings` etc.);
  - `MCP (análise de fluxo)` — requer rastrear o fluxo ou referências no modelo
    aberto (por exemplo, laços com sub-action, dependência entre consultas,
    `Assign` em `Site.*`, `GetUserId()` em contexto client);
  - `Code Quality (pós-publicação)` — depende do motor do Code Quality sobre o
    código publicado; manter como **PENDENTE** até o desenvolvedor conferir o
    painel depois do publish.

## Arquitetura (18 padrões)

| # | Padrão oficial | Correção recomendada | Tipo de módulo | Verificação | Como conferir |
| --- | --- | --- | --- | --- | --- |
| A1 | Lack of module classification | Classificar o módulo na camada correta no Discovery | Todos | Code Quality (pós-publicação) | Declarar a camada esperada no desenho e confirmar no Discovery / Code Quality |
| A2 | Orchestration module providing services | Mover os elementos consumidos para módulos Core ou Foundation | Todos | MCP (análise de fluxo) | Usar `getReferrers` nos elementos públicos e conferir a camada dos consumidores |
| A3 | End-user module providing services | Mover os elementos consumidos para módulos Core ou Foundation | Todos | MCP (análise de fluxo) | Mesmo procedimento de A2 |
| A4 | Core module consumed by Foundation | Mover lógica agnóstica para Foundation ou retirar a dependência do módulo Core | Todos | MCP (análise de fluxo) | Inspecionar referências do módulo Foundation procurando produtores na camada Core |
| A5 | Cyclic references between modules | Quebrar o ciclo entre módulos | Todos | MCP (análise de fluxo) | Inspecionar referências entre os módulos envolvidos (`A -> B` e `B -> A`) |
| A6 | Orchestration application providing services | Mover módulos compartilhados para aplicações Core ou Foundation | Todos | Code Quality (pós-publicação) | Conferir no painel do Code Quality e no Discovery |
| A7 | End-user application providing services | Mover módulos compartilhados para aplicações Core ou Foundation | Todos | Code Quality (pós-publicação) | Conferir no painel do Code Quality e no Discovery |
| A8 | Core application consumed by Foundations | Reorganizar módulos para eliminar dependência de Foundation sobre Core | Todos | Code Quality (pós-publicação) | Conferir no painel do Code Quality e no Discovery |
| A9 | Cyclic references between applications | Reorganizar módulos para eliminar ciclo entre aplicações | Todos | Code Quality (pós-publicação) | Conferir no painel do Code Quality e no Discovery |
| A10 | Client and server-side Entities and logic aren't isolated | Separar lógica/entidades genéricas no servidor da lógica específica por app client | MOB | Code Quality (pós-publicação) | Conferir na revisão de arquitetura mobile e no Code Quality |
| A11 | Monolithic mobile UI module | Dividir a interface em blocos ou módulos por área funcional | MOB | Code Quality (pós-publicação) | Sem limiar público fechado; confirmar no painel do Code Quality |
| A12 | Public Entities aren't read-only | Marcar `Expose Read-Only = Yes` e expor escrita via actions do módulo dono | Todos | MCP (leitura direta) | Usar `getDataModel` e conferir entidades públicas sem read-only |
| A13 | Foundation or Core module with screens | Mover telas de usuário final para módulo End User | Todos | MCP (leitura direta) | Listar telas do módulo Core/Foundation pelo MCP |
| A14 | Monolithic Service Module | Dividir responsabilidades em módulos menores e coesos | Todos | Code Quality (pós-publicação) | Sem limiar público fechado; confirmar no painel do Code Quality |
| A15 | Monolithic web UI module | Separar jornadas e fluxos em módulos Web distintos | Web | Code Quality (pós-publicação) | Sem limiar público fechado; confirmar no painel do Code Quality |
| A16 | Core module providing services to sublayers | Descer o módulo ou a lógica para a subcamada correta | Todos | Code Quality (pós-publicação) | Conferir no Discovery / Code Quality |
| A17 | Foundation module providing services to sublayers | Descer o produtor ou os elementos para a subcamada correta | Todos | Code Quality (pós-publicação) | Conferir no Discovery / Code Quality |
| A18 | Team strongly coupled with another team | Reduzir acoplamento forte entre domínios/times (preferir Service Actions e contratos estáveis) | Todos | Code Quality (pós-publicação) | Conferir no Discovery / Code Quality |

## Desempenho (27 padrões)

| # | Padrão oficial | Correção recomendada | Tipo de módulo | Verificação | Como conferir |
| --- | --- | --- | --- | --- | --- |
| P1 | Unlimited records in Aggregate | Perguntar ao desenvolvedor o limite e definir `Max. Records` no Aggregate (regra do valor fixo) | Todos | MCP (leitura direta) | Ler o Aggregate pelo MCP e verificar se `Max. Records` está preenchido |
| P2 | Unlimited records in SQL query | Perguntar ao desenvolvedor como limitar o resultado (regra do valor fixo); se ele decidir retornar tudo, documentar na `Description` | Todos | MCP (leitura direta) | Ler o nó `Advanced SQL` e verificar `Max. Records` / cláusula `TOP` ou paginação |
| P3 | Aggregate or SQL query inside a cycle *(probes 4.0+)* | Buscar dados antes do laço, usar join ou processar em lote | Todos | MCP (análise de fluxo) | Inspecionar o corpo de todo `For Each`, inclusive chamadas a sub-actions ou wrappers de gravação |
| P4 | Sequence of connected Aggregates *(probes 4.0+)* | Consolidar num único Aggregate com join (com prova de equivalência) | Todos | MCP (análise de fluxo) | Montar a tabela de dependência de dados entre consultas da mesma action |
| P5 | Query data in ViewState | Passar apenas Ids necessários e buscar no servidor | TW | Code Quality (pós-publicação) | Confirmar no painel do Code Quality após publicar |
| P6 | Large input parameter or local variable in ViewState | Evitar estruturas/listas grandes em Screen Actions de Traditional Web | TW | Code Quality (pós-publicação) | Confirmar no painel do Code Quality após publicar |
| P7 | Long server requests timeout | Cachear dados ou manter timeout do pedido ao servidor em até 10 s | R+M | Code Quality (pós-publicação) | Conferir configuração de timeout e validar no Code Quality |
| P8 | Inline JavaScript | Mover scripts para propriedades de JS da tela, bloco ou recurso | TW | Code Quality (pós-publicação) | Inspecionar expressões/widgets e confirmar no Code Quality |
| P9 | Inline CSS style | Mover estilos para o Style Sheet do tema, tela ou bloco | Todos | Code Quality (pós-publicação) | Inspecionar widgets (`Style`/`Extended Properties`) e confirmar no Code Quality |
| P10 | Site property update | Nunca alterar `Site Property` em tempo de execução; guardar estado mutável em entidade | Todos | MCP (análise de fluxo) | Conferir todo `Assign` com destino `Site.*` nas actions tocadas |
| P11 | Inefficient empty list test | Testar lista vazia com `List.Empty` em vez de `List.Count` | Todos | MCP (análise de fluxo) | Procurar comparações de `.Count` com `0` ou `1` em condições e expressões |
| P12 | Inefficient query count | Usar consulta simplificada própria para contar registros | Todos | Code Quality (pós-publicação) | Revisar consultas usadas apenas para contagem e confirmar no Code Quality |
| P13 | Inadequate data preparation | Trazer os dados numa consulta adequada em vez de consultas repetidas em laço | Todos | MCP (análise de fluxo) | Mesmo procedimento de P3 (conferir Aggregates/SQL dentro de `For Each` ou sub-actions) |
| P14 | Large Session Variable | Guardar apenas Ids na sessão e armazenar o estado em entidade | Todos | Code Quality (pós-publicação) | Inspecionar `getSessionVariables` quando disponível e confirmar no Code Quality |
| P15 | Large image | Reduzir tamanho da imagem ou servi-la externamente | Todos | Code Quality (pós-publicação) | Conferir no painel do Code Quality |
| P16 | Large resource | Reduzir tamanho do recurso ou servi-lo externamente | Todos | Code Quality (pós-publicação) | Conferir no painel do Code Quality |
| P17 | Server requests in client events | Evitar chamadas ao servidor em `On Initialize`, `On Ready`, `On Render` e `On After Fetch` | R+M | MCP (análise de fluxo) | Ler os handlers de eventos de tela/bloco pelo MCP e conferir se há chamada ao servidor |
| P18 | Non-optimized local data fetch | Otimizar consultas no Local Storage conforme a documentação oficial | MOB | Code Quality (pós-publicação) | Conferir no painel do Code Quality |
| P19 | Non-optimized local storage | Modelar entidades locais enxutas conforme a documentação oficial | MOB | Code Quality (pós-publicação) | Conferir no painel do Code Quality |
| P20 | Not taking advantage of local storage | Usar Local Storage para leituras repetidas em apps mobile | MOB | Code Quality (pós-publicação) | Conferir no painel do Code Quality |
| P21 | Multiple server requests inside Client Actions | Agrupar múltiplas chamadas ao servidor numa única Server Action ou Data Action | R+M | MCP (análise de fluxo) | Contar chamadas a Server Actions, `Refresh Data` e Aggregates de servidor dentro da Client/Screen Action |
| P22 | Incorrect offline sync method | Ajustar estratégia de sincronização offline conforme a documentação oficial | MOB | Code Quality (pós-publicação) | Conferir no painel do Code Quality |
| P23 | No asynchronous offline sync | Evitar sincronização síncrona que trava a experiência mobile | MOB | Code Quality (pós-publicação) | Conferir no painel do Code Quality |
| P24 | Not addressing bad network and server connection | Tratar falhas de rede e timeout no app mobile | MOB | Code Quality (pós-publicação) | Conferir no painel do Code Quality |
| P25 | CSS in the screen's style sheet | Mover regras reutilizáveis para o Style Sheet do Theme | R+M | Code Quality (pós-publicação) | Ler Style Sheet da tela e confirmar no Code Quality |
| P26 | Complex splash screen | Simplificar lógica e elementos da Splash Screen | MOB | Code Quality (pós-publicação) | Conferir no painel do Code Quality |
| P27 | Avoid long-running Timers | Usar timeout lógico, commit parcial (checkpoint) e `Wake` para retomar o lote | Todos | MCP (análise de fluxo) | Ler `getTimers` e a Server Action do timer conferindo timeout, checkpoint e `Wake` |

## Segurança (12 padrões)

| # | Padrão oficial | Correção recomendada | Tipo de módulo | Verificação | Como conferir |
| --- | --- | --- | --- | --- | --- |
| S1 | Automatically generated publicly exposed REST endpoint | Remover acesso anônimo ou revalidar autorização e dados no servidor | R+M | Code Quality (pós-publicação) | Usar `getDataExposure` com `includeServerSide: true` no modelo e confirmar a exposição no Code Quality |
| S2 | SQL injection | Manter `Expand Inline = No`; quando inevitável, usar `EncodeSql` ou `BuildSafe_InClauseIntegerList` | TW | MCP (leitura direta) | Ler parâmetros de `Advanced SQL` e conferir `Expand Inline` e sanitização |
| S3 | Vulnerable SQL injection | Manter `Expand Inline = No` ou sanitizar corretamente antes de interpolar | R+M | MCP (leitura direta) | Mesmo procedimento de S2 |
| S4 | Visible disabled button | Tornar invisível (`Visible = False`) o botão que o usuário não tem permissão para usar | Todos | Code Quality (pós-publicação) | Conferir propriedades `Enabled`/`Visible` na tela e validar no Code Quality |
| S5 | Avoid setting Anonymous Roles to access Screens | Restringir a tela com roles específicas sempre que não for pública | Todos | MCP (leitura direta) | Ler as roles da tela pelo MCP |
| S6 | Avoid setting Registered Roles to access Screens | Restringir a tela com roles específicas do domínio | Todos | MCP (leitura direta) | Ler as roles da tela pelo MCP |
| S7 | Exposed REST services are not secured | Exigir HTTPS/TLS e autenticação nos endpoints REST expostos | Todos | Code Quality (pós-publicação) | Ler `getIntegrations` quando disponível e confirmar no Code Quality |
| S8 | JavaScript or HTML injection | Manter `Escape Content = Yes` e usar funções `EncodeHtml`/`EncodeJavaScript` | TW | Code Quality (pós-publicação) | Conferir expressões com `Escape Content = No` e confirmar no Code Quality |
| S9 | Insecure usage of GetUserId function on client context *(probes 4.0+)* | Obter `GetUserId()` sempre no servidor, nunca enviar do client como parâmetro | R+M | MCP (análise de fluxo) | Procurar `GetUserId()` em Client/Screen Actions e em argumentos enviados a Server Actions |
| S10 | Screen aggregates exposing system entities on anonymous screens | Remover entidades de `(System)` de Screen Aggregates ou restringir o acesso da tela | R+M | MCP (análise de fluxo) | Conferir Screen Aggregates com fonte `(System)` em telas com role `Anonymous` e usar `getDataExposure` |
| S11 | Screen aggregates exposing system entities on registered screens | Restringir com role específica, filtrar corretamente ou mover a leitura para Server/Data Action | R+M | MCP (análise de fluxo) | Mesmo procedimento de S10 em telas com role `Registered` |
| S12 | Insecure usage of GetUserId in client block parameters | Obter `GetUserId()` no servidor em vez de passá-lo como parâmetro de Block | R+M | MCP (análise de fluxo) | Procurar `GetUserId()` passado em parâmetros de entrada de Blocks |

## Manutenção (11 padrões)

| # | Padrão oficial | Correção recomendada | Tipo de módulo | Verificação | Como conferir |
| --- | --- | --- | --- | --- | --- |
| M1 | Duplicated Code | Extrair a lógica repetida para uma action ou bloco reutilizável | Todos | Code Quality (pós-publicação) | Sem limiar público fechado; revisar trechos duplicados e confirmar no Code Quality |
| M2 | Missing descriptions on public element or parameter | Preencher `Description` no módulo, nos elementos públicos e em todos os seus parâmetros | Todos | MCP (leitura direta) | Ler elementos públicos e parâmetros pelo MCP e conferir se `Description` está preenchida |
| M3 | Unidentified public action managing transaction | Incluir `[commit transaction]` ou `[abort transaction]` na `Description` da action pública | Todos | MCP (análise de fluxo) | Conferir se a action pública (ou sub-action chamada por ela) chama `CommitTransaction`/`AbortTransaction` e se a `Description` declara isso |
| M4 | Long undocumented flow | Dividir o fluxo em sub-actions coesas (referência prática: acima de 20 nós de lógica em Server/Service Action ou 15 em Client/Screen Action, preservando a fronteira de transação) e documentar os blocos de regra com comentários | Todos | MCP (leitura direta) | Contar nós de lógica do fluxo e conferir comentários; lembrar que só comentar não resolve excesso de tamanho |
| M5 | Too much disabled code | Remover nós e trechos desabilitados em vez de deixá-los no fluxo | Todos | MCP (leitura direta) | Procurar nós com `Enabled = False` nas actions e telas tocadas |
| M6 | Unreachable logic | Remover ramificações inalcançáveis e revisar condições fixas (`True`/`False`) | Todos | MCP (análise de fluxo) | Conferir condições de `If`/`Switch` fixas ou caminhos sem entrada |
| M7 | Unused Actions in Module | Remover actions, referências, variáveis e parâmetros sem uso após conferir referências, em todo o módulo, mesmo fora do escopo da tarefa; elemento Public só com confirmação do desenvolvedor | Todos | MCP (leitura direta) | Usar `getReferrers` (resultado vazio cobre só o módulo aberto; em action pública, conferir módulos consumidores) |
| M8 | Unused Aggregate or SQL Query | Remover consultas cujo resultado não é utilizado no fluxo ou na tela | Todos | MCP (análise de fluxo) | Conferir se o `.List` ou `.Count` da consulta é usado em algum nó ou widget |
| M9 | Reminder comments | Resolver a pendência e desmarcar `Is Reminder = Yes` (ou remover o lembrete) | Todos | MCP (leitura direta) | Procurar `Comment` nodes com `Is Reminder = Yes` |
| M10 | Consuming deprecated element | Substituir o consumo pela alternativa recomendada pelo produtor | Todos | Code Quality (pós-publicação) | Conferir avisos do TrueChange e confirmar no painel do Code Quality |
| M11 | Exposed secrets in site properties | Apontar ao desenvolvedor a `Site Property` com valor sensível (senha, token, chave) sem `Is Secret = Yes` e perguntar como ele quer resolver; não alterar a propriedade por conta própria | Todos | MCP (leitura direta) | Ler `getSettings` e conferir nomes sensíveis sem `Is Secret = Yes` (nunca exibir o valor padrão) |
