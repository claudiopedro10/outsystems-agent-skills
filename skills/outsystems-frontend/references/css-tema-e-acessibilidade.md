# CSS, tema e acessibilidade

Regras para escrever e revisar CSS em módulos Reactive Web com a OutSystems UI.
Antes de usar qualquer variável, confira o tema (Classic ou novo) em
[tema Classic ou novo](tema-classic-e-novo.md).

## Onde fica cada CSS

O CSS de um app OutSystems pode estar em vários lugares:

- **Tema** → Style Sheet: regras da aplicação inteira e as variáveis no
  `:root`. É o lugar padrão para CSS novo.
- **Screen** → Style Sheet: regras de uma tela.
- **Block** → Style Sheet: regras de um bloco.
- CSS dentro de expressões ou de elementos HTML.
- Style Sheets de módulos de UI que o app consome (bibliotecas, temas
  compartilhados).

Ao investigar um estilo que não aparece, procure em todos esses lugares, não
só no tema. Para descobrir de que módulo vem um bloco na tela, o
desenvolvedor pode ver no navegador o atributo `data-block` de um elemento
acima dele.

Mantenha o CSS no tema, organizado por seções, e evite CSS em Screens e Blocks:
fica espalhado, é difícil de reaproveitar e, pelo MCP, a publicação de Style
Sheets de Screen ou Block que já têm conteúdo não é confiável (veja o
`SKILL.md`).

## Acrescentar CSS ao tema

Regras confirmadas pela skill oficial `servicestudio-mcp-oml`:

1. **O bloco do Theme Editor perde caracteres logo depois dele.** O Style Sheet
   do tema começa com o bloco gerado pelo Theme Editor, que termina com um
   `:root { … }`. O que for acrescentado logo depois desse bloco perde os dois
   primeiros caracteres. Um `/*` perdido deixa um `*/` solto, que derruba a
   regra seguinte. Comece a sua seção com uma regra descartável, como
   `.app-tema-inicio { }`, e não use banners como `/* =====`, que o Theme
   Editor usa como marcadores.
2. **O tema carrega em todas as Screens**, inclusive Login e outras com layout
   em branco. Uma regra que antes estava numa Screen ou num bloco de layout
   passa a valer em todo o app. Dê escopo às regras de uma tela só (por
   exemplo, `.pedidos-tela .card`, ou `body:has(.login-screen) …`) e peça para
   conferir as telas de layout em branco depois. O layout em branco da
   OutSystems UI usa as classes `.layout.blank`, não `.layout-blank`.
3. **Não mexa na Icon Library do tema.** Editar o Style Sheet pode fazer o
   validador da sessão de edição reportar `InvalidIconLibrary`; a skill
   oficial explica quando esse erro pode ser ignorado. Definir a Icon Library
   para "resolver" o erro pode fazer o merge ser rejeitado em versões antigas
   do Service Studio.

## Seletores e nomes de classes

- Não use seletores por ID: os IDs do OutSystems são gerados e mudam.
- Use classes com prefixo do app ou da Screen (`pedidos-card-destaque`), em
  minúsculas com hífen.
- **Nomes reservados.** Não crie classes chamadas `main-content`, `sidebar`,
  `header`, `content`, `footer`, `main` ou `layout`: a OutSystems UI já tem
  regras de layout para elas, e as duas regras passam a valer ao mesmo tempo
  (deslocamento dobrado, barra lateral presa do lado errado). Use o prefixo
  (`pedidos-sidebar`).
- Não monte barra lateral ou cabeçalho com containers próprios: use os
  placeholders do layout (`LayoutSideMenu` com o bloco `Menu` na navegação;
  conteúdo de topo no Header). O bloco `Sidebar` é um painel deslizante, não a
  navegação.
- Links: a OutSystems UI define a cor de `a` com `!important`, então uma cor
  de link sem `!important` não tem efeito. É um dos poucos casos em que
  `!important` se justifica. Fora isso, evite `!important`; no tema novo, use a
  variável `--osui-*` do componente.
- Seletores curtos e sem encadear muitos níveis. Não use prefixos de
  navegador desnecessários.
- Para mudar uma cor da marca, mude a variável no `:root` do tema (por
  exemplo, `--color-primary` com `--color-primary-hover`), não cada
  componente.

## Responsividade

- Use os blocos Columns, com os inputs `PhoneBehavior` e `TabletBehavior`
  (`Entities.BreakColumns.All` ou `.Middle`), para a grade. Não use CSS
  próprio para quebrar colunas.
- Use `DisplayOnDevice` para mostrar conteúdo diferente por dispositivo.
- A OutSystems UI coloca as classes `phone`, `tablet` e `desktop` no `body`.
  Para uma regra de um dispositivo, escreva `.phone .pedidos-card { … }` em vez
  de criar media queries próprias.
- Alvos de toque com pelo menos 44 × 44 px no celular, com pelo menos 8 px
  entre eles.
- Confira as três larguras (desktop, tablet, phone) antes de considerar a
  tarefa pronta.

## Acessibilidade visual

- O bloco de layout da OutSystems UI tem o input `EnableAccessibilityFeatures`,
  que liga estados de foco, o link de pular para o conteúdo e contraste
  reforçado. Ele afeta todas as Screens que usam o layout: proponha, mas só
  ligue se a tarefa pedir.
- Contraste mínimo (WCAG AA): 4,5:1 para texto comum e 3:1 para texto grande e
  componentes de interface.
- Nunca use só a cor para indicar status ou erro: junte um ícone ou um texto.
- Todo campo tem um `Label` ligado a ele; toda imagem tem texto alternativo
  (vazio se for decorativa); toda tela tem título; os títulos seguem a ordem
  h1, h2, h3.
- Não remova o contorno de foco (`outline: none`) sem colocar outro indicador
  visível no lugar.
- Para conteúdo que muda sem recarregar, a OutSystems UI tem client actions
  de acessibilidade, como `SetAccessibilityRole`, `SetAriaHidden` e
  `SetFocus`.
- Não afirme que a tela está em conformidade com a WCAG sem uma avaliação.
  Diga o que foi verificado no modelo e o que precisa ser conferido no
  navegador ou com leitor de tela.

## Cores e textos quando o design não define

- Cores semânticas para estados: sucesso, alerta, erro e informação. Elas
  indicam status, não a marca.
- Hierarquia de texto padrão: títulos em `text-neutral-9` ou `text-neutral-10`,
  corpo em `text-neutral-8`, texto secundário em `text-neutral-7` e
  desabilitado em `text-neutral-5`. No tema novo, confira o contraste: a
  escala de neutros mudou.

Fontes: [skill oficial servicestudio-mcp-oml](https://github.com/OutSystems/outsystems11-mcp/blob/main/servicestudio-mcp-oml/SKILL.md)
(licença MIT, commit `7b4936f`), guias do
[design-to-app](https://github.com/OutSystems/outsystems-mcp/tree/main/design-to-app/skills/outsystems-design-to-app/references)
(colisões de tema e estilos padrão; licença MIT), o
[catálogo da OutSystems UI para IA](https://github.com/OutSystems/outsystems-ui/tree/dev/docs-ai)
e o [guia de migração de CSS](https://github.com/OutSystems/outsystems-ui/blob/dev/THEME-MIGRATION-GUIDE.md)
(licença BSD-3), conferidos em 10/12/2026.
