# Fontes e manutenção

Data de revisão da documentação: **17 de dezembro de 2026**. Estes links apoiam
conceitos da plataforma e locais de configuração. Eles não implicam endosso dos
fornecedores nem execução de todos os exemplos.

## OutSystems

- [Architecture Canvas — OutSystems 11](https://success.outsystems.com/documentation/11/app_architecture/designing_the_architecture_of_your_outsystems_applications/the_architecture_canvas/): referência para Foundation, Core e End User.
- [Code analysis patterns — OutSystems 11](https://success.outsystems.com/documentation/11/monitoring_and_troubleshooting_apps/manage_technical_debt/code_analysis_patterns/): catálogo oficial dos 68 padrões do Code Quality (antigo AI Mentor Studio) que apoia o inventário em [padroes-code-quality.md](../../skills/outsystems-developer/references/padroes-code-quality.md) (conferido em 10/12/2026; página atualizada em 25/08/2026).
- [Documentação oficial](https://success.outsystems.com/documentation/): confirme as capacidades da plataforma e da versão aplicáveis.
- [Get started with OutSystems MCP (O11)](https://success.outsystems.com/documentation/11/outsystems_mcp/get_started_with_outsystems_mcp/): pré-requisitos, servidor local, configuração do agente e verificação.
- [Repositório oficial OutSystems O11 MCP](https://github.com/OutSystems/outsystems11-mcp): guias de configuração por host e a skill oficial `servicestudio-mcp-oml`, instalada junto com as skills deste repositório como referência das ferramentas MCP e da Model API. As partes que chamam o servidor por shell ou `curl` não devem ser seguidas pelo agente.
- Guias oficiais por agente, no repositório O11 MCP (`setup-docs/`):
  [Copilot no VS Code](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/copilot-vscode.md),
  [Copilot CLI](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/copilot-cli.md),
  [Antigravity](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/antigravity.md),
  [Cursor](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/cursor.md),
  [Kiro](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/kiro.md) e
  [Codex](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/codex.md).
  Pastas das skills, arquivo lido em toda conversa e configuração MCP de cada um.
  Os arquivos de configuração deste repositório (`.mcp.json`, `.vscode/mcp.json`,
  `.cursor/mcp.json`, `.kiro/settings/mcp.json` e `mcp/`) são cópias dos oficiais,
  conferidas no commit [`599c9cb`](https://github.com/OutSystems/outsystems11-mcp/tree/599c9cb)
  em 17 de dezembro de 2026. Ao atualizar, copie de novo e rode os testes.
- [Contratos MCP do Service Studio](https://github.com/OutSystems/outsystems11-mcp/blob/main/servicestudio-mcp-oml/reference/contracts.md):
  ferramentas de cada versão a partir da 11.55.91.
- [OutSystems UI (repositório oficial)](https://github.com/OutSystems/outsystems-ui), licença BSD-3:
  o [guia de migração de CSS para o novo tema](https://github.com/OutSystems/outsystems-ui/blob/dev/THEME-MIGRATION-GUIDE.md)
  e o [catálogo para IA](https://github.com/OutSystems/outsystems-ui/tree/dev/docs-ai) apoiam a skill
  `outsystems-frontend` (tema Classic ou novo, variáveis, classes utilitárias e acessibilidade).
  Conferidos no commit `f05281b` em 17/12/2026. A skill `frontend-design` desse repositório
  é uma cópia da skill genérica da Anthropic e não foi usada: as orientações dela (fontes e
  layouts fora do padrão) conflitam com o tema da OutSystems UI.
- Referências de UI da skill oficial O11 MCP (licença MIT, commit `599c9cb`):
  [osui-verified-blocks.md](https://github.com/OutSystems/outsystems11-mcp/blob/main/servicestudio-mcp-oml/reference/osui-verified-blocks.md)
  e [styleguide-ui-patterns.md](https://github.com/OutSystems/outsystems11-mcp/blob/main/servicestudio-mcp-oml/reference/styleguide-ui-patterns.md),
  além das regras de edição do Style Sheet do tema no `SKILL.md` oficial.
- [Design-to-app (outsystems-mcp)](https://github.com/OutSystems/outsystems-mcp/tree/main/design-to-app), licença MIT,
  commit `03e8984`: só para ODC e Mentor, por isso não é instalado; os guias de colisões de tema e
  de estilos padrão serviram de base para a skill `outsystems-frontend`.
- [Anúncio da OutSystems UI 3.0](https://www.outsystems.com/forums/discussion/107205/announcing-outsystems-ui-3-0/)
  no fórum oficial: tema novo para O11 e ODC, tema Classic mantido para apps existentes.
- [ODC: Use MCP servers](https://success.outsystems.com/documentation/outsystems_developer_cloud/building_apps/build_ai_powered_apps/agentic_apps_in_odc/tools_and_connectors/use_mcp_servers/): consumo de ferramentas MCP externas por apps agênticos do ODC; não é um guia para um agente de código editar aplicações ODC ou O11.
- Regras de camada (A1–A9) e prontidão O11 -> ODC em [camadas-e-odc.md](../../skills/outsystems-architecture/references/camadas-e-odc.md) (conferidas em 03/12/2026; páginas ODC de timers e portfolios reconfirmadas em 16/12/2026):
  [Validating your application architecture (O11)](https://success.outsystems.com/documentation/11/app_architecture/designing_the_architecture_of_your_outsystems_applications/validating_your_application_architecture/),
  [Applying the Architecture Canvas to applications (O11)](https://success.outsystems.com/Support/Enterprise_Customers/Maintenance_and_Operations/Designing_the_Architecture_of_Your_OutSystems_Applications/Application_composition/Applying_the_Architecture_Canvas_to_applications),
  [Domain Driven Design with OutSystems (O11)](https://success.outsystems.com/documentation/11/app_architecture/outsystems_domain_driven_architecture/domain_driven_design_with_outsystems/),
  [Understand strong and weak dependencies (O11)](https://success.outsystems.com/documentation/11/building_apps/reusing_and_refactoring/understand_strong_and_weak_dependencies/),
  [OutSystems 11 to ODC conversion patterns](https://success.outsystems.com/documentation/11/outsystems_11_to_odc_conversion/o11_to_odc_conversion_patterns/)
  ([Server Action entre apps](https://success.outsystems.com/documentation/11/outsystems_11_to_odc_conversion/o11_to_odc_conversion_patterns/asset_consuming_an_odc_application_server_action/) e
  [Delete Rule entre apps](https://success.outsystems.com/documentation/11/outsystems_11_to_odc_conversion/o11_to_odc_conversion_patterns/unsupported_delete_rule_to_an_entity_from_another_app/)),
  [ODC for O11 developers](https://success.outsystems.com/documentation/outsystems_developer_cloud/odc_for_o11_developers/),
  [Best practices for asset portfolios in ODC](https://success.outsystems.com/documentation/outsystems_developer_cloud/managing_outsystems_platform_and_apps/asset_portfolios/best_practices_for_asset_portfolios_in_odc/),
  [Building a well-architected app (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/app_architecture/building_a_well_architected_app/),
  [About event-driven architecture (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/building_apps/about_event_driven_architecture/),
  [Relationships between entities (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/building_apps/data_management/data_modeling/relationships_between_entities/) e
  [Best practices for data management (ODC)](https://success.outsystems.com/documentation/outsystems_developer_cloud/building_apps/data_management/best_practices_for_data_management/).

A referência do Architecture Canvas é do O11. Esta biblioteca não presume a
mesma organização nem os mesmos mecanismos no ODC. Cite a documentação do ODC
correspondente ao fazer recomendações específicas da plataforma.

## Agentes

- [Codex: Build skills](https://learn.chatgpt.com/docs/build-skills): estrutura, descoberta e pastas.
- [GitHub Copilot: Add agent skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills): pastas de skills do projeto e descoberta.
- [Claude Code: Extend Claude with skills](https://code.claude.com/docs/en/skills): pastas do projeto e invocação.
- [Claude: Custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills): upload e uso na interface.
- [Gemini CLI: Agent Skills](https://geminicli.com/docs/cli/skills/): descoberta, ativação e comandos.
- [Kimi Code: Agent Skills](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills.html): locais e invocação.
- [DeepSeek: Chat Completions API](https://api-docs.deepseek.com/api/create-chat-completion/): referência de mensagens para quem usa a API, não uma especificação de instalação de skills.

## Manutenção

Confira a fonte oficial e registre a data ao mudar instruções de configuração.
Se uma interface não foi verificada, ofereça o método manual e explique o
limite. Revisar documentação não é teste de execução.

## Registro da auditoria anterior

A comparação com o MCP O11 na auditoria de 6/11/2026 usou o repositório oficial
no commit [`8f36d5a`](https://github.com/OutSystems/outsystems11-mcp/tree/8f36d5ad38bb57e34e3078f882f0909ee5650cda).
O fluxo de merge e publicação, a verificação posterior e os limites de
identificação de módulos daquela skill inspiraram as orientações daqui. Desde
24/11/2026, a skill oficial é instalada junto, como referência, e a regra de não
usar terminal prevalece sobre ela; a versão conferida foi o commit `91c9e09`.
Em 25/11/2026, as skills foram revisadas para o contrato MCP 2 com o commit
[`5ded562`](https://github.com/OutSystems/outsystems11-mcp/tree/5ded562) (módulos abertos e fechados pelo MCP,
sessão de edição, leituras uma por vez fora da sessão e aviso de aprovação), e o
`.mcp.json` da raiz deste repositório passou a ser cópia do arquivo oficial. Em 3/12/2026, com o commit
[`1aafdcb`](https://github.com/OutSystems/outsystems11-mcp/tree/1aafdcb), as skills passaram a
orientar `getReferrers`, `getDataExposure` e `getObjectByCompoundKey` (leitura do módulo
aberto, builds mínimos e limites de cada uma). Em 6/12/2026, com o commit
[`7b4936f`](https://github.com/OutSystems/outsystems11-mcp/tree/7b4936f), as skills passaram a
cobrir o contrato MCP 3 (propriedades de site secretas) e a leitura de quem alterou um elemento
pelo `runQuery`. Em 16/12/2026, com o commit
[`bb222f8`](https://github.com/OutSystems/outsystems11-mcp/tree/bb222f8), as skills passaram a
descrever o auto arrange que roda antes de salvar e o limite de 300 s do Claude Code durante
uma revisão no Compare-and-Merge. Em 17/12/2026, com o commit
[`599c9cb`](https://github.com/OutSystems/outsystems11-mcp/tree/599c9cb), as skills passaram a
orientar o subconjunto de C# aceito pelo `applyModelApiCode` no contrato MCP 6. Veja as auditorias de
[6/11](audits/2026-11-06.md) e [24/11](audits/2026-11-24.md).
