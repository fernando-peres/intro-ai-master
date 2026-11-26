# 02 · DuoGen: avaliação do projeto

> Escala 0–4 · critérios e fórmula em [instructions.md](instructions.md)

| Integrante | Número de matrícula |
| --- | --- |
| Constanze Jürgens | 20261326 |
| Nur İpek | 20261255 |
| Luis Alves | 20261534 |

**Projeto:** Railwayman: um assistente de conhecimento fundamentado em fontes para técnicos ferroviários que diagnosticam falhas em oficinas.


## A. Problema e solução (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| A1 | Problema de negócio delimitado | 3 | Técnicos das oficinas pesquisam em manuais, fichas de fornecedores e ordens de serviço dispersos; uma estimativa de 54 minutos por ordem de serviço quantifica o problema. |
| A2 | Métricas de sucesso: referência inicial → meta, método | 3 | A redução relatada é uma meta, não é uma economia comprovada; propõe-se validá-la com técnicos e trens reais. |
| A3 | Hipótese de solução e visão geral | 3 | São explicados um fluxo de recuperação de informações, verificações de segurança e a decisão do técnico; relata-se um custo de aproximadamente dois centavos por execução. A responsabilidade pela premissa crítica não é explícita. |
| | **Subtotal** | **9/12** | Seção completa, provisória. |

## B. Uso de IA generativa e design do sistema (35%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| B1 | IA adequada para cada tarefa | 3 | A recuperação, a ordenação e a geração de respostas são separadas. Declara-se explicitamente que o reordenador baseado em LLM proposto não está em execução na demonstração. |
| B2 | Contexto e ferramentas | 3 | São usados documentos aprovados, pertinência ao trem, metadados de revisão/página e ordens de serviço anteriores. Os procedimentos de permissão e atualização precisam ser confirmados. |
| B3 | Salvaguardas e responsabilidade | 3 | Verificações de entrada, execução e saída rejeitam solicitações inseguras e respostas sem respaldo; o julgamento do técnico continua central. O tratamento regulatório não é claro. |
| B4 | Avaliações e observabilidade | 3 | Segundo o relato, 42 cenários passaram; são mencionadas 50 regras de referência e outras contagens de testes. Os rastros mostram informações do fluxo de trabalho e do modelo, mas é preciso conciliar as suítes exatas, os limiares e os critérios dos experimentos. |
| | **Subtotal** | **12/16** | Seção completa, provisória. |

## C. Casos de uso (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| C1 | Portfólio: priorizado, caso de maior risco ★ | 3 | O diagnóstico de falhas é explicitamente o caso de maior valor e maior risco; são discutidos transferência de conhecimento, casos anteriores, conflitos e futura entrada por foto. |
| C2 | História e fluxo | 3 | A demonstração inclui esclarecimentos, recuperação de fontes e solicitações bloqueadas, com o técnico decidindo o que fazer. |
| C3 | Catálogo de componentes e consistência | NE | Os IDs entre os materiais entregues e o catálogo completo não estão disponíveis na transcrição. |
| | **Subtotal** | **6 avaliados; 1 NE** | Incompleta; NE não recebe pontuação zero. |

## D. Apresentação e protótipo (15%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| D1 | Pitch e resumo de uma página | 3 | A apresentação breve informa uma meta, o custo unitário e a validação em campo na próxima etapa. O resumo de uma página e a estrutura exata dos slides não foram verificados. |
| D2 | Protótipo | 3 | A transcrição registra uma demonstração de diagnóstico, esclarecimentos, contexto das fontes e um rastro de injeção bloqueada; as evidências numéricas de segurança ainda dependem dos artefatos de teste. |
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

- Os controles de segurança e os rastros de execução são centrais ao projeto.
- A equipe distingue os resultados de testes relatados das economias de tempo em campo ainda não comprovadas.

## Melhorias

- Concilie as diferentes contagens de testes e publique os limiares de aceitação por dimensão.
- Atribua um responsável pela aprovação e atualização dos documentos e pelos conflitos entre revisões.
- Teste uma interface de voz junto com a entrada por foto com técnicos em campo.

## Observações sobre perguntas e respostas

As perguntas e os comentários abaixo são paráfrases da transcrição; os comentários não são apresentados como alterações implementadas.

| Pergunta feita / comentário | Qualidade da resposta / observações |
| --- | --- |
| Qual é o problema e qual é a solução proposta? | A equipe explicou o diagnóstico mais rápido, a menor dependência do conhecimento individual e um assistente de recuperação de informações documentado. |
| O fluxo de trabalho exibido muda conforme a execução? | Sim: a equipe disse que um componente de observabilidade posterior à execução registra o rastro usado na visualização. |
| Quais dispositivos os técnicos usam? | Celulares ou tablets; foi sugerida a entrada por voz junto com o recurso de imagem planejado. |

## Comentário final

Um protótipo sólido, focado em segurança, com visibilidade útil dos rastros de execução. A validação em campo e uma suíte de avaliação claramente documentada são as principais evidências ainda necessárias.
