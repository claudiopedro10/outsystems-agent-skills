# Instalação por agente

O jeito mais simples de instalar é colar o prompt da seção
[Como começar](../README.md#como-começar) do README: o próprio agente copia as
skills deste repositório e a skill oficial da OutSystems, confere o MCP e avisa quando estiver pronto. Este guia explica a
instalação manual, caso você prefira ou o agente não consiga fazer sozinho.

Documentação conferida em **6 de novembro de 2026**. Os procedimentos se baseiam
em [fontes oficiais](manutencao/sources.md); não foram executados em todos os produtos.

> [!IMPORTANT]
> Para acessar um módulo OutSystems 11, ligue o MCP Server no Service Studio,
> registre o endereço exibido no agente e confira a leitura do módulo aberto.
> Veja o [guia do MCP](service-studio-mcp.md). O agente deve acessar o Service
> Studio **somente pelas ferramentas MCP**, nunca por PowerShell ou terminal.
> Sem MCP, a análise manual com evidências fornecidas continua possível; o ODC
> tem orientação própria.

## Escolha a sua configuração

| Aplicativo | Onde colocar as skills | Arquivo lido em toda conversa | Configuração MCP pronta neste repositório | Como conferir |
| --- | --- | --- | --- | --- |
| Claude Code | Pasta `.claude/skills` | `CLAUDE.md` | [`.mcp.json`](../.mcp.json) → raiz do projeto | `/outsystems-developer` |
| GitHub Copilot no VS Code | Pasta `.github/skills` | `.github/copilot-instructions.md` | [`.vscode/mcp.json`](../.vscode/mcp.json) → `.vscode/mcp.json` | Pedir para usar a skill no modo agente |
| GitHub Copilot CLI | Pasta do projeto, junto do `AGENTS.md` | `AGENTS.md` (ou `.github/copilot-instructions.md`) | [`mcp/copilot-cli.mcp-config.json`](../mcp/copilot-cli.mcp-config.json) → arquivo de MCP do CLI, ou `/mcp add` | `/mcp` no CLI |
| Antigravity | Pasta global `~/.gemini/skills` | `AGENTS.md` | [`mcp/antigravity.mcp_config.json`](../mcp/antigravity.mcp_config.json) → `~/.gemini/config/mcp_config.json` (chave `serverUrl`) | `/skills` |
| Cursor | Pasta `.cursor/skills` ou `.agents/skills` | `AGENTS.md` | [`.cursor/mcp.json`](../.cursor/mcp.json) → `.cursor/mcp.json` | Sessão nova; perguntar quais skills existem |
| Kiro | Pasta `.kiro/skills` ou `~/.kiro/skills` | `AGENTS.md` | [`.kiro/settings/mcp.json`](../.kiro/settings/mcp.json) → `.kiro/settings/mcp.json` | `/context show` |
| Codex | Pasta `.agents/skills` | `AGENTS.md` | [`mcp/codex.config.toml`](../mcp/codex.config.toml) → `~/.codex/config.toml` | Disponível numa nova sessão |
| Gemini CLI | Pasta `.gemini/skills` | `GEMINI.md` | Configuração do próprio Gemini CLI | Lista e ativação de skills |
| Kimi Code | Pasta `.agents/skills` | Conforme a documentação do Kimi Code | Configuração do próprio Kimi Code | `/skill:outsystems-developer` |
| DeepSeek Harness (dsh) | Pasta `.agents/skills` ou `~/.dsh/skills` | `AGENTS.md` | Bloco `insert` no `cordis.patch.yml` do perfil ([ver seção](#deepseek-harness-dsh)) | Conversa nova com as ferramentas `mcp__servicestudio__*` |
| DeepSeek chat | Colar as instruções da skill | Não se aplica | Não se aplica | Confirmar que recebeu o contexto |
| Outros chats | Colar ou anexar as instruções | Não se aplica | Não se aplica | Confirmar que recebeu o arquivo ou texto |

Os arquivos de configuração MCP deste repositório são cópias dos arquivos do
[repositório oficial da OutSystems](https://github.com/OutSystems/outsystems11-mcp)
(pasta `mcp/`, `.cursor/` e `.kiro/`). Copie ou junte o conteúdo, sem redigitar:
cada agente usa um formato diferente. O host usa o endereço e a porta exibidos
no seu Service Studio; esta biblioteca não conecta nada automaticamente.

**Por que o arquivo lido em toda conversa importa:** a skill é aberta quando o
agente decide que precisa dela. As regras do MCP (uma leitura por vez, pedir os
módulos no início, não travar a tarefa) precisam valer desde a primeira chamada,
por isso também vão no arquivo de instruções sempre ativo.

Em cada pedido, use **Módulo-alvo** para o escopo pretendido e **Módulos
abertos** só para o acesso verificado pelo MCP. Aplicação e Módulos relacionados
são contexto opcional, não prova de acesso. Use o [modelo de pedido](request-template.md)
quando a tarefa precisar de mais contexto.

Instale todas as pastas de `skills/` e também a pasta `servicestudio-mcp-oml`
do [repositório oficial da OutSystems](https://github.com/OutSystems/outsystems11-mcp).
A `outsystems-developer` é a porta de entrada e escolhe sozinha o fluxo; os
especialistas são consultados quando necessário; a skill oficial é a referência
das ferramentas MCP e da Model API.

## Baixar a biblioteca

Baixe o repositório em **Code > Download ZIP** no GitHub e extraia. Quem usa Git
pode rodar:

```sh
git clone https://github.com/claudiopedro10/outsystems-agent-skills.git
git clone https://github.com/OutSystems/outsystems11-mcp.git
```

A biblioteca baixada é a origem. O seu projeto de trabalho é onde o agente vai
usar as skills. Copie as pastas completas de skills da origem para o destino
descrito abaixo. Não sobrescreva uma skill existente sem revisá-la.

Para que o agente use a skill certa em toda sessão, adicione ao arquivo de
instruções do projeto (`AGENTS.md`, `CLAUDE.md` ou equivalente):

```text
Para qualquer tarefa OutSystems, use a skill outsystems-developer como ponto de
entrada. A skill oficial servicestudio-mcp-oml serve só como referência de como
usar as ferramentas MCP e a Model API; não a use para escolher o fluxo da
tarefa. Acesse o Service Studio somente pelas ferramentas MCP; nunca use
PowerShell nem terminal para testar ou se conectar ao MCP. Se a skill oficial e
as skills outsystems-* entrarem em conflito, vale a regra de não usar terminal e
o fluxo da outsystems-developer.

MCP do Service Studio (funciona a partir da 11.55.91):
1. Antes da primeira leitura, veja quais ferramentas o servidor anuncia e diga
   em uma linha qual é o perfil: listApps (11.55.91 a 11.55.98, sem
   openModule); listOpenModules sem openModule (11.55.98 build 65437 ou mais
   recente); ou listOpenModules com openModule (11.55.99 ou mais recente).
   Nunca chame nem procure uma ferramenta que o servidor não anuncia.
2. Sem openModule, liste no início todos os módulos que a tarefa vai precisar
   ler (inclusive produtores, como o BDDFramework) e peça de uma vez para eu
   abri-los e salvá-los. Linhas com isReference: true não são módulos abertos.
3. Fora de uma sessão de edição (e sempre, se ela não existir), faça uma
   leitura MCP por vez (exceto getReferrers e getDataExposure). Se falhar com "OML not found" ou "Could not find file
   '…-in.oml'", repita só essa leitura, sozinha.
4. Prefira as ferramentas específicas (getServerAction, getScreenTraditional,
   getWebBlockTraditional, getDataModel etc.). Use runQuery só quando nenhuma
   servir: em Nodes, peça apenas Name, com executionOptions.includeTypeName:
   true. Erro -32602 é consulta malformada, não falha de conexão: simplifique
   ou troque de ferramenta, sem repetir a mesma consulta.
   Antes de apagar ou renomear, use getReferrers; vazio cobre só este módulo
   (um elemento Public pode ser usado por outros). Para auditar o que chega
   ao navegador, use getDataExposure com includeServerSide: true. Com uma
   compound key, use getObjectByCompoundKey. Nenhuma das três recebe
   includeJson. getReferrers e getDataExposure leem o módulo aberto, não a
   cópia da sessão de edição: rode-as antes de editar ou depois do omlMerge.
   Sem getReferrers (antes da 11.55.99.65457), diga que o uso não pôde ser
   verificado, nunca que nada usa o elemento.
   Quem criou ou alterou um elemento: só o runQuery devolve CreatedBy,
   LastModifiedBy e LastModifiedDate (em Nodes, por fragmento: ... on
   WebScreen { Name LastModifiedBy }); nunca use o lastChangedBy do
   searchApps. Propriedade de site secreta (contrato 3): a leitura omite o
   valor padrão e o omlMerge nunca o aplica (devolve merged: true e cita a
   propriedade na message): diga que o valor é definido no Service Center e
   nunca desmarque Is secret para defini-lo.
5. O que o MCP não confirma (versão publicada no Service Center, comportamento
   em execução, implementação de módulo fechado): pergunte tudo no início,
   numa única lista. Sem resposta, continue o trabalho reversível que não
   depende disso, sem publicar, e entregue com as pendências marcadas. Não
   trave a tarefa inteira por algo que afeta só uma parte.
6. Escritas: se o servidor não anunciar startOmlEditSession, siga a descrição
   ao vivo das ferramentas de escrita e não invente o fluxo do contrato 2 ou
   mais novo. No applyModelApiCode, escreva C# simples: foreach como único
   laço, sem for/while/do, try/catch, função local, lambda em variável ou
   string.Format (use interpolação). O contrato 6 rejeita o resto com
   restrictionErrors, que não é falha de conexão.
   Nunca publique sem eu pedir.
7. Token: chame createSessionToken uma única vez, no início, e reaproveite o
   mesmo token depois de tempo esgotado ou reconexão; nunca peça outro na
   mesma conversa. Envie sessionToken em toda chamada, inclusive em
   omlPublish, omlRefreshReferences e getRoleExceptions, mesmo sem estar no
   schema. Toda ferramenta, exceto listApps e listOpenModules, recebe os
   argumentos dentro de input: { "input": { ... }, "sessionToken": "..." }.
8. Tempo esgotado (MCP error -32001, Request timed out, did not respond
   within), mesmo no listApps, não é falha de conexão. Pare na primeira vez:
   nenhuma chamada nova, nenhuma repetição por conta própria e um único aviso
   curto com a ferramenta e o que ficou pendente; peça para eu conferir se o
   Service Studio está ocupado (janela aberta, Compare-and-Merge, aprovação,
   salvar, compilação) e espere. Se estourou numa escrita
   (startOmlEditSession, applyModelApiCode, omlMerge, endOmlEditSession), ela
   pode ter sido concluída: na retomada, se startOmlEditSession responder que
   a sessão já está aberta, continue nela; releia antes de reaplicar; nunca
   descarte sem eu pedir. Se um omlMerge ficou sem resposta (no Claude Code,
   uma revisão com mais de 300 s), pergunte se eu aceitei o merge antes de
   repetir. Depois que eu confirmar, repita uma vez só.
9. Skill oficial ausente (servicestudio-mcp-oml): instale sozinho, clonando
   https://github.com/OutSystems/outsystems11-mcp numa pasta fora do projeto e
   copiando a pasta servicestudio-mcp-oml para a pasta de skills. Nunca use
   outro endereço. Sem conseguir clonar, siga sem ela e mostre o erro real das
   chamadas da Model API que falharem.
```

No GitHub Copilot, copie também o arquivo
[`.github/copilot-instructions.md`](https://github.com/OutSystems/outsystems11-mcp/blob/main/.github/copilot-instructions.md)
do repositório oficial para `.github/copilot-instructions.md` do seu projeto. O
[guia oficial do Copilot no VS Code](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/copilot-vscode.md)
diz que esse arquivo entra em toda conversa do workspace. Assim as regras
oficiais das ferramentas MCP (contrato, leituras sequenciais, módulos abertos)
valem sempre, e não só quando o Copilot decide abrir a skill. Se o arquivo já
existir, junte o conteúdo em vez de sobrescrever.

O arquivo oficial diz que a skill fica em `servicestudio-mcp-oml/`, na raiz do
projeto. Se ela estiver em `.github/skills/servicestudio-mcp-oml`, acrescente
uma linha logo abaixo do título dizendo isso, para o Copilot encontrar as
referências da skill.

## Codex

Copie as pastas de `skills/` para `.agents/skills/` no seu projeto:

```text
seu-projeto/
  .agents/
    skills/
      outsystems-developer/
        SKILL.md
        references/
          layout-de-fluxo.md
      outsystems-core/
        SKILL.md
      ...
      servicestudio-mcp-oml/
        SKILL.md
```

Abra uma nova sessão do Codex no projeto e mande:

```text
Use $outsystems-developer. Refatore a validação duplicada e preserve os dois
contratos públicos. Me dê o plano.
Plataforma: OutSystems 11.
Confirme a conexão MCP com o Service Studio e o módulo aberto.
Use as ferramentas de leitura; informe qualquer falta de acesso. Não edite nem publique.
[Adicione o seu contexto e as evidências.]
```

O local pessoal documentado é `~/.agents/skills/`. Aqui, `~` é a pasta do seu
usuário. Num ambiente remoto, a pasta precisa existir onde o Codex roda.

O Codex lê o `AGENTS.md` do projeto em toda sessão: cole lá o bloco de regras.
Para o MCP, junte o conteúdo de [`mcp/codex.config.toml`](../mcp/codex.config.toml)
em `~/.codex/config.toml`, como no
[guia oficial para o Codex](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/codex.md).
Um erro de sintaxe TOML impede a conexão.

## GitHub Copilot no VS Code

Copie as pastas completas das skills para `.github/skills/` no seu repositório
de trabalho. No modo agente, peça ao Copilot para usar `outsystems-developer` e
descreva a tarefa. Veja o [guia de skills do GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
para descoberta e clientes suportados.

Registre o endereço do MCP do Service Studio nas configurações de MCP do VS
Code. Uma skill disponível para o Copilot no GitHub não torna o Service Studio
do seu computador acessível a um agente na nuvem.

## Claude Code

Copie as pastas das skills para `.claude/skills/` no seu projeto:

```text
.claude/skills/outsystems-developer/SKILL.md
```

Inicie uma sessão no projeto e mande:

```text
/outsystems-developer
O modal de aprovação continua aberto depois do sucesso. Encontre a causa.
Plataforma: OutSystems 11.
Confirme a conexão MCP com o Service Studio e o módulo aberto.
Use só ferramentas de leitura; informe qualquer falta de acesso.
[Adicione o seu contexto e as evidências.]
```

Instalações pessoais usam `~/.claude/skills/`. Uma instalação local do Claude
Code não deixa a skill disponível automaticamente no navegador ou na nuvem.

### Claude no navegador

Use o método manual abaixo. Se a sua conta permitir skills personalizadas, siga
as instruções oficiais de upload e empacotamento da Anthropic, citadas nas
[fontes](manutencao/sources.md).

## Gemini CLI

Copie as pastas das skills para `.gemini/skills/` no seu projeto:

```text
.gemini/skills/outsystems-developer/SKILL.md
```

Inicie uma sessão e peça:

```text
Use a skill outsystems-developer para desenhar um filtro de pedidos pendentes
nesta tela.
Plataforma: OutSystems 11.
Confirme a conexão MCP com o Service Studio e o módulo aberto, se disponível.
[Adicione o seu contexto e as evidências.]
```

Use `gemini skills list --all` para conferir a descoberta. Revise o pedido de
ativação quando aparecer. O Gemini no navegador não carrega pastas locais; use o
método manual.

## Antigravity

Segundo o [guia oficial da OutSystems para o Antigravity](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/antigravity.md):

1. **Skills:** copie as pastas para a pasta **global** `~/.gemini/skills/`
   (usada pelo IDE e pelo CLI), uma pasta por skill:
   `~/.gemini/skills/outsystems-developer/SKILL.md`. O guia oficial não documenta
   uma pasta de skills dentro do projeto para o Antigravity.
2. **Regras sempre ativas:** o Antigravity lê o `AGENTS.md` da raiz do projeto
   como instrução de sistema. Cole lá o bloco de regras da seção
   [Baixar a biblioteca](#baixar-a-biblioteca). Ele não lê o `CLAUDE.md`.
3. **MCP:** junte o conteúdo de
   [`mcp/antigravity.mcp_config.json`](../mcp/antigravity.mcp_config.json) em
   `~/.gemini/config/mcp_config.json`, o arquivo único do Antigravity 2.0, do IDE
   e do CLI. A chave é **`serverUrl`**, não `url`: com `url` o servidor não
   conecta. Também dá para colar a entrada em **MCP Servers > Manage MCP
   Servers > View raw config**.
4. **Conferir:** `/skills` lista `outsystems-developer` e
   `servicestudio-mcp-oml`, e o servidor `servicestudio` aparece conectado.

## Cursor

Segundo o [guia oficial para o Cursor](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/cursor.md):

1. **Skills:** `.cursor/skills/` ou `.agents/skills/` no projeto (a segunda é a
   mesma pasta do Codex).
2. **Regras sempre ativas:** `AGENTS.md` na raiz do projeto.
3. **MCP:** copie [`.cursor/mcp.json`](../.cursor/mcp.json) para
   `.cursor/mcp.json` do projeto (ou junte em `~/.cursor/mcp.json`). Abra o
   Cursor na raiz do projeto: aberto numa pasta acima ou abaixo, ele não encontra
   o arquivo.
4. **Sessão nova:** o Cursor só lê as skills ao iniciar uma conversa.

## Kiro

Segundo o [guia oficial para o Kiro](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/kiro.md):

1. **Skills:** `.kiro/skills/` no projeto ou `~/.kiro/skills/` global, sempre
   como `<nome>/SKILL.md`. A skill do projeto tem prioridade sobre a global.
2. **Regras sempre ativas:** `AGENTS.md` na raiz, sempre incluído.
3. **MCP:** copie [`.kiro/settings/mcp.json`](../.kiro/settings/mcp.json) para
   `.kiro/settings/mcp.json` do projeto (ou junte em
   `~/.kiro/settings/mcp.json`). Rode o `kiro-cli` da raiz do projeto.
4. **Use o agente padrão:** um agente personalizado (`--agent`) não carrega
   skills nem o `AGENTS.md`.
5. **Conferir:** sessão nova, `/context show` e `/mcp`.

## GitHub Copilot CLI

Segundo o [guia oficial para o Copilot CLI](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/copilot-cli.md):

1. **Regras sempre ativas:** `AGENTS.md` (principal) ou
   `.github/copilot-instructions.md`, no diretório onde você abre o `copilot`.
   Mantenha as pastas das skills no mesmo projeto.
2. **MCP:** `/mcp add` dentro do CLI, ou junte o conteúdo de
   [`mcp/copilot-cli.mcp-config.json`](../mcp/copilot-cli.mcp-config.json) no
   arquivo de MCP do CLI (normalmente `~/.copilot/mcp-config.json`).
3. **Conferir:** `/mcp` mostra `servicestudio` conectado.
4. É o Copilot CLI agêntico (`copilot`), não a antiga extensão
   `gh copilot suggest`, que não usa MCP.

Os guias oficiais sugerem `netstat` ou `lsof` quando a porta não responde. Isso
é para você conferir a porta, não para o agente: ele continua sem usar terminal
para o MCP.

## Kimi Code

Copie as pastas das skills para `.agents/skills/` no seu projeto, um dos locais
de descoberta documentados do Kimi Code:

```text
.agents/skills/outsystems-developer/SKILL.md
```

Inicie uma nova sessão e mande:

```text
/skill:outsystems-developer Proponha uma refatoração da regra duplicada abaixo.
Confirme a conexão MCP com o Service Studio e o módulo aberto, se disponível.
```

Adicione a plataforma, o contexto e as evidências. Se a sua versão for
diferente, consulte a documentação oficial de descoberta. No Kimi chat, use o
método manual.

## DeepSeek chat

Para o DeepSeek chat no navegador, o método documentado é o **uso manual**. Cole o
`SKILL.md` escolhido na conversa e depois mande o pedido.

Esse método não precisa de chave de API. Se você usa um modelo DeepSeek por
outro cliente ou pela API, o acesso a arquivos e o carregamento de skills
dependem desse cliente. Para o agente DeepSeek Harness, veja a
[seção dele](#deepseek-harness-dsh).

## DeepSeek Harness (dsh)

O DeepSeek Harness é o agente do DeepSeek com app desktop e web. Segundo a
[documentação de skills dele](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md),
ele procura skills em `.agents/skills` na raiz do projeto (a pasta mais próxima
que tem `.git`) e em `~/.dsh/skills`, e percebe uma skill nova sem reiniciar.

1. **Skills:** copie as pastas de `skills/` e a pasta `servicestudio-mcp-oml`
   do oficial para `.agents/skills/` do projeto de trabalho, ou para
   `~/.dsh/skills/` se quiser em todos os projetos. Abra no DeepSeek o projeto de
   trabalho, não a pasta deste repositório: aqui as skills ficam em `skills/`,
   onde o DeepSeek não procura, e a skill oficial não vem junto.
2. **Regras sempre ativas:** grave o bloco da seção
   [Baixar a biblioteca](#baixar-a-biblioteca) no `AGENTS.md` da raiz do
   projeto. Numa conversa nova, pergunte quais regras do MCP ele segue para
   confirmar que o arquivo foi lido.
3. **MCP:** o servidor entra como um plugin `@deepseek-ai/dsh-mcp-client`
   dentro de um bloco `insert` no arquivo de patch do perfil:
   `~/.dsh/profiles/desktop/cordis.patch.yml` no app desktop, ou
   `~/.dsh/profiles/web/cordis.patch.yml` no navegador. Acrescente no fim do
   arquivo, sem mexer nas outras entradas:

   ```yaml
   - insert:
       - id: mcp-servicestudio
         name: "@deepseek-ai/dsh-mcp-client"
         config:
           serverName: servicestudio
           transport: streamable-http
           url: http://127.0.0.1:41820/mcp
           toolCallTimeoutMs: 180000
   ```

   - **Não ponha a entrada solta no topo do arquivo, sem o `insert`.** Ali, cada
     entrada só ajusta um plugin que já existe, procurado pelo `id`. Como
     `mcp-servicestudio` não existe, o servidor nunca é montado e a janela de
     aprovação nunca aparece no Service Studio.
   - `toolCallTimeoutMs: 180000` dá tempo de aprovar a janela no Service Studio
     (o padrão é 60 segundos).
   - Use o endereço e a porta exibidos no seu Service Studio.
   - Um plugin novo só entra depois de reiniciar o app. Feche o DeepSeek por
     completo, abra de novo e comece uma conversa nova.
4. **Conferir:** na conversa nova, as ferramentas aparecem como
   `mcp__servicestudio__createSessionToken`, `mcp__servicestudio__getServerAction`
   e assim por diante. Quando o agente chamar o `createSessionToken`, aprove a
   janela no Service Studio, que pode abrir atrás de outras janelas.

## Método manual: ChatGPT, Gemini web, Kimi chat e outros assistentes

1. Abra o `SKILL.md` escolhido (normalmente o da `outsystems-developer`).
2. Copie o texto completo para a conversa, ou anexe o arquivo se for possível.
3. Diga: “Use estas instruções para a tarefa a seguir.”
4. Descreva a tarefa ou use o [modelo de pedido](request-template.md).
5. Envie as evidências de que o assistente precisar.

Exemplo:

```text
Use a skill OutSystems Developer anexada.
Vou descrever um modal de aprovação que continua aberto depois do sucesso.
Se o seu cliente tiver o MCP do Service Studio configurado, confirme o módulo
aberto e use as ferramentas de leitura, nunca o terminal. Se não tiver, peça
evidências sanitizadas.
Use primeiro o que estiver disponível; peça só a evidência que faltar antes de
escolher uma causa.
[Cole o modelo de pedido preenchido.]
```

Isso adiciona instruções à conversa. Não é uma instalação nativa e não garante
resultados iguais entre modelos.

## Se o assistente não encontrar a skill

Confira se a pasta tem o `SKILL.md`, se está no projeto certo e se você abriu
uma nova sessão. Pergunte qual arquivo de skill foi carregado. Se o aplicativo
não consegue ler arquivos locais, cole as instruções manualmente.

## Atualizar ou remover

Para atualizar, use o prompt de [Atualizar a instalação](atualizar-instalacao.md).

Atualize a biblioteca baixada, revise as diferenças e copie de novo as skills,
substituindo as pastas antigas. Atualize também a skill oficial: no clone do
`outsystems11-mcp`, rode `git pull` e depois
`scripts/install.ps1 -Source .` (ou `scripts/install.sh`). O passo a passo
completo está no [README](../README.md#já-usa-este-repositório-atualize-assim).
Para remover uma skill, apague a pasta instalada e abra uma nova sessão. Isso não
altera as suas aplicações OutSystems.
