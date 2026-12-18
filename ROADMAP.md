# Roadmap

## Disponível

- Uma skill de entrada para Investigar, Refatorar e Implementar, mais oito especialistas instalados juntos, incluindo a de front-end para apps Reactive Web (tema Classic ou novo tema da OutSystems UI 3.0) e a de SQL e DBA para Advanced SQL e Aggregates no O11.
- Documentação e skills em português do Brasil.
- Dois jeitos de começar: clonar e abrir a pasta no agente (o `AGENTS.md` escolhe a skill), ou o prompt que instala as skills, o `AGENTS.md` e o MCP em outro projeto.
- Cada regra num lugar só: regras comuns nas referências da `outsystems-developer`, lidas sob demanda; especialistas enxutas; teste que acusa parágrafos repetidos.
- Acesso ao Service Studio só pelo MCP, sem PowerShell ou terminal.
- Compatibilidade com o Service Studio a partir da 11.55.91: o agente identifica as ferramentas anunciadas, pede no início os módulos que precisa abertos, lê um módulo por vez e não trava a tarefa inteira pelo que o MCP não confirma.
- Registro do MCP feito pelo próprio agente no prompt de instalação, com `.mcp.json` na raiz (cópia do arquivo oficial da OutSystems, servidor `servicestudio`) e `.vscode/mcp.json` para o Copilot, ambos iguais aos do repositório oficial.
- Instalação e configuração MCP para Claude Code, Copilot (VS Code e CLI), Antigravity, Cursor, Kiro e Codex, com arquivos prontos copiados do repositório oficial e teste automático do formato de cada um.
- Guia de primeiro uso com modelo de pedido reutilizável.
- Instalação por agente, guia do MCP do Service Studio e uso manual em chat.
- Exemplos didáticos de investigação do modal de aprovação, leitura de Server Action e arquitetura.
- Critérios de manutenção e maturidade.
- Separação entre alvo, aplicação, módulos relacionados e acesso verificado.
- Verificações automáticas de metadados, links locais, configurações de MCP, regras principais e duplicidade.
- Casos de avaliação de comportamento e de roteamento, com status de execução explícito.

## Próximos passos propostos

- Rodar os casos de roteamento e de comportamento em agentes reais, em O11 e ODC.
- Skills de desempenho, testes, documentação e entrega.
- Mais exemplos de integrações, autorização e jornadas de usuário.
- Registro de compatibilidade de MCP e skills por agente e versão.

Os itens propostos não são funcionalidades entregues nem compromissos de entrega.
