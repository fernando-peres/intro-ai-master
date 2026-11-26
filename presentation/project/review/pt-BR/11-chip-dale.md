# 11 · Chip & Dale: avaliação do projeto

> Escala de 0–4 · critérios e fórmula em [instructions.md](instructions.md)

| Integrante | Número de estudante |
| --- | --- |
| Ricardo Caldas | 20261247 |
| Nuno Pereira | 20261244 |

**Projeto:** MAN Service Care “ask before you ticket”: respostas de autoatendimento com fontes e triagem revisada por pessoas, a partir de uma base de conhecimento construída com chamados anteriores do Jira.

**Avaliador:** Rascunho assistido por IA; aguardando validação do professor · **Data e hora da avaliação (UTC):** 2026-11-24-19-29-27

**Evidências:** [Transcrição da apresentação](../../transcriptions.md), procure por “ask before you take it”.

**Atribuição:** Confirmada pela apresentação de Ricardo e Nuno e pela explicação sobre o MAN Service Care.

**Status:** Avaliação provisória baseada apenas na transcrição. As pontuações descrevem evidências registradas na fala, não uma implementação verificada nem notas finais dos documentos. **NE** significa não avaliável a partir desta fonte, e não zero. D1 avalia apenas o pitch; as entregas escritas e a diagramação visual continuam sem verificação. Os totais e a nota final permanecem pendentes sempre que houver um critério NE.

## A. Problema e solução (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| A1 | Problema de negócio delimitado | 3 | Um quadro interno real de incidentes recebe perguntas que interrompem os desenvolvedores; a equipe usa 203 chamados históricos para delimitar o escopo inicial. |
| A2 | Métricas de sucesso: linha de base → meta, método | 3 | A meta é reduzir o tempo até a primeira resposta de quase um dia para um minuto; a utilidade das respostas e o comportamento de abertura de chamados são registrados. A terminologia de mediana/média e a medição operacional precisam ser esclarecidas. |
| A3 | Hipótese de solução e visão geral | 3 | Os chamados históricos se tornam 75 artigos que alimentam a busca, as respostas e a triagem. Os papéis dos revisores estão claros; o custo operacional e a premissa decisiva de manutenção do conhecimento precisam ser tratados explicitamente. |
| | **Subtotal** | **9/12** | Seção completa, provisória. |

## B. Uso de IA generativa e design do sistema (35%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| B1 | IA adequada para cada tarefa | 4 | Fluxo de trabalho e busca são escolhidos em vez de um agente ou do treinamento de um modelo; o BM25 é comparado com recuperação híbrida e modelos diferentes são avaliados para tarefas diferentes. |
| B2 | Contexto e ferramentas | 3 | São descritos chamados anonimizados, artigos com fontes e respostas que consideram a assinatura. Não ocorrem gravações automáticas no Jira; a atualidade, os bloqueios condicionados à revisão e as permissões precisam ser verificados. |
| B3 | Salvaguardas e responsabilização | 3 | O mascaramento de dados pessoais e de veículos, as verificações de injeção de instruções e a revisão humana da triagem e dos artigos tratam dos riscos. Alguns artigos não foram revisados; a aplicação dos bloqueios de publicação e a cobertura regulatória permanecem pouco claras. |
| B4 | Avaliações e observabilidade | 3 | São demonstradas comparações de modelos e recuperação, avaliações de triagem, casos de injeção de instruções e métricas de uso. As pontuações exatas, os limiares e os rastros das versões de prompts e modelos não podem ser recuperados da fala. |
| | **Subtotal** | **13/16** | Seção completa, provisória. |

## C. Casos de uso (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| C1 | Portfólio: priorizado, maior risco ★ | 3 | São descritos vários casos de uso e três papéis de usuário; as respostas autônomas anteriores à abertura de chamados são explicitamente o caso de maior risco e o foco da demonstração. A ordenação completa do portfólio depende dos documentos. |
| C2 | História e fluxo | 3 | As respostas citam fontes, ambiguidades geram pedidos de esclarecimento e a ausência de correspondência leva a um chamado; a triagem posterior e os artigos têm revisores. |
| C3 | Catálogo de componentes e consistência | NE | Não é possível verificar o catálogo de componentes nem a consistência entre os artefatos entregues. |
| | **Subtotal** | **6 avaliados; 1 NE** | Incompleta; NE não recebe pontuação zero. |

## D. Apresentação e protótipo (15%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| D1 | Pitch e resumo de uma página | 2 | São apresentados um problema claro, uma meta e a próxima demonstração interna. Não são estabelecidos uma solicitação específica de aprovação, um orçamento nem a conformidade do resumo de uma página. |
| D2 | Protótipo | 3 | O protótipo exercita caminhos de busca, esclarecimento e ausência de resultados e disponibiliza avaliações. O acesso restrito é explicado, enquanto as gravações reais no Jira estão explicitamente fora da POC. |
| | **Subtotal** | **5/8** | Seção completa, provisória. |

## Resumo

| Seção | Peso | Pontos | % | Ponderado |
| --- | :--: | :--: | :--: | :--: |
| A. Problema e solução | 25% | 9/12 | 75,00% | 18,75 pp |
| B. Uso de IA generativa e design do sistema | 35% | 13/16 | 81,25% | 28,44 pp |
| C. Casos de uso | 25% | 6 avaliados; 1 NE | Pendente | Pendente |
| D. Apresentação e protótipo | 15% | 5/8 | 62,50% | 9,38 pp |
| **Total** | **100%** | **33 avaliados; 1 NE** | Pendente | **Pendente** |

**Nota:** Pendente /20 — não normalize o subconjunto avaliado para gerar uma nota final.

## Pontos fortes

- Um conjunto real de dados históricos sustenta um protótipo de ponta a ponta e experimentos comparativos.
- A visibilidade das fontes, os caminhos alternativos em caso de falha e a revisão humana estão integrados ao fluxo.

## Melhorias

- Publicar os resultados das comparações de modelos e recuperação com limiares de aceitação e custos.
- Exigir artigos aprovados para respostas em produção e definir quem é responsável por mantê-los atualizados.
- Seguir os comentários da sessão sobre modelagem de tópicos e análise de dados para distinguir necessidades de treinamento de falhas no serviço ou no processo.

## Observações sobre perguntas e respostas

As perguntas e os comentários abaixo são paráfrases da transcrição; os comentários não são apresentados como mudanças implementadas.

| Pergunta feita / comentário | Qualidade da resposta / observações |
| --- | --- |
| Comentário do professor: o que uma análise mais aprofundada dos chamados poderia revelar? | Perguntas repetidas podem indicar necessidades de treinamento ou problemas no processo ou na interface; foram sugeridas modelagem de tópicos e análise do tempo de atendimento. |
| O que já está acontecendo no fluxo de desenvolvimento? | O apresentador descreveu ferramentas conectadas ao Jira e supervisionadas por desenvolvedores; isso não comprova gravações automáticas no Jira neste protótipo. |

## Comentário final

Um protótipo sólido e fundamentado, com trabalho útil de avaliação e análise de dados. A prontidão para produção depende de publicação de artigos com curadoria, critérios mensuráveis de qualidade e custos operacionais claros.
