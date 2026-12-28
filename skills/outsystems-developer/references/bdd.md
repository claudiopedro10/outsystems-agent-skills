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

## Cenários no BDDFramework (O11)

Escreva o Gherkin na própria suíte: título no `BDDScenario` e o texto de Dado,
Quando e Então em cada `BDDStep`. Por exemplo:

```gherkin
Cenário: Adicionar produto ao carrinho
  Dado que existe um carrinho vazio
  E que o produto "Caneca" está disponível
  Quando adiciono o produto ao carrinho
  Então o carrinho tem 1 item
```

- Um comportamento e um só Quando por cenário; se precisar de outro, divida.
  Prefira de 3 a 5 passos, proporcionais à tarefa.
- Cada cenário fica num Web Block próprio. A lógica do passo fica na Screen
  Action dele e as asserções, no Então.
- Prepare e limpe dados com `SetupOrTeardownStep` e termine a tela de testes
  com `FinalResult`.

### Origem dos cenários: Excel ou direto na suíte

Se o pedido não disser, pergunte ao desenvolvedor qual das duas usar e se ele já
tem uma planilha:

- **Direto na suíte:** poucos casos, ou casos com passos diferentes.
- **Excel:** os mesmos passos com muitos dados, uma linha por caso.
  - Com planilha do desenvolvedor: siga o modelo dela, sem mudar colunas.
  - Sem planilha: crie uma, com identificador, descrição, entradas e resultado
    esperado, e mostre as colunas antes de montar a suíte.

Guarde a planilha em Resources da aplicação de teste. Se as ferramentas
disponíveis não conseguirem incluir o arquivo, entregue-o e peça ao
desenvolvedor para importar. Leia com Excel To Record List, numa Structure com
as mesmas colunas, e repita o Web Block do cenário para cada linha, com os
valores por parâmetro. Não coloque dados reais de pessoas ou de clientes na
planilha.

Fontes: [Cucumber BDD](https://cucumber.io/docs/bdd/), [Gherkin](https://cucumber.io/docs/gherkin/reference/), [OutSystems component testing](https://success.outsystems.com/documentation/11/testing_apps/component_testing/), [BDDFramework O11](https://www.outsystems.com/forge/component-overview/1201/bddframework-o11).
