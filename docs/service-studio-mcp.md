# Conectar o MCP do Service Studio (OutSystems 11)

Este guia descreve o **servidor MCP local do Service Studio (OutSystems 11)**.
Ele conecta um agente de IA compatível ao módulo aberto no Service Studio. As
skills deste repositório orientam a tarefa; elas não ligam o servidor nem
registram a conexão. O ODC usa outros recursos; consulte a documentação dele.

## Antes de começar

- Service Studio 11.55.91 ou mais recente, aberto com o módulo-alvo. Da
  11.55.91 à 11.55.98 você abre os módulos; na 11.55.99 ou mais recente
  (contrato MCP 2 ou mais novo) o agente também abre sozinho. Veja a tabela abaixo.
- Um agente ou host com suporte a MCP, com o acesso de conta necessário.
- As skills deste repositório prontas no agente (clone ou instalação, veja o
  [README](../README.md)). A skill oficial `servicestudio-mcp-oml` o agente
  instala sozinho.

Os requisitos de versão e a configuração estão em
[Get started with OutSystems MCP](https://success.outsystems.com/documentation/11/outsystems_mcp/get_started_with_outsystems_mcp/).

## Versão do servidor: o contrato MCP

O servidor MCP do Service Studio tem um **número de contrato**, que sobe quando
ferramentas mudam. A primeira linha das instruções do servidor diz
`Service Studio <versão>, MCP contract <N>.`; sem essa linha, é o contrato 1.

| Contrato | Service Studio | O servidor anuncia | O que muda para o agente |
| --- | --- | --- | --- |
| 1 (antigo) | 11.55.91 até antes do 11.55.98.65437 | `listApps` | Não busca nem abre módulos: você abre no Service Studio. |
| 1 (posterior) | 11.55.98.65437 até antes do 11.55.99.65452 | `listOpenModules` e `searchApps`, sem `openModule` | Busca, mas não abre módulos: você abre no Service Studio. |
| 2 | 11.55.99 ou mais recente | `listOpenModules`, `searchApps`, `openModule` e `closeModule` | Abre e fecha módulos; escritas dentro de uma sessão de edição (`startOmlEditSession` / `endOmlEditSession`). |
| 3 | Uma versão posterior à 11.55.99 (número não informado pela fonte oficial) | As mesmas ferramentas do contrato 2 | Propriedades de site secretas: a leitura omite o valor padrão e o `omlMerge` nunca o aplica; o valor é definido no Service Center. No contrato 2 ou 1, a leitura devolve esse valor: nunca o repasse. |
| 4 | Uma versão posterior (número ainda não informado pela fonte oficial) | A lista ao vivo do servidor; contratos posteriores acrescentam ferramentas | Sem regra nova específica para as skills: o agente confere a lista de ferramentas antes de usar uma. |
| 5 | 11.55.102 é a primeira que informa o contrato 5 | A lista ao vivo do servidor | Sem regra nova específica para as skills: o agente confere a lista de ferramentas antes de usar uma. |
| 6 | Uma versão posterior (a fonte oficial ainda não informa o número) | A lista ao vivo do servidor | O `applyModelApiCode` rejeita, antes de compilar, C# fora de um subconjunto (`restrictionErrors:`): `foreach` é o único laço; sem `try`/`catch`, função local, lambda em variável ou `string.Format`. Código escrito assim roda também nas versões anteriores. |

Três ferramentas de leitura dependem do build, dentro desses perfis:
`getDataExposure` a partir do 11.55.94.65313, `getObjectByCompoundKey` a partir
do 11.55.97.65389 e `getReferrers` a partir do 11.55.99.65457. Sem
`getReferrers`, o agente diz que não conseguiu verificar o uso de um elemento,
nunca que nada o usa.

Fonte dos builds: `reference/contracts.md` na skill oficial
([no GitHub](https://github.com/OutSystems/outsystems11-mcp/blob/main/servicestudio-mcp-oml/reference/contracts.md)).
Para saber a sua versão, abra **Help > About** no Service Studio.

As skills deste repositório funcionam a partir da 11.55.91: antes da primeira
leitura, o agente diz qual perfil de ferramentas o servidor anuncia e se adapta
a ele.

### Trabalhando com 11.55.91 a 11.55.98

Nessas versões o agente não abre módulos e, se o servidor não anunciar
`startOmlEditSession`, toda leitura cria uma cópia temporária nova do módulo.
Para o agente não travar no meio da tarefa:

1. **Salve os módulos** antes do pedido. Uma aba com `*` tem alterações não
   salvas e deixa as leituras mais lentas.
2. **Abra todos os módulos que a tarefa vai ler**, inclusive produtores. Uma
   referência mostra só a assinatura do elemento: para ver como um bloco do
   BDDFramework funciona por dentro, o próprio BDDFramework precisa estar
   aberto. O agente lista esses módulos no início e pede de uma vez.
3. **Diga no pedido o que só você pode confirmar**, como a versão publicada no
   Service Center. Use o campo "Confirmações que só eu posso dar" do
   [modelo de pedido](usage.md#como-escrever-um-pedido).
4. **Uma leitura por vez.** O agente não dispara leituras em paralelo; se você
   vir `OML not found`, peça para ele repetir só aquela leitura.
5. **Escritas:** a skill oficial não detalha a escrita nessas versões. Faça a
   primeira escrita num módulo de teste e revise no Service Studio antes de
   usar em módulos de negócio.

### Situações que parecem erro de conexão

Estas situações parecem erro de conexão, mas não são:

- **Porta trocada.** `ConnectionRefused` ou `Failed to reconnect to
  servicestudio` quando o servidor está **Running**: o Service Studio está em
  outra porta. Veja [porta e ambiente](#porta-e-ambiente).

- **Pedido de aprovação esperando.** A primeira chamada fica parada até você
  aprovar o pedido na janela do Service Studio, que pode estar atrás de outras
  janelas.
- **Leituras em paralelo.** Logo depois de abrir o módulo, leituras simultâneas
  falham com `OML not found` ou `Could not find file '…-in.oml'`. Repetir a
  leitura sozinha resolve; as skills mandam o agente ler uma coisa por vez fora
  da sessão de edição.
- **Tempo esgotado.** `did not respond within` ou, no GitHub Copilot,
  `MCP error -32001: Request timed out`, com o Service Studio ocupado (diálogo
  aberto, Compare-and-Merge, compilação, módulo carregando). Pode acontecer até
  no `listApps`. As skills mandam o agente parar no primeiro, avisar uma vez e
  esperar você liberar o Service Studio. Se o tempo esgotou numa escrita (por
  exemplo, `startOmlEditSession`), a sessão de edição pode ter sido aberta
  mesmo sem resposta: o agente continua nela em vez de abrir outra.
- **Token pedido de novo.** Cada `createSessionToken` abre outra janela de
  aprovação. As skills mandam o agente pedir o token uma vez só e reaproveitá-lo
  na conversa inteira.
- **Consulta malformada.** `runQuery` com `-32602` e `The query is malformed:
  Schema is not configured correctly to fetch field…` é erro na consulta: ela
  pediu um campo que nem todo tipo de nó tem (por exemplo, `Label` em Start e
  End). As skills mandam o agente preferir as ferramentas de leitura
  específicas e, no `runQuery`, pedir só `Name` com `includeTypeName`.

## Só MCP, nunca terminal

O agente acessa o Service Studio **somente** pelas ferramentas MCP registradas
nele; se elas não funcionarem, ele para e pede para você conferir o Service
Studio. A skill oficial da OutSystems é a referência das ferramentas e da Model API,
mas parte do material dela mostra como chamar o servidor por shell e `curl`
(transporte HTTP), e os guias de setup sugerem `netstat` para achar a porta.
As skills deste repositório mandam o agente **não** seguir essas partes.

## 1. Ligar o servidor

1. Abra o módulo-alvo no Service Studio.
2. Escolha **Edit > MCP Server**. O nome do menu pode variar conforme a versão.
3. Inicie o servidor e confirme que o status está **Running**.
4. Copie o endereço exibido nessa janela. Ele tem este formato:

```text
http://127.0.0.1:<PORTA>/mcp
```

Troque `<PORTA>` pela porta que aparece no seu Service Studio. Normalmente é
`41820`, mas ela não é fixa: veja [porta e ambiente](#porta-e-ambiente).

### Porta e ambiente

Cada Service Studio aberto liga o seu próprio servidor MCP. Ele tenta a
`41820` e, se ela estiver ocupada (outro Service Studio aberto, uma sessão que
não fechou direito ou outro programa), usa a próxima livre, até 20 portas
adiante (referência `mcp-design-choices.md` da skill oficial). Com dois Service
Studio abertos, por exemplo um no DEV e outro no QA, quem abriu primeiro fica
com a `41820`; amanhã pode ser o contrário.

O agente fica ligado a **um** Service Studio por vez, pelo servidor
`servicestudio`. Para trabalhar no outro ambiente:

1. Copie o endereço da janela **Edit > MCP Server** (botão **Copy**) do Service
   Studio logado no ambiente que você quer e mande para o agente. Ele troca
   sozinho só a URL no arquivo de MCP dele, sem terminal.
2. Recarregue o agente e aprove a conexão de novo no Service Studio.
3. O agente diz em qual ambiente está (quando o servidor tem `searchApps`) e
   pede a sua confirmação antes da primeira alteração. Na 11.55.91 a 11.55.98
   sem `searchApps`, o MCP não informa o ambiente: confira você.

Para não precisar descobrir a porta toda vez, escolha uma porta fixa para cada
ambiente na janela **Edit > MCP Server** antes de ligar o servidor (por exemplo,
`41820` no DEV e `41821` no QA). Mesmo assim, o agente confirma o ambiente pelo
MCP, porque o número da porta não prova nada. No clone deste repositório, a URL
trocada aparece no `git status` do arquivo de MCP; ela não atrapalha o
`git pull`, a menos que o mesmo arquivo mude no repositório.

Se quiser saber quem ocupa uma porta, rode você mesmo no Windows
`netstat -ano | findstr :4182` e confira o PID no Gerenciador de Tarefas. Esse
comando é para você, não para o agente.

## 2. Registrar o endereço no agente

No clone deste repositório, Claude Code, Copilot no VS Code, Cursor e Kiro já
encontram o servidor `servicestudio`. Nos outros casos, use o arquivo pronto do
seu agente na [instalação por agente](agents.md#escolha-a-sua-configuração):
copie o arquivo em vez de digitar ou colar o JSON, porque colar trechos do chat
é a causa mais comum de arquivo quebrado. Se a porta no Service Studio não for
`41820`, troque só o número na URL, ou mande o endereço para o agente trocar. Depois recarregue o agente (no VS Code:
**Developer: Reload Window**) e aprove o servidor `servicestudio`.

- **Outros hosts com MCP (Gemini CLI, Kimi etc.):** use a configuração de
  servidores MCP do host; o [repositório oficial da OutSystems](https://github.com/OutSystems/outsystems11-mcp)
  tem guias por host.
- **Chat sem MCP:** cole as instruções da skill e envie evidências sanitizadas.
  O chat não consegue inspecionar o módulo aberto.

`127.0.0.1` é a máquina onde o cliente MCP roda. Um agente na nuvem ou remoto
não alcança o Service Studio do seu computador por esse endereço. Este guia não
recomenda expor o servidor local.

## 3. Aprovar e verificar

1. Inicie ou reinicie a sessão do agente, se o host pedir.
2. Se o Service Studio perguntar se o agente pode se conectar, aprove.
3. Peça ao agente:

```text
Use somente as ferramentas MCP do Service Studio que estão configuradas para
você. Não use PowerShell nem terminal. Liste os módulos abertos e acessíveis.
Módulo-alvo: [nome]. Leia esse módulo e resuma o que encontrou. Informe o nome
do módulo, a evidência inspecionada e qualquer falha de acesso ou de
identificação. Não altere, não faça merge e não publique nada.
```

4. Confira o nome e o conteúdo informados com o que aparece no Service Studio.
   Uma resposta genérica ou a simples afirmação de que as ferramentas existem
   não prova que o módulo foi lido.
5. Mande a sua demanda. Veja [como escrever um pedido](usage.md#como-escrever-um-pedido)
   se quiser dar mais contexto.

Para testar a leitura de uma Server Action específica, use o
[exemplo de leitura pelo MCP](../examples/mcp-read-server-action.md).

## Permissões e problemas

Para análise, peça ao agente que use só operações de leitura. Para edições,
revise as **Write permissions** do Service Studio e as mudanças propostas; o
Compare and Merge manual deixa você revisar as mudanças. Não mude essas
configurações para pular a revisão. Na documentação oficial, a leitura é GA e a
escrita no modelo é Beta. Confira as capacidades da versão instalada.

Merge não publica, e validação do modelo não prova comportamento em execução.

Se a conexão falhar, confira:

1. se o servidor está **Running** no Service Studio;
2. se o arquivo de configuração MCP é um JSON completo (compare com os
   [arquivos prontos](agents.md#escolha-a-sua-configuração)) e usa a mesma porta exibida;
3. se o agente tem suporte a MCP;
4. se a conexão foi aprovada no Service Studio;
5. se o módulo certo está aberto.

Tempo esgotado não é falha de conexão: veja
[situações que parecem erro de conexão](#situações-que-parecem-erro-de-conexão).

O agente não deve tentar diagnosticar a conexão pelo terminal. Se o MCP
continuar indisponível, peça uma análise manual com prints ou trechos
sanitizados; ela não deve ser apresentada como inspeção pelo MCP.

Documentação oficial: [Get started with OutSystems MCP](https://success.outsystems.com/documentation/11/outsystems_mcp/get_started_with_outsystems_mcp/).
