# Exemplo: implementação segura ponta a ponta

*Cenário fictício em OutSystems 11 (módulo Core). Ilustra o
[fluxo seguro de trabalho](../docs/usage.md#fluxo-seguro-de-trabalho) de ponta
a ponta, e não um teste executado em ambiente real.*

## 1. Pedido inicial (objetivo, escopo, base e ambiente)

O desenvolvedor informa o módulo, o objetivo e ativa o **perfil estrito
opcional** (spec prévia e restrição de ambiente). Merge e publicação ficam
sempre com a pessoa, em qualquer perfil:

```text
Plataforma: OutSystems 11 (Core)
Ambiente pretendido: DEV (edição só em DEV)
Módulo-alvo: Pedidos_CS
Objetivo: criar a Server Action pública CancelarPedidoRascunho para permitir
que o autor cancele o próprio pedido enquanto o status for Rascunho e dentro
do prazo configurado.
Restrições:
- Preservar contratos e entidades existentes.
- Perfil estrito: leia primeiro, confirme o ambiente pelo MCP, entregue uma
  spec curta com a diferença esperada e aguarde meu "ok" antes de editar.
- Pare no staged. Eu reviso, faço o merge e publico.
```

## 2. Leitura da base e critério para parar no diagnóstico

O agente lê o módulo aberto seguindo
[MCP: conexão e leitura](../skills/outsystems-developer/references/mcp-leitura.md):
confirma o ambiente pelo MCP (nunca pelo número da porta; veja
[porta e ambiente](../docs/service-studio-mcp.md#porta-e-ambiente)) e inspeciona
entidades, `Site Properties` e actions existentes de `Pedidos_CS`.

**Quando encerrar só no diagnóstico:** se a leitura encontrar uma ação que já
cobre exatamente essa regra (por exemplo, `Pedido_Cancelar` com a mesma
validação de autor, status `Rascunho` e prazo), ou se o pedido for só análise,
o agente não abre sessão de edição: relata os fatos `VERIFICADO` e encerra.

## 3. Spec curta, diferença esperada e autorização humana

Confirmado que a ação não existe, o agente entrega uma spec curta antes de
editar:

- **Contrato proposto:** `CancelarPedidoRascunho(PedidoId)` → saídas
  `IsSuccess` (Boolean) e `Message` (Text).
- **Diferença esperada:** criar `CancelarPedidoRascunho` usando a `Site
  Property` `LimiteHorasCancelamento` e o wrapper `Pedido_Update`; preservar
  entidade `Pedido`, static `StatusPedido` e ações públicas existentes.
- **Segurança:** obter `GetUserId()` no servidor, validar role e autoria do
  pedido e retornar `IsSuccess = False` para recusas esperadas (status ou
  prazo).
- **Pergunta antes de editar:** como `LimiteHorasCancelamento` ainda não existe,
  o agente pergunta como o desenvolvedor quer resolver antes de criá-la
  ([Site Property](../skills/outsystems-developer/references/mcp-edicao.md#site-property)).

O desenvolvedor responde: `"Ambiente DEV confirmado e spec ok. Pode criar a
Site Property com padrão 24 e aplicar no staged."`

## 4. Staged em DEV e desvio por timeout de escrita

Com o ambiente e a spec confirmados, o agente aplica no `staged` seguindo
[MCP: edição](../skills/outsystems-developer/references/mcp-edicao.md) e
[layout de fluxo](../skills/outsystems-developer/references/layout-de-fluxo.md).

**Se acontecer timeout de escrita:** o agente para na primeira ocorrência,
confirma se o Service Studio está livre e **verifica o estado completo** —
tanto a `Site Property` `LimiteHorasCancelamento` quanto o fluxo inteiro de
`CancelarPedidoRascunho` (nós, ligações e validação), pois a existência da ação
sozinha não prova conclusão:

- **completa** → segue para a revisão;
- **comprovadamente ausente** → repete só a operação faltante após confirmação;
- **parcial ou incerta** → para e devolve o controle sem duplicar nem descartar
  a sessão ([escrita pela metade](../skills/outsystems-developer/references/mcp-edicao.md#escrita-pela-metade)).

## 5. Revisão de risco alto e retorno seguro

Pela tabela de [revisão proporcional ao risco](../docs/usage.md#revisão-proporcional-ao-risco),
esta mudança tem **risco alto**, porque a ação pública decide quem pode
cancelar um pedido (envolve **autorização no servidor**). Antes do merge
humano, o agente confere (e recomenda conferência independente quando possível):

- **autorização no servidor:** `GetUserId()` no servidor, checagem de role e
  autoria do pedido antes da atualização;
- validação do modelo, layout/comentários, ausência de valores fixos sem origem
  e itens aplicáveis dos
  [padrões do Code Quality](../skills/outsystems-developer/references/padroes-code-quality.md).

Como não há `Advanced SQL` nesta mudança, não se exige revisão de SQL. Qualquer
ajuste volta para a sessão `staged` (DEV); se a pessoa desistir, o descarte da
sessão só acontece com confirmação explícita.

## 6. Merge humano, releitura pós-merge e publish humano

Resumo entregue pelo agente para o Compare-and-Merge:

- **Aceitar:** `Site Property` `LimiteHorasCancelamento` (padrão `24`) e
  `Server Action` `CancelarPedidoRascunho`.
- **Manter sem mudança:** demais elementos de `Pedidos_CS`.

Sequência até o encerramento:

1. **Merge (humano):** a pessoa revisa no Compare-and-Merge, aceita e salva.
2. **Releitura pós-merge (agente):** o agente relê a `Site Property`, a action
   e as mensagens de validação. Se houver divergência ou erro novo, **para
   antes de publicar**.
3. **Publish (humano):** confirmado o merge sem divergência, a pessoa publica
   `Pedidos_CS` em DEV.
4. **Validação pós-publish (pessoa):** a própria pessoa confere o que o MCP não
   alcança — o painel do **Code Quality (AI Mentor)** em DEV e os 4 cenários de
   **runtime**:
   - *Caminho feliz:* autor cancela pedido em `Rascunho` dentro de 24 h →
     `IsSuccess = True`, status `Cancelado`.
   - *Negado por status:* pedido `Aprovado` → `IsSuccess = False`, sem alteração.
   - *Negado por prazo:* pedido em `Rascunho` acima de 24 h →
     `IsSuccess = False`, sem alteração.
   - *Negado por autoria/permissão (segurança):* outro usuário ou perfil sem
     permissão → `IsSuccess = False`, sem alteração.

## 7. Evidência final esperada

| Estado | Situação | Fonte |
| --- | --- | --- |
| **Staged** | Aplicado em DEV (`Pedidos_CS`) com validação e layout conferidos | **VERIFICADO** (MCP na sessão) |
| **Merge** | Aceito no Compare-and-Merge e confirmado na releitura pós-merge | **VERIFICADO** (pessoa + releitura MCP) |
| **Publicado** | Publicado em DEV pela pessoa | **VERIFICADO** (relato da pessoa) |
| **Testado em execução** | 4 cenários em runtime + painel Code Quality | **PENDENTE** até confirmação da pessoa |
