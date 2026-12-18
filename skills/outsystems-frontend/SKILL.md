---
name: outsystems-frontend
description: "Revisão e implementação especializada da camada visual de aplicações OutSystems Reactive Web: tema e Style Sheet, CSS, blocos e padrões da OutSystems UI, classes utilitárias, variáveis CSS e tokens, tema Classic ou novo tema da OutSystems UI 3.0, Style Guide do projeto, responsividade e acessibilidade visual. Use quando o pedido for sobre aparência, layout, espaçamento, cores, tipografia, tema, CSS ou consistência visual de Screens e Blocks. Mobile e Traditional Web ficam fora do escopo. Jornadas, estados de tela e o dono de cada estado ficam com outsystems-enduser. Para bugs, refatorações e funcionalidades do dia a dia, use outsystems-developer, que aciona esta skill quando precisa."
---

# Front-end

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

## Escopo desta skill

Esta skill cuida da camada visual de aplicações **Reactive Web**: tema, CSS,
blocos e padrões da OutSystems UI, classes utilitárias, variáveis CSS,
responsividade e acessibilidade visual.

- Confira o tipo do módulo no campo `moduleType` de `listOpenModules` (ou
  `listApps`) e `searchApps`. Só `Reactive` e `ReactiveLibrary` estão no
  escopo. Para `Mobile`, `Traditional`, as bibliotecas deles ou `Service`, diga
  em uma linha que esta skill não cobre esse tipo de módulo e siga só com a
  `outsystems-developer`, sem aplicar as regras abaixo.
- Trabalhe no mesmo fluxo da `outsystems-developer` (Investigar, Refatorar ou
  Implementar). Diga em uma linha qual fluxo está seguindo. Quando a
  `outsystems-developer` acionar esta skill, mantenha a mesma tarefa, as
  restrições e as evidências.
- Jornada do usuário, transições de estado e o dono de cada estado ficam com a
  `outsystems-enduser`. Esta skill cuida de como cada estado aparece.

## Antes de propor qualquer estilo

Faça estas três descobertas e diga o resultado em poucas linhas, com
VERIFICADO, INFERIDO ou DESCONHECIDO:

1. **Tipo do módulo**, como na seção anterior.
2. **Tema da OutSystems UI: Classic ou novo tema (3.0).** A OutSystems UI 3.0
   trouxe um tema novo, baseado em design tokens, e manteve o anterior como
   Classic. Os blocos, as classes e os parâmetros são os mesmos nos dois, mas
   várias variáveis CSS mudaram ou deixaram de existir. Descubra o tema pelo
   procedimento de [tema Classic ou novo](references/tema-classic-e-novo.md).
   Enquanto ele for DESCONHECIDO, use só o vocabulário que funciona nos dois
   temas, descrito no mesmo arquivo.
3. **Style Guide do projeto.** Leia o tema do módulo pelo MCP (`getThemeNames`
   e `getTheme`) para ver o tema base, as variáveis e as classes que ele já
   define. Depois pergunte ao desenvolvedor, junto com as outras perguntas do
   início, se o projeto segue um tema ou Style Guide próprio (por exemplo, um
   módulo de tema ou uma biblioteca de UI compartilhada) e qual é. Não presuma
   a resposta e não cite nomes de empresas, clientes ou marcas. Quando houver
   um Style Guide, ele vale mais que os padrões da OutSystems UI e que qualquer
   preferência sua: reaproveite as classes e as variáveis dele. Sem resposta,
   siga o tema atual do módulo sem mudar a identidade visual.

## Ordem de escolha da solução

Use a primeira opção que resolve e diga qual escolheu:

1. **Um bloco ou padrão da OutSystems UI** (Columns, Card, Tag, Counter,
   BlankSlate e outros). Veja [blocos da OutSystems UI](references/blocos-osui.md).
2. **Os inputs do bloco**, como `Color`, `Size`, `Shape`, `IsVertical` e
   `ExtendedClass`.
3. **Classes utilitárias** da OutSystems UI nas Style Classes do widget ou no
   `ExtendedClass` do bloco (por exemplo, `padding-m`, `margin-top-base`,
   `text-neutral-8`, `display-flex`).
4. **Variáveis do tema**, como `--color-primary` e `--space-m`. No novo tema,
   prefira também as variáveis do próprio componente (`--osui-*`).
5. **CSS próprio no Style Sheet do tema**, com uma classe prefixada pelo nome
   do app ou da Screen.

Não use estilo inline para cor, tipografia ou borda. `CustomStyle` serve só
para espaçamento de uma instância específica. Não escreva cor em hexadecimal
nem tamanho em px quando existir uma variável ou classe equivalente. Não
monte grade com `display: grid` ou larguras fixas quando os blocos Columns
resolvem.

## Onde o CSS fica

- **CSS novo vai no Style Sheet do tema do módulo.** É o lugar recomendado
  para CSS da aplicação, e é o único Style Sheet que a skill oficial
  `servicestudio-mcp-oml` confirmou publicar de forma confiável depois de
  edições pelo MCP.
- **Style Sheet de Screen ou Block com conteúdo:** a skill oficial registra que
  editar pelo MCP um Style Sheet de Screen ou Block que já tem conteúdo pode
  entrar no módulo e mesmo assim não ser publicado. Prefira mover a regra para
  o tema com o escopo certo. Se a regra precisar ficar ali, entregue o CSS
  pronto e peça para o desenvolvedor colar no editor do Service Studio.
- **Ao acrescentar CSS ao tema**, siga [CSS, tema e acessibilidade](references/css-tema-e-acessibilidade.md#acrescentar-css-ao-tema):
  o bloco do Theme Editor perde caracteres logo depois dele, e o tema carrega
  em todas as Screens, inclusive Login e outras com layout em branco.
- Não altere a Icon Library do tema. Siga a skill oficial sobre o erro
  `InvalidIconLibrary` quando a única mudança for o Style Sheet do tema.

As regras de seletores, nomes de classes, responsividade e acessibilidade
estão em [CSS, tema e acessibilidade](references/css-tema-e-acessibilidade.md).

## Direção visual de telas novas

- **Com design (print, Figma, HTML):** o design é o contrato para o que ele
  mostra. Mapeie cada elemento para um bloco real da OutSystems UI e use as
  regras padrão só para o que o design não define (um estado que ele não
  mostra, uma cor que ele não especifica).
- **Sem design:** antes de compor, diga em uma linha o propósito da tela, o
  público e a densidade de informação (por exemplo, consulta rápida ou
  operação com muitos dados). Monte com o layout padrão do módulo e os blocos
  da OutSystems UI, dentro do tema e do Style Guide.
- Não crie fontes, paletas, sombras ou efeitos fora do tema. Se o
  desenvolvedor pedir uma identidade visual nova, proponha as mudanças como
  variáveis no tema e peça aprovação antes de aplicar.

## Verificação

- Depois do merge, leia de novo os widgets e o tema alterados e confira a
  validação do Service Studio.
- O MCP lê o modelo, não a tela renderizada. Peça para o desenvolvedor
  conferir no navegador, no app publicado: desktop, tablet e phone; o tema
  escuro, se o app usa; e as Screens de layout em branco, como Login, quando
  o tema mudar. Marque essa conferência como pendente até ele responder.
- Não use terminal, `curl` nem scripts para baixar o CSS publicado ou testar a
  tela.

## Entrega

Informe:

- o tipo do módulo, o tema da OutSystems UI e o Style Guide considerado, cada
  um com a evidência;
- cada mudança por elemento (widget, bloco, classe, variável ou regra CSS),
  com o motivo e a opção da ordem de escolha usada;
- o que ficou preparado (staged), o que entrou no módulo (merge) e o que foi
  publicado;
- as conferências visuais pendentes.

Nunca invente classes, variáveis ou inputs de bloco.

Fontes: [OutSystems UI (repositório oficial)](https://github.com/OutSystems/outsystems-ui), [guia de migração de CSS para o novo tema](https://github.com/OutSystems/outsystems-ui/blob/dev/THEME-MIGRATION-GUIDE.md), [skill oficial servicestudio-mcp-oml](https://github.com/OutSystems/outsystems11-mcp/tree/main/servicestudio-mcp-oml).

## Exemplo de pedido

Numa tela fictícia de pedidos de um módulo Reactive Web, os cards da lista têm
espaçamentos diferentes entre si, o status aparece só como texto colorido e,
no celular, as colunas ficam espremidas. Revise a tela seguindo a OutSystems
UI e o tema do app, diga qual tema da OutSystems UI o módulo usa e proponha as
mudanças na ordem de escolha desta skill.
