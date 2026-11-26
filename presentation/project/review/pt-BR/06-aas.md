# 06 · AAS: avaliação do projeto

> Escala 0–4 · critérios e fórmula em [instructions.md](instructions.md)

| Integrante | Número de estudante |
| --- | --- |
| Ana Leal | 20261503 |
| Sonia Contreras | 20261327 |

**Projeto:** Fluxo de documentação de obras: reunir evidências de presença e seguro, identificar documentos faltantes e redigir solicitações para aprovação do gestor.

**Avaliador:** Rascunho elaborado com auxílio de IA; aguardando validação do professor · **Data e hora da avaliação (UTC):** 2026-11-24-19-29-27

**Evidências:** [Transcrição da apresentação](../../transcriptions.md), procure por “I have already opened 6”.

**Identificação do grupo:** Provisória: Ana e Sonia são chamadas para se preparar antes deste trecho, e a chamada posterior sugere que já apresentaram. As falas individuais não são claramente identificadas; confirme a atribuição ao grupo AAS.

**Status:** Avaliação provisória baseada apenas na transcrição. As pontuações descrevem as evidências registradas nas falas, não uma implementação verificada nem notas finais dos documentos. **NE** significa não avaliável com esta fonte, não zero. D1 avalia apenas a apresentação breve; as entregas escritas e a diagramação visual ainda não foram verificadas. Os totais e a nota final permanecem pendentes sempre que um critério é NE.

## A. Problema e solução (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| A1 | Problema de negócio delimitado | 3 | Uma pessoa proprietária de negócios atende a solicitações de documentos de canteiros de obras em diferentes negócios; são descritas horas de busca manual, embora as declarações sobre os tempos sejam inconsistentes. |
| A2 | Métricas de sucesso: linha de base → meta, método | 2 | Afirma-se uma redução para menos de dez minutos; não são fornecidos um procedimento reproduzível de cronometragem, o tamanho da amostra nem a separação entre tempo de espera e trabalho ativo. |
| A3 | Hipótese de solução e visão geral | 3 | Um fluxo de trabalho conecta presença, certificados e rascunhos. Registros confiáveis e acessíveis são explicitamente a premissa principal; não estão definidos um responsável nem o custo operacional. |
| | **Subtotal** | **8/12** | Seção completa, provisória. |

## B. Uso de IA generativa e design do sistema (35%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| B1 | IA adequada para cada tarefa | 3 | Um fluxo de trabalho no n8n usa Gemini para extrair conteúdo de e-mails/PDFs e etapas determinísticas para validação e aprovação. |
| B2 | Contexto e ferramentas | 2 | Confirmações de presença, certificados datados e seguros específicos para cada atividade são contextos relevantes. Controles de acesso, atualização das fontes e um esquema formal precisam de confirmação. |
| B3 | Salvaguardas e responsabilização | 2 | A aprovação do gestor condiciona o envio de solicitações; são identificados riscos de datas incorretas, seguro inadequado e erros de arquivamento. Os controles de privacidade e os detalhes da validação em código não são mostrados integralmente. |
| B4 | Avaliações e observabilidade | 2 | São relatados dois cenários e seis validações; os eventos de aprovação/rejeição são registrados. A cobertura, os limiares de qualidade e os rastros completos do modelo não estão estabelecidos. |
| | **Subtotal** | **9/16** | Seção completa, provisória. |

## C. Casos de uso (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| C1 | Portfólio: priorizado, maior risco ★ | 3 | Três casos de uso abrangem solicitações de clientes, requisitos programados e arquivamento de documentos renovados; as solicitações de clientes são explicitamente as de maior risco e foram selecionadas para a demonstração. |
| C2 | História e fluxo | 3 | A demonstração distingue uma presença ainda não confirmada de um certificado faltante, preserva o resultado do trabalhador não afetado e pausa para aprovação. |
| C3 | Catálogo de componentes e consistência | NE | Não há evidências do catálogo completo de componentes nem da consistência entre as entregas. |
| | **Subtotal** | **6 avaliados; 1 NE** | Incompleta; NE não recebe pontuação zero. |

## D. Apresentação e protótipo (15%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| D1 | Pitch e resumo de uma página | 2 | A apresentação breve conecta um problema operacional a uma meta e a uma demonstração; não estão estabelecidos um piloto com custos estimados, uma decisão solicitada com responsável identificado nem o cumprimento dos requisitos do resumo de uma página. |
| D2 | Protótipo | 3 | Dois cenários mostram mudanças nas evidências, tratamento de documentos faltantes e aprovação humana no fluxo de risco selecionado; a validação mais ampla permanece limitada. |
| | **Subtotal** | **5/8** | Seção completa, provisória. |

## Resumo

| Seção | Peso | Pontos | % | Ponderado |
| --- | :--: | :--: | :--: | :--: |
| A. Problema e solução | 25% | 8/12 | 66,67% | 16,67 pp |
| B. Uso de IA generativa e design do sistema | 35% | 9/16 | 56,25% | 19,69 pp |
| C. Casos de uso | 25% | 6 avaliados; 1 NE | Pendente | Pendente |
| D. Apresentação e protótipo | 15% | 5/8 | 62,50% | 9,38 pp |
| **Total** | **100%** | **28 avaliados; 1 NE** | Pendente | **Pendente** |

**Nota:** Pendente /20 — não normalize o subconjunto avaliado para obter uma nota final.

## Pontos fortes

- Um problema concreto fundamentado nas operações existentes do negócio.
- A demonstração testa mudanças nas evidências e pontos de aprovação, em vez de apenas um fluxo sem falhas com documentação completa.

## Melhorias

- Confirme a identificação do grupo antes de finalizar esta avaliação.
- Meça separadamente o tempo de trabalho ativo e a espera externa; amplie os testes para além de dois cenários.
- Defina verificações de validade, procedência e acesso aos documentos; use modelos de requisitos específicos por contrato quando disponíveis.

## Notas de perguntas e respostas

As perguntas e os comentários abaixo são paráfrases da transcrição; os comentários não são apresentados como mudanças implementadas.

| Pergunta feita / comentário | Qualidade da resposta / observações |
| --- | --- |
| Os requisitos documentais poderiam ser organizados em modelos por empresa? | A apresentadora disse que isso é possível quando o contrato especifica quais documentos devem ser entregues a cada mês. |

## Comentário final

Um fluxo de trabalho prático com uma demonstração útil em dois cenários. Confirme a identificação do grupo e fortaleça os controles documentais e as evidências mensuráveis do piloto.
