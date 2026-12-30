# Timer avulso de correção de dados

Use ao desenhar, escrever ou revisar um `Timer` avulso que altera ou apaga dados
em massa. Lotes longos e retomada também seguem o P27 dos
[padrões do Code Quality](padroes-code-quality.md); criar ou alterar uma
`Site Property` é [decisão do desenvolvedor](mcp-edicao.md#site-property).

- O padrão é não gravar. O parâmetro que habilita a gravação (por exemplo, uma
  `Site Property`) nasce no valor desligado. Não conte com "limpar o valor" para
  voltar ao desligado quando o default for outro.
- Antes de gravar, conte os elegíveis e compare com o volume esperado, informado
  por quem vai executar. Se forem diferentes, registre no log e encerre sem
  alterar.
- Volume igual não prova que são os registros certos. O conjunto aprovado tem
  de ser o mesmo durante toda a execução, inclusive entre retomadas: fixe as
  chaves antes e grave só nelas, ou use um filtro determinístico e confirme com
  quem vai executar que nada novo entra nele.
- Se houver commit parcial e retomada, o que já foi processado precisa deixar
  de ser elegível ou ser excluído da contagem e da gravação. Guarde o total
  aprovado e o já confirmado, atualizados na mesma transação do lote. Na
  retomada, compare os elegíveis restantes com `aprovado - confirmado`, não com
  o total original. Se divergir, encerre sem alterar e peça nova aprovação.
- Em teste, não presuma que um filtro (como uma data futura) isola a massa de
  teste. Antes de executar, verifique que todos os elegíveis são da massa de
  teste, mesmo que a contagem bata, sobretudo em ambiente compartilhado.
- Se a alteração não puder ser desfeita, diga isso antes da execução.
