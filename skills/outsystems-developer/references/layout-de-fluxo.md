# Layout de fluxo e comentários

Vale para todas as skills `outsystems-*`.

## Regras

Toda escrita que cria, religa ou move nós de uma action (Server, Client,
Service ou Screen Action) termina com o fluxo organizado. Um fluxo logicamente
certo, mas com nós sobrepostos ou linhas cruzando o caminho principal, **não está
pronto**: não faça `omlMerge` com ele assim. Este arquivo vale mesmo que a skill
oficial diga outra coisa. O código está em [Código pronto](#código-pronto).

**Nunca deixe um nó sem posição.** Um nó criado sem posição cai numa posição
padrão fixa, e não perto do nó que ele segue: pode ficar **em cima do Start** ou
de outros nós. O "Action Flow auto arrange" do Service Studio não organiza o
fluxo: nas versões atuais ele roda antes de salvar e só desfaz colisões
(empilha em coluna, fora da ordem do fluxo e sem abrir os ramos); nas anteriores,
nada dele ficava salvo. A passada e a conferência continuam obrigatórias.

**Action criada nesta tarefa.** Crie todos os nós primeiro, inclusive os
exception handlers e a cadeia deles (Assign, End próprio), e os comentários
(trecho 4 da referência). Depois rode a **passada completa** (trecho 1) como a
**última escrita antes do merge**, de preferência no mesmo `applyModelApiCode`
da criação. Se outra escrita acrescentar nós depois, rode a passada de novo.

A passada segue o padrão do Service Studio e do layout oficial, com os ajustes
medidos na referência:
- cada exception handler fica na linha do Start, duas colunas à direita do
  fluxo;
- uma saída antecipada do If (o False que termina num End, como uma
  validação) fica na horizontal, na linha do If;
- a continuação do For Each fica abaixo do corpo inteiro do laço;
- os comentários ficam colados ao nó que explicam: à esquerda da coluna
  principal, na mesma linha, ou acima do exception handler.

**Action que já existia.** Mantenha o layout do desenvolvedor e não rode a
passada completa sem pedido.
- Para inserir entre dois nós, desloque uma linha para baixo os nós da linha de
  inserção para baixo e use a vaga (receita oficial "Inserting into an existing
  flow"). Abra a vaga e posicione o nó no mesmo `applyModelApiCode` que o cria:
  um nó novo salvo em cima ou colado em outro faz o auto arrange empurrar os nós
  do desenvolvedor para baixo, e eles aparecem como alterados no
  Compare-and-Merge.
- Para criar um exception handler, use o trecho 2 da referência. **Primeiro
  posicione o handler** na linha do Start, duas colunas (2 × 1828) à direita do
  nó mais à direita. Só depois crie a cadeia com `ConnectedBelow` a partir dele,
  com End próprio. `ConnectedBelow` calcula a posição na hora da chamada: um
  handler movido depois deixa a cadeia para trás, sobreposta ao fluxo.

**Conferência antes do merge.** Rode a conferência (trecho 3 da referência,
só leitura) com o `modo` certo: `"criado"` para action criada nesta tarefa ou
reorganizada a pedido, `"insercao"` para inserção local numa action existente.
A trava é a linha que o probe devolve: faça `omlMerge` só se o **último** probe
da sessão começar com `PROBE:GATE=OK` e não houver nenhuma escrita depois dele.
Qualquer `applyModelApiCode` depois do probe pede um probe novo. Copie a linha
`PROBE:` inteira no relatório final. Os critérios que o `GATE` aplica:
- Fluxo criado ou reorganizado: `sobreposicoes`, `setasSubindo`,
  `handlerNaFaixaPrincipal` e `comentariosComLinhaLonga` precisam dar zero, e
  `comentarios` precisa chegar ao `comentariosMinimo`.
- Fluxo existente com inserção local: `sobreposicoes` precisa dar zero, e
  também `handlerNaFaixaPrincipal` do handler que você criou. O probe não sabe
  qual handler é novo: confira esse item você mesmo e diga no relatório.
- Com `GATE=BLOQUEADO[...]`, corrija sozinho o que está entre colchetes e rode
  o probe de novo antes de fazer o merge. Só
  pergunte à pessoa quando a passada parar com nós que ela não consegue
  posicionar.
- `cruzamentos`, `linhaSobreNo` e `cruzamentosDeCiclo` não travam o merge, mas
  vão para o relatório com os trechos. Não mova nós à mão para tentar zerar:
  sem pontos de curva nos conectores, alguns fluxos não têm desenho limpo.
  Quando um trecho continuar confuso, diga qual e sugira a refatoração (por
  exemplo, extrair uma action), sem fazer sem pedido.
- Diga que as coordenadas foram conferidas, mas a aparência no Service Studio
  não foi vista por você, e peça para a pessoa conferir.

## Comentários nas actions

Toda action que você criar ou alterar na tarefa termina com comentários
suficientes. Nas actions que a tarefa não tocou, não crie comentário: só avise
se faltarem.

**Quantidade mínima.** Conte os nós do caminho do Start: os que se alcançam a
partir do Start, sem os exception handlers e sem os comentários. A conferência
(trecho 3) devolve essa contagem em `nosCaminhoStart`.

| Nós no caminho do Start | Comentários no mínimo |
| --- | --- |
| até 4 | 1 |
| 5 a 10 | 3 |
| 11 a 15 | 5 |
| 16 a 20 | 7 |
| mais de 20 | 10 |

Os comentários que já existem contam. Complete só o que faltar; nunca apague
nem reescreva comentário do desenvolvedor.

**Onde comentar.** Ligue cada comentário ao nó que ele explica (trecho 4).
Comente **nós da coluna principal** (a do Start) e exception handlers. Assim o
comentário fica colado ao nó (à esquerda da coluna principal, ou acima do
handler) e a linha dele não atravessa o fluxo. Comece pelo Start, com o objetivo
da action. Depois siga esta ordem até chegar ao mínimo:
1. decisões (If, Switch), explicando os ramos no próprio comentário da decisão,
   por exemplo "Soma o valor fixo de cada tipo: hospedagem, transporte e
   alimentação; outros tipos seguem sem valor";
2. laços (For Each), explicando o corpo no comentário do laço;
3. exception handlers;
4. junções e o que vem depois delas;
5. chamadas a outras actions, integrações e consultas;
6. trechos com várias atribuições que fazem uma coisa só.

Só ligue comentário a um nó dentro de um ramo quando a coluna principal não
tiver nós suficientes para chegar ao mínimo. Não comente cada Assign isolado.

**Como escrever.**
- Português do Brasil, numa frase funcional no presente. Diga o que o trecho
  faz e por quê (a regra de negócio), não a sintaxe. Por exemplo, "Recusa
  valor zerado ou negativo antes de calcular o reembolso" em vez de "If Valor
  > 0".
- **Nenhuma linha passa de 50 caracteres.** Quebre entre palavras, sem cortar
  palavra; o `Quebrar` do trecho 4 faz isso.
- Sem nome de agente, "via MCP", nome de pessoa, dado de cliente, credencial ou
  dado sensível.

A conferência acusa `comentarios` abaixo do `comentariosMinimo` e
`comentariosComLinhaLonga` acima de zero. Corrija antes do merge e informe no
relatório quantos comentários a action tinha e quantos você criou.

## Reorganizar um fluxo bagunçado

Quando a pessoa pedir para organizar o layout de uma action (nós sobrepostos,
ramos empilhados numa coluna, linhas cruzando), use o fluxo
[Refatorar](../SKILL.md#refatorar). O comportamento a preservar é a lógica inteira.

1. Leia a action e rode a conferência para registrar o antes.
2. Rode a passada completa na action inteira. Ela **só muda posições**: não
   renomeia, não apaga, não cria e não religa nós. Ela também compara as
   ligações antes e depois e para com `LAYOUT-CHECK failed` se alguma mudar.
   Os comentários vão para perto do nó que explicam, como na criação.
3. Rode a conferência de novo (`modo = "criado"`) e faça o merge só com
   `GATE=OK`. No passo 1, o `GATE=BLOQUEADO` é esperado: é o registro do antes.
   Depois, uma
   leitura de confirmação deve mostrar as mesmas mensagens do TrueChange de
   antes.
4. Informe o antes e o depois da conferência e lembre que o layout manual
   anterior foi substituído pelo padrão do Service Studio. Para várias actions,
   faça uma por vez e confira cada uma.

Limites: a Model API não tem pontos de curva nos conectores, então num fluxo
muito denso ainda pode sobrar algum cruzamento. Comentários muito longos podem
encostar uns nos outros na faixa de cima. Diga isso em vez de prometer um
resultado perfeito.

## Código pronto

Rode cada trecho com `applyModelApiCode`, dentro da sessão de edição.
Os tipos vão escritos por extenso, como na skill oficial, porque o sandbox do
MCP rejeita reflexão e imports fora da Model API.

**Contrato MCP 6.** Os trechos 1, 3 e 4 usam funções locais e, em alguns casos,
`for`, `while` ou `Enumerable.Range`, que o contrato 6 rejeita com
`restrictionErrors:`. Se o servidor anuncia o contrato 6 ou mais novo, não os
envie como estão: no trecho 1, parta do `examples/LayoutActionFlow.cs` atual da
skill oficial (já reescrito para o subconjunto, sem os ajustes desta
referência); nos trechos 3 e 4, reescreva com `foreach`, uma `List` como pilha e
os helpers em linha, mantendo as mesmas conferências e regras de posição. No
trecho 3, mantenha também a variável `modo` e o cálculo do `GATE`: sem eles a
trava some. O
trecho 2 não usa essas construções. Até o contrato 5, os trechos rodam como
estão.

Em todos os trechos, **troque só a linha da action**. As formas aceitas são:

```csharp
eSpace.ServerActions.Named("NomeDaAction").Nodes.ToList()     // Server Action
eSpace.ClientActions.Named("NomeDaAction").Nodes.ToList()     // Client Action
eSpace.ServiceActions.Named("NomeDaAction").Nodes.ToList()    // Service Action
screen.ScreenActions.Named("NomeDaAction").Nodes.ToList()     // Screen Action (Reactive, Mobile e Traditional)
```

Numa Screen Action, ache a tela primeiro e use `screen.ScreenActions`. Nunca use
`screen.ClientActions`: essa propriedade quebra numa tela Reactive (skill
oficial, `reference/reactive-widget-api.md`).

Ordem numa action nova: crie os nós, depois os comentários (trecho 4), depois
rode a passada (trecho 1) e a conferência (trecho 3), e só então faça o merge.

## 1. Passada completa

Parte do `examples/LayoutActionFlow.cs` oficial, que a OutSystems validou ao
vivo em 17/10/2026 com If, Switch, For Each e exception handler:

- grade de 1828 × 1371, com origem em (3200, 800);
- a saída True de um If desce;
- as condições de um Switch vão para colunas à direita, e o Otherwise desce;
- o ciclo de um For Each vai uma coluna à direita, na mesma linha;
- um ponto de junção fica abaixo do ramo mais fundo;
- cada exception handler começa na linha do Start, duas colunas à direita de
  tudo o que já foi posicionado.

O que muda em relação ao oficial:

- **Saída antecipada do If na horizontal.** Quando o False é uma cadeia simples
  (até 4 nós, sem If, Switch ou For Each) que termina num End, como uma
  validação com mensagem, ela fica na linha do If, para a direita, do jeito que
  o desenvolvedor desenha. Isso só vale para If na coluna principal e com a
  linha livre. Nos outros casos, o False desce uma linha e vai uma coluna à
  direita, como no oficial.
- **Continuação do For Each abaixo do corpo inteiro do laço**, para a volta do
  ciclo não passar por cima da continuação.
- **Junção sem cruzamento.** Quando um ramo mais curto voltaria à junção
  cruzando um ramo mais comprido, o último nó dele desce até a linha logo
  acima da junção.
- **Comentários colados ao nó que explicam**, onde a linha deles não atravessa
  o fluxo:
  - nó da coluna principal: 3 colunas à esquerda, na mesma linha, porque à
    esquerda da coluna principal nunca há nada;
  - nó de exception handler ou da cadeia dele: acima da cabeça do handler;
  - nó de ramo: logo depois do último nó daquela linha. Neste caso a linha pode
    passar por cima dos nós do meio, por isso a skill manda explicar os ramos
    no comentário da decisão;
  - sem ligação: na faixa da esquerda, de cima para baixo.
- Funciona com qualquer tipo de action, dá colunas próprias às cadeias soltas e
  para com `LAYOUT-CHECK failed` se sobrar nó sem posição ou se alguma ligação
  mudar. A passada só mexe em posições.

Medição em 300 fluxos gerados ao acaso (média de 22 nós, com Ifs aninhados,
saídas antecipadas, Switch, laços aninhados e handlers), comparando com a
passada oficial:

| Medida | Oficial | Esta passada |
| --- | --- | --- |
| Cruzamentos entre ligações | 886 | 781 |
| Ligação passando por cima de nó | 667 | 562 |
| Cruzamentos na volta de laço | 317 | 228 |

Num modelo do fluxo de teste `testefluxo` (50 nós, Switch, For Each e
handler), a oficial deixava 1 cruzamento e esta deixa 0. Não existe garantia de
zero cruzamentos: sem pontos de curva nos conectores, alguns grafos não têm
desenho limpo. A conferência (trecho 3) mostra o que sobrou.

```csharp
eSpace => {
    // Troque só esta linha (veja as formas aceitas no início do arquivo).
    var nodes = eSpace.ServerActions.Named("NomeDaAction").Nodes.ToList();

    // Saída antecipada do If: o False é uma cadeia simples (até 4 nós, sem If/Switch/For Each,
    // cada nó com uma entrada e uma saída) que termina num End. Ela fica na horizontal, na linha
    // do If, como o dev desenha a validação. O ramo que volta para o fluxo desce em diagonal.
    var exitHead = new HashSet<OutSystems.Model.Logic.Nodes.IActionNode>();
    var inExit = new HashSet<OutSystems.Model.Logic.Nodes.IActionNode>();
    foreach (var i in nodes.OfType<OutSystems.Model.Logic.Nodes.IIfNode>()) {
        var x = i.FalseTarget; var ch = new List<OutSystems.Model.Logic.Nodes.IActionNode>(); bool ok = false;
        while (x != null && ch.Count < 4 && !(x is OutSystems.Model.Logic.Nodes.IIfNode || x is OutSystems.Model.Logic.Nodes.ISwitchNode || x is OutSystems.Model.Logic.Nodes.IForEachNode)
               && x.IncomingConnectors.Count(c => !(c.Source is OutSystems.Model.Logic.Nodes.ICommentNode)) == 1) {
            ch.Add(x);
            if (x is OutSystems.Model.Logic.Nodes.IEndNode) { ok = true; break; }
            var nx = x.Connectors.Where(c => c.Target != null).ToList(); if (nx.Count != 1) break; x = nx[0].Target;
        }
        if (ok) { exitHead.Add(ch[0]); foreach (var y in ch) inExit.Add(y); }
    }

    // Saídas de cada nó com o deslocamento de grade: (destino, colunas, linhas).
    List<(OutSystems.Model.Logic.Nodes.IActionNode t, int dc, int dr)> Succ(OutSystems.Model.Logic.Nodes.IActionNode n) {
        var r = new List<(OutSystems.Model.Logic.Nodes.IActionNode, int, int)>();
        if (n is OutSystems.Model.Logic.Nodes.ICommentNode) return r;   // comentário não é caminho
        if (n is OutSystems.Model.Logic.Nodes.IIfNode i) {
            if (i.TrueTarget != null) r.Add((i.TrueTarget, 0, 1));
            if (i.FalseTarget != null) r.Add((i.FalseTarget, 1, exitHead.Contains(i.FalseTarget) ? 0 : 1));
        } else if (n is OutSystems.Model.Logic.Nodes.ISwitchNode s) {
            int k = 1;
            foreach (var c in s.Conditions) if (c.Target != null) r.Add((c.Target, k++, 1));
            if (s.OtherwiseTarget != null) r.Add((s.OtherwiseTarget, 0, 1));
        } else if (n is OutSystems.Model.Logic.Nodes.IForEachNode f) {
            if (f.CycleTarget != null) r.Add((f.CycleTarget, 1, 0));
            if (f.Target != null) r.Add((f.Target, 0, 1));
        } else {
            foreach (var c in n.Connectors) if (c.Target != null) r.Add((c.Target, inExit.Contains(n) ? 1 : 0, inExit.Contains(n) ? 0 : 1));
        }
        return r;
    }

    var col = new Dictionary<OutSystems.Model.Logic.Nodes.IActionNode, int>();
    var row = new Dictionary<OutSystems.Model.Logic.Nodes.IActionNode, int>();
    var used = new HashSet<(int, int)>();
    var back = new HashSet<(OutSystems.Model.Logic.Nodes.IActionNode, OutSystems.Model.Logic.Nodes.IActionNode)>();

    // Posiciona tudo o que sai de root e ainda não tem lugar.
    void Place(OutSystems.Model.Logic.Nodes.IActionNode root, int rootCol) {
        // 1) Arestas de volta (fim do ciclo do For Each) por DFS, para o laço não aprofundar o fluxo.
        var state = new Dictionary<OutSystems.Model.Logic.Nodes.IActionNode, int>();
        void Dfs(OutSystems.Model.Logic.Nodes.IActionNode n) {
            state[n] = 1;
            foreach (var e in Succ(n)) {
                if (col.ContainsKey(e.t)) continue;
                if (!state.ContainsKey(e.t)) Dfs(e.t);
                else if (state[e.t] == 1) back.Add((n, e.t));
            }
            state[n] = 2;
        }
        Dfs(root);
        // 2) Ordem topológica: linha = maior entre os antecessores (a junção fica abaixo do ramo
        //    mais fundo); coluna = menor entre os antecessores (a junção volta à coluna principal).
        var preds = state.Keys.ToDictionary(n => n, n => new List<(OutSystems.Model.Logic.Nodes.IActionNode p, int dc, int dr)>());
        foreach (var n in state.Keys)
            foreach (var e in Succ(n))
                if (state.ContainsKey(e.t) && !back.Contains((n, e.t))) preds[e.t].Add((n, e.dc, e.dr));
        // Continuação do For Each abaixo de todo o corpo do laço: o corpo são os
        // nós que saem do ciclo e voltam ao For Each.
        var after = state.Keys.ToDictionary(n => n, n => new List<OutSystems.Model.Logic.Nodes.IActionNode>());
        foreach (var be in back.Where(b => b.Item2 is OutSystems.Model.Logic.Nodes.IForEachNode && state.ContainsKey(b.Item2)).ToList()) {
            var f = (OutSystems.Model.Logic.Nodes.IForEachNode)be.Item2;
            if (f.Target == null || !state.ContainsKey(f.Target) || back.Contains((f, f.Target))) continue;
            var reach = new HashSet<OutSystems.Model.Logic.Nodes.IActionNode>(); var st = new Stack<OutSystems.Model.Logic.Nodes.IActionNode>(); if (f.CycleTarget != null) st.Push(f.CycleTarget);
            while (st.Count > 0) { var x = st.Pop(); if (x != f && reach.Add(x)) foreach (var e in Succ(x)) if (!back.Contains((x, e.t)) && state.ContainsKey(e.t)) st.Push(e.t); }
            foreach (var b in reach) {
                var seen = new HashSet<OutSystems.Model.Logic.Nodes.IActionNode>(); var s2 = new Stack<OutSystems.Model.Logic.Nodes.IActionNode>(); s2.Push(b); bool hit = false;
                while (s2.Count > 0 && !hit) { var y = s2.Pop(); if (y == be.Item1) hit = true; else if (seen.Add(y)) foreach (var e in Succ(y)) if (!back.Contains((y, e.t))) s2.Push(e.t); }
                if (hit && b != f.Target) after[f.Target].Add(b);
            }
        }
        var pending = new List<OutSystems.Model.Logic.Nodes.IActionNode>(state.Keys);
        while (pending.Count > 0) {
            var n = pending.FirstOrDefault(x => preds[x].All(p => col.ContainsKey(p.p)) && after[x].All(b => col.ContainsKey(b)));
            if (n == null) break;
            pending.Remove(n);
            int c = preds[n].Count == 0 ? rootCol : preds[n].Min(p => col[p.p] + p.dc);
            int r = preds[n].Count == 0 ? 0 : preds[n].Max(p => row[p.p] + p.dr);
            if (exitHead.Contains(n) && preds[n].Count == 1) {
                // tamanho da cadeia de saída a partir da cabeça
                int len = 1; var x = n; while (!(x is OutSystems.Model.Logic.Nodes.IEndNode)) { x = x.Connectors.First(cn => cn.Target != null).Target; len++; }
                bool rowFree = col[preds[n][0].p] == rootCol && Enumerable.Range(c, len).All(k => !used.Contains((k, r)));   // só na coluna principal: num ramo lateral, a linha é dos ramos irmãos
                if (!rowFree) {   // linha ocupada: a cadeia desce, como na passada oficial
                    exitHead.Remove(n); var rem = new List<OutSystems.Model.Logic.Nodes.IActionNode>(); var y = n;
                    while (true) { inExit.Remove(y); rem.Add(y); if (y is OutSystems.Model.Logic.Nodes.IEndNode) break; y = y.Connectors.First(cn => cn.Target != null).Target; }
                    r += 1;
                    foreach (var q in state.Keys) foreach (var i2 in preds[q].Where(i2 => rem.Contains(i2.p)).ToList()) { preds[q].Remove(i2); preds[q].Add((i2.p, 0, 1)); }
                }
            }
            if (after[n].Count > 0) r = Math.Max(r, after[n].Max(b => row[b]) + 1);
            while (used.Contains((c, r))) c++;   // 3) nunca dois nós na mesma célula
            col[n] = c; row[n] = r; used.Add((c, r));
        }
    }

    // As ligações de antes, para provar no fim que só as posições mudaram.
    string Graph() => string.Join(";", nodes.Select((n, i) =>
        i + ">" + string.Join(",", n.Connectors.Select(c => nodes.IndexOf(c.Target)))));
    var before = Graph();

    Place(nodes.OfType<OutSystems.Model.Logic.Nodes.IStartNode>().Single(), 0);
    int NextCol() => (col.Count == 0 ? 0 : col.Values.Max()) + 2;

    // Exception handlers não são alcançáveis do Start: cada um ganha colunas próprias à direita,
    // começando na linha do Start.
    foreach (var h in nodes.OfType<OutSystems.Model.Logic.Nodes.IExceptionHandlerNode>())
        if (!col.ContainsKey(h)) Place(h, NextCol());

    // Cadeias soltas: nó de fluxo sem entrada vinda de outro nó de fluxo.
    foreach (var n in nodes.ToList())
        if (!(n is OutSystems.Model.Logic.Nodes.ICommentNode) && !col.ContainsKey(n)
            && !n.IncomingConnectors.Any(c => !(c.Source is OutSystems.Model.Logic.Nodes.ICommentNode)))
            Place(n, NextCol());

    // Conferência antes de gravar (a trava de conclusão).
    var notPlaced = nodes.Where(n => !(n is OutSystems.Model.Logic.Nodes.ICommentNode) && !col.ContainsKey(n))
        .Select(n => n.GetType().Name + "@" + n.HorizontalPosition + "," + n.VerticalPosition).ToList();
    var upward = col.Keys.SelectMany(n => Succ(n)
        .Where(e => col.ContainsKey(e.t) && !back.Contains((n, e.t)) && row[e.t] < row[n])
        .Select(e => n.GetType().Name + "->" + e.t.GetType().Name)).ToList();
    if (used.Count != col.Count || upward.Count > 0 || notPlaced.Count > 0)
        throw new Exception("LAYOUT-CHECK failed: setasSubindo=[" + string.Join(",", upward)
            + "] naoPosicionados=[" + string.Join(",", notPlaced) + "]");

    // Junção: o último nó de cada ramo lateral desce até a linha logo acima da junção, para a
    // ligação de volta não cruzar os ramos mais compridos.
    foreach (var m in col.Keys.ToList()) {
        var pm = col.Keys.Where(p => Succ(p).Any(e => e.t == m && !back.Contains((p, e.t)))).ToList();
        if (pm.Count < 2) continue;
        foreach (var p in pm) {
            if (col[p] <= col[m] || row[p] >= row[m] - 1 || inExit.Contains(p) || Succ(p).Count != 1) continue;
            // Só quando há cruzamento: outro ramo da mesma junção, entre esta coluna e a da junção, desce mais.
            if (!pm.Any(q => q != p && col[q] > col[m] && col[q] < col[p] && row[q] > row[p])) continue;
            int target = row[m] - 1;
            if (col.Keys.Any(o => o != p && col[o] == col[p] && row[o] > row[p] && row[o] <= target)) continue;
            used.Remove((col[p], row[p])); row[p] = target; used.Add((col[p], row[p]));
        }
    }

    // Comentários, colados ao nó que explicam, onde a linha deles não atravessa o fluxo:
    // - nó da coluna principal: 3 colunas à esquerda, na mesma linha (à esquerda não há nada);
    // - nó de exception handler (ou da cadeia dele): acima da cabeça do handler;
    // - nó de ramo: logo depois do último nó daquela linha;
    // - comentário sem ligação: na faixa da esquerda, de cima para baixo.
    var start = nodes.OfType<OutSystems.Model.Logic.Nodes.IStartNode>().Single();
    int mainCol = col[start];
    var handlerOf = new Dictionary<OutSystems.Model.Logic.Nodes.IActionNode, OutSystems.Model.Logic.Nodes.IActionNode>();
    foreach (var h in nodes.OfType<OutSystems.Model.Logic.Nodes.IExceptionHandlerNode>()) {
        var st = new Stack<OutSystems.Model.Logic.Nodes.IActionNode>(); st.Push(h);
        while (st.Count > 0) { var x = st.Pop(); if (handlerOf.ContainsKey(x)) continue; handlerOf[x] = h; foreach (var e in Succ(x)) st.Push(e.t); }
    }
    var cpos = new Dictionary<OutSystems.Model.Logic.Nodes.ICommentNode, (int c, int r)>();
    var cused = new HashSet<(int, int)>();
    foreach (var cm in nodes.OfType<OutSystems.Model.Logic.Nodes.ICommentNode>()) {
        var t = cm.Connectors.Select(cn => cn.Target).FirstOrDefault(x => x != null && col.ContainsKey(x));
        int c, r;
        if (t != null && handlerOf.ContainsKey(t)) {
            var h = handlerOf[t]; c = col[h]; r = row[h] - 1;
            while (cused.Contains((c, r))) r--;
        } else if (t == null || col[t] == mainCol) {
            c = mainCol - 3; r = t == null ? 0 : row[t];
            for (int d = 0; ; d++) {
                if (!cused.Contains((c, r + d))) { r += d; break; }
                if (r - d >= 0 && !cused.Contains((c, r - d))) { r -= d; break; }
            }
        } else {
            r = row[t];
            c = col.Keys.Where(x => row[x] == r).Max(x => col[x]) + 1;
            while (cused.Contains((c, r))) c += 3;
        }
        cused.Add((c, r)); cpos[cm] = (c, r);
    }

    // Grava, sem coordenada negativa.
    int minC = Math.Min(col.Values.Min(), cpos.Count == 0 ? 0 : cpos.Values.Min(v => v.c));
    int minR = Math.Min(0, cpos.Count == 0 ? 0 : cpos.Values.Min(v => v.r));
    foreach (var n in col.Keys) {
        n.HorizontalPosition = 3200 + (col[n] - minC) * 1828;
        n.VerticalPosition = 800 + (row[n] - minR) * 1371;
    }
    foreach (var kv in cpos) {
        kv.Key.HorizontalPosition = 3200 + (kv.Value.c - minC) * 1828;
        kv.Key.VerticalPosition = 800 + (kv.Value.r - minR) * 1371;
    }

    if (Graph() != before) throw new Exception("LAYOUT-CHECK failed: as ligações mudaram");
}
```

Se a passada parar com `naoPosicionados`, sobrou um nó que ela não consegue
ordenar, normalmente um laço sem For Each. Não force: liste esses nós para a
pessoa e pergunte onde ela quer que fiquem.

## 2. Exception handler numa action existente

Este trecho é para quando a action já existia e não vai passar pela passada
completa. **Posicione o handler antes de criar a cadeia.** `ConnectedBelow`
calcula a posição na hora da chamada: um handler movido depois deixa a cadeia
para trás.

```csharp
eSpace => {
    var act = eSpace.ServerActions.Named("NomeDaAction");   // troque pela action
    var nodes = act.Nodes.ToList();
    var start = nodes.OfType<OutSystems.Model.Logic.Nodes.IStartNode>().Single();
    // Duas colunas à direita do nó mais à direita (inclusive handlers que já existem).
    int maxX = nodes.Where(n => !(n is OutSystems.Model.Logic.Nodes.ICommentNode)).Max(n => n.HorizontalPosition);

    var h = act.CreateNode<OutSystems.Model.Logic.Nodes.IExceptionHandlerNode>("AllExceptions");
    h.HorizontalPosition = maxX + 2 * 1828;
    h.VerticalPosition = start.VerticalPosition;
    h.Exception = eSpace.AllExceptions;
    h.AbortTransaction = false;   // só se o handler for para recuperar; o padrão desfaz a transação

    // Só agora a cadeia, que desce a partir do handler já posicionado, com End próprio.
    var fix = act.CreateNode<OutSystems.Model.Logic.Nodes.IAssignNode>().ConnectedBelow(h);
    act.CreateNode<OutSystems.Model.Logic.Nodes.IEndNode>().ConnectedBelow(fix);
}
```

## 3. Conferência (só leitura)

Rode antes do `omlMerge`, na mesma sessão de edição. O trecho termina com o
throw-probe da skill oficial, então não altera nada e devolve os números em
`exceptionMessage`. A mensagem começa com `PROBE:GATE=OK` ou
`PROBE:GATE=BLOQUEADO[...]`, com o que falhou entre colchetes, pelo critério da
tabela no fim deste trecho. No código, troque a linha da action e ajuste o
`modo`. O que cada número mede:

- `sobreposicoes`: dois nós de fluxo a menos de meia coluna (914) na horizontal
  e a menos de meia linha (685) na vertical se cobrem na tela. A comparação é
  por distância, e não por coordenada igual, porque um fluxo desenhado à mão não
  segue a grade.
- `setasSubindo`: ligações que sobem mais de meia linha. A volta do ciclo para
  o For Each não conta.
- `handlerNaFaixaPrincipal`: nós de um exception handler, ou da cadeia dele,
  que ficaram a menos de meia coluna da faixa horizontal do caminho principal.
- `cruzamentos` e `linhaSobreNo`: ligações de fluxo que se cruzam ou que passam
  a menos de 400 unidades do centro de um nó que não é ponta delas. As linhas
  dos comentários ficam de fora, porque elas atravessam o fluxo por escolha.
  `cruzamentosDeCiclo` conta à parte os cruzamentos da volta do For Each.
- `nosCaminhoStart`, `comentarios`, `comentariosMinimo` e
  `comentariosComLinhaLonga`: a regra de comentários da skill (seção
  "Comentários nas actions").

```csharp
eSpace => {
    var nodes = eSpace.ServerActions.Named("NomeDaAction").Nodes.ToList();   // troque pela action
    var modo = "criado";   // "criado" (nova ou reorganizada a pedido) ou "insercao" (existente, inserção local)
    var flow = nodes.Where(n => !(n is OutSystems.Model.Logic.Nodes.ICommentNode)).ToList();
    string L(OutSystems.Model.Logic.Nodes.IActionNode n) => n.GetType().Name + "@" + n.HorizontalPosition + "," + n.VerticalPosition;

    // 1) Sobreposição: nós a menos de meia coluna e meia linha um do outro.
    var overlaps = new List<string>();
    for (int i = 0; i < flow.Count; i++)
        for (int j = i + 1; j < flow.Count; j++)
            if (Math.Abs(flow[i].HorizontalPosition - flow[j].HorizontalPosition) < 914
                && Math.Abs(flow[i].VerticalPosition - flow[j].VerticalPosition) < 685)
                overlaps.Add(L(flow[i]) + "~" + L(flow[j]));

    // 2) Setas subindo (a volta do ciclo para o For Each não conta).
    var upward = new List<string>();
    foreach (var n in flow)
        foreach (var c in n.Connectors)
            if (c.Target != null && !(c.Target is OutSystems.Model.Logic.Nodes.IForEachNode)
                && c.Target.VerticalPosition < n.VerticalPosition - 685)
                upward.Add(L(n) + "->" + L(c.Target));

    // 3) Handler na faixa do caminho principal.
    HashSet<OutSystems.Model.Logic.Nodes.IActionNode> Reach(IEnumerable<OutSystems.Model.Logic.Nodes.IActionNode> roots) {
        var seen = new HashSet<OutSystems.Model.Logic.Nodes.IActionNode>();
        var stack = new Stack<OutSystems.Model.Logic.Nodes.IActionNode>(roots);
        while (stack.Count > 0) {
            var n = stack.Pop();
            if (!seen.Add(n)) continue;
            foreach (var c in n.Connectors) if (c.Target != null) stack.Push(c.Target);
        }
        return seen;
    }
    var main = Reach(flow.OfType<OutSystems.Model.Logic.Nodes.IStartNode>());
    int mainMaxX = main.Max(n => n.HorizontalPosition);
    var handlerInMain = Reach(flow.OfType<OutSystems.Model.Logic.Nodes.IExceptionHandlerNode>())
        .Where(n => !main.Contains(n) && n.HorizontalPosition < mainMaxX + 914).Select(L).ToList();

    // 4) Cruzamentos e linha passando por cima de nó, entre ligações de fluxo (as dos comentários
    //    ficam de fora). A volta do ciclo do For Each é contada à parte.
    var edges = flow.SelectMany(n => n.Connectors.Where(c => c.Target != null).Select(c => (s: n, t: c.Target))).ToList();
    bool Loop((OutSystems.Model.Logic.Nodes.IActionNode s, OutSystems.Model.Logic.Nodes.IActionNode t) e) => e.t is OutSystems.Model.Logic.Nodes.IForEachNode && e.t.VerticalPosition <= e.s.VerticalPosition;
    double Or(double ax, double ay, double bx, double by, double cx, double cy) => (bx - ax) * (cy - ay) - (by - ay) * (cx - ax);
    bool Cross((OutSystems.Model.Logic.Nodes.IActionNode s, OutSystems.Model.Logic.Nodes.IActionNode t) e, (OutSystems.Model.Logic.Nodes.IActionNode s, OutSystems.Model.Logic.Nodes.IActionNode t) f) {
        double ax = e.s.HorizontalPosition, ay = e.s.VerticalPosition, bx = e.t.HorizontalPosition, by = e.t.VerticalPosition;
        double cx = f.s.HorizontalPosition, cy = f.s.VerticalPosition, dx = f.t.HorizontalPosition, dy = f.t.VerticalPosition;
        return Or(ax, ay, bx, by, cx, cy) * Or(ax, ay, bx, by, dx, dy) < 0 && Or(cx, cy, dx, dy, ax, ay) * Or(cx, cy, dx, dy, bx, by) < 0;
    }
    double Dist(OutSystems.Model.Logic.Nodes.IActionNode p, (OutSystems.Model.Logic.Nodes.IActionNode s, OutSystems.Model.Logic.Nodes.IActionNode t) e) {
        double ax = e.s.HorizontalPosition, ay = e.s.VerticalPosition, vx = e.t.HorizontalPosition - ax, vy = e.t.VerticalPosition - ay;
        double l = vx * vx + vy * vy, t = l == 0 ? 0 : Math.Max(0, Math.Min(1, ((p.HorizontalPosition - ax) * vx + (p.VerticalPosition - ay) * vy) / l));
        double x = ax + t * vx - p.HorizontalPosition, y = ay + t * vy - p.VerticalPosition;
        return Math.Sqrt(x * x + y * y);
    }
    var crossings = new List<string>(); int loopCrossings = 0;
    for (int i = 0; i < edges.Count; i++)
        for (int j = i + 1; j < edges.Count; j++) {
            var e = edges[i]; var f = edges[j];
            if (e.s == f.s || e.s == f.t || e.t == f.s || e.t == f.t || !Cross(e, f)) continue;
            if (Loop(e) || Loop(f)) loopCrossings++; else crossings.Add(L(e.s) + ">" + L(e.t) + " x " + L(f.s) + ">" + L(f.t));
        }
    var overNode = new List<string>();
    foreach (var e in edges)
        foreach (var n in flow)
            if (n != e.s && n != e.t && Dist(n, e) < 400) overNode.Add(L(e.s) + ">" + L(e.t) + " sobre " + L(n));

    // 5) Comentários: mínimo pela quantidade de nós do caminho do Start (sem handlers).
    int count = main.Count;
    int minComments = count <= 4 ? 1 : count <= 10 ? 3 : count <= 15 ? 5 : count <= 20 ? 7 : 10;
    var comments = nodes.OfType<OutSystems.Model.Logic.Nodes.ICommentNode>().ToList();
    int longLines = comments.Count(c => (c.Text ?? "").Split('\n').Any(l => l.TrimEnd('\r').Length > 50));

    // 6) Trava: o veredito que libera o merge, pela tabela abaixo.
    var bloqueios = new List<string>();
    if (modo != "criado" && modo != "insercao") bloqueios.Add("modoInvalido");
    if (overlaps.Count > 0) bloqueios.Add("sobreposicoes");
    if (modo == "criado" && upward.Count > 0) bloqueios.Add("setasSubindo");
    if (modo == "criado" && handlerInMain.Count > 0) bloqueios.Add("handlerNaFaixaPrincipal");
    if (longLines > 0) bloqueios.Add("comentariosComLinhaLonga");
    if (comments.Count < minComments) bloqueios.Add("comentariosAbaixoDe" + minComments);
    var gate = bloqueios.Count == 0 ? "OK" : "BLOQUEADO[" + string.Join(",", bloqueios) + "]";

    throw new Exception("PROBE:GATE=" + gate + ";sobreposicoes=" + overlaps.Count + " [" + string.Join(",", overlaps)
        + "];setasSubindo=" + upward.Count + " [" + string.Join(",", upward)
        + "];handlerNaFaixaPrincipal=" + handlerInMain.Count + " [" + string.Join(",", handlerInMain)
        + "];cruzamentos=" + crossings.Count + " [" + string.Join(",", crossings)
        + "];linhaSobreNo=" + overNode.Count + " [" + string.Join(",", overNode)
        + "];cruzamentosDeCiclo=" + loopCrossings
        + ";nosCaminhoStart=" + count + ";comentarios=" + comments.Count + ";comentariosMinimo=" + minComments
        + ";comentariosComLinhaLonga=" + longLines);
}
```

O critério de aprovação depende de quem desenhou o fluxo:

| Fluxo | Precisa dar zero | Só informar |
| --- | --- | --- |
| Criado nesta tarefa ou reorganizado a pedido | `sobreposicoes`, `setasSubindo`, `handlerNaFaixaPrincipal` e `comentariosComLinhaLonga`; e `comentarios` no mínimo igual a `comentariosMinimo` | `cruzamentos`, `linhaSobreNo` e `cruzamentosDeCiclo`, com os trechos |
| Existente, com inserção local | `sobreposicoes` e, se um handler foi criado agora, `handlerNaFaixaPrincipal` do handler novo; comentários como acima, se a action foi alterada | As setas subindo, os cruzamentos e as linhas sobre nó de um fluxo desenhado pelo dev |

## 4. Comentários

Cria comentários ligados ao nó que explicam, com o texto quebrado em linhas de
até 50 caracteres sem cortar palavras. A posição segue a mesma regra da
passada: à esquerda dos nós da coluna principal, acima do handler, ou depois do
último nó da linha num ramo. Numa action nova, a passada completa recalcula
depois; numa action existente, esta posição é a final. Escreva o texto seguindo a
seção "Comentários nas actions" da skill.

```csharp
eSpace => {
    var act = eSpace.ServerActions.Named("NomeDaAction");   // troque pela action
    var nodes = act.Nodes.ToList();

    // Quebra o texto em linhas de até 50 caracteres, sem cortar palavras.
    string Quebrar(string texto) {
        var linhas = new List<string>(); var atual = "";
        foreach (var w in texto.Split(' ')) {
            if (atual.Length > 0 && atual.Length + 1 + w.Length > 50) { linhas.Add(atual); atual = w; }
            else atual = atual.Length == 0 ? w : atual + " " + w;
        }
        if (atual.Length > 0) linhas.Add(atual);
        return string.Join("\n", linhas);
    }

    // Posição, colada ao nó e sem a linha atravessar o fluxo. Numa action nova, a passada completa
    // recalcula depois com a mesma regra; numa action existente, esta posição é a final.
    // - nó da coluna principal (a do Start): 3 colunas à esquerda, na mesma linha;
    // - nó de exception handler ou da cadeia dele: acima da cabeça do handler;
    // - nó de ramo: logo depois do último nó daquela linha.
    var flow = nodes.Where(n => !(n is OutSystems.Model.Logic.Nodes.ICommentNode)).ToList();
    var startNode = flow.OfType<OutSystems.Model.Logic.Nodes.IStartNode>().Single();
    int leftLane = flow.Min(n => n.HorizontalPosition) - 3 * 1828;
    var handlerOf = new Dictionary<OutSystems.Model.Logic.Nodes.IActionNode, OutSystems.Model.Logic.Nodes.IActionNode>();
    foreach (var h in flow.OfType<OutSystems.Model.Logic.Nodes.IExceptionHandlerNode>()) {
        var st = new Stack<OutSystems.Model.Logic.Nodes.IActionNode>(); st.Push(h);
        while (st.Count > 0) { var x = st.Pop(); if (handlerOf.ContainsKey(x)) continue; handlerOf[x] = h; foreach (var cn in x.Connectors) if (cn.Target != null) st.Push(cn.Target); }
    }
    var taken = new HashSet<(int, int)>(nodes.OfType<OutSystems.Model.Logic.Nodes.ICommentNode>().Select(c => (c.HorizontalPosition, c.VerticalPosition)));

    // Cria um comentário ligado ao nó que ele explica.
    void Comentar(OutSystems.Model.Logic.Nodes.IActionNode alvo, string texto) {
        var c = act.CreateNode<OutSystems.Model.Logic.Nodes.ICommentNode>();
        c.Text = Quebrar(texto);
        c.CreateConnector(alvo);
        int x, y;
        if (handlerOf.ContainsKey(alvo)) {
            var h = handlerOf[alvo]; x = h.HorizontalPosition; y = h.VerticalPosition - 1371;
            while (taken.Contains((x, y))) y -= 1371;
        } else if (Math.Abs(alvo.HorizontalPosition - startNode.HorizontalPosition) < 914) {
            x = leftLane; y = alvo.VerticalPosition;
            while (taken.Contains((x, y))) y += 1371;
        } else {
            y = alvo.VerticalPosition;
            x = flow.Where(n => Math.Abs(n.VerticalPosition - y) < 685).Max(n => n.HorizontalPosition) + 1828;
            while (taken.Contains((x, y))) x += 3 * 1828;
        }
        taken.Add((x, y));
        c.HorizontalPosition = x;
        c.VerticalPosition = y;
    }

    Comentar(startNode, "Valida o reembolso de uma despesa de viagem e devolve se foi aprovado, com a mensagem para o usuário.");
    // Comentar(<nó da coluna principal ou handler>, "<o que o trecho faz e por quê>");
}
```

Depois de criar, releia o `Text` de cada comentário. Se o Service Studio mostrar
o texto numa linha só, a quebra `\n` não foi aceita naquela versão: avise a
pessoa em vez de trocar o separador por conta própria.
