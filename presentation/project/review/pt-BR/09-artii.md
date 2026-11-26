# 09 · Artii: avaliação do projeto

> Escala de 0–4 · critérios e fórmula em [instructions.md](instructions.md)

| Integrante | Número de estudante |
| --- | --- |
| Beatriz Silva | 20261250 |
| Ricardo Fernandes | 20261322 |

**Projeto:** Momento de venda do gado: combinar previsão de peso, recuperação de informações restrita à fazenda e um painel conversacional para identificar animais prontos para análise.

**Avaliador:** Rascunho assistido por IA; aguardando validação do professor · **Data e hora da avaliação (UTC):** 2026-11-24-19-29-27

**Evidências:** [Transcrição da apresentação](../../transcriptions.md), procure por “right time to sell an animal”.

**Atribuição:** Confirmada pela apresentação de Beatriz e Ricardo.

**Status:** Avaliação provisória baseada apenas na transcrição. As pontuações descrevem evidências registradas na fala, não uma implementação verificada nem notas finais dos documentos. **NE** significa não avaliável a partir desta fonte, e não zero. D1 avalia apenas o pitch; as entregas escritas e a diagramação visual continuam sem verificação. Os totais e a nota final permanecem pendentes sempre que houver um critério NE.

## A. Problema e solução (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| A1 | Problema de negócio delimitado | 3 | Os produtores usam planilhas de peso dispersas; vendas tardias aumentam os custos de alimentação e operação. A tarefa e o usuário estão claramente delimitados. |
| A2 | Métricas de sucesso: linha de base → meta, método | 3 | A proporção estimada de animais fora da meta deve cair de 15% para 10%; duas–três horas de trabalho devem cair para, no máximo, 30 minutos. Propõe-se um piloto de aproximadamente seis meses em pequenas fazendas. |
| A3 | Hipótese de solução e visão geral | 2 | A previsão e uma camada conversacional são delineadas. A qualidade dos dados é uma dependência crítica, mas o custo, a responsabilidade pela premissa e a validação preditiva não estão claros. |
| | **Subtotal** | **8/12** | Seção completa, provisória. |

## B. Uso de IA generativa e design do sistema (35%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| B1 | IA adequada para cada tarefa | 3 | A previsão específica da tarefa é separada das explicações geradas; as escolhas adicionais de classificação e reordenação não são plenamente justificadas. |
| B2 | Contexto e ferramentas | 3 | São descritos acesso específico por fazenda, recuperação de informações, verificações de esquema e rejeição de evidências fracas. A atualidade dos dados e a implementação das permissões precisam ser verificadas. |
| B3 | Salvaguardas e responsabilização | 2 | São propostas verificações de perfil, verificações de saída e validação humana durante o piloto. A terminologia de privacidade não está clara na transcrição; a regulamentação e os controles efetivamente aplicados precisam de confirmação. |
| B4 | Avaliações e observabilidade | 2 | São planejadas comparações com dados históricos, verificações de casos-armadilha e erros e comentários dos usuários, sem resultados relatados, limiares de aceitação ou rastros detalhados. |
| | **Subtotal** | **10/16** | Seção completa, provisória. |

## C. Casos de uso (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| C1 | Portfólio: priorizado, maior risco ★ | 2 | A lista semanal de animais prontos para venda é selecionada como o caso de maior risco/mais importante; o portfólio priorizado mais amplo não é enumerado. |
| C2 | História e fluxo | 3 | São descritos a consulta do produtor, os dados delimitados, a previsão, a verificação da saída e a revisão humana; evidências fracas interrompem o fluxo. Os detalhes de recuperação são limitados. |
| C3 | Catálogo de componentes e consistência | NE | Não é possível avaliar o catálogo nem a consistência entre as entregas escritas. |
| | **Subtotal** | **5 avaliados; 1 NE** | Incompleta; NE não recebe pontuação zero. |

## D. Apresentação e protótipo (15%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| D1 | Pitch e resumo de uma página | 2 | São apresentadas metas e um piloto; não são definidos um responsável concreto pela aprovação, uma solicitação com custos estimados nem os requisitos do resumo de uma página. |
| D2 | Protótipo | 2 | A demonstração mostra um painel de pesos, filtros e consultas sobre animais; não demonstra a acurácia da previsão nem o bloqueio de uma falha de acesso ou de qualidade dos dados. |
| | **Subtotal** | **4/8** | Seção completa, provisória. |

## Resumo

| Seção | Peso | Pontos | % | Ponderado |
| --- | :--: | :--: | :--: | :--: |
| A. Problema e solução | 25% | 8/12 | 66,67% | 16,67 pp |
| B. Uso de IA generativa e design do sistema | 35% | 10/16 | 62,50% | 21,88 pp |
| C. Casos de uso | 25% | 5 avaliados; 1 NE | Pendente | Pendente |
| D. Apresentação e protótipo | 15% | 4/8 | 50,00% | 7,50 pp |
| **Total** | **100%** | **27 avaliados; 1 NE** | Pendente | **Pendente** |

**Nota:** Pendente /20 — não normalize o subconjunto avaliado para gerar uma nota final.

## Pontos fortes

- Um problema de negócio concreto, com painel e interface conversacional adequados.
- A modelagem preditiva é diferenciada da interação por linguagem.

## Melhorias

- Validar as previsões em períodos reservados para teste e acompanhar dados de peso desatualizados ou ausentes.
- Demonstrar as verificações de isolamento entre fazendas e de evidências fracas com casos de falha.
- Usar a sugestão do professor para apresentar proativamente os animais relevantes e as próximas ações.

## Observações sobre perguntas e respostas

As perguntas e os comentários abaixo são paráfrases da transcrição; os comentários não são apresentados como mudanças implementadas.

| Pergunta feita / comentário | Qualidade da resposta / observações |
| --- | --- |
| Por que incluir conversa junto ao painel? | A equipe explicou que os produtores no campo podem consultar rapidamente os identificadores dos animais em um celular ou tablet. |
| Comentário do professor: o que a interface deveria fazer a seguir? | Mostrar proativamente os animais relevantes e as ações do dia, evoluindo para inteligência de negócios conversacional. |

## Comentário final

Uma interface útil e uma hipótese de negócio plausível. As principais evidências ausentes são a qualidade das previsões e o tratamento confiável de dados desatualizados ou restritos.
