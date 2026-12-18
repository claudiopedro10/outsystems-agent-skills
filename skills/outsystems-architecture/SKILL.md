---
name: outsystems-architecture
description: "Revisão especializada da arquitetura entre módulos OutSystems: responsabilidades, dependências, ciclos de referência e em qual camada ou módulo algo deve ficar (Architecture Canvas do O11: Foundation, Core, End User; adaptado explicitamente para ODC). Use quando o pedido for sobre a organização ou as dependências entre módulos. Para bugs, refatorações e funcionalidades do dia a dia, use outsystems-developer, que aciona esta skill quando precisa."
---

# Arquitetura

## Antes de começar

As regras comuns ficam na skill `outsystems-developer`, que é instalada junto.
Leia só o que a tarefa precisa:

| Quando | Leia |
| --- | --- |
| Sempre, antes de começar | [contexto, evidências e entrega](../outsystems-developer/references/contexto-e-entrega.md) |
| Antes da primeira chamada MCP | [MCP: conexão e leitura](../outsystems-developer/references/mcp-leitura.md) |
| Antes de alterar o módulo | [MCP: edição](../outsystems-developer/references/mcp-edicao.md) (layout, comentários e Code Quality) |

Se a tarefa virar correção de bug, refatoração ou funcionalidade fora desta
especialidade, passe para a `outsystems-developer` com o que já apurou.

## Procedimento

1. Levante os módulos/aplicações reais, responsabilidades, elementos públicos e dependências observadas.
2. No O11, aplique as regras de camada **C1–C9** de [regras de camada e prontidão para ODC](references/camadas-e-odc.md): use Foundation para capacidades técnicas agnósticas de negócio, Core para conceitos e serviços de negócio e End User para jornadas e interfaces (e Orchestration acima de End User quando o modelo usar 4 camadas). Classifique pelo conteúdo real, não por nomes ou sufixos.
3. Rastreie consumidores e provedores (entre módulos e entre aplicações). Procure ciclos, consumo de Core por Foundation, referências de camadas inferiores para End User, referências laterais entre módulos End User, telas em módulos Core/Foundation e entidades públicas sem `Expose Read-Only = Yes`. Avalie dependências laterais em Core/Foundation pela responsabilidade e pelo acoplamento.
4. Não imponha uma única cadeia de consumo para todo cenário. Entre domínios distintos, prefira acoplamento fraco (entidades públicas somente leitura e `Service Actions`, lembrando que `Service Action` executa em transação própria). Avalie o contrato e o contexto antes de chamar uma dependência de inadequada.
5. Proponha a menor mudança coerente e avalie consumidores, contratos e dados. Use migração incremental quando for preciso manter a compatibilidade.
   Antes de propor tirar um módulo de uma aplicação ou mover entidades, leia [mover módulo com dados](references/mover-modulo-com-dados.md). Mover módulo com entidades nunca é "código 0": use só o Move to do módulo inteiro, nunca copiar e colar, recortar e colar ou clonar, e conduza o dev no plano de dados.
6. Para ODC ou desenhos O11 com visão de migração para ODC, consulte [regras de camada e prontidão para ODC](references/camadas-e-odc.md): descreva a organização real de Apps/Libraries/Portfolios e sinalize bloqueios de conversão ainda no O11 (`Public Server Action` consumida por outra aplicação, `Delete Rule` diferente de `Ignore` entre aplicações, entidades públicas editáveis, JOIN entre domínios e limites de portfolio/transação).

## Entregável opcional: diagrama de arquitetura (draw.io)

Não é obrigatório. Produza um arquivo `.drawio` **somente quando a pessoa pedir**
um desenho de arquitetura.

Quando produzir, siga o [padrão de diagrama draw.io](references/diagrama-drawio.md)
e adapte diretamente o [modelo XML draw.io](references/modelo-arquitetura.drawio)
(sem script externo e sem alterar cores, fontes ou medidas por conta própria).
Coloque no diagrama apenas fatos **VERIFICADO** (marque elementos novos como
`(proposto)`), sem dados pessoais nem credenciais, e recomende a conferência
visual no draw.io antes de exportar PNG/SVG.

## Entrega

Inventário classificado, grafo de dependências em texto, achados com evidência, proposta incremental e verificações de compatibilidade. Quando a tarefa criar módulos, reorganizar camadas ou avaliar migração futura, inclua uma tabela de alocação (`elemento -> módulo/camada -> motivo`) e um bloco curto de **Independência e prontidão para ODC** separando o que já está desacoplado do que ainda gera acoplamento.

## Exemplo de pedido

> Analise o ciclo Orders_UI -> Orders_CS -> ERP_IS -> Orders_UI no O11. Explique como investigar e remover o ciclo.
