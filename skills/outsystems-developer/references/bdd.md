# Cenários de comportamento (BDD)

Vale para todas as skills `outsystems-*` quando a tarefa pedir cenários,
critérios de aceitação ou testes. Cada skill diz o que os seus cenários
precisam descrever.

Para mudanças de comportamento, levante exemplos concretos com o desenvolvedor
ou com o dono do negócio antes da implementação dependente. Reaproveite
requisitos e decisões já fornecidos. Resolva só as lacunas relevantes e mantenha
regras de negócio desconhecidas como perguntas. Escreva cenários curtos no
formato Dado/Quando/Então (Given/When/Then), na linguagem do domínio, com
resultados observáveis e mensuráveis. Escolha casos de sucesso, falha e limite
conforme o risco.

Verifique a infraestrutura de testes existente. Quando houver suporte e
autorização, implemente o cenário como teste antes da correção, confirme a
falha esperada, implemente o comportamento e rode de novo as verificações
relevantes. Separe falhas de infraestrutura de falhas de comportamento. Confira
dados de teste, isolamento e limpeza antes de testes com efeitos persistentes.

Para testes de componente no O11, avalie o BDDFramework disponível e os seus
limites por versão. Mantenha o código de teste numa aplicação de teste
dedicada, verifique o impacto nos contratos públicos e siga as restrições para
produção. Para jornadas no navegador ou para o ODC, use a ferramenta aplicável.
Texto Gherkin só vira automação com passos e asserções executáveis. Instalar
dependências, publicar e executar seguem a autorização da tarefa e as
capacidades das ferramentas.

Informe cada cenário como documentado, teste implementado e não executado,
aprovado, reprovado ou bloqueado (com o motivo). Indique as verificações
manuais e guarde o alvo, a revisão e a evidência. Validação do modelo ou merge
não prova sucesso em execução. Sem automação, entregue os cenários e a
verificação possível, com a lacuna restante. Guarde artefatos do projeto só no
espaço de trabalho autorizado.

Se o projeto usar o DevMode, siga as convenções dele para a implementação e
reaproveite o seu contexto de BDD e as evidências. Mantenha os cenários de
aceitação curtos e proporcionais à tarefa.

Fontes: [Cucumber BDD](https://cucumber.io/docs/bdd/), [Gherkin](https://cucumber.io/docs/gherkin/reference/), [OutSystems component testing](https://success.outsystems.com/documentation/11/testing_apps/component_testing/), [BDDFramework O11](https://www.outsystems.com/forge/component-overview/1201/bddframework-o11).
