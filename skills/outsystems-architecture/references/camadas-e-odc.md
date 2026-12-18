# Regras de camada (C1–C9) e prontidão para ODC

Os códigos C1–C9 são deste guia; os padrões A1–A18 do Code Quality ficam em
[padrões do Code Quality](../../outsystems-developer/references/padroes-code-quality.md#arquitetura-18-padrões).

Guia de referência para revisar fronteiras entre módulos e aplicações no
**OutSystems 11 (O11)** usando o Architecture Canvas e preparar o desenho para
evolução ou migração ao **OutSystems Developer Cloud (ODC)**.

As regras marcadas com fonte vêm da documentação oficial da OutSystems
(`success.outsystems.com`, conferida em 03/12/2026 e reconfirmada nas páginas
ODC em 16/12/2026). Orientações práticas que não constam como regra rígida na
documentação estão sinalizadas como **recomendação prática**. Antes de citar um
limite numérico específico em produção (como timeouts ou cotas), confirme a
documentação vigente da plataforma.

## 1. Regras de camada e prontidão ODC (C1–C9)

| # | Regra | Escopo | Fonte oficial |
| --- | --- | --- | --- |
| C1 | **Architecture Canvas (módulos):** `Foundation` reúne serviços agnósticos de negócio, conectores e componentes técnicos; `Core` concentra conceitos, entidades e regras de negócio; `End User` abriga jornadas e telas (e, quando o modelo usar 4 camadas, `Orchestration` fica acima de `End User` apenas para compor jornadas). Não pode haver referências de baixo para cima, referências laterais entre módulos `End User` nem ciclos entre módulos. Referências laterais em `Core` ou `Foundation` são aceitas apenas quando acíclicas e coerentes com a responsabilidade do domínio. | O11 | [Validating your application architecture](https://success.outsystems.com/documentation/11/app_architecture/designing_the_architecture_of_your_outsystems_applications/validating_your_application_architecture/) |
| C2 | **Aplicações seguem as mesmas regras dos módulos:** não pode haver ciclos entre aplicações nem consumo de camadas superiores por camadas inferiores. Módulos compartilhados por várias aplicações devem ficar numa aplicação `Core` ou `Foundation` separada. | O11 | [Applying the Architecture Canvas to applications](https://success.outsystems.com/Support/Enterprise_Customers/Maintenance_and_Operations/Designing_the_Architecture_of_Your_OutSystems_Applications/Application_composition/Applying_the_Architecture_Canvas_to_applications) |
| C3 | **Acoplamento fraco entre domínios:** entre domínios de negócio distintos, prefira entidades públicas somente leitura (`Expose Read-Only = Yes`) e `Service Actions` para operações de escrita. Use referência forte entre domínios apenas como exceção justificada para orquestração. | O11 / ODC | [Domain Driven Design with OutSystems](https://success.outsystems.com/documentation/11/app_architecture/outsystems_domain_driven_architecture/domain_driven_design_with_outsystems/) |
| C4 | **Dependência forte vs. fraca:** `Public Server Action` cria dependência **forte** (executa na mesma transação do chamador e exige republicar consumidores em mudanças de contrato). `Service Action` cria dependência **fraca** (executa no contexto do produtor e em **transação própria**; mudanças internas valem sem republicar consumidores). | O11 / ODC | [Understand strong and weak dependencies](https://success.outsystems.com/documentation/11/building_apps/reusing_and_refactoring/understand_strong_and_weak_dependencies/), [Service Action (O11)](https://success.outsystems.com/documentation/11/reference/outsystems_language/logic/implementing_logic/logic_elements/service_action/) |
| C5 | **Server Actions entre aplicações no ODC:** no ODC, um App **não pode consumir Server Actions de outro App** — apenas de uma `Library`. Converta lógica de negócio compartilhada entre aplicações para `Service Actions` ainda no O11 (tratando a transação distribuída) ou mova utilitários sem estado para uma `Library`. | O11 -> ODC | [Asset consuming an ODC application Server Action](https://success.outsystems.com/documentation/11/outsystems_11_to_odc_conversion/o11_to_odc_conversion_patterns/asset_consuming_an_odc_application_server_action/) |
| C6 | **Delete Rule entre aplicações no ODC:** chaves estrangeiras para entidades de outro App no ODC suportam apenas `Delete Rule = Ignore` (sem constraint de banco). Altere para `Ignore` ainda no O11 e trate proteção ou limpeza de órfãos na lógica. | O11 -> ODC | [Unsupported delete rule to an entity from another app](https://success.outsystems.com/documentation/11/outsystems_11_to_odc_conversion/o11_to_odc_conversion_patterns/unsupported_delete_rule_to_an_entity_from_another_app/), [Relationships between entities (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/building_apps/data_management/data_modeling/relationships_between_entities/) |
| C7 | **Fronteiras no ODC (Apps, Libraries e Portfolios):** mapeie Apps a contextos delimitados (*bounded contexts*, um dono de negócio por App). Elementos compartilháveis de Apps (`Service Actions` e entidades) funcionam apenas entre Apps do **mesmo portfolio** (respeitando as regras de compartilhamento / *sharing rules*); entre portfolios diferentes, use `Libraries` para lógica compartilhada sem estado (sem entidades persistentes) e APIs REST para trocar dados. | ODC | [Best practices for asset portfolios in ODC](https://success.outsystems.com/documentation/outsystems_developer_cloud/managing_outsystems_platform_and_apps/asset_portfolios/best_practices_for_asset_portfolios_in_odc/), [Service Actions (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/app_architecture/service_actions/), [Building a well-architected app](https://success.outsystems.com/documentation/outsystems_developer_cloud/app_architecture/building_a_well_architected_app/) |
| C8 | **Integração orientada a eventos no ODC:** use eventos (*Events*: produtor publica, consumidores assinam) para integração assíncrona e desacoplada entre Apps no ODC. | ODC | [About event-driven architecture (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/building_apps/about_event_driven_architecture/) |
| C9 | **Classificação e validação de módulos (Discovery / Code Quality):** ao criar ou reorganizar um módulo no O11, classifique-o na camada certa no Discovery e confira os padrões de Arquitetura do Code Quality ([A1–A18](../../outsystems-developer/references/padroes-code-quality.md#arquitetura-18-padrões)). Indicadores de módulo monolítico, subcamadas e acoplamento entre times dependem da análise publicada do Code Quality (evidência externa). | O11 | [Code analysis patterns (O11)](https://success.outsystems.com/documentation/11/monitoring_and_troubleshooting_apps/manage_technical_debt/code_analysis_patterns/) |

### Resumo rápido: o que cada camada pode consumir no O11

| Camada | Responsabilidade | Pode consumir | Não deve ter / fazer |
| --- | --- | --- | --- |
| **Orchestration** *(quando adotada)* | Composição de jornadas entre vários apps `End User` | `End User`, `Core`, `Foundation` | Fornecer serviços reutilizáveis para camadas inferiores; lógica de negócio ou entidades próprias |
| **End User** | Jornadas, `Screens`, UI específica da aplicação | `Core`, `Foundation` | Referências laterais para outro módulo `End User`; fornecer serviços reutilizáveis para `Core`/`Foundation` |
| **Core** | Conceitos de negócio, entidades do domínio, regras e serviços reutilizáveis | Outros `Core` (sem ciclos; fraco entre domínios) e `Foundation` | Telas de usuário final; consumo de `End User`; entidades públicas sem `Expose Read-Only = Yes` |
| **Foundation** | Conectores externos, integrações técnicas, bibliotecas e serviços agnósticos de negócio | Outros `Foundation` (sem ciclos) | Consumo de `Core` ou `End User`; regras específicas de negócio; telas de usuário final |

Classifique sempre pelo **conteúdo e responsabilidade reais**, nunca apenas pelo
sufixo do nome do módulo.

## 2. O que no O11 vira bloqueio na migração para ODC

Ao desenhar ou revisar módulos O11 em organizações que planejam evoluir para o
ODC, verifique estes pontos antes de criar novas dependências:

| Tema | O que vira bloqueio ou retrabalho na migração | Como desenhar já pensando em ODC |
| --- | --- | --- |
| **Chamadas entre aplicações** (`C5`) | Consumir `Public Server Action` de outra aplicação O11 falha no ODC (Apps não consomem Server Actions de outros Apps). | Expor contratos entre aplicações via `Service Actions` (uma tarefa clara, usando `Structures` em vez de `Entities` nos parâmetros) ou extrair utilitários sem estado para `Library`. |
| **Transações distribuídas** (`C4`) | Trocar `Server Action` por `Service Action` quebra o rollback automático conjunto: cada `Service Action` roda em transação própria. | Manter gravações atômicas dentro do mesmo módulo/App; quando precisar chamar `Service Action` de escrita, planejar a ordem (gravar por último) e a compensação explícita no `Exception Handler`. |
| **Delete Rule entre aplicações** (`C6`) | `Delete Rule` igual a `Protect` ou `Delete` apontando para entidade de outra aplicação não é suportado no ODC. | Configurar `Delete Rule = Ignore` entre aplicações já no O11 e validar referências ou limpeza de órfãos na lógica. |
| **Escrita direta em entidades externas** | No ODC, entidades públicas de um App são sempre somente leitura para consumidores. | No O11, já marcar `Expose Read-Only = Yes` em entidades públicas e concentrar a escrita em actions do módulo dono. |
| **Isolamento de banco de dados** | No O11, JOINs entre entidades de módulos/aplicações diferentes funcionam no banco compartilhado; no ODC, cada App tem banco isolado. | Evitar consultas que cruzem fronteiras de domínio/App por JOIN direto; integrar via `Service Actions`, `Events` ou Data Fabric quando aplicável. |
| **Portfolios e comunicação assíncrona** (`C7`, `C8`) | `Service Actions` e entidades compartilháveis de Apps no ODC só podem ser consumidas dentro do mesmo portfolio (respeitando *sharing rules*). | Entre portfolios distintos, prever APIs REST (dados) ou `Libraries` (lógica sem estado); para fluxos assíncronos entre Apps, prever `Events`. |
| **Dados binários e textos grandes** | Manter binários ou textos longos na entidade principal degrada consultas e dificulta separação entre serviços. | Isolar binários e textos grandes em entidade dedicada (lidos só quando necessários). No ODC, usar tipo `File` para conteúdo grande ou trafegado entre actions, deixando `BinaryData` para dados pequenos/transitórios. |
| **Static Entities e Libraries** | IDs numéricos de `Static Entities` podem variar entre ambientes O11; `Static Entities` em Library O11 não entram em queries, dropdowns nem chaves estrangeiras. | Evitar comparações com ID numérico fixo (preferir código textual estável) e não depender de `Static Entity` dentro de Library para filtros ou FKs. |
| **Configurações** | `Site Properties` alteradas em tempo de execução quebram cache e não combinam com `Settings` do ODC. | Tratar `Site Property` (O11) / `Setting` (ODC) como configuração estática por ambiente/stage; guardar estado mutável em entidade. |
| **Timers, UI e código customizado** | Traditional Web não existe no ODC; Extensions C# viram External Logic; no ODC, Timers são agendados em **UTC** (intervalos a partir de 5 min, na aba Events / ODC Portal). | Para novas jornadas, preferir Reactive Web; desenhar timers longos com timeout lógico, checkpoint com commit parcial e `Wake` (não depender de execução única sem retomada). |

## 3. Como estruturar o desenho (recomendação prática)

Quando a tarefa incluir criação de módulos, reorganização entre aplicações ou
avaliação de prontidão para ODC, inclua dois blocos curtos na entrega:

1. **Tabela de alocação** antes de criar novos elementos:

   | Elemento proposto | Módulo / App | Camada | Motivo |
   | --- | --- | --- | --- |
   | `Order_Create` (Service Action) | `Orders_CS` | Core | Centraliza criação e invariantes do pedido sem expor escrita direta na entidade |

2. **Independência e prontidão para ODC:**
   - **Já desacoplado:** o que já se comporta como futuro App, `Service Action`
     ou `Library` independente no ODC (por exemplo, serviço técnico agnóstico de
     negócio com contrato por `Service Actions` e dados próprios).
   - **Ainda acopla:** pontos que exigiriam ajuste numa migração futura (como
     `Public Server Action` consumida por outra app, `Delete Rule` diferente de
     `Ignore` entre apps, entidade pública sem `Expose Read-Only`, JOIN entre
     domínios ou tela Traditional Web).

## Fontes oficiais

- [Validating your application architecture (O11)](https://success.outsystems.com/documentation/11/app_architecture/designing_the_architecture_of_your_outsystems_applications/validating_your_application_architecture/)
- [Applying the Architecture Canvas to applications (O11)](https://success.outsystems.com/Support/Enterprise_Customers/Maintenance_and_Operations/Designing_the_Architecture_of_Your_OutSystems_Applications/Application_composition/Applying_the_Architecture_Canvas_to_applications)
- [Domain Driven Design with OutSystems (O11)](https://success.outsystems.com/documentation/11/app_architecture/outsystems_domain_driven_architecture/domain_driven_design_with_outsystems/)
- [Understand strong and weak dependencies (O11)](https://success.outsystems.com/documentation/11/building_apps/reusing_and_refactoring/understand_strong_and_weak_dependencies/)
- [Service Action (O11)](https://success.outsystems.com/documentation/11/reference/outsystems_language/logic/implementing_logic/logic_elements/service_action/)
- [OutSystems 11 to ODC conversion patterns](https://success.outsystems.com/documentation/11/outsystems_11_to_odc_conversion/o11_to_odc_conversion_patterns/)
- [Conversion: Asset consuming an ODC application Server Action](https://success.outsystems.com/documentation/11/outsystems_11_to_odc_conversion/o11_to_odc_conversion_patterns/asset_consuming_an_odc_application_server_action/)
- [Conversion: Unsupported delete rule to an entity from another app](https://success.outsystems.com/documentation/11/outsystems_11_to_odc_conversion/o11_to_odc_conversion_patterns/unsupported_delete_rule_to_an_entity_from_another_app/)
- [ODC for O11 developers](https://success.outsystems.com/documentation/outsystems_developer_cloud/odc_for_o11_developers/)
- [Best practices for asset portfolios in ODC](https://success.outsystems.com/documentation/outsystems_developer_cloud/managing_outsystems_platform_and_apps/asset_portfolios/best_practices_for_asset_portfolios_in_odc/)
- [Building a well-architected app (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/app_architecture/building_a_well_architected_app/)
- [Service Actions (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/app_architecture/service_actions/)
- [Relationships between entities (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/building_apps/data_management/data_modeling/relationships_between_entities/)
- [Best practices for data management (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/building_apps/data_management/best_practices_for_data_management/)
- [About event-driven architecture (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/building_apps/about_event_driven_architecture/)
- [Configuration management (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/managing_outsystems_platform_and_apps/configuration_management/)
- [Best practices for consuming O11 entities in ODC apps](https://success.outsystems.com/documentation/outsystems_developer_cloud/extending_o11_with_odc/data_interoperability/best_practices_for_consuming_o11_entities_in_odc_apps/)
- [Libraries (O11)](https://success.outsystems.com/documentation/11/building_apps/reusing_and_refactoring/libraries/)
- [Code analysis patterns (O11)](https://success.outsystems.com/documentation/11/monitoring_and_troubleshooting_apps/manage_technical_debt/code_analysis_patterns/)
