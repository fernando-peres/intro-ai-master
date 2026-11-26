# 01 · MMs: avaliação do projeto

> Escala 0–4 · critérios e fórmula em [instructions.md](instructions.md)

| Integrante | Número de matrícula |
| --- | --- |
| Marco Sato | 20261299 |
| Marina Moeser | 20261254 |


## A. Problema e solução (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| A1 | Problema de negócio delimitado | 3 | Um processo específico de atendimento de uma distribuidora, com demora relatada de quatro horas para responder e equipe a 95% da capacidade; os números vêm de uma empresa fictícia. |
| A2 | Métricas de sucesso: referência inicial → meta, método | 2 | Foi relatada uma redução de quatro horas para 30 minutos em simulação; também aparece uma meta anterior de uma hora. Não há comprovação de medição cronometrada na operação. |
| A3 | Hipótese de solução e visão geral | 2 | A leitura/triagem e a redação por IA são separadas da aprovação. A capacidade liberada é explicada, mas o custo, a responsabilidade pela premissa e a arquitetura subjacente precisam ser esclarecidos. |
| | **Subtotal** | **7/12** | Seção completa, provisória. |

## B. Uso de IA generativa e design do sistema (35%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| B1 | IA adequada para cada tarefa | 3 | A IA generativa se limita a tarefas de linguagem em um fluxo de trabalho. A discussão posterior confunde um modelo específico para a tarefa com testes de LLM; os apresentadores esclarecem que testaram as respostas geradas. |
| B2 | Contexto e ferramentas | 2 | As políticas da empresa, as regras de crédito e as mensagens de entrada são descritas; o esquema, a atualização das fontes e os controles de acesso não são estabelecidos. |
| B3 | Salvaguardas e responsabilidade | 2 | A revisão pelo líder da equipe identifica dois erros de crédito. A aprovação humana não comprova risco residual zero; não há evidências dos detalhes de aplicação dos controles nem do tratamento regulatório. |
| B4 | Avaliações e observabilidade | 2 | São relatadas 48 mensagens inventadas, dois erros de crédito e um resultado de 8/10 em créditos. Os denominadores, os dados de teste independentes, os limiares de aceitação e a cobertura dos rastros de execução continuam pouco claros. |
| | **Subtotal** | **9/16** | Seção completa, provisória. |

## C. Casos de uso (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| C1 | Portfólio: priorizado, caso de maior risco ★ | 2 | São discutidos pedidos, créditos e casos de segurança dos alimentos, mas não se estabelece um portfólio priorizado de 3–5 casos nem uma seleção explícita do caso de maior risco. |
| C2 | História e fluxo | 3 | As etapas de leitura, classificação, redação e aprovação são claras; créditos de risco passam por revisão. As respostas automáticas propostas para uma etapa posterior precisam de um critério explícito de liberação. |
| C3 | Catálogo de componentes e consistência | NE | Não é possível verificar pela fala um catálogo completo de componentes nem a consistência entre os documentos entregues. |
| | **Subtotal** | **5 avaliados; 1 NE** | Incompleta; NE não recebe pontuação zero. |

## D. Apresentação e protótipo (15%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| D1 | Pitch e resumo de uma página | 3 | A apresentação breve inclui números e um piloto de seis semanas com dois atendentes. Não é possível verificar o formato do resumo de uma página nem os requisitos dos títulos dos slides. |
| D2 | Protótipo | 2 | A demonstração posterior discute saídas de testes registradas e erros, mas não comprova claramente um controle de segurança ao vivo nem uma execução rastreável de ponta a ponta. |
| | **Subtotal** | **5/8** | Seção completa, provisória. |

## Resumo

| Seção | Peso | Pontos | % | Ponderado |
| --- | :--: | :--: | :--: | :--: |
| A. Problema e solução | 25% | 7/12 | 58,33% | 14,58 pp |
| B. Uso de IA generativa e design do sistema | 35% | 9/16 | 56,25% | 19,69 pp |
| C. Casos de uso | 25% | 5 avaliados; 1 NE | Pendente | Pendente |
| D. Apresentação e protótipo | 15% | 5/8 | 62,50% | 9,38 pp |
| **Total** | **100%** | **26 avaliados; 1 NE** | Pendente | **Pendente** |

**Nota:** Pendente /20 — não normalize o subconjunto avaliado para obter uma nota final.

## Pontos fortes

- Um problema operacional delimitado e um papel claro para a aprovação humana.
- A equipe informou o uso de dados sintéticos, os erros observados e uma segunda execução de testes com resultado pior.

## Melhorias

- Separe os erros do modelo dos erros identificados por pessoas; informe contagens, denominadores e resultados em dados reservados para teste.
- Especifique o mecanismo de atualização: mais uso, por si só, não demonstra que um modelo aprende ou fica livre de erros.
- Documente o fluxo de trabalho, os custos e as condições de liberação antes de permitir respostas automáticas.

## Observações sobre perguntas e respostas

As perguntas e os comentários abaixo são paráfrases da transcrição; os comentários não são apresentados como alterações implementadas.

| Pergunta feita / comentário | Qualidade da resposta / observações |
| --- | --- |
| O objetivo é qualidade, redução de custos ou crescimento? | A equipe descreveu respostas mais rápidas e melhores, além do redirecionamento da capacidade liberada da equipe para o crescimento. |
| Qual é o maior desafio de implementação? | Identificaram a falta de dados reais de clientes e a dificuldade de selecionar mensagens representativas para teste. |
| Como os erros foram medidos; há rastros de execução? | Descreveram um resultado de 8/10 em créditos e uma fórmula de pontuação. A pergunta sobre observabilidade não tem resposta clara na transcrição. |

## Comentário final

Um pequeno experimento útil com um fluxo de trabalho plausível. O principal próximo passo é uma avaliação reproduzível que separe erros gerados, correções dos revisores e impacto medido no negócio.
