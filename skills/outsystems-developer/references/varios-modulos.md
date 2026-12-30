# Mudança em vários módulos (OutSystems 11)

Leia quando a tarefa altera um módulo produtor e o consumidor dele (por exemplo,
CS e UI), ou quando um módulo precisa usar um elemento de outro que ainda não é
dependência. Vale junto com [MCP: edição](mcp-edicao.md): em cada módulo,
confirme o ambiente, pergunte a revisão e publique só com autorização.

**Decida pela ferramenta, nunca pelo número da versão.** Cada desenvolvedor pode
estar numa versão diferente do Service Studio. Veja quais ferramentas o servidor
anuncia nesta conversa e siga a descrição delas.

## Ordem do trabalho

1. **Combine antes.** Diga quais módulos mudam, em que ordem, quais elementos
   públicos são criados ou alterados, quais dependências faltam e quais módulos
   o desenvolvedor precisa abrir. Se um elemento público já usado mudar de
   assinatura, mostre os consumidores afetados e pergunte antes. O que não der
   para verificar, diga.
2. **Produtor completo.** Faça a lógica, o merge e encerre a sessão. Peça
   autorização para publicar: o consumidor só enxerga o que foi publicado.
3. **Consumidor.** Resolva a [dependência nova](#dependência-nova) ou
   [atualize a referência](#referência-que-mudou), depois faça a edição, o merge
   e peça autorização para publicar.
4. **Entrega.** Informe por módulo o que mudou, o que foi publicado e o que
   falta. Se parar no meio, diga quais módulos ficaram incompatíveis.

## Dependência nova

Junte tudo o que o consumidor precisa e resolva de uma vez, fora da sessão de
edição.

- **Se o servidor anunciar `addDependency`:** ache os elementos com
  `searchDependencyElements` e adicione você mesmo, sem pedir um "ok" para cada
  um. A ferramenta grava direto no módulo aberto: confirme antes o ambiente e
  nunca use em produção. Confira no retorno o que entrou, o que falhou e o que
  veio junto. Se houver aviso de referência circular, pare e avise.
- **Se não anunciar:** peça ao desenvolvedor para marcar em **Manage
  Dependencies**, com uma lista única de produtor e elementos. Quando ele
  confirmar, leia as referências antes de seguir.

## Referência que mudou

Quando o consumidor já usa o elemento e o produtor mudou:

1. Faça o merge do que estiver pendente no consumidor e encerre a sua sessão.
   Atualizar com edição pendente descarta essa edição.
2. Use a ferramenta de atualizar referências que o servidor anunciar
   (`refreshReferences` ou `omlRefreshReferences`):
   - se ela aceitar `producers`, passe só os produtores desta tarefa;
   - se não aceitar, ela atualiza todas as referências e remove as de módulos
     que não existem mais: avise e peça o "ok" antes;
   - se não houver ferramenta, peça ao desenvolvedor para atualizar em **Manage
     Dependencies**.
3. Leia a validação do módulo e ajuste o consumidor numa sessão nova.
