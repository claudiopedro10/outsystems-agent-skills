# Atualizar a instalação

Use este guia quando o repositório ganhar uma versão nova e você já tiver as
skills instaladas. O `git pull` atualiza só a pasta `skills/` deste
repositório. O agente lê as **cópias instaladas** (por exemplo, em
`.github/skills` e no `AGENTS.md`), e elas só mudam quando você copia de novo.

## Prompt para colar no agente

Abra o agente no projeto onde as skills estão instaladas e cole:

```text
Atualize as skills OutSystems instaladas neste projeto. Use o terminal só para
atualizar o repositório e copiar arquivos; nunca para testar ou se conectar ao
MCP do Service Studio. Não faça commit nem push.

1. Atualize o repositório outsystems-agent-skills (este projeto, ou o clone
   usado na instalação):
   - rode git status; se houver alterações locais em arquivos do repositório,
     me mostre e não descarte nada;
   - rode git pull --ff-only. Se o pull recusar, pare e me mostre o motivo.

2. Substitua as pastas outsystems-* da sua pasta de skills (por exemplo
   .github/skills, .claude/skills, .agents/skills, .cursor/skills,
   .kiro/skills ou ~/.gemini/skills) pelas pastas de skills/ do repositório.
   Não mexa na pasta servicestudio-mcp-oml nem em outras skills.

3. No arquivo de regras que você lê em toda conversa (AGENTS.md, CLAUDE.md
   ou .github/copilot-instructions.md), substitua o bloco antigo de regras
   OutSystems pelo bloco atual da seção "Baixar a biblioteca" de
   docs/agents.md (as regras gerais e o bloco "MCP do Service Studio").
   Não altere o resto do arquivo.

4. Se você é o GitHub Copilot e não existe .github/copilot-instructions.md,
   me avise: vou baixar o arquivo oficial da OutSystems. Se existir, não mexa.

5. Não altere o arquivo de configuração MCP (.mcp.json, .vscode/mcp.json ou
   equivalente): ele pode ter a porta ou outro ajuste local.

6. Me mostre a lista do que mudou e peça para eu abrir uma sessão nova do
   agente (no VS Code: Developer: Reload Window).
```

## Depois de atualizar

Numa sessão nova, peça:

```text
Liste os módulos abertos e diga qual perfil de ferramentas o servidor
anuncia.
```

A resposta deve dizer o perfil, por exemplo `listApps` (Service Studio 11.55.91
a 11.55.98, sem `openModule`). Se disser, as regras novas estão ativas.

## Atualizar a skill oficial

A skill oficial `servicestudio-mcp-oml` vem de outro repositório. Para
atualizá-la, veja [Atualizar a skill oficial](service-studio-mcp.md#atualizar-a-skill-oficial).

## Se você instalou dentro do clone deste repositório

Os arquivos da instalação (`.github/`, `AGENTS.md`, backups como
`.mcp.json.bak`) aparecem no `git status` como não rastreados. Para o Git
ignorá-los só na sua máquina, sem mudar o `.gitignore` do repositório, rode no
PowerShell, na pasta do clone:

```powershell
Add-Content .git\info\exclude ".github/`nAGENTS.md`n.mcp.json.bak"
```

O arquivo `.git/info/exclude` vale só para o seu clone e não vai para o GitHub.
