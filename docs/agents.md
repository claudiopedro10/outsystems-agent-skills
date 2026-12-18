# Instalação e atualização por agente

Há dois jeitos de usar as skills (veja o [README](../README.md)):

- **Clonar e usar:** abra a pasta clonada no agente. O `AGENTS.md` da raiz já
  diz ao agente qual skill usar e onde estão as regras. Só os agentes que guardam
  o MCP numa configuração do usuário precisam do passo 3 abaixo.
- **Instalar em outro projeto:** o prompt do README manda o agente seguir a
  seção [Instalar em outro projeto](#instalar-em-outro-projeto). Você também pode
  seguir à mão.

Para acessar um módulo OutSystems 11, ligue o MCP Server no Service Studio; veja
o [guia do MCP](service-studio-mcp.md). O agente acessa o Service Studio
**somente pelas ferramentas MCP**, nunca por PowerShell ou terminal.

## Escolha a sua configuração

| Agente | Pasta de skills | Arquivo lido em toda conversa | MCP: arquivo pronto → destino | Como conferir |
| --- | --- | --- | --- | --- |
| Claude Code | `.claude/skills` | `CLAUDE.md` com a linha `@AGENTS.md` | [`.mcp.json`](../.mcp.json) → raiz do projeto | `/mcp` e `/outsystems-developer` |
| GitHub Copilot no VS Code | `.github/skills` | `.github/copilot-instructions.md` | [`.vscode/mcp.json`](../.vscode/mcp.json) → `.vscode/mcp.json` | Pedir para usar a skill no modo agente |
| GitHub Copilot CLI | Pasta do projeto | `AGENTS.md` | [`mcp/copilot-cli.mcp-config.json`](../mcp/copilot-cli.mcp-config.json) → `~/.copilot/mcp-config.json`, ou `/mcp add` | `/mcp` |
| Antigravity | `~/.gemini/skills` (global) | `AGENTS.md` | [`mcp/antigravity.mcp_config.json`](../mcp/antigravity.mcp_config.json) → `~/.gemini/config/mcp_config.json` | `/skills` |
| Cursor | `.cursor/skills` ou `.agents/skills` | `AGENTS.md` | [`.cursor/mcp.json`](../.cursor/mcp.json) → `.cursor/mcp.json` | Sessão nova; perguntar quais skills existem |
| Kiro | `.kiro/skills` ou `~/.kiro/skills` | `AGENTS.md` | [`.kiro/settings/mcp.json`](../.kiro/settings/mcp.json) → `.kiro/settings/mcp.json` | `/context show` e `/mcp` |
| Codex | `.agents/skills` | `AGENTS.md` | [`mcp/codex.config.toml`](../mcp/codex.config.toml) → `~/.codex/config.toml` | Sessão nova |
| Gemini CLI | `.gemini/skills` | `GEMINI.md` | Configuração do próprio Gemini CLI | `gemini skills list --all` |
| Kimi Code | `.agents/skills` | Conforme a documentação do Kimi Code | Configuração do próprio Kimi Code | `/skill:outsystems-developer` |
| DeepSeek Harness (dsh) | `.agents/skills` ou `~/.dsh/skills` | `AGENTS.md` | Bloco `insert` no `cordis.patch.yml` ([ver seção](#deepseek-harness-dsh)) | Ferramentas `mcp__servicestudio__*` |
| Chats sem skills | Colar as instruções | Não se aplica | Não se aplica | [Método manual](#método-manual-chats-sem-skills) |

Os arquivos de MCP deste repositório são cópias dos arquivos do
[repositório oficial da OutSystems](https://github.com/OutSystems/outsystems11-mcp)
e usam o servidor `servicestudio`. Cada agente usa um formato diferente: copie
ou junte o conteúdo, sem redigitar.

## Instalar em outro projeto

1. **Skills.** Copie todas as pastas de `skills/` para a pasta de skills do seu
   agente (tabela acima), sem mexer em outras skills. Clone também
   `https://github.com/OutSystems/outsystems11-mcp` numa pasta fora do projeto e
   copie a pasta `servicestudio-mcp-oml` para a mesma pasta de skills. Cursor e
   Kiro só leem skills ao abrir uma sessão nova.
2. **Arquivo lido em toda conversa.** Copie o [`AGENTS.md`](../AGENTS.md) deste
   repositório para a raiz do projeto. Se já existir um `AGENTS.md`, acrescente
   o conteúdo no fim, sem apagar o que está lá; se ele tiver um bloco antigo de
   regras OutSystems, troque esse bloco pelo conteúdo atual.
   - **Claude Code:** crie ou complete o `CLAUDE.md` da raiz com a linha
     `@AGENTS.md`.
   - **Copilot no VS Code:** em `.github/copilot-instructions.md`, acrescente
     a linha "Leia e siga o arquivo AGENTS.md da raiz do projeto." e, no fim, o
     conteúdo do `.github/copilot-instructions.md` do repositório oficial. Ele
     diz que a skill oficial fica em `servicestudio-mcp-oml/` na raiz: logo
     abaixo do título dele, acrescente uma linha com o caminho real (por
     exemplo, `.github/skills/servicestudio-mcp-oml`). Em conflito, vale a
     regra de não usar terminal para o MCP e as skills `outsystems-*`; diga o
     que juntou.
3. **MCP.** Use o endereço que o Service Studio mostra. O formato depende de qual
   agente **você é**, não do editor em que está rodando:
   - **Claude Code** (inclusive a extensão no VS Code): copie o
     [`.mcp.json`](../.mcp.json) para a raiz do projeto. Não use
     `.vscode/mcp.json`: o Claude Code não lê esse arquivo.
   - **Copilot no VS Code:** copie [`.vscode/mcp.json`](../.vscode/mcp.json).
   - **Antigravity:** junte o conteúdo em `~/.gemini/config/mcp_config.json`. A
     chave é **`serverUrl`**, não `url`: com `url` o Antigravity não conecta.
   - **Cursor:** copie [`.cursor/mcp.json`](../.cursor/mcp.json). Abra o Cursor
     na raiz do projeto.
   - **Kiro:** copie [`.kiro/settings/mcp.json`](../.kiro/settings/mcp.json) e
     use o agente padrão: um agente personalizado (`--agent`) não carrega
     skills nem o `AGENTS.md`.
   - **Codex** e **Copilot CLI:** junte o conteúdo no arquivo de configuração
     do usuário indicado na tabela.
   - **Outro agente:** o arquivo de MCP que a documentação dele indica, com o
     servidor `servicestudio`.

   Se o arquivo já existir, acrescente só o servidor `servicestudio`, sem apagar
   os outros. Se outro servidor já apontar para o mesmo endereço (por exemplo
   `outsystems`, de uma instalação anterior), pergunte antes de trocar: dois
   servidores para o mesmo Service Studio confundem o agente. Se a porta for
   outra, troque só a URL. Salve no disco, leia de novo e confira se é um JSON
   (ou TOML, no Codex) válido e completo. Diga qual agente você é e qual arquivo
   criou.

## Atualizar

O `git pull` atualiza só o clone. Numa instalação em outro projeto, o agente lê
as **cópias instaladas**, que só mudam quando você copia de novo. Abra o agente
no projeto onde as skills estão instaladas (ou no clone, se você usa o clone) e
cole:

```text
Atualize as skills OutSystems deste projeto. Use o terminal só para atualizar
os repositórios e copiar arquivos; nunca para testar ou se conectar ao MCP do
Service Studio. Não faça commit nem push.

1. Atualize o clone do outsystems-agent-skills (este projeto ou o clone usado
   na instalação): rode git status; se houver alterações locais em arquivos do
   repositório, me mostre e não descarte nada. Se existirem AGENTS.md,
   CLAUDE.md ou .github/copilot-instructions.md não rastreados (de uma
   instalação antiga dentro do clone), renomeie para .bak e me avise. Depois
   rode git pull --ff-only. Se o pull recusar, pare e me mostre o motivo.
2. Atualize o clone do outsystems11-mcp com git pull --ff-only, ou clone
   https://github.com/OutSystems/outsystems11-mcp numa pasta fora do projeto.
3. Se as skills estão instaladas numa pasta de skills, siga de novo os passos
   1 e 2 de "Instalar em outro projeto" do docs/agents.md, substituindo as
   pastas outsystems-* e servicestudio-mcp-oml e o bloco de regras OutSystems.
   Não mexa em outras skills nem no resto do arquivo de regras.
4. Não altere o arquivo de configuração MCP: ele pode ter a porta ou outro
   ajuste local.
5. Me mostre o que mudou e peça para eu abrir uma sessão nova do agente (no VS
   Code: Developer: Reload Window).
```

Numa sessão nova, peça "Liste os módulos abertos e diga qual perfil de
ferramentas o servidor anuncia". Se ele disser o perfil (por exemplo,
`listApps`), as regras novas estão ativas.

Para atualizar só a skill oficial: no clone do `outsystems11-mcp`, rode
`git pull --ff-only` e copie de novo a pasta `servicestudio-mcp-oml`. No Claude
Code, o script oficial faz a cópia:
`powershell -ExecutionPolicy Bypass -File scripts\install.ps1 -Source .` (ele só
instala em `~/.claude/skills`).

Para remover uma skill, apague a pasta instalada e abra uma sessão nova. Isso
não altera as suas aplicações OutSystems.

## Detalhes por agente

### Claude Code

Invoque com `/outsystems-developer` ou deixe o agente escolher. Instalações
pessoais usam `~/.claude/skills/`. No Claude no navegador, use o
[método manual](#método-manual-chats-sem-skills) ou o upload de skills
personalizadas, se a sua conta permitir.

### GitHub Copilot no VS Code

No modo agente, peça para usar `outsystems-developer`. Veja o
[guia de skills do GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills).
Uma skill disponível para o Copilot no GitHub não torna o Service Studio do seu
computador acessível a um agente na nuvem.

### Codex

Invoque com `$outsystems-developer`. O local pessoal é `~/.agents/skills/`. Um
erro de sintaxe no `~/.codex/config.toml` impede a conexão
([guia oficial](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/codex.md)).

### Gemini CLI

Revise o pedido de ativação da skill quando aparecer. O Gemini no navegador não
carrega pastas locais: use o método manual.

### Antigravity

As skills ficam só na pasta global `~/.gemini/skills/` (usada pelo IDE e pelo
CLI). O Antigravity lê o `AGENTS.md`, não o `CLAUDE.md`. O MCP também pode ser
colado em **MCP Servers > Manage MCP Servers > View raw config**
([guia oficial](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/antigravity.md)).

### Cursor e Kiro

Guias oficiais: [Cursor](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/cursor.md)
e [Kiro](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/kiro.md).
No Kiro, a skill do projeto tem prioridade sobre a global; rode o `kiro-cli` da
raiz do projeto.

### GitHub Copilot CLI

É o Copilot CLI agêntico (`copilot`), não a antiga extensão
`gh copilot suggest`, que não usa MCP
([guia oficial](https://github.com/OutSystems/outsystems11-mcp/blob/main/setup-docs/copilot-cli.md)).

Os guias oficiais sugerem `netstat` ou `lsof` quando a porta não responde. Isso
é para você conferir a porta, não para o agente.

### Kimi Code

Invoque com `/skill:outsystems-developer`. No Kimi chat, use o método manual.

### DeepSeek Harness (dsh)

Segundo a [documentação de skills dele](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md),
o dsh procura skills em `.agents/skills` na raiz do projeto e em
`~/.dsh/skills`, e lê o `AGENTS.md`. Aberto no clone deste repositório, ele
segue o `AGENTS.md` e lê as skills de `skills/`.

O MCP entra como um plugin `@deepseek-ai/dsh-mcp-client` dentro de um bloco
`insert` no arquivo de patch do perfil: `~/.dsh/profiles/desktop/cordis.patch.yml`
no app desktop, ou `~/.dsh/profiles/web/cordis.patch.yml` no navegador.
Acrescente no fim do arquivo, sem mexer nas outras entradas:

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
  entrada só ajusta um plugin que já existe, procurado pelo `id`; como
  `mcp-servicestudio` não existe, o servidor nunca é montado e a janela de
  aprovação nunca aparece no Service Studio.
- `toolCallTimeoutMs: 180000` dá tempo de aprovar a janela no Service Studio (o
  padrão é 60 segundos).
- Um plugin novo só entra depois de reiniciar o app. Feche o DeepSeek por
  completo, abra de novo e comece uma conversa nova.
- Na conversa nova, as ferramentas aparecem como
  `mcp__servicestudio__createSessionToken`, `mcp__servicestudio__getServerAction`
  e assim por diante.

### Método manual: chats sem skills

Vale para ChatGPT, Gemini web, Kimi chat, DeepSeek chat e outros:

1. Abra o `SKILL.md` escolhido (normalmente o da `outsystems-developer`) e as
   referências que ele indica para a tarefa.
2. Copie o texto para a conversa, ou anexe os arquivos, e diga: “Use estas
   instruções para a tarefa a seguir.”
3. Descreva a tarefa (veja [como escrever um pedido](usage.md#como-escrever-um-pedido))
   e envie as evidências sanitizadas.

Isso adiciona instruções à conversa. Não é uma instalação nativa e não garante
resultados iguais entre modelos. Sem MCP, o chat não inspeciona o módulo.

## Se o agente não encontrar a skill

Confira se a pasta tem o `SKILL.md`, se está no projeto certo e se você abriu
uma sessão nova. Pergunte qual arquivo de skill foi carregado. No clone, peça
para o agente ler o `AGENTS.md`.
