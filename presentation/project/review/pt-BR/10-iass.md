# 10 · IASS: avaliação do projeto

> Escala de 0–4 · critérios e fórmula em [instructions.md](instructions.md)

| Integrante | Número de estudante |
| --- | --- |
| Alberto Araujo | 20261589 |
| Filipe Ribeiro | 20261614 |

**Projeto:** Dossiês clínicos da Segurança Social: preparar evidências médicas atualizadas antes das comissões de avaliação da aptidão para o trabalho, deixando a decisão aos médicos.

**Avaliador:** Rascunho assistido por IA; aguardando validação do professor · **Data e hora da avaliação (UTC):** 2026-11-24-19-29-27

**Evidências:** [Transcrição da apresentação](../../transcriptions.md), procure por “Alberto and Felipe”.

**Atribuição:** Confirmada pela apresentação de Alberto e Felipe e pelo tema da Segurança Social.

**Status:** Avaliação provisória baseada apenas na transcrição. As pontuações descrevem evidências registradas na fala, não uma implementação verificada nem notas finais dos documentos. **NE** significa não avaliável a partir desta fonte, e não zero. D1 avalia apenas o pitch; as entregas escritas e a diagramação visual continuam sem verificação. Os totais e a nota final permanecem pendentes sempre que houver um critério NE.

## A. Problema e solução (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| A1 | Problema de negócio delimitado | 3 | Um gargalo específico na avaliação pelas comissões, com uma linha de base relatada de dez minutos por exame e mais de 300.000 exames anuais. |
| A2 | Métricas de sucesso: linha de base → meta, método | 3 | Propõem-se a redução de dez para cinco minutos e a duplicação da capacidade; uma comparação A/B inclui divergências nos resultados. Os benefícios financeiros relatados continuam sendo projeções, com transcrição ambígua da moeda e dos honorários. |
| A3 | Hipótese de solução e visão geral | 3 | São explicados um fluxo de coleta e síntese anterior à comissão e sua justificativa econômica. As dependências jurídicas e de acesso aos dados são reconhecidas, mas as responsabilidades e o custo operacional precisam de mais detalhes. |
| | **Subtotal** | **9/12** | Seção completa, provisória. |

## B. Uso de IA generativa e design do sistema (35%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| B1 | IA adequada para cada tarefa | 3 | As tarefas conhecidas são explicitamente encaminhadas por código; a IA generativa sintetiza documentos e uma fórmula separada estima o tempo de recuperação. |
| B2 | Contexto e ferramentas | 3 | Relatórios médicos, decisões anteriores e outros dados do sistema alimentam um dossiê preparado na noite anterior, com links para as fontes restaurados após o mascaramento. As garantias de acesso e atualidade precisam ser verificadas. |
| B3 | Salvaguardas e responsabilização | 3 | Os médicos decidem; o GDPR, a reidentificação e a revisão jurídica são explicitamente abordados. Não são estabelecidos detalhes da aplicação dos controles, da validação das saídas nem do tratamento do EU AI Act. |
| B4 | Avaliações e observabilidade | 2 | Na comparação planejada, um ATC/médico responsável revisa resultados divergentes. Não são apresentados um conjunto de testes concluído, limiares de qualidade clínica nem rastros completos. |
| | **Subtotal** | **11/16** | Seção completa, provisória. |

## C. Casos de uso (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| C1 | Portfólio: priorizado, maior risco ★ | NE | Vários casos de uso são mencionados, mas apenas a preparação do dossiê é descrita; não é possível avaliar o tamanho do portfólio, a prioridade nem a indicação do caso de maior risco. |
| C2 | História e fluxo | 3 | Coleta, mascaramento, síntese, consulta às fontes e decisão médica formam um fluxo claro. A recuperação diante de registros ausentes ou conflitantes não é detalhada. |
| C3 | Catálogo de componentes e consistência | NE | A transcrição não estabelece o catálogo de componentes nem a consistência entre as entregas. |
| | **Subtotal** | **3 avaliados; 2 NE** | Incompleta; NE não recebe pontuação zero. |

## D. Apresentação e protótipo (15%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| D1 | Pitch e resumo de uma página | 2 | A apresentação oferece uma justificativa quantificada para uma prova de conceito, mas os valores de economia precisam ser verificados e não há registro de uma solicitação de decisão com prazo e responsável; o resumo de uma página não está disponível. |
| D2 | Protótipo | 2 | Uma demonstração com dados sintéticos mostra uma agenda, um dossiê, documentos-fonte e a decisão final. Ela não comprova a fidelidade do resumo nem a segurança de exames mais rápidos. |
| | **Subtotal** | **4/8** | Seção completa, provisória. |

## Resumo

| Seção | Peso | Pontos | % | Ponderado |
| --- | :--: | :--: | :--: | :--: |
| A. Problema e solução | 25% | 9/12 | 75,00% | 18,75 pp |
| B. Uso de IA generativa e design do sistema | 35% | 11/16 | 68,75% | 24,06 pp |
| C. Casos de uso | 25% | 3 avaliados; 2 NE | Pendente | Pendente |
| D. Apresentação e protótipo | 15% | 4/8 | 50,00% | 7,50 pp |
| **Total** | **100%** | **27 avaliados; 2 NE** | Pendente | **Pendente** |

**Nota:** Pendente /20 — não normalize o subconjunto avaliado para gerar uma nota final.

## Pontos fortes

- As decisões médicas permanecem com os médicos, com acesso às evidências que as fundamentam.
- A comparação proposta verifica divergências nos resultados, além da economia de tempo.

## Melhorias

- Definir limiares de fidelidade do resumo e de omissões antes de avaliar a economia de tempo.
- Especificar o tratamento de evidências ausentes ou conflitantes, a revisão com responsabilidades definidas e os controles de privacidade.
- Conciliar as premissas financeiras e dividir o sistema maior em fluxos conectados e testáveis.

## Observações sobre perguntas e respostas

As perguntas e os comentários abaixo são paráfrases da transcrição; os comentários não são apresentados como mudanças implementadas.

| Pergunta feita / comentário | Qualidade da resposta / observações |
| --- | --- |
| Como o piloto comparará os resultados? | As avaliações habituais de dez minutos são comparadas com avaliações de cinco minutos apoiadas pelo dossiê; um ATC/médico responsável investiga decisões divergentes. |
| Comentário do professor: como o sistema maior deveria ser estruturado? | Usar fases e fluxos conectados, considerando ferramentas especializadas quando apropriado. |

## Comentário final

Uma proposta substancial e bem fundamentada. Uma prova de conceito deve estabelecer a fidelidade das evidências e a qualidade das decisões antes de considerar como alcançadas a redução do tempo dos exames ou as economias projetadas.
