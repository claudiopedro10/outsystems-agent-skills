# MCP do Service Studio: edição (OutSystems 11)

Leia antes da primeira escrita no módulo, em qualquer skill `outsystems-*`. As
regras de conexão e leitura estão em [MCP: conexão e leitura](mcp-leitura.md).
Para preparar a edição, fazer o merge e validar, siga a skill oficial
`servicestudio-mcp-oml`; aqui ficam só as regras deste repositório.

## Antes de editar

- **Confirme o ambiente.** Antes da primeira escrita, diga em qual ambiente o
  módulo está (o `environment` do `searchApps`, ou "não confirmado pelo MCP" no
  perfil `listApps`) e peça para o desenvolvedor confirmar que é o ambiente
  certo. Sem a confirmação, não escreva. Veja
  [porta e ambiente](mcp-leitura.md#porta-e-ambiente).
- **Produção nunca.** Se o host do ambiente tiver `prd`, `prod`, `producao`,
  `produção` ou `production`, trate como produção: não escreva, mesmo que a
  pessoa confirme o ambiente, e peça para ela conectar o agente a um ambiente
  de desenvolvimento. Sem `searchApps`, vale só a confirmação acima.
- **Spec antes de editar, quando o desenvolvedor pedir** (por exemplo, "me
  mande a spec antes de editar"). Depois das leituras, entregue uma spec curta:
  o que muda, o que fica igual, contratos afetados, o
  [porte da mudança](#porte-da-mudança-e-revisão) e as perguntas em aberto. Só
  abra a sessão de edição depois do "ok" dele.
- Inspecione antes o fluxo afetado e os consumidores e faça a menor mudança
  justificada.
- Em findings ou débitos técnicos (por exemplo, do AI Mentor), confirme o
  critério da regra e meça o estado atual (como a quantidade de nós) antes de
  editar. Diga se a mudança proposta resolve o critério; não edite só para
  parecer resolvido.
- Aplique já no desenho os [padrões do Code Quality e a regra do valor fixo](padroes-code-quality.md).

## Sessão de edição

Escritas pelo MCP acontecem dentro de uma sessão de edição
(`startOmlEditSession` e `endOmlEditSession`), como a skill oficial descreve. Se
já houver uma sessão aberta que você não iniciou, não escreva nela nem a
encerre: avise a pessoa. Se o servidor não anunciar `startOmlEditSession`, não
invente esse fluxo: siga a descrição ao vivo das ferramentas de escrita e,
antes da primeira escrita, avise a pessoa que a skill oficial não detalha a
escrita nessa versão.

**C# no `applyModelApiCode`.** O contrato 6 passa a rejeitar, antes de
compilar, C# fora de um subconjunto (`Script validation failed` com
`restrictionErrors:`; não é falha de conexão). Em qualquer versão, escreva o
código já assim: `foreach` como único laço (sem `for`, `while` ou `do`), sem
`try`/`catch`, função local, lambda guardada em variável ou chamada estática
como `string.Format` (use interpolação). A lista completa está no § 1.1 da
skill oficial.

## Site Property

Não crie, altere, apague nem marque `Site Property` por conta própria. Quando a
tarefa precisar de uma (valor que muda por ambiente, segredo, limite de
configuração), **pergunte ao desenvolvedor como ele quer resolver e explique o
porquê**. Só siga o caminho que ele escolher. Se ele pedir para você fazer:

- propriedade secreta (contrato 3): a leitura não mostra o valor padrão e o
  `omlMerge` nunca aplica o que você definir: ele devolve `merged: true` e a
  `message` cita a propriedade. Diga que o valor é definido no Service Center;
  nunca desmarque Is secret para defini-lo;
- marcar uma propriedade como Secret faz o merge remover o valor padrão, e a
  `message` avisa: diga isso;
- se o `reason` do `omlPublish` disser que uma propriedade secreta ainda tem
  Default Value, peça que a pessoa o remova no Service Studio; não mude Is
  secret por conta própria.

## Antes do merge

1. **Layout e comentários:** toda escrita que cria, religa ou move nós de uma
   action segue [layout de fluxo e comentários](layout-de-fluxo.md). Sem
   `PROBE:GATE=OK` no último probe da conferência, sem escrita depois dele,
   não faça `omlMerge`.
2. **Code Quality e valores fixos:** confira os padrões tocados pela mudança em
   [padrões do Code Quality](padroes-code-quality.md).
3. **Porte e revisão:** classifique a mudança pela tabela abaixo e **pergunte
   sempre ao desenvolvedor** qual revisão ele quer antes do merge. Faça as
   conferências do porte escolhido e diga quais fez.
4. Respeite as configurações de revisão do Service Studio e qualquer limite de
   merge definido pelo desenvolvedor. Lembre que a escrita pelo MCP ainda é Beta:
   a pessoa deve conferir as mudanças no Compare-and-Merge antes de aceitar.

### Porte da mudança e revisão

| Porte | Exemplos | Conferência antes do merge |
| --- | --- | --- |
| Leve | `Description`, `Label`, texto de mensagem ou comentário, sem mudar lógica | Diff só no escopo pedido e TrueChange sem erro novo |
| Média | Lógica de action, `Aggregate`, fluxo, Screen ou Block | Leve + valores fixos, padrões do Code Quality e casos de borda |
| Alta | `Advanced SQL`, transação (`CommitTransaction`), timer, integração, segurança ou dados pessoais | Média + revisão da skill especialista (`outsystems-sql-dba`, `outsystems-security` ou `outsystems-foundation`) |

O layout e os comentários do item 1 valem em qualquer porte sempre que a escrita
mexe em nós.

## Escrita pela metade

Se um tempo esgotado acontecer em `startOmlEditSession`, `applyModelApiCode`,
`omlMerge` ou `endOmlEditSession`, a operação pode ter sido concluída no
Service Studio mesmo sem resposta; diga isso. Na retomada, use o mesmo token.

- Se `startOmlEditSession` desta conversa responder
  `An OML edit session is already started`, essa é a sessão que você tentou
  abrir: continue nela, sem encerrá-la.
- Depois de um `applyModelApiCode` sem resposta, leia de novo o elemento (as
  leituras da sessão mostram as suas aplicações) antes de reaplicar, para não
  duplicar.
- Depois de um `omlMerge` sem resposta, pergunte se a janela Compare-and-Merge
  apareceu ou se a mudança já está no módulo antes de repetir. O Claude Code
  encerra uma chamada que fica 300 s sem resposta: uma revisão mais longa no
  Compare-and-Merge perde a resposta, mas o merge entra se a pessoa aceitar,
  então pergunte se ela aceitou.
- Nunca descarte (`endOmlEditSession`, `omlReset`) sem a pessoa pedir.

## Depois do merge

Confirme as mudanças com novas leituras e a validação disponível. Informe
separadamente o que ficou só preparado (staged), o que entrou no módulo (merge)
e o que foi testado em execução. Uma resposta limpa da ferramenta ou a
validação do modelo não é teste em execução. **Publique só com autorização
explícita.** Informe falhas e verificações que não puderam ser feitas.
