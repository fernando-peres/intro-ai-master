# 04 · unAImed: avaliação do projeto

> Escala 0–4 · critérios e fórmula em [instructions.md](instructions.md)

| Integrante | Número de matrícula |
| --- | --- |
| Francisco Leite | 20180557 |
| Ali Baydoun | 20261257 |

**Projeto:** Compass: um assistente de orientações selecionadas sobre saúde mental e apoio psicossocial, com citações, verificações de versão e roteamento fixo para perguntas sensíveis.

**Avaliador:** Rascunho com apoio de IA; pendente de validação pelo professor · **Data e hora da avaliação (UTC):** 2026-11-24-19-29-27

**Evidências:** [Transcrição da apresentação](../../transcriptions.md), procure por “introducing Compass”.

**Atribuição:** Confirmada: Francisco e Ali são apresentados como unAImed imediatamente antes desta apresentação.

**Status:** Avaliação provisória baseada apenas na transcrição. As pontuações descrevem evidências registradas na fala, não uma implementação verificada nem notas finais dos documentos. **NE** significa que não é possível avaliar com esta fonte, e não zero. D1 avalia apenas a apresentação breve; os materiais escritos e o leiaute visual continuam sem verificação. Os totais e a nota final permanecem pendentes sempre que algum critério for NE.

## A. Problema e solução (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| A1 | Problema de negócio delimitado | 3 | A equipe pesquisa em orientações extensas e versionadas para fundamentar relatórios e respostas; é informada uma referência inicial de 20 minutos por pesquisa. Os números financeiros são inconsistentes na transcrição. |
| A2 | Métricas de sucesso: referência inicial → meta, método | 3 | As metas incluem menos de três minutos, 100% de roteamento de casos sensíveis, no máximo 10% de alertas falsos, pelo menos 90% de respostas com respaldo e zero versões desatualizadas; os protocolos de medição não estão totalmente especificados. |
| A3 | Hipótese de solução e visão geral | 3 | São explicados um fluxo de trabalho roteado por código e uma biblioteca com curadoria. A manutenção da biblioteca é atribuída à equipe de orientações; são informados os custos de desenvolvimento e os custos mensais. |
| | **Subtotal** | **9/12** | Seção completa, provisória. |

## B. Uso de IA generativa e design do sistema (35%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| B1 | IA adequada para cada tarefa | 3 | Um fluxo de trabalho é escolhido explicitamente em vez de um agente. Respostas sensíveis usam um protocolo fixo; a IA generativa produz respostas de orientação com respaldo nas fontes. |
| B2 | Contexto e ferramentas | 3 | São descritos documentos selecionados e versionados, citações, mascaramento de dados pessoais e abstenção quando há pouca evidência; as regras de acesso e o esquema de saída precisam ser verificados. |
| B3 | Salvaguardas e responsabilidade | 3 | O roteamento de casos sensíveis e as verificações de citação/versão tratam riscos concretos. O professor identifica a necessidade de uma salvaguarda de saída caso a classificação não detecte uma entrada sensível; o tratamento regulatório não é estabelecido. |
| B4 | Avaliações e observabilidade | 3 | Segundo o relato, o Copilot falhou em três de seis casos. O protótipo testa versões atuais, ausência de evidências e roteamento de casos sensíveis; não são demonstrados ampla cobertura adversarial nem rastros completos. |
| | **Subtotal** | **12/16** | Seção completa, provisória. |

## C. Casos de uso (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| C1 | Portfólio: priorizado, caso de maior risco ★ | 3 | Quatro casos de uso são claramente identificados; o roteamento de casos sensíveis é explicitamente o primeiro e o de maior risco. |
| C2 | História e fluxo | 3 | O fluxo distingue consultas sensíveis e comuns, abstenção e orientações conflitantes; os usuários mantêm a responsabilidade pelas ações posteriores. |
| C3 | Catálogo de componentes e consistência | NE | Não é possível avaliar pela transcrição o catálogo completo nem a consistência entre os materiais entregues. |
| | **Subtotal** | **6 avaliados; 1 NE** | Incompleta; NE não recebe pontuação zero. |

## D. Apresentação e protótipo (15%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| D1 | Pitch e resumo de uma página | 3 | Solicita-se uma decisão da liderança global/TI central para um piloto de seis semanas, com 30 usuários em três países, com custo de desenvolvimento de 20K e custo mensal de 1,2K. A moeda e as alegações inconsistentes de economia precisam ser verificadas; o resumo de uma página não foi verificado. |
| D2 | Protótipo | 3 | Três perguntas da demonstração testam rejeição de versão, ausência de evidências e roteamento fixo de casos sensíveis. Isso dá respaldo ao conceito de risco, mas não estabelece a segurança abrangente do classificador. |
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

- Um fluxo de trabalho claro, com um responsável pela dependência de manutenção da biblioteca.
- Metas específicas de qualidade e uma demonstração que inclui abstenção e roteamento de casos sensíveis.

## Melhorias

- Adicione uma verificação de segurança na saída para consultas sensíveis não detectadas na entrada, como sugerido na sessão.
- Teste paráfrases e entradas adversariais com rótulos revisados de forma independente.
- Concilie os números de economia mensal/anual e documente o método de medição.

## Observações sobre perguntas e respostas

As perguntas e os comentários abaixo são paráfrases da transcrição; os comentários não são apresentados como alterações implementadas.

| Pergunta feita / comentário | Qualidade da resposta / observações |
| --- | --- |
| Comentário do professor: como são contidas as consequências de não detectar uma entrada sensível na classificação? | Foi recomendada uma salvaguarda de saída. A transcrição não comprova que essa verificação adicional foi implementada. |

## Comentário final

Uma proposta clara, consciente dos riscos, com uma solicitação concreta de piloto. A tarefa crítica de validação é a detecção de consultas sensíveis e a contenção das consequências quando essa detecção falha.
