# Mover módulo ou entidade sem perder dados (O11)

Leia antes de propor tirar um módulo de uma aplicação, quebrar um ciclo
movendo elementos ou separar um módulo com entidades (CS, Core, Data). Mover
um módulo com entidades nunca é "código 0, tamanho P": envolve dados e, às
vezes, outro time.

## A regra

| Operação | O que acontece com os dados | Pode propor? |
|---|---|---|
| **Move to** do módulo inteiro para outra aplicação (tela da aplicação no Service Studio) | O módulo continua o mesmo, com a mesma key e as mesmas tabelas | Sim. É o caminho correto |
| Copiar e colar, ou recortar e colar, entidades para outro módulo | A plataforma cria entidades novas, com tabelas novas e vazias. Os dados ficam na tabela antiga | Só com um plano de migração aprovado pelo dev |
| **Clone** do módulo e depois Move to do clone | O clone é outro módulo, com outra key e tabelas novas e vazias | Nunca para "mover" um módulo com dados |
| Apagar o módulo ou a aplicação antiga depois de recriar | As tabelas antigas ficam órfãs; a limpeza do banco pode apagá-las | Nunca sem backup e confirmação do dev |

Quando a mudança envolver dados, prefira manter as entidades onde estão e
mover a lógica e as telas para outros módulos. Mova entidades só quando não
houver outra saída.

## O que o agente faz

O MCP do Service Studio não move módulos entre aplicações. O agente conduz o
dev, passo a passo, e não executa o Move to sozinho.

1. **Confirme o que vai mudar:** liste as entidades do módulo, os consumidores
   e as aplicações envolvidas. Marque como VERIFICADO, INFERIDO ou
   DESCONHECIDO.
2. **Escolha a operação:** se der para resolver com Move to do módulo inteiro,
   proponha só isso. Diga explicitamente para não copiar e colar, não recortar
   e colar e não clonar o módulo.
3. **Antes de mover:** peça ao dev para anotar a quantidade de registros das
   entidades principais e confirmar que existe backup do banco no ambiente.
4. **Mover:** explique o caminho do Move to (abrir a aplicação de origem no
   Service Studio, escolher o módulo, Move to, aplicação de destino). A
   aplicação de destino precisa existir antes.
5. **Depois de mover:** peça para publicar, conferir que a contagem de
   registros é a mesma, rodar o Code Quality e classificar o módulo no
   Discovery.
6. **Outro time:** se a aplicação de origem ou de destino for de outro time,
   registre que ele precisa concordar antes.

## Quando for preciso mover entidades

Monte o plano com o dev antes de qualquer alteração:

- a ordem das entidades, respeitando as chaves estrangeiras (primeiro as que
  não dependem de ninguém);
- como copiar os dados: um Timer que lê a entidade antiga e grava na nova, em
  lotes, ou um script SQL feito pelo DBA quando houver acesso ao banco;
- o que fazer com os Ids (manter ou remapear) e com as entidades que apontam
  para eles;
- a conferência: contagem e amostra de registros antes e depois;
- o rollback: manter as entidades antigas até a validação terminar e só
  apagar com a confirmação do dev.

## Ferramentas

Cite a origem de cada uma ao sugerir. Nenhuma ferramenta da Forge é obrigatória;
o dev e o time de plataforma decidem.

| Ferramenta | Origem | Para que serve | Cuidados |
|---|---|---|---|
| Move to (Service Studio) | Oficial da OutSystems, nativo | Mover o módulo inteiro de aplicação | Não move entidades entre módulos |
| Timer ou script SQL de migração | Oficial: recursos nativos da plataforma | Copiar dados de entidades antigas para novas | Exige plano, lotes e conferência |
| [Refactor](https://www.outsystems.com/forge/component-overview/496/refactor) | Comunidade (Francisco Menezes); sem selo de suporte da OutSystems | Mover entidades, roles e site properties entre módulos mantendo os dados | Usa APIs internas não documentadas da plataforma, que podem quebrar com atualizações; última versão de 2021. Teste primeiro fora de PRD |
| [Cool Data Mover](https://www.outsystems.com/forge/component-overview/5872/cool-data-mover) | Parceiro (CoolProfs); licença paga; sem selo de suporte da OutSystems | Copiar dados entre ambientes | Não é ferramenta para mover entidade entre módulos |

A OutSystems não tem um recurso nativo para mover uma entidade entre módulos
mantendo os dados. O pedido está aberto no Ideas desde 2010
([idea 72](https://www.outsystems.com/ideas/72/)).
