# 03 · RPF: avaliação do projeto

> Escala 0–4 · critérios e fórmula em [instructions.md](instructions.md)

| Integrante | Número de matrícula |
| --- | --- |
| Rui Gago | 20261245 |
| Pedro Botelho | 20261246 |
| Filipe França | 20261251 |

**Projeto:** Classificação de despesas de veículos da empresa: regras e coleta de evidências com limites definidos propõem rótulos de uso profissional/pessoal para aprovação pelo motorista e pelo RH.

**Avaliador:** Rascunho com apoio de IA; pendente de validação pelo professor · **Data e hora da avaliação (UTC):** 2026-11-24-19-29-27

**Evidências:** [Transcrição da apresentação](../../transcriptions.md), procure por “company car statement”.

**Atribuição:** Confirmada pela apresentação de Rui, Pedro e Felipe; a grafia na transcrição difere da lista de integrantes.

**Status:** Avaliação provisória baseada apenas na transcrição. As pontuações descrevem evidências registradas na fala, não uma implementação verificada nem notas finais dos documentos. **NE** significa que não é possível avaliar com esta fonte, e não zero. D1 avalia apenas a apresentação breve; os materiais escritos e o leiaute visual continuam sem verificação. Os totais e a nota final permanecem pendentes sempre que algum critério for NE.

## A. Problema e solução (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| A1 | Problema de negócio delimitado | 3 | Uma tarefa concreta de classificação mensal de despesas para funcionários e RH; 30 minutos por motorista e uma empresa com 100 veículos ilustram a escala. |
| A2 | Métricas de sucesso: referência inicial → meta, método | 3 | As metas incluem a redução de 30 para oito minutos e mais de 70% de resolução automática. Relata-se uma comparação de 61% contra 82%, mas o tamanho da amostra e a medição dos erros precisam ser confirmados. |
| A3 | Hipótese de solução e visão geral | 3 | O código direciona regras, coleta de evidências, explicações e aprovações. Propõe-se um custo inferior a EUR 1 por veículo; a premissa decisiva de acesso aos dados precisa de um responsável. |
| | **Subtotal** | **9/12** | Seção completa, provisória. |

## B. Uso de IA generativa e design do sistema (35%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| B1 | IA adequada para cada tarefa | 3 | As regras precedem um agente com limites definidos para casos ambíguos; o protótipo substitui declaradamente o agente de evidências por um script fixo. |
| B2 | Contexto e ferramentas | 3 | São especificados extratos, política, registros de afastamento e possíveis ferramentas de calendário/CRM; as integrações reais e as permissões das ferramentas continuam sem comprovação. |
| B3 | Salvaguardas e responsabilidade | 3 | São abordados a aprovação pelo motorista e pelo RH, os estornos, as sinalizações de conflito e os riscos dos dados dos funcionários. São mencionados o GDPR e uma proposta de avaliação de impacto; as afirmações jurídicas não foram verificadas de forma independente. |
| B4 | Avaliações e observabilidade | 3 | São mostrados resultados com apenas regras e com regras mais evidências, além de rastros de transações. É informado um limiar de roteamento de 0,80; a cobertura de dados reservados para teste e de casos adversariais continua pouco clara. |
| | **Subtotal** | **12/16** | Seção completa, provisória. |

## C. Casos de uso (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| C1 | Portfólio: priorizado, caso de maior risco ★ | 3 | São declarados cinco casos de uso e selecionado o mais relevante/de maior risco; a ordenação completa do portfólio depende dos documentos entregues. |
| C2 | História e fluxo | 3 | O exemplo da véspera de Natal conecta ambiguidade, evidências, explicação e duas aprovações; são discutidos o estorno e o tratamento da ausência de resposta. |
| C3 | Catálogo de componentes e consistência | NE | A transcrição não permite estabelecer o catálogo completo nem a concordância entre os materiais entregues. |
| | **Subtotal** | **6 avaliados; 1 NE** | Incompleta; NE não recebe pontuação zero. |

## D. Apresentação e protótipo (15%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| D1 | Pitch e resumo de uma página | 3 | Um piloto de três meses, uma meta de tempo, uma comparação e uma proposta de custo unitário sustentam a apresentação breve. O leiaute do resumo de uma página e a identificação do responsável pela decisão não foram verificados. |
| D2 | Protótipo | 3 | O fluxo de classificação e aprovação de risco é demonstrado com rastros; a coleta de evidências é simulada, portanto a confiabilidade do agente/das ferramentas em execução ao vivo não está comprovada. |
| | **Subtotal** | **6/8** | Seção completa, provisória. |

## Resumo

| Seção | Peso | Pontos | % | Ponderado |
| --- | :--: | :--: | :--: | :--: |
| A. Problema e solução | 25% | 9/12 | 75,00% | 18,75 pp |
| B. Uso de IA generativa e design do sistema | 35% | 12/16 | 75,00% | 26,25 pp |
| C. Casos de uso | 25% | 6 avaliados; 1 NE | Pendente | Pendente |
| D. Apresentação e protótipo | 15% | 6/8 | 75,00% | 11,25 pp |
| **Total** | **100%** | **33 avaliados; 1 NE** | Pendente | **Pendente** |

**Nota:** Pendente /20 — não normalize o subconjunto avaliado para obter uma nota final.

## Pontos fortes

- Uma divisão fundamentada entre regras, coleta de evidências com limites definidos e decisões humanas.
- Uma comparação explícita com o uso apenas de regras e a divulgação transparente de que o agente é simulado.

## Melhorias

- Valide a melhoria alegada em transações reservadas para teste, usando integrações reais.
- Calibre a confiança e meça cobranças pessoais indevidas separadamente do sucesso geral.
- Defina o acesso, a imutabilidade das evidências e o comportamento de auditoria/estorno antes da integração com a folha de pagamento.

## Observações sobre perguntas e respostas

As perguntas e os comentários abaixo são paráfrases da transcrição; os comentários não são apresentados como alterações implementadas.

| Pergunta feita / comentário | Qualidade da resposta / observações |
| --- | --- |
| Como a confiança é usada? | Um limiar de 0,80 e uma sinalização independente de conflito entre regras encaminham casos para obtenção de evidências adicionais. |
| Qual é a proposta de negócio e de custo operacional? | Um serviço voltado a empresas, com custo operacional proposto inferior a EUR 1 por veículo. |
| Casos de alta confiança poderiam ser pré-aprovados? | O grupo discutiu uma automação configurável, mantendo a supervisão humana porque há movimentação de dinheiro. |

## Comentário final

Um fluxo de trabalho bem fundamentado, com uma comparação útil com a referência inicial. Sua alegação mais forte ainda depende da substituição da coleta simulada de evidências e da validação do risco de classificação.
