# Exemplo: implementação segura ponta a ponta

*Cenário fictício em OutSystems 11 (módulo Core). Ilustra o
[fluxo seguro de trabalho](../docs/usage.md#fluxo-seguro-de-trabalho) de ponta
a ponta, e não um teste executado em ambiente real.*

## 1. Pedido inicial

O desenvolvedor informa o módulo, o objetivo e pede a spec antes de editar:

```text
Plataforma: OutSystems 11 (Core)
Módulo-alvo: Pedidos_CS
Objetivo: criar a Server Action pública CancelarPedidoRascunho para permitir
que o autor cancele o próprio pedido enquanto o status for Rascunho e dentro
do prazo configurado.
Restrições:
- Preservar contratos e entidades existentes.
- Me mande a spec antes de editar.
```

## 2. Leitura da base, ambiente e critério para parar no diagnóstico

O agente lê o módulo aberto usando apenas as ferramentas que o servidor MCP
anunciar (por exemplo, `getDataModel`, `getSettings`, `getActionNames` e
`getServerAction`; regra em
[MCP: conexão e leitura](../skills/outsystems-developer/references/mcp-leitura.md))
e informa o ambiente identificado pelo MCP, nunca pelo número da porta
([porta e ambiente](../docs/service-studio-mcp.md#porta-e-ambiente)):

```text
127.0.0.1:41820 → dev.example.com
```

*Nota para Service Studio 11.55.91–98 (perfil `listApps`):* nessas versões o
MCP não informa o ambiente e não abre módulos. O desenvolvedor abre e salva os
módulos antes e confirma o ambiente sozinho.

**Quando encerrar só no diagnóstico:** se a leitura encontrar uma ação que já
cobre exatamente essa regra (por exemplo, `Pedido_Cancelar` com a mesma
validação de autor, status `Rascunho` e prazo), ou se o pedido for só análise,
o agente não abre sessão de edição: relata os fatos `VERIFICADO` e encerra.

## 3. Spec curta, opções para o limite e aprovação

Confirmado que a ação não existe, o agente entrega uma spec curta antes de
editar ([antes de editar](../skills/outsystems-developer/references/mcp-edicao.md#antes-de-editar)):

- **Contrato proposto:** `CancelarPedidoRascunho(PedidoId)` → saídas
  `IsSuccess` (Boolean) e `Message` (Text).
- **Diferença esperada:** criar `CancelarPedidoRascunho` usando o wrapper
  `Pedido_Update`; preservar entidade `Pedido`, static `StatusPedido` e ações
  públicas existentes.
- **Segurança:** obter `GetUserId()` no servidor, validar role e autoria do
  pedido e retornar `IsSuccess = False` para recusas esperadas (status ou
  prazo).
- **Pergunta sobre o limite de prazo:** sem criar `Site Property` por conta
  própria ([Site Property](../skills/outsystems-developer/references/mcp-edicao.md#site-property)),
  o agente apresenta as opções com o porquê de cada uma e pergunta como o
  desenvolvedor quer resolver:
  - *parâmetro de entrada*, se quem chama definir o prazo por operação;
  - *Static Entity*, se houver prazos fixos por tipo de pedido;
  - *Site Property* (`LimiteHorasCancelamento`), se o limite variar por
    ambiente e precisar ser ajustado no Service Center sem republicar.

O desenvolvedor responde: `"Spec ok. Pode criar a Site Property
LimiteHorasCancelamento com padrão 24."`

## 4. Confirmação do ambiente, `staged` e desvio por timeout

Antes de abrir a sessão de edição, o agente pede a confirmação explícita do
ambiente identificado (`dev.example.com` é o ambiente certo para editar?). Com
a confirmação do desenvolvedor (`"Sim, pode aplicar em dev.example.com"`), o
agente abre a sessão, aplica no `staged`, organiza o layout e comentários
([layout de fluxo](../skills/outsystems-developer/references/layout-de-fluxo.md))
e confere a validação usando apenas as ferramentas anunciadas pelo servidor
(como `getValidationMessages`).

**Se acontecer timeout de escrita:** o agente para e aguarda o desenvolvedor
confirmar que o Service Studio está livre
([tempo esgotado](../skills/outsystems-developer/references/mcp-leitura.md#tempo-esgotado-não-é-falha-de-conexão)
e [escrita pela metade](../skills/outsystems-developer/references/mcp-edicao.md#escrita-pela-metade)).
Após a confirmação, a leitura da sessão mostra que `LimiteHorasCancelamento`
já existe, mas faltam ligações na action `CancelarPedidoRascunho`: o agente
apresenta a diferença encontrada e para sem reaplicar.

## 5. Porte da mudança e revisão antes do merge

Antes do merge, o agente sugere o porte **Média** (nova lógica de action e
`Aggregate` em módulo Core) e pergunta qual revisão o desenvolvedor quer fazer,
conforme [porte da mudança e revisão](../skills/outsystems-developer/references/mcp-edicao.md#porte-da-mudança-e-revisão)
(como a ação também valida autorização no servidor, o desenvolvedor pode optar
por elevar para **Alta** com `outsystems-security`; como não há `Advanced SQL`,
não entra revisão de SQL).

Com o porte escolhido, o agente confere:

- validação do modelo, layout/comentários e autorização no servidor
  (`GetUserId()`, role e autoria);
- ausência de valores fixos sem origem e `Max. Records` — na busca por
  `PedidoId`, `Max. Records = 1` é exceção prevista na
  [regra do valor fixo](../skills/outsystems-developer/references/padroes-code-quality.md#regra-do-valor-fixo-número-mágico);
  para qualquer outro limite, o agente pergunta ao desenvolvedor;
- demais itens aplicáveis dos
  [padrões do Code Quality](../skills/outsystems-developer/references/padroes-code-quality.md).

Qualquer ajuste volta para a sessão `staged`; para abertura, encerramento ou
descarte da sessão, veja
[sessão de edição](../skills/outsystems-developer/references/mcp-edicao.md#sessão-de-edição).

## 6. Merge, releitura pós-merge e publicação

Resumo entregue pelo agente para o Compare-and-Merge:

- **Aceitar:** `Site Property` `LimiteHorasCancelamento` (padrão `24`) e
  `Server Action` `CancelarPedidoRascunho`.
- **Manter sem mudança:** demais elementos de `Pedidos_CS`.

Sequência até o encerramento:

1. **Merge:** o agente prepara o merge e o desenvolvedor revisa, aceita no
   Compare-and-Merge e salva.
2. **Releitura pós-merge (agente):** o agente relê a `Site Property`, a action
   e as mensagens de validação. Se houver divergência ou erro novo, para antes
   da publicação ([depois do merge](../skills/outsystems-developer/references/mcp-edicao.md#depois-do-merge)).
3. **Publicação:** neste exemplo, **quem publica é o desenvolvedor** em
   `dev.example.com`. O agente só publicaria com um pedido explícito.
4. **Validação pós-publish (desenvolvedor):** o desenvolvedor confere o que o
   MCP não alcança — o painel do **Code Quality (AI Mentor)** em DEV e os 4
   cenários em **runtime**:
   - *Caminho feliz:* autor cancela pedido em `Rascunho` dentro de 24 h →
     `IsSuccess = True`, status `Cancelado`.
   - *Negado por status:* pedido `Aprovado` → `IsSuccess = False`, sem alteração.
   - *Negado por prazo:* pedido em `Rascunho` acima de 24 h →
     `IsSuccess = False`, sem alteração.
   - *Negado por autoria/permissão:* outro usuário ou perfil sem permissão →
     `IsSuccess = False`, sem alteração.

## 7. Evidência final esperada

| Estado | Situação | Fonte |
| --- | --- | --- |
| **Staged** | Aplicado em `dev.example.com` (`Pedidos_CS`) com validação e layout conferidos | **VERIFICADO** (MCP na sessão) |
| **Merge** | Aceito no Compare-and-Merge e confirmado na releitura pós-merge | **VERIFICADO** (releitura MCP) |
| **Publicado** | Publicado em `dev.example.com` pelo desenvolvedor | **Informado pelo desenvolvedor** |
| **Testado em execução** | 4 cenários em runtime + painel Code Quality | **PENDENTE** até confirmação do desenvolvedor |
