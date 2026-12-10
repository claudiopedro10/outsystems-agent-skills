# Tema Classic ou novo tema (OutSystems UI 3.0)

A OutSystems UI 3.0 (novembro de 2026, para O11 e ODC) trouxe um tema novo,
baseado nos OutSystems Design Tokens. A versão mudou só estilos: os padrões
mantêm o mesmo HTML, as mesmas classes, os mesmos parâmetros e as mesmas APIs
JavaScript. Os apps que já existiam continuam no tema anterior, agora chamado
**Classic**, até o time decidir migrar. Apps novos começam no tema novo e podem
voltar para o Classic.

O que muda entre os dois é o vocabulário de variáveis CSS. Uma variável que
não existe mais no tema do módulo faz o navegador descartar a declaração
inteira, sem erro visível. Por isso, descubra o tema antes de escrever CSS.

## Como descobrir

1. **Pelo MCP.** Leia o tema do módulo (`getThemeNames` e `getTheme`) e o
   Style Sheet dele.
   - Se alguma leitura mostrar a versão da referência OutSystemsUI do módulo,
     uma versão anterior à 3.0 é Classic (VERIFICADO). Não invente uma
     ferramenta ou consulta para obter a versão.
   - CSS do tema que já usa `--token-*` ou `--osui-*` sugere o tema novo
     (INFERIDO). CSS que usa `--shadow-*`, `--font-size-*` ou
     `--border-size-*` sem problema relatado sugere o Classic (INFERIDO).
2. **Pergunte ao desenvolvedor**, na lista de perguntas do início, qual tema o
   app usa. Se ele não souber, ofereça este teste: no app rodando no navegador,
   abrir as ferramentas do desenvolvedor (F12), aba Console, e rodar:

   ```js
   getComputedStyle(document.documentElement).getPropertyValue('--shadow-m')
   ```

   Um valor de sombra indica o **Classic**: as variáveis `--shadow-*` existiam
   no pacote Classic e foram retiradas do novo. Um resultado vazio indica o
   **tema novo**. É o desenvolvedor quem roda o teste; o agente não usa
   terminal, navegador automatizado nem scripts para isso.
3. **Sem resposta:** o tema fica DESCONHECIDO. Use só o vocabulário comum
   abaixo e marque a pendência na entrega.

## Vocabulário que funciona nos dois temas

- Blocos e padrões da OutSystems UI, com os mesmos inputs e placeholders.
- Classes utilitárias: todas mantiveram o nome (`padding-m`, `margin-top-base`,
  `shadow-m`, `font-size-h1`, `text-neutral-8`, `background-primary` etc.).
- `--space-none`, `--space-xs`, `--space-s`, `--space-base`, `--space-m`,
  `--space-l`, `--space-xl` e `--space-xxl`, com os mesmos valores (0, 4, 8,
  16, 24, 32, 40 e 48 px).
- `--color-primary`, `--color-secondary`, `--color-error`, `--color-warning`,
  `--color-success` e `--color-info`. Existem nos dois, mas os valores padrão
  são diferentes.
- `--border-radius-soft` e `--border-radius-rounded`. O `soft` passou de 4px
  para 8px no tema novo.

Cuidados com o vocabulário comum:

- `--color-neutral-0` a `--color-neutral-10` existem nos dois, mas no tema novo
  a escala foi rebaseada e `--color-neutral-0` não é branco. Para texto branco
  sobre fundo colorido no tema novo, use `--color-text-light` em fundos que
  continuam escuros no modo escuro (primary, red, green, blue) e
  `--color-text-inverse` nos demais.
- Para mexer na cor do texto do corpo no tema novo, use `--color-text`: mudar
  `--color-neutral-9` não altera mais o texto.

## Só no Classic

Estas variáveis não existem no tema novo e, nele, a declaração é descartada:

- `--shadow-*`, `--font-size-*`, `--border-size-*` e os pesos de fonte
  (`--font-light`, `--font-regular`, `--font-semi-bold`, `--font-bold`);
- os tons da paleta estendida (`--color-red-dark`, `--color-indigo-light` e
  semelhantes);
- `--border-radius-circle`.

No Classic elas funcionam, mas quebram numa migração futura. Quando houver uma
classe utilitária equivalente (`shadow-m`, `font-size-h1`), prefira a classe,
que existe nos dois temas.

`--background-color-*`, `--text-color-*` e `--border-color-*` eram ganchos que
o Classic lia. O tema novo não lê essas variáveis: defini-las não tem efeito.

## Só no tema novo

- **Variáveis do componente (`--osui-{componente}-{propriedade}`).** Para mudar
  a aparência de um padrão, defina a variável dele em vez de sobrescrever
  propriedades da classe `.osui-*` ou usar `!important`. Exemplo:
  `.pedidos-tela .osui-sidebar { --osui-sidebar-background: var(--color-neutral-0); }`.
  A lista completa está na página CSS API Reference do Storybook oficial da
  OutSystems UI. Não invente o nome de uma variável que você não encontrou lá
  ou no CSS do módulo.
- **`--token-*` sempre com valor reserva.** Os tokens não ficam declarados no
  `:root` do tema claro, então `var(--token-scale-400)` sozinho não funciona.
  Escreva `var(--token-scale-400, 16px)`. Tokens de cor só são declarados no
  modo escuro: um token de cor sem reserva parece certo no escuro e não faz
  nada no claro. Prefira `--color-*` e `--border-radius-*`, que já existem no
  `:root`.
- **Propriedades lógicas.** O framework usa `padding-inline`, `padding-block`,
  `margin-inline-start` e `inset-inline-start`. Uma regra sua com
  `padding-left` no mesmo elemento não tem relação de especificidade com elas:
  vence a que vier depois. Escreva também com propriedades lógicas.
- **`font-size` com `line-height`.** Alguns padrões usam altura de linha fixa.
  Ao aumentar `font-size`, defina `line-height` junto (por exemplo, `1.5`).
  Depois, confira se a mesma regra tem `border-radius: 100%`: num elemento que
  deixou de ser quadrado, isso desenha uma elipse.
- **Modo escuro.** O tema novo tem modo escuro com a classe `os-dark-theme` no
  elemento `html`, ligado por uma client action da OutSystems UI. Confira o
  nome da action na versão instalada antes de citá-la. Se o app usa modo
  escuro, toda mudança de cor precisa ser conferida nos dois modos.

## Migrar do Classic para o tema novo

Migrar não faz parte de uma tarefa comum. Só faça quando o desenvolvedor
pedir. Nesse caso, siga o
[guia oficial de migração](https://github.com/OutSystems/outsystems-ui/blob/dev/THEME-MIGRATION-GUIDE.md):
reúna todo o CSS (tema, Screens, Blocks e CSS dentro de expressões) e
classifique cada diferença em três grupos:

- **Quebra**: o CSS deixou de funcionar. Corrija.
- **Colisão**: um padrão novo invalida uma regra que já existia. Corrija.
- **Preferência**: o componente só ficou diferente. Por padrão, mantenha o
  visual novo e informe como reverter, para o desenvolvedor decidir.

Fonte: [guia de migração de CSS da OutSystems UI](https://github.com/OutSystems/outsystems-ui/blob/dev/THEME-MIGRATION-GUIDE.md)
(repositório oficial, licença BSD-3), conferido em 10/12/2026.
