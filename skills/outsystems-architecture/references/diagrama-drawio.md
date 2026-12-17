# Padrão de diagrama de arquitetura em draw.io (modelo XML)

Entregável opcional da skill `outsystems-architecture`. Produza um arquivo
`.drawio` **somente quando a pessoa pedir** um desenho de arquitetura; em uma
revisão comum, o inventário e o grafo em texto bastam.

Quando produzir, parta sempre do modelo XML pronto
[modelo-arquitetura.drawio](modelo-arquitetura.drawio), preservando o mesmo
layout, paleta de cores, tipografia e regras de escrita abaixo. Não depende de
script externo nem de linha de comando: o próprio arquivo `.drawio` é um XML
aberto diretamente no draw.io (desktop ou web).

## 1. Como usar o modelo XML

1. Copie [modelo-arquitetura.drawio](modelo-arquitetura.drawio) para o caminho
   combinado com a pessoa (por exemplo, `<tema>-arquitetura.drawio`) e adapte
   título, subtítulo, raias, cartões e setas ao sistema analisado.
2. Mantenha **exatamente** as dimensões da página, as cores, a fonte e os
   estilos das células (`style="..."`). Não invente paletas novas por diagrama.
3. Preserve o XML bem formado:
   - dentro de atributos `value="..."`, escape `<`, `>`, `&` e `"` como
     `&lt;`, `&gt;`, `&amp;` e `&quot;`;
   - mantenha IDs únicos (`id="..."`) para cada `<mxCell>` e referências válidas
     em `parent`, `source` e `target`;
   - para mais de uma visão, duplique o bloco `<diagram id="p2" name="...">`
     dentro de `<mxfile pages="2">` em vez de encolher a fonte.
4. Peça à pessoa para abrir o `.drawio` no draw.io para conferência visual (sem
   texto cortado ou vazando) e exportação em PNG ou SVG, se precisar.

## 2. Layout fixo e paleta

- **Página:** `1600 x 900`, fundo `#F8FAFC`, fonte `Segoe UI`, margem lateral
  `20 px` (largura útil `1560 px`).
- **Barra de título no topo (`#0F172A`, altura `70 px`, `y=16`):**
  - linha principal (`21px` negrito, `#FFFFFF`):
    `<SISTEMA>    /    <Visão> — <elemento principal>`;
  - subtítulo (`14px`, `#CBD5E1`): 2 a 4 fatos separados por `  •  ` e, após
    `     |     `, o gatilho/agendamento e o ambiente inspecionado (por exemplo,
    `Agendamento lido em DEV: seg–sex 00:30`).
- **Raias horizontais (`swimlane`, altura do cabeçalho `34 px`, espaço `14 px`
  entre raias):** uma raia por módulo (ou pequeno grupo unido com `+`),
  empilhadas de cima para baixo na ordem de chamada. Cabeçalho no formato
  `<NomeDoModulo>   —   <propósito em 2 a 4 palavras>`.
- **Cores por papel da raia:**

| Papel | Quando usar (O11 / adaptação ODC) | Cabeçalho (`fillColor`) | Borda (`strokeColor`) | Texto (`fontColor`) | Borda do cartão padrão | Texto do cartão padrão |
| --- | --- | --- | --- | --- | --- | --- |
| `orchestration` | Timers, BPT, módulos TM ou dono do fluxo (no ODC: App/Timer ou fluxo orquestrador) | `#EFF6FF` | `#93C5FD` | `#1E40AF` | `#93C5FD` | `#1E3A8A` |
| `logic` | Módulos BL / lógica Core (no ODC: regras de negócio do App) | `#F0FDF4` | `#6EE7B7` | `#065F46` | `#6EE7AB` | `#14532D` |
| `data` | Módulos CS / Entities e Static Entities (no ODC: entidades do App) | `#F5F3FF` | `#C4B5FD` | `#5B21B6` | `#B6A7E8` | `#373066` |
| `service` | Foundation, bibliotecas, integrações e e-mail (no ODC: Libraries, REST, Events) | `#F1F5F9` | `#94A3B8` | `#334155` | `#94A3B8` | `#1E293B` |

- **Cartões dentro de cada raia:** de **1 a 5 cartões** por raia, todos com a
  mesma largura, margem interna lateral `20 px` (`PAD`), espaço `32 px`
  (`CARD_GAP`) entre cartões e `1` a `4` itens (`• `) por cartão.
  - Em 4 raias (`height=184`, `y` em `100`, `298`, `496`, `694`), cada cartão
    fica em `y=50` com `height=118`.
  - Largura e posições horizontais (`x`) de referência para largura útil `1560`:
    - **1 cartão:** `width=1520` (`x=20`);
    - **2 cartões:** `width=744` (`x=20, 796`);
    - **3 cartões:** `width=485` (`x=20, 537, 1055`);
    - **4 cartões:** `width=356` (`x=20, 408, 796, 1184`);
    - **5 cartões:** `width=278` (`x=20, 330, 641, 951, 1262`).
- **Tipos de cartão (significado visual):**

| Tipo | Quando usar | Fundo (`fillColor`) | Borda (`strokeColor`) | Texto (`fontColor`) |
| --- | --- | --- | --- | --- |
| `step` (âmbar) | Passos numerados do fluxo principal | `#FEF3C7` | `#D97706` | `#78350F` |
| `success` (verde) | Commit final ou conclusão com sucesso | `#DCFCE7` | `#16A34A` | `#14532D` |
| `error` (vermelho) | Tratamento de erro, rollback ou compensação | `#FEE2E2` | `#DC2626` | `#7F1D1D` |
| Padrão da raia | Cartões de referência (lógica, entidades, serviços) | `#FFFFFF` | Cor da borda da raia | Cor do texto da raia |

- **Setas:** use setas **somente** entre cartões consecutivos da mesma raia que
  executam em sequência (`strokeColor=#475569`, largura `2`, ponta `block`
  preenchida). A seta que entra em um cartão `success` usa verde (`#16A34A`).
  **Não trace setas cruzando raias:** a ordem vertical das raias já comunica a
  ordem de chamada, e o mapa de módulos no guia `.md` mostra as dependências.
- **Numeração dos cartões:**
  - fluxo principal: `1.`, `2.`, `3.`...;
  - séries por raia de apoio: prefixo por letra (`B1.` lógica, `C1.` dados,
    `D1.` serviços/integrações);
  - erros e compensação: `E1.`, `E2.`;
  - timeouts ou retomada: `T1.`;
  - detalhamento de um passo `n` em outra página: `na.` (ex.: `2a.`).
- **Quando não couber em uma página:** divida em páginas por visão (por
  exemplo, `Fluxo de execução` e `Timers de apoio`), nunca reduza a fonte.

## 3. Regras de escrita (diagrama e guia `.md`)

- **Idioma:** siga o idioma do pedido (padrão: português do Brasil), mantendo os
  nomes técnicos do OutSystems em inglês (`Timer`, `Site Property`,
  `Static Entity`, `Service Action`, `Settings`, `Events`).
- **Estilo:** frases curtas na voz ativa, um fato por item (cerca de 6 a 10
  palavras), sem ponto final nos marcadores dos cartões.
- **Fidelidade ao modelo:** use nomes de módulos, actions, entidades e
  configurações exatamente como lidos pelo MCP (ou fornecidos no pedido). Nunca
  invente nomes; marque elementos novos com `(proposto)`.
- **Evidência vs. suposição:** o diagrama mostra apenas fatos **VERIFICADO** (e
  propostas marcadas explicitamente). Registre afirmações **INFERIDO** e
  **DESCONHECIDO** no guia escrito `.md`, nunca misturadas no desenho como fato
  confirmado.
- **Privacidade e limpeza:** não inclua dados pessoais, credenciais, nomes de
  agentes ou caminhos internos da máquina.

## 4. Guia escrito acompanhante (`.md`, recomendado junto ao `.drawio`)

Quando a pessoa pedir a documentação da arquitetura junto com o diagrama,
organize o arquivo `.md` nesta ordem (omita uma seção apenas se não se aplicar):

1. **Propósito:** 2 a 3 frases sobre o que roda, o que produz e como rastrear
   uma execução.
2. **Mapa de módulos:** diagrama Mermaid `flowchart TB` com subgrupos por camada
   (`Foundation` / `Core` / `End User` no O11; `Apps` / `Libraries` no ODC) e
   setas rotuladas.
3. **Fluxo ponta a ponta:** diagrama Mermaid `sequenceDiagram` com blocos `alt`
   para guardas/desvios e `Note` para fronteiras de transação.
4. **Componentes:** tabela `Elemento | Módulo | Tipo | Responsabilidade`.
5. **Controle e recuperação:** estado do lote, timeout/retomada, falha,
   reexecução e reset de teste.
6. **Configuração (`Site Properties` no O11 / `Settings` no ODC):** tabela
   `Módulo | Propriedade | O que conferir`.
7. **Por onde começar a depurar:** itens `**Sintoma** — primeiro ponto a
   conferir`.
8. **Linha final de escopo (em itálico):** qual ambiente/fonte foi inspecionada
   (ex.: leitura pelo MCP) e o que ainda depende de evidência em execução.

## 5. Checklist antes de entregar

- [ ] Todos os nomes conferidos na leitura do MCP ou nas evidências fornecidas
      (elementos novos marcados como `(proposto)`).
- [ ] XML bem formado (tags fechadas, IDs únicos, entidades XML escapadas) e
      mesma paleta/geometria do [modelo-arquitetura.drawio](modelo-arquitetura.drawio).
- [ ] Conferência visual no draw.io recomendada à pessoa (sem texto cortado,
      sem raia vazia, setas apenas entre passos sequenciais da mesma raia).
- [ ] Guia `.md` (quando produzido) coerente com o diagrama e com a
      classificação **VERIFICADO / INFERIDO / DESCONHECIDO**.
- [ ] Sem dados pessoais, credenciais, nomes de agentes ou valores fixos sem
      origem apresentados como decisão.
