---
name: outsystems-sql-dba
description: "Escrita e revisão especializada de SQL no OutSystems 11 (Advanced SQL e Aggregates sobre SQL Server): estrutura com CTE, documentação no próprio SQL, desempenho (consultas SARGable, índices, EXISTS), segurança (parâmetros, Expand Inline, dados pessoais) e valores fixos sem origem. Use quando o pedido for escrever, revisar ou explicar o desempenho de uma consulta. Adapta explicitamente para ODC. Para bugs, refatorações e funcionalidades do dia a dia, use outsystems-developer, que aciona esta skill quando precisa."
---

# SQL e DBA

## Antes de começar

As regras comuns ficam na skill `outsystems-developer`, que é instalada junto.
Leia só o que a tarefa precisa:

| Quando | Leia |
| --- | --- |
| Sempre, antes de começar | [contexto, evidências e entrega](../outsystems-developer/references/contexto-e-entrega.md) |
| Antes da primeira chamada MCP | [MCP: conexão e leitura](../outsystems-developer/references/mcp-leitura.md) |
| Antes de alterar o módulo | [MCP: edição](../outsystems-developer/references/mcp-edicao.md) (layout, comentários e Code Quality) |
| A tarefa pede cenários ou testes | [BDD](../outsystems-developer/references/bdd.md) |

Se a tarefa virar correção de bug, refatoração ou funcionalidade fora desta
especialidade, passe para a `outsystems-developer` com o que já apurou.

## Escopo

Esta skill cobre Advanced SQL e Aggregates do O11 sobre SQL Server. No ODC o
banco é PostgreSQL e não há SQL entre aplicações: não transfira as regras de
sintaxe, índices ou dicas de consulta automaticamente; diga o que muda. Plano
de execução, volume e índices reais só ficam VERIFICADOS com evidência do
ambiente. Consistência vale mais que gosto: na dúvida, siga o padrão já usado
no módulo.

## Procedimento

Leia cada consulta com a ferramenta específica (`getServerAction` para o
Advanced SQL, a leitura do Aggregate para filtros e joins), um elemento por
vez. Nunca copie para a resposta Test Values com dados reais. Revise na ordem
abaixo e registre cada item como atendido, achado ou não verificado.

### 1. Estrutura

1. Use CTEs nomeadas para tudo que seria repetido; consultas seguintes usam o
   alias da CTE, sem refazer joins e filtros.
2. Ordem das CTEs: fontes e filtros base, depois regras de negócio, depois o
   resultado. Um propósito por CTE e nome que diz o que contém
   (`ActiveContracts`, nunca `t1`).
3. `SELECT` final só com as colunas usadas; nada de `SELECT *` nem
   `{Entity}.*` sem necessidade.
4. Joins explícitos (`INNER JOIN` / `LEFT JOIN ... ON`). Condição de junção no
   `ON`, regra de negócio no `WHERE`; filtros do lado opcional de um
   `LEFT JOIN` ficam no `ON`.
5. Alias curtos e consistentes por entidade e prefixo em toda coluna.
6. Palavras-chave em maiúsculas, uma cláusula por linha, até 120 caracteres.
7. `UNION ALL` quando não há duplicata possível; `UNION` só com motivo.

### 2. Documentação no próprio SQL

1. Cabeçalho em comentário: objetivo, requisito de origem, parâmetros e o que
   retorna.
2. Um comentário por CTE com a regra de negócio (o porquê), não o que a
   sintaxe já diz.
3. Valor fixo (status, minutos, limites) segue a
   [regra do valor fixo](../outsystems-developer/references/padroes-code-quality.md#regra-do-valor-fixo-número-mágico), também em
   filtros de Aggregate e expressões de data como `AddMinutes(..., -20)`.
   Literal só com origem registrada, citada no comentário.
4. Description da consulta e dos parâmetros preenchidas; Test Values com
   dados fictícios.
5. Comentários seguros em Advanced SQL (O11): há ocorrência real de quebra
   de consulta com apóstrofo (`'`) dentro de comentário. Como medida
   preventiva e conservadora (não um levantamento completo do parser), adote
   as restrições abaixo:
   - Use apenas comentário de bloco (`/* ... */`); nunca comentário de linha
     com `--`.
   - No conteúdo entre os delimitadores, use só letras ASCII sem acento
     (`A-Z`, `a-z`), números (`0-9`), espaço, quebra de linha e
     `. , : ( ) - _`. Não use apóstrofo (`'`), aspas (`"`), acentos, outros
     caracteres especiais nem as sequências `--`, `/*` e `*/` dentro do
     bloco.
   - Cite entidades e atributos sem `{ }` e `[ ]` (por exemplo,
     `entidade Order` ou `Order_Item`) e parâmetros sem `@` (por exemplo,
     `o parametro MinAmount`, nunca `@MinAmount`).
   - Comentário novo ou alterado fora dessas regras é achado; não exija
     reescrever SQL antigo só por isso.

   Exemplo errado (`--`, apóstrofo, `@` e acento):

   ```sql
   -- Pedidos com valor >= @MinAmount
   /* Não incluir valor abaixo do mínimo (como '0') */
   SELECT {Order}.[Id]
   FROM {Order}
   WHERE {Order}.[Amount] >= @MinAmount
   ```

   Exemplo certo:

   ```sql
   /* Pedidos com valor maior ou igual ao parametro MinAmount. */
   SELECT {Order}.[Id]
   FROM {Order}
   WHERE {Order}.[Amount] >= @MinAmount
   ```

### 3. Desempenho (SQL Server)

1. Predicados SARGable: nada de função sobre coluna indexada no `WHERE` ou no
   `ON` (`WHERE o.CreatedOn >= @Start`, não `CAST(o.CreatedOn AS DATE)`).
2. `EXISTS` / `NOT EXISTS` para testar existência; evite `IN (subconsulta)`
   grande e `NOT IN` com coluna que aceita NULL.
3. Filtre cedo, na CTE base, inclusive `IsDeleted = 0` onde existir.
4. Índices: liste os usados; proponha índice novo só com evidência (plano ou
   volume), no módulo dono da entidade.
5. Nunca consulta dentro de For Each: uma consulta em lote.
6. Evite consulta que depende do resultado de outra na mesma action (padrão
   de Code Quality "Sequence of connected Aggregates"); prefira um Aggregate
   com join e entregue a
   [prova de equivalência](../outsystems-developer/references/padroes-code-quality.md#consulta-encadeada-e-prova-de-equivalência).
7. Existência: `List.Empty`. Contagem: consulta própria e simples (padrão
   "Inefficient query count").
8. `DISTINCT` só quando a duplicata é esperada e explicada; prefira corrigir
   o join.
9. Max. Records: pergunte ao desenvolvedor como limitar a consulta e diga
   por quê (por exemplo, o limite de exibição da tela). Sem limite só com
   decisão dele, documentada na `Description`.
10. Sem `WITH (NOLOCK)` sem decisão registrada (leitura suja).

### 4. Segurança

1. Parâmetros tipados e `Expand Inline = No`. Inline só com
   `BuildSafe_InClauseIntegerList` ou `EncodeSql` e justificativa.
2. Mínimo de colunas com dado pessoal; nada de dado pessoal em log, exceção
   ou Test Values.
3. Entidades de outros módulos só para leitura; escrita pelas actions do
   módulo dono.
4. Tela que dispara ou baixa o resultado verifica a role no servidor.

Fontes: [Advanced SQL (O11)](https://success.outsystems.com/documentation/11/reference/outsystems_language/data/sql/), [Code analysis patterns (O11)](https://success.outsystems.com/documentation/11/monitoring_and_troubleshooting_apps/manage_technical_debt/code_analysis_patterns/), [dbt: How we style our SQL](https://docs.getdbt.com/best-practices/how-we-style/2-how-we-style-our-sql), [GitLab SQL Style Guide](https://handbook.gitlab.com/handbook/enterprise-data/platform/sql-style-guide/), [SQLFluff rules](https://docs.sqlfluff.com/en/stable/reference/rules.html).

## Cenários (BDD)

Descreva o resultado esperado da consulta com dados concretos: conjunto vazio, um registro, duplicatas possíveis, valores nulos, limites de data e o volume esperado. Siga o método em
[BDD](../outsystems-developer/references/bdd.md).

## Entrega

Relatório de revisão com a contagem por bloco e os achados:

`Estrutura x/7 · Documentação x/5 · Performance x/10 · Segurança x/4`

| Linha | Problema | Correção | Status |
| --- | --- | --- | --- |

Liste também todos os valores fixos do SQL e dos filtros de Aggregate (linha,
valor, origem); valor sem origem é achado. Termine com o veredito
**APROVADO** ou **AJUSTAR** e o que ficou sem verificar (por exemplo, plano
de execução não lido).

## Exemplo de pedido

> Revise o Advanced SQL da Server Action GetOrdersByStatus no módulo
> Orders_CS. Quero saber se ele usa índice, se tem risco de SQL injection e
> se algum valor fixo precisa virar parâmetro.
