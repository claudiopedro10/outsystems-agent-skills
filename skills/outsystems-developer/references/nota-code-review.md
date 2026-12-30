# Nota de code review do ticket

Use quando o desenvolvedor pedir a nota de code review de um ticket: um HTML que
ele abre no navegador e de onde copia o texto para colar no ticket. É um resumo
para quem vai revisar e testar. Ela não substitui a
[revisão antes do merge](mcp-edicao.md#porte-da-mudança-e-revisão).

## Como gerar

1. Copie o [modelo](modelo-code-review.html) para `code-review-<TICKET>.html`,
   na pasta de entrega que o desenvolvedor usa.
2. Troque só os dados: o título da página, a linha do ticket (todos os tickets
   relacionados, separados por vírgula) e as listas das duas `section`. Não mexa
   no estilo nem no script.
3. O modelo está em inglês. Se o time escreve o ticket em outro idioma, traduza
   também os títulos (inclusive o `data-title`), os botões e os textos de retorno
   deles (`data-done` e `data-fail`).

## O que a nota traz

A primeira seção lista o que mudou, nesta ordem: módulo, tipo de elemento
(Screen, Web Block, Server Action, Service Action, Structure, Entity, registro
de Static Entity, `Advanced SQL`, `Site Property`, `Timer`...), nome, `new` ou
`changed` e uma descrição curta de negócio.

- Uma linha por elemento. Subitem só para uma regra relevante, como uma consulta
  única ou um exception handler.
- A descrição diz o porquê para o negócio, não repete a sintaxe.
- Liste só o que foi confirmado no módulo ou informado pelo desenvolvedor.

A segunda seção, `How to validate`, traz passos numerados na linguagem de quem
usa o sistema: menu ou tela, operação e resultado esperado. O bloco
`Site Properties / Timers` entra só quando for preciso mudar um valor, rodar ou
ligar algo para o teste; sem isso, apague a lista inteira. Não ponha o valor de
uma `Site Property` secreta: diga só quem precisa preenchê-la.

## O que fica de fora

Nomes de agentes ou de ferramentas de IA, veredito de revisão, hash de commit,
data da revisão, dados pessoais ou reais de produção, links externos e imagens.

## Botões de copiar

`Copy all` copia a linha do ticket e as duas seções; `Copy` copia uma seção. Vai
texto com marcadores (`•`, `○`, `§`, `□` e passos numerados) e também a lista
formatada, para editores que aceitam texto rico. O botão só mostra `Copied`
quando a cópia deu certo; se falhar, pede para selecionar o texto e usar
`Ctrl+C`. Antes de entregar, peça ao
desenvolvedor para abrir o arquivo e colar uma vez no ticket, se você não puder
testar no navegador.
