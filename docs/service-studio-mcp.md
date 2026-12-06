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
- As skills deste repositório e a skill oficial `servicestudio-mcp-oml`
  instaladas no agente. O jeito mais simples é colar o prompt da seção
  [Como começar](../README.md#como-começar) do README, que instala as duas.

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
| 3 | A próxima versão do Service Studio (a versão será acrescentada quando for lançada) | As mesmas ferramentas do contrato 2 | Propriedades de site secretas: a leitura omite o valor padrão e o `omlMerge` nunca o aplica; o valor é definido no Service Center. No contrato 2 ou 1, a leitura devolve esse valor: nunca o repasse. |

Três ferramentas de leitura dependem do build, dentro desses perfis:
`getDataExposure` a partir do 11.55.94.65313, `getObjectByCompoundKey` a partir
do 11.55.97.65389 e `getReferrers` a partir do 11.55.99.65457. Sem
`getReferrers`, o agente diz que não conseguiu verificar o uso de um elemento,
nunca que nada o usa.

Fonte dos builds: `reference/contracts.md` na skill oficial
([no GitHub](https://github.com/OutSystems/outsystems11-mcp/blob/main/servicestudio-mcp-oml/reference/contracts.md)).
Para saber a sua versão, abra **Help > About** no Service Studio.

As skills deste repositório funcionam a partir da 11.55.91. Antes da primeira
leitura, o agente diz qual perfil de ferramentas o servidor anuncia e se adapta
a ele; ele nunca chama uma ferramenta que o servidor não anuncia. Quando o servidor
fala um contrato mais novo que o da skill oficial instalada, o agente avisa e
oferece atualizar; ele só atualiza se você concordar. Detalhes: `reference/contracts.md`
na skill oficial.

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
   [modelo de pedido](request-template.md).
4. **Uma leitura por vez.** O agente não dispara leituras em paralelo; se você
   vir `OML not found`, peça para ele repetir só aquela leitura.
5. **Escritas:** a skill oficial não detalha a escrita nessas versões. Faça a
   primeira escrita num módulo de teste e revise no Service Studio antes de
   usar em módulos de negócio.

No GitHub Copilot, copie também o `.github/copilot-instructions.md` do
repositório oficial para o seu projeto, como explica a
[instalação por agente](agents.md#escolha-a-sua-configuração). Ele entra em
toda conversa e traz as regras oficiais sobre contratos e leituras.

### Situações que parecem erro de conexão

Quatro situações parecem erro de conexão, mas não são:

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

## Atualizar a skill oficial

A skill oficial muda com frequência. O jeito mais simples é o prompt de
[Atualizar a instalação](atualizar-instalacao.md), que atualiza as skills
deste repositório e a oficial em qualquer agente.

À mão, no clone do repositório oficial:

```powershell
cd <pasta>\outsystems11-mcp
git pull --ff-only
```

Depois, copie a pasta `servicestudio-mcp-oml` para a pasta de skills do seu
agente, substituindo a antiga. No **Claude Code**, o script oficial faz isso:
`powershell -ExecutionPolicy Bypass -File scripts\install.ps1 -Source .`. O
script instala só em `~/.claude/skills`; no Copilot, no Antigravity e nos
outros agentes, copie a pasta. No Copilot no VS Code, copie também o
`.github/copilot-instructions.md` oficial. Abra uma sessão nova do agente
depois.

## Regra principal: só MCP, nunca terminal

O agente acessa o Service Studio **somente** pelas ferramentas MCP registradas
nele. Ele nunca deve usar PowerShell, cmd, bash, curl, `Invoke-WebRequest`,
`netstat`, scripts ou varredura de portas para testar, descobrir ou se conectar
ao MCP. Se as ferramentas MCP não funcionarem, ele para e pede para você
conferir o Service Studio. Essa regra já está em todas as skills.

A skill oficial da OutSystems é a referência das ferramentas e da Model API,
mas parte do material dela mostra como chamar o servidor por shell e `curl`
(transporte HTTP), e os guias de setup sugerem `netstat` para achar a porta.
As skills deste repositório e a regra do AGENTS.md mandam o agente **não**
seguir essas partes: em conflito, vale a regra de não usar terminal.

## 1. Ligar o servidor

1. Abra o módulo-alvo no Service Studio.
2. Escolha **Edit > MCP Server**. O nome do menu pode variar conforme a versão.
3. Inicie o servidor e confirme que o status está **Running**.
4. Copie o endereço exibido nessa janela. Ele tem este formato:

```text
http://127.0.0.1:<PORTA>/mcp
```

Troque `<PORTA>` pela porta que aparece no seu Service Studio. Por exemplo,
pode aparecer `41820`, mas a porta não é fixa. Se você mudar a porta, atualize
também a configuração do agente.

## 2. Registrar o endereço no agente

O jeito mais simples é deixar o agente fazer isso: o prompt da seção
[Como começar](../README.md#como-começar) traz o endereço na primeira linha e
manda o agente criar o arquivo de configuração com o JSON certo. Na primeira
vez, ele para e pede para você reiniciar a sessão e aprovar o servidor; depois
responda "continue".

Se preferir registrar à mão, **copie o arquivo pronto** em vez de digitar ou
colar o JSON. Colar trechos do chat é a causa mais comum de arquivo quebrado
(falta o começo `{"mcpServers": {...` e o agente não encontra o servidor).

| Agente | Arquivo pronto neste repositório | Onde colocar no projeto |
| --- | --- | --- |
| Claude Code | [`.mcp.json`](../.mcp.json) (cópia do arquivo oficial da OutSystems) | `.mcp.json` na raiz |
| GitHub Copilot no VS Code | [`.vscode/mcp.json`](../.vscode/mcp.json) (cópia do arquivo oficial) | `.vscode/mcp.json` |
| GitHub Copilot CLI | [`mcp/copilot-cli.mcp-config.json`](../mcp/copilot-cli.mcp-config.json) | Arquivo de MCP do CLI (normalmente `~/.copilot/mcp-config.json`) ou `/mcp add` |
| Antigravity | [`mcp/antigravity.mcp_config.json`](../mcp/antigravity.mcp_config.json) | `~/.gemini/config/mcp_config.json` (chave `serverUrl`, não `url`) |
| Cursor | [`.cursor/mcp.json`](../.cursor/mcp.json) | `.cursor/mcp.json` |
| Kiro | [`.kiro/settings/mcp.json`](../.kiro/settings/mcp.json) | `.kiro/settings/mcp.json` |
| Codex | [`mcp/codex.config.toml`](../mcp/codex.config.toml) | `~/.codex/config.toml` |

Todos são cópias dos arquivos oficiais da OutSystems. Cada agente usa um
formato próprio; detalhes por agente na [instalação por agente](agents.md#escolha-a-sua-configuração).

O Claude Code dentro do VS Code continua sendo Claude Code: ele usa `.mcp.json`
na raiz, não `.vscode/mcp.json`. Salve o arquivo antes de recarregar.

Se a porta no Service Studio não for `41820`, troque só o número no `url`.
Depois recarregue o agente (no VS Code: **Developer: Reload Window**) e aprove o
servidor `servicestudio`. No Claude Code, `/mcp` deve mostrar `servicestudio`
como **Connected**.

O nome `servicestudio` é o mesmo do repositório oficial e das mensagens de erro
da skill oficial. Não registre um segundo servidor com outro nome (por exemplo
`outsystems`) para o mesmo endereço: o agente passa a ver ferramentas
duplicadas.

- **Outros hosts com MCP (Gemini CLI, Kimi etc.):** use a configuração de
  servidores MCP do host. O [repositório oficial da OutSystems](https://github.com/OutSystems/outsystems11-mcp)
  tem guias de configuração por host. Esses guias são para você, não para o
  agente.
- **DeepSeek, ChatGPT ou outra interface:** o suporte depende do cliente, da
  versão e da conta, não só do nome do modelo. Confira se o cliente consegue se
  conectar a um servidor MCP.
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
5. Mande a sua demanda. A skill [outsystems-developer](../skills/outsystems-developer/SKILL.md)
   escolhe o fluxo. Use o [modelo de pedido](request-template.md) se quiser dar
   mais contexto.

Para testar a leitura de uma Server Action específica, use o
[exemplo de leitura pelo MCP](../examples/mcp-read-server-action.md).

## Autoria das alterações feitas pelo agente

No Service Studio, qualquer alteração num nó, action ou outro elemento passa a
ficar no nome do usuário logado. Quando a alteração é feita pelo agente, pela
Model API, os campos de auditoria do elemento (`CreatedBy`, `LastModifiedBy`,
`LastModifiedDate`, `LastMergedBy`, `LastMergedDate`) podem ser escritos pelo
código do agente. O AI Mentor e os débitos técnicos usam essa autoria.

Se um agente copiar esses campos de outro elemento ou preencher com um nome que
encontrou no módulo, a alteração fica no nome de outra pessoa, inclusive de
quem já saiu da equipe. As skills proíbem isso: o agente nunca escreve nesses
campos com nomes encontrados, não copia auditoria ao duplicar elementos e, depois
de escrever, confere o `LastModifiedBy`. Se não for você, ele avisa e só ajusta
com o usuário do Service Studio que você informar na conversa.

A publicação em si (versão do módulo no LifeTime) é registrada pelo Service
Studio com o usuário logado; o agente não altera isso.

## Identidade do módulo e acesso

No [modelo de pedido](request-template.md), separe o módulo-alvo dos módulos
abertos verificados, da aplicação e dos módulos relacionados. Um inventário
pode incluir referências carregadas; isso não prova que cada provedor esteja
aberto ou legível. Confirme cada módulo necessário para a tarefa.

Quando as ferramentas identificam módulos só pelo nome, pode não ser possível
distinguir ambientes. Se a identidade estiver ambígua, o agente deve confirmar
o alvo com você antes de uma operação dependente. Não deduza o ambiente por um
nome ou sufixo.

## Permissões e problemas

Para análise, peça ao agente que use só operações de leitura. Para edições,
revise as **Write permissions** do Service Studio e as mudanças propostas; o
Compare and Merge manual deixa você revisar as mudanças. Não mude essas
configurações para pular a revisão. Na documentação oficial, a leitura é GA e a
escrita no modelo é Beta. Confira as capacidades da versão instalada.

Uma edição pode existir primeiro só num modelo preparado (staged). Em edições
autorizadas, o agente deve conferir o resultado do merge, ler de novo os
elementos afetados e as mensagens de validação e informar separadamente o que
ficou preparado, o que entrou no módulo, o que foi publicado e o que foi testado
em execução. Merge não publica, e validação do modelo não prova comportamento
em execução. Publique só com autorização explícita.

Se a conexão falhar, confira:

1. se o servidor está **Running** no Service Studio;
2. se o arquivo de configuração MCP é um JSON completo (compare com os
   [arquivos prontos](#2-registrar-o-endereço-no-agente)) e usa a mesma porta exibida;
3. se o agente tem suporte a MCP;
4. se a conexão foi aprovada no Service Studio;
5. se o módulo certo está aberto.

Se uma chamada demora até estourar o tempo (`did not respond within 120s` ou
`MCP error -32001: Request timed out`), mesmo que seja a listagem de módulos,
o problema não é a conexão. Confira se o
Service Studio está ocupado (diálogo aberto, publicação ou compilação em
andamento, módulo sem salvar) e peça para o agente repetir uma vez. Se
continuar, mande o trecho (SQL, fluxo ou print) para ele analisar sem essa
leitura.

O agente não deve tentar diagnosticar a conexão pelo terminal. Se o MCP
continuar indisponível, peça uma análise manual com prints ou trechos
sanitizados; ela não deve ser apresentada como inspeção pelo MCP.

Documentação oficial: [Get started with OutSystems MCP](https://success.outsystems.com/documentation/11/outsystems_mcp/get_started_with_outsystems_mcp/).
