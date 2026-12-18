# Política de manutenção do repositório

Este repositório é público para que as pessoas leiam, baixem e usem as skills.

As contribuições são feitas por pull request, somente por colaboradores
convidados pelo dono do repositório. Ser público não dá acesso de escrita: o
GitHub pode permitir forks ou cópias locais independentes, mas isso não dá
permissão para alterar o repositório original.

## Como contribuir

1. Crie uma branch a partir da `main` atualizada. Não faça push direto na `main`.
2. Faça uma mudança focada, um assunto por pull request.
3. Rode `python3 -m unittest discover -s tests` e confira que os testes passam.
4. Abra o pull request explicando o que mudou, por quê e como você verificou.
5. Aguarde a revisão. Mudanças em configuração de MCP, no prompt de instalação,
   em regras de segurança, nos testes ou em `.github/` são decididas pelo dono.

## Orientações para mantenedores

Mantenha toda a documentação, as instruções das skills, os modelos e os
exemplos em português do Brasil, com os nomes técnicos do OutSystems em inglês.
Explique os termos necessários, traga pedidos realistas e mostre como avaliar
uma resposta de IA. Mantenha as mudanças focadas em escolher, usar, avaliar ou
melhorar as skills.

Cada regra existe num lugar só (veja a
[estrutura das skills](docs/manutencao/skill-design.md#uma-regra-num-lugar-só)):
antes de escrever uma regra, procure onde ela já está e mude lá. Preserve a
precisão sobre a plataforma, suposições explícitas, links funcionando e
instruções verificáveis. Não inclua credenciais, dados pessoais nem artefatos
de clientes sem autorização.

## Licença e acesso

A licença MIT rege o reuso do material publicado. Ela não dá acesso de escrita a
este repositório no GitHub. Cópias independentes são separadas do projeto
oficial.

## Validação antes de uma atualização

Rode as [verificações estruturais](docs/manutencao/evaluation.md) e revise juntos os
modelos, exemplos e fontes oficiais de configuração afetados. Ao mudar uma
descrição de skill, revise os [casos de roteamento](docs/manutencao/evaluation.md#casos-de-roteamento).
Registre avaliações de comportamento à parte; não informe um caso não executado
como aprovado. Use uma branch de mantenedor para revisão sem mudar as
configurações de contribuição do repositório.
