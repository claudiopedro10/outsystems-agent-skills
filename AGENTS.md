# Regras OutSystems para o agente

Se a tarefa for editar o repositório outsystems-agent-skills (skills, docs ou
testes), siga o [CONTRIBUTING.md](CONTRIBUTING.md) e ignore o resto deste
arquivo.

## Escolha a skill pelo pedido

| O pedido é... | Skill |
| --- | --- |
| bug, comportamento inesperado, refatoração, funcionalidade nova ou alterada, análise de módulo, ou não dá para saber a camada | `outsystems-developer` |
| escrever ou revisar Advanced SQL ou Aggregate, consulta lenta | `outsystems-sql-dba` |
| aparência, CSS, tema ou OutSystems UI de app Reactive Web | `outsystems-frontend` |
| dependências entre módulos, camadas, preparação para ODC, diagrama, mover módulo | `outsystems-architecture` |
| quem acessa o quê, credenciais, tokens, dados sensíveis | `outsystems-security` |
| incidente com várias causas possíveis, análise de logs | `outsystems-troubleshooting` |
| contrato ou falhas de integração externa (REST, SOAP, ERP) | `outsystems-foundation` |
| modelo de dados ou regra de domínio | `outsystems-core` |
| jornada e estados de tela (Screens, Blocks, loading, modal) | `outsystems-enduser` |

Diga em uma linha qual skill escolheu. Se as skills estiverem instaladas, use-a
pelo nome. Se não estiverem (por exemplo, você abriu o clone deste
repositório), leia `skills/<nome>/SKILL.md` e siga as instruções dele.

## Sempre

- Acesse o Service Studio **somente pelas ferramentas MCP**. Nunca use
  PowerShell nem terminal para testar ou se conectar ao MCP.
- Antes da primeira chamada MCP, leia
  `outsystems-developer/references/mcp-leitura.md` (na pasta de skills do agente
  ou em `skills/` deste repositório). Antes de alterar o módulo, leia também
  `mcp-edicao.md`, na mesma pasta.
- A skill oficial `servicestudio-mcp-oml` é referência das ferramentas MCP e da
  Model API; ela não escolhe a skill nem o fluxo. Em conflito, valem as skills
  `outsystems-*`.
- Nunca publique sem o desenvolvedor pedir.
