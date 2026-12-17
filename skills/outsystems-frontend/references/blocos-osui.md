# Blocos da OutSystems UI (Reactive Web)

Use um bloco da OutSystems UI **na primeira versão** da tela, não como
acabamento depois. Containers com CSS próprio são o último recurso, para quando
nenhum bloco serve. Uma tela que mostra indicadores como divs estilizadas,
status como texto colorido, lista vazia como tabela vazia ou itens de catálogo
como linhas de tabela está incompleta.

Para o código da Model API (achar o bloco na referência, instanciar, definir
inputs, preencher placeholders), siga a skill oficial `servicestudio-mcp-oml`,
em `reference/osui-verified-blocks.md` e `reference/reactive-widget-api.md`.
Este arquivo diz **qual** bloco usar.

## Necessidade → bloco

| Necessidade | Bloco |
| --- | --- |
| Indicador (KPI) | `Counter` |
| Status ou categoria | `Tag`, com a cor pelo input `Color` |
| Lista ou tabela sem dados | `BlankSlate` |
| Card de registro ou item de catálogo | `CardSectioned` ou `Card` |
| Gráfico de proporção ou série | Blocos da OutSystemsCharts (rosca, colunas, pizza, linha), dentro de um card. O nome exato varia por versão (por exemplo, `DonutChart` ou `DonutChart_v1`): confira na referência do módulo |
| Grade de cards responsiva | `Gallery` com uma `List` dentro |
| Lista com detalhe ao lado | `MasterDetail` |
| Seções que abrem e fecham | `Accordion` com `AccordionItem` |
| Abas | `Tabs` com `TabsHeaderItem` e `TabsContentItem` |
| Colunas | `Columns2` a `Columns6`; com pesos: `ColumnsSmallLeft`, `ColumnsSmallRight`, `ColumnsMediumLeft`, `ColumnsMediumRight` |
| Mostrar ou esconder por dispositivo | `DisplayOnDevice` (`OnPhone`, `OnTablet`, `OnDesktop`) |
| Campo com ícone, busca, data | `InputWithIcon`, `Search`, `DatePicker` |
| Botão com loading | `ButtonLoading` |
| Paginação | `Pagination` |

O layout padrão das Screens é o `LayoutTopMenu`, com os placeholders Header,
Breadcrumbs, Title, Actions, MainContent e Footer. O título da página vai em
Title, e os botões de ação da tela vão em Actions, não dentro do Form.

Não use blocos marcados como `DEPRECATED_` na biblioteca, como
`DEPRECATED_Carousel` e `DEPRECATED_HorizontalScroll`.

## Inputs que mais aparecem

| Bloco | Placeholders | Inputs principais |
| --- | --- | --- |
| `Counter` | `Content` | `BackgroundColor`, `IsVertical`, `Height`, `ExtendedClass` |
| `Tag` | `Tag` | `Color`, `Size`, `Shape`, `IsLight`, `ExtendedClass` |
| `BlankSlate` | `Icon`, `Content`, `Actions` | `FullHeight`, `ExtendedClass` |
| `Card` | `Content` | inputs de espaçamento e estilo |
| `CardSectioned` | `Image`, `Title`, `Content`, `Footer` | `UsePadding`, `IsVertical`, `ImagePadding`, `ExtendedClass` |

`Color` do `Tag` e do `Counter` recebe um registro da entidade `Color` da
OutSystems UI, por exemplo `Entities.Color.Green`, `Entities.Color.Red`,
`Entities.Color.Orange` ou `Entities.Color.Blue`. `Success` e `Error` não são
registros dessa entidade. Para a cor por linha, passe um `If(...)` no input.

## Composições de referência

- **Painel (dashboard):** linha de indicadores com `Columns3` de `Counter`;
  gráficos em `Columns2` de `CardSectioned`, cada um com `If` entre o gráfico e
  um `BlankSlate`; tabela dentro de `CardSectioned` com estado de loading e de
  vazio.
- **Formulário:** botões no placeholder Actions; `Form` com colunas
  (`ColumnsMediumLeft` para imagem e campos); `Label` ligado a cada campo;
  `Popup` para confirmar exclusão.
- **Lista com detalhe:** `MasterDetail` com a `List` à esquerda e, à direita,
  `If` entre o detalhe e um `BlankSlate` quando nada está selecionado.
- **Catálogo com filtros:** `ColumnsSmallRight` com a `Gallery` de
  `CardSectioned` e a `Pagination` numa coluna, e `Search` e filtros na outra.

## Lista do Dropdown atrás de um overlay

A lista aberta do `Dropdown` é renderizada no `body`, com `z-index` inline 251,
suficiente na escala de camadas do Classic. No tema novo os overlays ficam mais
alto e podiam cobrir a lista; a OutSystems UI corrigiu isso na branch `dev`
(16/12/2026), levando a lista à camada `--layer-global-instant-interaction`. Se o
app define `zIndex` por `SetProviderConfigs`, o componente põe a classe
`has--custom-z-index` e o valor do app é mantido. Ao investigar esse sintoma,
confira a versão da OutSystems UI do app e se existe um `zIndex` customizado
antes de escrever CSS.

## Estados na tela

- Carregando: `If not GetX.IsDataFetched`.
- Vazio: `If GetX.IsDataFetched and GetX.List.Empty`, com `BlankSlate` no ramo
  verdadeiro e a lista ou tabela no falso.
- Com dados: `If not GetX.List.Empty`.

O `BlankSlate` leva um ícone discreto, um título curto, uma ou duas frases
explicando por que está vazio e uma ação que resolve ("Limpar filtros",
"Cadastrar o primeiro item"). Quem decide as transições e o dono de cada estado
é a `outsystems-enduser`; esta skill cuida de como cada estado aparece.

## Versões

Os nomes, inputs e placeholders acima foram conferidos pela OutSystems na
OutSystems UI 2.27. A versão 3.0 mudou só estilos e manteve parâmetros e
classes. Se um input ou placeholder não existir no módulo, leia o bloco pelo
MCP e siga o que ele declara; não invente.

Fontes: [osui-verified-blocks.md](https://github.com/OutSystems/outsystems11-mcp/blob/main/servicestudio-mcp-oml/reference/osui-verified-blocks.md)
e [styleguide-ui-patterns.md](https://github.com/OutSystems/outsystems11-mcp/blob/main/servicestudio-mcp-oml/reference/styleguide-ui-patterns.md)
(repositório oficial outsystems11-mcp, licença MIT, commit `7b4936f`), e o
[catálogo da OutSystems UI para IA](https://github.com/OutSystems/outsystems-ui/tree/dev/docs-ai)
(licença BSD-3, commit `f05281b`), conferidos em 17/12/2026.
