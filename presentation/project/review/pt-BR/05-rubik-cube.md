# 05 · Rubik cube: avaliação do projeto

> Escala 0–4 · critérios e fórmula em [instructions.md](instructions.md)

| Integrante | Número de estudante |
| --- | --- |
| Dömötör Nagy | 20261248 |

**Projeto:** Verificação de documentos de pedidos de crédito imobiliário: combinar a análise de conteúdo por IA generativa com verificações formais em código antes da aprovação pela equipe da agência.

**Avaliador:** Rascunho elaborado com auxílio de IA; aguardando validação do professor · **Data e hora da avaliação (UTC):** 2026-11-24-19-29-27

**Evidências:** [Transcrição da apresentação](../../transcriptions.md), procure por “Hungarian market practice”.

**Identificação do grupo:** Provisória: a apresentação individual sobre o mercado húngaro parece corresponder a Dömötör Nagy / Rubik cube, mas o apresentador não é claramente identificado pelo nome. Confirme antes de usar estas pontuações.

**Status:** Avaliação provisória baseada apenas na transcrição. As pontuações descrevem as evidências registradas nas falas, não uma implementação verificada nem notas finais dos documentos. **NE** significa não avaliável com esta fonte, não zero. D1 avalia apenas a apresentação breve; as entregas escritas e a diagramação visual ainda não foram verificadas. Os totais e a nota final permanecem pendentes sempre que um critério é NE.

## A. Problema e solução (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| A1 | Problema de negócio delimitado | 3 | A equipe da agência valida os documentos de crédito imobiliário antes da análise de risco; a escala ilustrativa é de 1.000 pedidos, 180 minutos de trabalho e quase 900 ciclos de devolução para correção. |
| A2 | Métricas de sucesso: linha de base → meta, método | 2 | Os valores da linha de base são descritos como aproximados, não inteiramente reais. Não há registro de uma meta quantificada nem de um método de medição. |
| A3 | Hipótese de solução e visão geral | 2 | O fluxo de envio/validação de arquivos e a aprovação humana estão claros; os custos, uma premissa decisiva e seu responsável não estão definidos. |
| | **Subtotal** | **7/12** | Seção completa, provisória. |

## B. Uso de IA generativa e design do sistema (35%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| B1 | IA adequada para cada tarefa | 3 | A IA generativa trata do conteúdo semântico, enquanto o código verifica identificadores e se todas as páginas estão presentes: uma divisão justificada por tarefa. |
| B2 | Contexto e ferramentas | 3 | Contratos de compra, comprovantes de registro e evidências das políticas alimentam verificações distintas. São consideradas versões aprovadas das políticas; os controles de acesso e os procedimentos de atualização precisam de confirmação. |
| B3 | Salvaguardas e responsabilização | 3 | São descritas verificações de entrada/saída, evidências de auditoria e aprovação humana. Afirma-se que há bloqueio de injeção de instruções, mas isso não é demonstrado na apresentação registrada; a regulamentação não é explícita. |
| B4 | Avaliações e observabilidade | 2 | Os testes retrospectivos incluem identificadores coincidentes e divergentes; é mostrado um relatório de auditoria. A abrangência do conjunto de testes, os limiares e a rastreabilidade do modelo/prompt não estão claros. |
| | **Subtotal** | **11/16** | Seção completa, provisória. |

## C. Casos de uso (25%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| C1 | Portfólio: priorizado, maior risco ★ | NE | São mostradas três regras de validação, mas elas não são necessariamente três casos de uso na perspectiva do usuário. Não é possível estabelecer o portfólio e a prioridade por risco. |
| C2 | História e fluxo | 3 | São explicados o envio de arquivos, as constatações fundamentadas em evidências e a aceitação humana; cláusulas ausentes, identificadores divergentes e páginas faltantes fornecem exemplos de falhas. |
| C3 | Catálogo de componentes e consistência | NE | O catálogo de componentes e a consistência entre documentos não estão disponíveis. |
| | **Subtotal** | **3 avaliados; 2 NE** | Incompleta; NE não recebe pontuação zero. |

## D. Apresentação e protótipo (15%)

| ID | Critério | Pontuação (0–4) | Observações |
| --- | --- | :--: | --- |
| D1 | Pitch e resumo de uma página | 2 | O problema e o protótipo estão claros, mas não há registro de uma meta, de um piloto com custos estimados nem de uma decisão solicitada. O resumo de uma página não está disponível. |
| D2 | Protótipo | 3 | A demonstração mostra verificações semânticas e determinísticas com evidências e aprovação humana. A seleção explícita do caso de maior risco e os resultados quantificados precisam ser verificados. |
| | **Subtotal** | **5/8** | Seção completa, provisória. |

## Resumo

| Seção | Peso | Pontos | % | Ponderado |
| --- | :--: | :--: | :--: | :--: |
| A. Problema e solução | 25% | 7/12 | 58,33% | 14,58 pp |
| B. Uso de IA generativa e design do sistema | 35% | 11/16 | 68,75% | 24,06 pp |
| C. Casos de uso | 25% | 3 avaliados; 2 NE | Pendente | Pendente |
| D. Apresentação e protótipo | 15% | 5/8 | 62,50% | 9,38 pp |
| **Total** | **100%** | **26 avaliados; 2 NE** | Pendente | **Pendente** |

**Nota:** Pendente /20 — não normalize o subconjunto avaliado para obter uma nota final.

## Pontos fortes

- Uma divisão útil entre análise semântica de documentos e validação determinística.
- Exemplos concretos de divergências e evidências das políticas apoiam as decisões de quem revisa.

## Melhorias

- Confirme a identificação do grupo antes de finalizar esta avaliação.
- Defina metas para o tempo de processamento e a redução dos ciclos de devolução para correção, com um conjunto de avaliação representativo.
- Siga o comentário da sessão: defina interfaces entre fluxos de trabalho sucessivos à medida que o processo mais amplo se expande.

## Notas de perguntas e respostas

As perguntas e os comentários abaixo são paráfrases da transcrição; os comentários não são apresentados como mudanças implementadas.

| Pergunta feita / comentário | Qualidade da resposta / observações |
| --- | --- |
| Você trabalha nesta área? | O apresentador disse que é gestor de políticas, não programador. |
| Comentário do professor: como isso poderia evoluir? | Modele o processo mais amplo como fluxos de trabalho conectados, com objetivos específicos e validação humana em cada fase. |

## Comentário final

Um conceito convincente de verificação de documentos, sujeito à confirmação da identidade do apresentador. Resultados quantificados, limiares de avaliação e um piloto delimitado fortaleceriam a proposta.
