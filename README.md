# OutSystems Agent Skills

**Investigue bugs, refatore e implemente mudanças em OutSystems 11 com um agente de IA.**

O agente lê o módulo aberto no Service Studio pelo MCP, escolhe sozinho a skill
certa para cada pedido, começa o trabalho e pergunta quando faltar informação.
Funciona com Claude Code, GitHub Copilot, Codex, Cursor, Kiro, Antigravity,
Gemini, Kimi, DeepSeek e outros agentes com skills e MCP.

## Antes de começar: o Service Studio

1. Abra o módulo no Service Studio (11.55.91 ou mais recente) e salve. Da
   11.55.91 à 11.55.98 o agente não consegue abrir módulos: abra você mesmo
   todos os que a tarefa precisar. Veja as
   [versões do Service Studio](docs/service-studio-mcp.md#versão-do-servidor-o-contrato-mcp).
2. Ligue o servidor em **Edit > MCP Server** e confira o endereço. Normalmente é
   `http://127.0.0.1:41820/mcp`; com outro Service Studio aberto, a porta muda.
   Veja [porta e ambiente](docs/service-studio-mcp.md#porta-e-ambiente).

## Opção 1: clonar e usar

```sh
git clone https://github.com/claudiopedro10/outsystems-agent-skills.git
```

Abra a pasta clonada no seu agente e mande a demanda. O `AGENTS.md` da raiz
(lido também pelo `CLAUDE.md` e pelo Copilot) diz ao agente qual skill usar.

- **Claude Code, Copilot no VS Code, Cursor e Kiro** já encontram o MCP pelos
  arquivos deste repositório. Na primeira vez, aprove o servidor `servicestudio`
  no agente e a conexão na janela do Service Studio.
- **Codex, Antigravity e Copilot CLI** guardam o MCP numa configuração do
  usuário: faça uma vez o passo de MCP da [instalação por agente](docs/agents.md#escolha-a-sua-configuração).
- Se a porta no Service Studio não for `41820`, mande o endereço da janela para
  o agente: ele troca só a URL no arquivo de MCP dele.
- A skill oficial da OutSystems, `servicestudio-mcp-oml`, é instalada pelo
  próprio agente na primeira tarefa, a partir do
  [repositório oficial](https://github.com/OutSystems/outsystems11-mcp).

## Opção 2: instalar em outro projeto

Cole no agente, aberto no seu projeto (troque o endereço se o seu for outro):

```text
Endereço do MCP Server (Service Studio > Edit > MCP Server):
http://127.0.0.1:41820/mcp

Instale as skills OutSystems de
https://github.com/claudiopedro10/outsystems-agent-skills neste projeto.
Use o terminal só para baixar e copiar arquivos; nunca para testar ou se
conectar ao MCP.

1. Clone o repositório numa pasta fora deste projeto (se já existir um clone,
   rode git pull --ff-only nele).
2. Siga a seção "Instalar em outro projeto" do docs/agents.md desse clone,
   para o agente que VOCÊ é. Se um arquivo ou skill já existir, me pergunte
   antes de sobrescrever.
3. Se você não tinha as ferramentas MCP do Service Studio antes, pare e me
   peça para reiniciar a sessão e aprovar o servidor "servicestudio". Quando
   eu responder "continue", siga.
4. Confirme o acesso só pelas ferramentas MCP: liste os módulos abertos e diga
   qual perfil de ferramentas o servidor anuncia. Se falhar, pare e me peça
   para conferir o Service Studio.
5. Responda: "Pronto, pode mandar a demanda: módulo, ação ou tela e o que
   precisa ser feito."
```

Já usa e quer atualizar? Use o [prompt de atualização](docs/agents.md#atualizar).

## Mande a demanda

```text
Módulo: PurchaseOrders_UI
Tela e ação: OrderDetails / SubmitApproval
O que fazer: depois de aprovar, o modal não fecha e o loading continua.
```

Você não precisa saber em qual camada está o problema nem qual skill usar. Veja
o [primeiro uso](docs/usage.md) para pedidos maiores.

## Skills

| Skill | Para |
| --- | --- |
| [outsystems-developer](skills/outsystems-developer/SKILL.md) | Porta de entrada: bug, refatoração e funcionalidade (Investigar, Refatorar, Implementar). Guarda as regras comuns. |
| [outsystems-sql-dba](skills/outsystems-sql-dba/SKILL.md) | Advanced SQL e Aggregates: estrutura, desempenho e segurança |
| [outsystems-frontend](skills/outsystems-frontend/SKILL.md) | Visual de apps Reactive Web: tema, CSS, OutSystems UI |
| [outsystems-architecture](skills/outsystems-architecture/SKILL.md) | Camadas e dependências, preparação para ODC, diagrama draw.io, mover módulo sem perder dados |
| [outsystems-security](skills/outsystems-security/SKILL.md) | Autenticação, autorização e dados sensíveis |
| [outsystems-troubleshooting](skills/outsystems-troubleshooting/SKILL.md) | Investigação com logs e várias hipóteses |
| [outsystems-foundation](skills/outsystems-foundation/SKILL.md) | Integrações externas: contratos, timeouts e retries |
| [outsystems-core](skills/outsystems-core/SKILL.md) | Entidades e regras de negócio |
| [outsystems-enduser](skills/outsystems-enduser/SKILL.md) | Screens, Blocks, jornadas e estados de tela |

Pedido especializado vai direto à skill especialista; o resto passa pela
`outsystems-developer`. Cada regra existe num lugar só: as regras comuns
(MCP, edição, layout dos fluxos, comentários, Code Quality, BDD) ficam em
[`skills/outsystems-developer/references`](skills/outsystems-developer/references/),
e o agente lê só o que a tarefa precisa.

## O que esperar do agente

- Acessa o módulo **somente pelo MCP do Service Studio**, nunca por PowerShell
  ou terminal. Se o MCP falhar, para e pede para você conferir.
- Separa o que verificou do que está supondo (VERIFICADO, INFERIDO,
  DESCONHECIDO).
- Pergunta antes de usar um valor fixo sem origem, um limite de consulta
  (`Max. Records`) ou uma `Site Property`, e explica por quê.
- Organiza o layout e comenta as actions que cria ou altera.
- Não publica sem você pedir. A escrita pelo MCP ainda é Beta: confira as
  mudanças no Compare and Merge antes de aceitar.

## Sem MCP

Cole o conteúdo de [outsystems-developer](skills/outsystems-developer/SKILL.md)
num chat, descreva a tarefa e envie prints ou trechos sanitizados. O agente
analisa só o que você mandou. Para ODC, use a documentação e as ferramentas do
ODC.

## Documentação

- [Primeiro uso e como escrever um pedido](docs/usage.md)
- [Conectar o MCP do Service Studio](docs/service-studio-mcp.md)
- [Instalação e atualização por agente](docs/agents.md)
- [Papéis de agentes e mapa de leitura (opcional)](docs/papeis-de-agentes.md)
- Exemplos: [implementação segura ponta a ponta](examples/fluxo-implementacao-segura.md),
  [modal que não fecha](examples/loading-and-modal.md),
  [ler uma Server Action pelo MCP](examples/mcp-read-server-action.md),
  [revisão de arquitetura](examples/architecture-review.md)
- Manutenção: [estrutura das skills](docs/manutencao/skill-design.md),
  [avaliação](docs/manutencao/evaluation.md),
  [fontes oficiais](docs/manutencao/sources.md), [roadmap](ROADMAP.md),
  [contribuir](CONTRIBUTING.md), [segurança](SECURITY.md)

## Status, acesso e licença

Os testes automáticos cobrem estrutura, links, configurações de MCP e a
presença das regras principais; eles não provam as decisões do modelo nem o
comportamento no OutSystems. Testes ao vivo em O11 e ODC ainda estão pendentes.

Documentação e skills em português do Brasil, com os nomes técnicos do
OutSystems em inglês. Você pode ler, baixar e usar as skills; contribuições
são por pull request, só de colaboradores convidados, sempre com revisão. Veja
[como contribuir](CONTRIBUTING.md).

Licença [MIT](LICENSE). Projeto independente da comunidade, sem afiliação ou
endosso da OutSystems ou dos fornecedores de IA. Os nomes de produtos pertencem
aos seus donos.
