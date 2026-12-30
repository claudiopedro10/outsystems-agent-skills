# Papéis de agentes (opcional)

Este guia é para quem quer dividir uma tarefa entre mais de um agente ou mais de
uma conversa, por exemplo um agente que só lê o módulo e outro que edita. Não é
obrigatório: um agente só, com o [`AGENTS.md`](../AGENTS.md), já escolhe a skill
e segue o fluxo.

O guia não cria regras. Cada papel só diz o que ler; as regras continuam nas
skills e no `AGENTS.md`. Se o guia e uma skill parecerem dizer coisas
diferentes, vale a skill, e o guia deve ser corrigido.

O texto é neutro de propósito: o repositório não traz um arquivo de agente por
ferramenta. Monte o papel no formato do seu agente (instrução do projeto,
subagente ou primeira mensagem da conversa) copiando só a lista do que ele lê.

Cada agente adicional pode aumentar o consumo de tokens (os pedaços de texto
que o modelo lê e gera a cada chamada), porque relê o pedido, as skills e as
evidências. Use papéis quando a tarefa for grande ou quando uma revisão
independente valer esse custo.

## Papéis sugeridos

| Papel | Faz | Altera o módulo? | Começa por |
| --- | --- | --- | --- |
| Analista | Lê o módulo, investiga, avalia camadas e escreve a spec quando pedida | Não | `outsystems-developer` ou `outsystems-architecture` |
| Implementador | Aplica a mudança autorizada | Sim, como diz [MCP: edição](../skills/outsystems-developer/references/mcp-edicao.md) | `outsystems-developer` |
| Revisor de SQL | Revisa Advanced SQL e Aggregates | Não | `outsystems-sql-dba` |
| Revisor de qualidade | Confere Code Quality, segurança e cenários de teste | Não | [padrões do Code Quality](../skills/outsystems-developer/references/padroes-code-quality.md), `outsystems-security`, [BDD](../skills/outsystems-developer/references/bdd.md) |
| Investigador | Compara hipóteses com logs num incidente | Não | `outsystems-troubleshooting` |

Para passar o trabalho de um papel a outro, siga o que enviar na delegação em
[prints e delegação](../skills/outsystems-developer/references/prints-e-delegacao.md).
Começar cada papel numa conversa nova, passando só esse recorte, pode reduzir o
contexto reenviado.

### Conversa nova e passagem de trabalho (sugestão)

Nas ferramentas em que cada chamada reenvia a conversa inteira, como as do
teste descrito em [O que já foi medido](#o-que-já-foi-medido), uma conversa
longa pesa mais que as skills lidas. Uma conversa nova, por outro lado, relê o
pedido e as evidências, e isso também custa. O teste sugere este arranjo:

- **Ao trocar de conversa,** a nova pode começar só pelo recorte descrito
  acima, por exemplo guardado num arquivo junto das evidências.
- **Implementador:** uma etapa por conversa (por exemplo, editar um módulo
  numa conversa e outro módulo na seguinte). Na simulação, foi onde a troca de conversa
  mais economizaria.
- **Revisor:** uma conversa nova por tarefa, não por rodada. Nas rodadas
  seguintes da mesma tarefa, ele pode revisar só o que mudou. Reler todas as
  evidências a cada rodada pode custar mais do que manter a conversa.

### Coordenação e teto de rodadas (sugestão)

Quando a tarefa usa mais de um agente, duas práticas ajudam a reduzir
retrabalho e estouro de contexto:

- **Coordenador separado da análise técnica:** quando um agente apenas
  orquestra os papéis (escopo, delegação e consolidação), evite fazer a
  análise técnica, a escrita de SQL ou a montagem de testes na conversa do
  coordenador. Concentrar esse trabalho na coordenação infla o contexto dela e
  contorna as skills especialistas carregadas nos papéis de análise.
- **Teto de rodadas de revisão:** recomenda-se um teto prático de até 2
  rodadas entre autor e revisor por artefato para evitar ciclos longos; se
  ainda houver pendência, junte os pontos em aberto e decida com o
  desenvolvedor.

## Mapa de leitura por tipo de tarefa

O mapa diz o que ler antes de começar, conforme o tipo de tarefa. Além dele,
leia a skill do assunto (tabela do `AGENTS.md`). O mapa cita títulos, não
números de linha, para continuar valendo quando os arquivos mudarem.

Duas sugestões ao usar o mapa:

- **Peça de uma vez todas as seções necessárias de um arquivo.** No teste, ler
  uma seção por chamada multiplicou as chamadas, e a revisão ficou mais cara que
  ler os arquivos inteiros.
- **Na dúvida, leia mais.** Se um título não for encontrado, se a tarefa mudar
  de tipo no meio do caminho ou se uma regra citada remeter a outra parte, leia
  o arquivo inteiro.

A skill oficial
[`servicestudio-mcp-oml`](https://github.com/OutSystems/outsystems11-mcp/blob/main/servicestudio-mcp-oml/SKILL.md)
é grande e está em inglês: os títulos abaixo estão como aparecem nela
(conferidos em 28/12/2026). Se um título mudar num sync, procure o mais parecido
e atualize este mapa.

### Ler: análise ou investigação, sem alterar o módulo

- **Neste repositório:** [contexto, evidências e entrega](../skills/outsystems-developer/references/contexto-e-entrega.md)
  e, antes da primeira chamada MCP, [MCP: conexão e leitura](../skills/outsystems-developer/references/mcp-leitura.md).
  No papel de investigação ou análise de incidente, carregue só o mínimo:
  `outsystems-troubleshooting`, a skill especialista do ponto investigado
  quando precisar (por exemplo, `outsystems-sql-dba` quando houver SQL) e as
  referências acima.
- **Skill oficial:** "0. Contract check, session token and argument envelope",
  "0.1 Choosing the module: `eSpaceName`, opening and closing",
  "2. Reading before writing", "4.1 Module style support" e "9. Security caveat".
  Na seção 2, leia junto
  [MCP: conexão e leitura](../skills/outsystems-developer/references/mcp-leitura.md);
  o `AGENTS.md` diz qual vale em conflito.
- **Não precisa:** MCP: edição, layout de fluxo, padrões do Code Quality
  (deixe para revisão ou implementação) e as seções de escrita da skill
  oficial.

### Revisar: conferir uma spec, uma mudança ou um SQL, sem alterar o módulo

- **Neste repositório:** [contexto, evidências e entrega](../skills/outsystems-developer/references/contexto-e-entrega.md);
  a skill especialista do assunto;
  [porte da mudança e revisão](../skills/outsystems-developer/references/mcp-edicao.md#porte-da-mudança-e-revisão),
  para saber o que conferir; nos padrões do Code Quality,
  [regra do valor fixo](../skills/outsystems-developer/references/padroes-code-quality.md#regra-do-valor-fixo-número-mágico),
  [como usar numa tarefa](../skills/outsystems-developer/references/padroes-code-quality.md#como-usar-numa-tarefa),
  [consulta encadeada e prova de equivalência](../skills/outsystems-developer/references/padroes-code-quality.md#consulta-encadeada-e-prova-de-equivalência)
  (quando houver `Aggregate` ou `Advanced SQL`) e só a categoria tocada
  (Arquitetura, Desempenho, Segurança ou Manutenção).
- **Evidência e MCP:** se o diff, a spec ou o trecho de SQL bastarem, a revisão
  não precisa do MCP nem da skill oficial. Se precisar consultar o módulo, leia
  também a parte de MCP em Ler (incluindo a subseção "Who changed it:
  per-element audit fields", dentro de "2. Reading before writing", só quando
  precisar saber quem alterou um elemento).
- **Fluxo com nós alterados:** consulte
  [conferência de layout](../skills/outsystems-developer/references/layout-de-fluxo.md#3-conferência-só-leitura)
  para interpretar o resultado gerado na edição.

### Editar: alterar o módulo

- **Antes:** tudo o que está em Ler.
- **Neste repositório:** [MCP: edição](../skills/outsystems-developer/references/mcp-edicao.md)
  inteiro, que leva ao layout de fluxo e aos padrões do Code Quality.
- **Skill oficial:** "1. The full-lambda contract — read this first",
  "1.1 The code sandbox",
  "2.1 The edit session: start it before the first write",
  "3. The `applyModelApiCode` invocation shape",
  "3.1 Finalising — auto-merge after the last mutation" (com "Flow layout is a
  completion gate — do it before you merge", se mexer em nós),
  "4. Default imports", "8. Known gaps" e "Common Mistakes". Ao ler a 3.1, leia
  junto [antes do merge](../skills/outsystems-developer/references/mcp-edicao.md#antes-do-merge);
  o `AGENTS.md` diz qual vale em conflito.
- **Só quando a tarefa pedir:** "3.3 Adding a dependency" (referenciar outro
  módulo), "3.2 Refreshing references and publishing" (atualizar referências
  ou publicar) e "5. Common patterns (pointers)", "6. Where to dig deeper" e
  "7. Integration walkthroughs" (um padrão ou exemplo específico).

## Revisão pelo tamanho da tarefa (sugestão)

O agente já sugere o porte da mudança (Leve, Média ou Alta) e pergunta qual
revisão você quer; os critérios estão em
[porte da mudança e revisão](../skills/outsystems-developer/references/mcp-edicao.md#porte-da-mudança-e-revisão).
Com papéis, surge outra pergunta: vale chamar um segundo agente para essa
revisão? A tabela é só sugestão; quem escolhe é o desenvolvedor.

| Porte | Segundo agente? |
| --- | --- |
| Leve | Em geral não compensa: o próprio implementador faz a conferência. |
| Média | Opcional. Ajuda quando a lógica é nova ou tem muitos casos de borda. |
| Alta | Vale a pena: o revisor usa a skill especialista, numa conversa nova, sem o raciocínio do autor. Se puder, use um modelo diferente do que escreveu. |

## Como medir

Antes de afirmar que um papel ou o mapa economiza tokens, meça com a mesma
tarefa:

1. Escolha uma tarefa fictícia, com módulo e dados fictícios, e escreva o
   pedido com o [modelo de pedido](usage.md#como-escrever-um-pedido).
2. Rode duas vezes, cada uma numa conversa nova, com o mesmo agente, modelo,
   pedido e evidências: antes (sem o mapa) e depois (com o mapa).
3. Anote os tokens de cada rodada, como o agente mostrar. Se ele não mostrar,
   estime pelos arquivos lidos e diga que é estimativa.
4. Anote o resultado: a resposta continuou correta e completa? Compare os
   achados, as perguntas feitas e as regras seguidas. Economia com resultado
   pior não conta.
5. Registre como no
   [protocolo de avaliação](manutencao/evaluation.md#protocolo-de-avaliação-de-comportamento).

### O que já foi medido

Num teste local com duas tarefas fictícias, a estimativa do volume de regras
carregadas na fase de leitura caiu de 22.948 para 15.475 tokens (32,6% a menos)
ao carregar só as partes necessárias em vez dos arquivos completos. Limites:

- É estimativa: contagem local dos arquivos com um contador de tokens
  (`o200k_base`, usado para aproximar o tamanho em modelos atuais), não a
  cobrança do fornecedor.
- Compara só os arquivos de regras carregados na fase de leitura, antes de
  qualquer edição. Não conta instruções do sistema, cache, ferramentas nem
  respostas.
- O teste comparou apenas o tamanho dos arquivos de regras em duas tarefas
  fictícias, sem rodar um agente de ponta a ponta.

Depois, uma medição analisou o registro de uso de uma demanda real de
manutenção, feita por cinco papéis em várias conversas, e testou o mapa em dois
revisores (SQL e qualidade). Os números abaixo não trazem nomes de módulos nem
dados:

- **Onde o custo estava:** a leitura das regras era cerca de um quarto da
  entrada. A maior parte vinha do contexto reenviado em conversas longas (o
  implementador chegou a 144 mil tokens em média por chamada).
- **Qualidade com o mapa:** dois revisores, de SQL e de qualidade, revisaram
  cópias da mesma entrega, cada um numa conversa nova. Na cópia sem defeitos, os
  dois deram o mesmo veredito da revisão original, sem apontar problema falso.
  Na cópia com cinco defeitos plantados, cada um achou os cinco.
- **Custo por revisão, em relação a ler os arquivos inteiros:** com o mapa, a
  revisão de SQL ficou 20% mais barata. A de qualidade ficou 15% mais barata,
  depois de passar a pedir as seções de uma vez (lendo seção por seção, ficava
  15% mais cara).
- **Economia simulada na demanda inteira:** de 14% a 28% menos, conforme o
  quanto do contexto a conversa nova precisa reler. A simulação recalculou o
  registro de cada chamada como se as sugestões desta página tivessem sido
  seguidas. Cerca de 80% do ganho veio do implementador, sobretudo de dar a
  ele uma etapa por conversa.

Limites: só os dois revisores rodaram com o mapa, uma vez cada; o custo da
demanda é uma simulação sobre o registro, não uma segunda execução; o
implementador e os demais papéis ainda não foram testados com o mapa de ponta a
ponta. Premissa da simulação e das revisões: os tokens foram somados com pesos,
em relação à entrada sem cache (1). O cache é o reaproveitamento de trechos já
enviados; pesos: escrita em cache 1,25, leitura de cache 0,1 e saída 5. Com outra cobrança, os percentuais mudam.
