# 07 · Ceilia & Laura: avaliação do projeto

> Escala 0–4 · critérios e fórmula em [instructions.md](instructions.md)

| Integrante | Número de estudante |
| --- | --- |
| Laura Portilheiro | 20261249 |
| Cecília Jardin | 20261256 |

**Projeto:** DeliveryX: classificar reclamações de entregas de comida, aplicar políticas de compensação em código e redigir propostas com fontes para aprovação da equipe de suporte.

**Avaliador:** Rascunho elaborado com auxílio de IA; aguardando validação do professor · **Data e hora da avaliação (UTC):** 2026-11-24-19-29-27

**Evidências:** [Transcrição da apresentação](../../transcriptions.md), procure por “I call it DeliveryX”.

**Identificação do grupo:** Confirmada pela apresentação de Laura e Cecília e pelas referências posteriores às participantes.

**Status:** Avaliação provisória baseada apenas na transcrição. As pontuações descrevem as evidências registradas nas falas, não uma implementação verificada nem notas finais dos documentos. **NE** significa não avaliável com esta fonte, não zero. D1 avalia apenas a apresentação breve; as entregas escritas e a diagramação visual ainda não foram verificadas. Os totais e a nota final permanecem pendentes sempre que um critério é NE.

## A. Problema e solução (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| A1 | Problema de negócio delimitado | 3 | Um processo específico de suporte para reclamações de entregas, com uma linha de base fictícia de nove minutos e uma ilustração do custo mensal. |
| A2 | Métricas de sucesso: linha de base → meta, método | 3 | A meta é reduzir de nove para quatro minutos por meio de um piloto de quatro semanas, com dez atendentes e 500 reclamações reais. A velocidade do protótipo não constitui validação operacional. |
| A3 | Hipótese de solução e visão geral | 3 | O fluxo de sete etapas distingue classificação, cálculo conforme as políticas e aprovação. É especificado um piloto em fases; o custo operacional e a responsabilidade pela premissa precisam de confirmação. |
| | **Subtotal** | **9/12** | Seção completa, provisória. |

## B. Uso de IA generativa e design do sistema (35%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| B1 | IA adequada para cada tarefa | 3 | A classificação/explicação pelo LLM é separada das verificações de pedidos e dos cálculos de compensação em código. |
| B2 | Contexto e ferramentas | 3 | São descritos a titularidade do pedido, as fontes das políticas, fotos/recibos e os limites de compensação; a aplicação das permissões e o esquema precisam ser verificados nos artefatos. |
| B3 | Salvaguardas e responsabilização | 3 | Limites em código, um limiar de confiança de 0,6 para encaminhamento a uma pessoa, aprovação do gestor e salvaguardas contra injeção de instruções tratam de riscos concretos. As declarações sobre aprovar todas ou quase todas as respostas precisam ser conciliadas; não há registro da regulamentação. |
| B4 | Avaliações e observabilidade | 3 | Segundo o relato, dez testes de compensação e onze testes de instruções maliciosas passaram; é mostrado um registro de decisões. Avaliação com dados reservados, rastros completos e critérios explícitos de aprovação por qualidade precisam de confirmação. |
| | **Subtotal** | **12/16** | Seção completa, provisória. |

## C. Casos de uso (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| C1 | Portfólio: priorizado, maior risco ★ | 2 | Um caso de uso é priorizado para o piloto e são demonstradas variantes de reclamações; não estão claros um portfólio completo de 3–5 casos e uma marcação explícita do caso de maior risco. |
| C2 | História e fluxo | 3 | Reclamações de qualidade exigem fotos; itens faltantes seguem outro caminho. Baixa confiança e valores elevados levam ao encaminhamento a pessoas. |
| C3 | Catálogo de componentes e consistência | NE | Os identificadores dos componentes e a consistência entre a apresentação, o resumo de uma página e os documentos de casos de uso não estão disponíveis. |
| | **Subtotal** | **5 avaliados; 1 NE** | Incompleta; NE não recebe pontuação zero. |

## D. Apresentação e protótipo (15%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| D1 | Pitch e resumo de uma página | 3 | A apresentação breve informa uma meta de tempo e um piloto de quatro semanas em fases. A responsabilidade pela decisão e o cumprimento dos requisitos do resumo de uma página permanecem sem verificação. |
| D2 | Protótipo | 3 | A demonstração mostra casos de qualidade e itens faltantes, com compensação fundamentada em fontes e aprovação. Um ataque bloqueado é discutido, mas não é demonstrado com sucesso na interação registrada. |
| | **Subtotal** | **6/8** | Seção completa, provisória. |

## Resumo

| Seção | Peso | Pontos | % | Ponderado |
| --- | :--: | :--: | :--: | :--: |
| A. Problema e solução | 25% | 9/12 | 75,00% | 18,75 pp |
| B. Uso de IA generativa e design do sistema | 35% | 12/16 | 75,00% | 26,25 pp |
| C. Casos de uso | 25% | 5 avaliados; 1 NE | Pendente | Pendente |
| D. Apresentação e protótipo | 15% | 6/8 | 75,00% | 11,25 pp |
| **Total** | **100%** | **32 avaliados; 1 NE** | Pendente | **Pendente** |

**Nota:** Pendente /20 — não normalize o subconjunto avaliado para obter uma nota final.

## Pontos fortes

- Os cálculos das políticas permanecem em código, com limiares explícitos para encaminhamento.
- A demonstração distingue os tipos de reclamação e torna visível a política que fundamenta a proposta.

## Melhorias

- Execute a comparação A/B sugerida usando casos reais de suporte e pessoas reais.
- Esclareça os limites de reembolso e de compensação e exatamente quais respostas exigem aprovação humana.
- Publique os casos de teste e seus resultados, incluindo ataques malsucedidos e erros observados anteriormente.

## Notas de perguntas e respostas

As perguntas e os comentários abaixo são paráfrases da transcrição; os comentários não são apresentados como mudanças implementadas.

| Pergunta feita / comentário | Qualidade da resposta / observações |
| --- | --- |
| Qual é o problema em poucas palavras? | O tratamento lento de reclamações consome tempo da equipe de suporte e mantém os clientes esperando. |
| Comentário do professor: como o piloto deve ser avaliado? | Compare o processo existente com o assistente usando casos reais e refine as regras de participação humana. |

## Comentário final

Um protótipo prático de suporte com controles explícitos de políticas. O próximo passo é obter evidências operacionais e definir uma política de aprovação sem ambiguidades.
