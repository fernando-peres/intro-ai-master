# Avaliação do projeto: instruções

Como pontuar o projeto de Design de Sistemas de IA Generativa de cada grupo. Uma página por grupo (`01-mms.md` … `12-ip.md`).

> As orientações não são regras rígidas. Valorize um desvio justificado; penalize um desvio sem explicação.

## Quando

| Etapa | Quando | O que avaliar |
| --- | --- | --- |
| Ler as entregas | Antes de 17 de novembro de 2026 | A, B, C (apresentação do projeto, casos de uso, resumo de uma página) |
| Apresentação ao vivo | Terça-feira, 17 de novembro de 2026 | D (pitch, protótipo) e ajustar A–C após as perguntas e respostas |

## Escala (0–4, por critério)

| Pontuação | Nível | Significado |
| :--: | --- | --- |
| 0 | Ausente | Ausente ou contradiz as orientações |
| 1 | Fraco | Mencionado, mas vago, genérico ou sem justificativa |
| 2 | Adequado | Presente e correto, com lacunas nas evidências ou na especificidade |
| 3 | Bom | Específico, justificado e consistente; pequenas lacunas |
| 4 | Excelente | Específico, justificado e mensurável; antecipa falhas e escolhas com vantagens e desvantagens |

## Critérios (12)

### A. Problema e solução: 25%

| ID | Critério | O que observar | 2 vs 4 |
| --- | --- | --- | --- |
| A1 | Problema de negócio delimitado | Um processo, um grupo de usuários; usuário, tarefa, causa e consequência mensurável | 2: problema real, escopo amplo · 4: escopo bem delimitado, causa e custo do problema quantificados |
| A2 | Métricas de sucesso | Linha de base → meta, método de medição; escopo e o que está fora dele | 2: metas sem linha de base ou método · 4: toda métrica tem linha de base, meta e método |
| A3 | Hipótese de solução e visão geral | Hipótese (capacidade, usuários, tarefa, linha de base → meta, riscos, salvaguardas); um diagrama do sistema; premissa central com responsável; valor em relação ao custo operacional | 2: diagrama, mas sem premissa declarada · 4: a premissa que inviabiliza o projeto é identificada e tem responsável; o valor compensa o custo |

### B. Uso de IA generativa e design do sistema: 35%

| ID | Critério | O que observar | 2 vs 4 |
| --- | --- | --- | --- |
| B1 | IA adequada para cada tarefa | A opção mais simples que funciona: regras / modelo específico para a tarefa / IA generativa; fluxo de trabalho antes de agente; qual alternativa mais simples foi descartada e por quê | 2: IA generativa em tudo, de forma plausível · 4: abordagem escolhida por tarefa, agente apenas quando o modelo precisa decidir o caminho |
| B2 | Contexto e ferramentas | Fontes de contexto com regras de atualização e acesso; esquema de saída; argumentos das ferramentas validados; ferramentas de ação limitadas ou aprovadas; apenas os blocos necessários, com justificativa para os omitidos | 2: blocos listados genericamente · 4: cada bloco justificado, acesso e ações de escrita controlados |
| B3 | Salvaguardas e responsabilidade | Salvaguardas adequadas ao risco (entrada, execução, saída) e implementadas em código; decisão humana efetiva, não apenas formal; GDPR / Regulamento de IA da UE mencionados | 2: “o prompt diz para não fazer” · 4: verificações obrigatórias, responsável por cada decisão, regulamentação abordada |
| B4 | Avaliações e observabilidade | Conjunto de testes (normais, difíceis, casos-limite, adversariais) com um limiar por dimensão; rastreabilidade até entrada, fontes, ferramentas, prompt e versão do modelo; experimentos com uma métrica de decisão | 2: “vamos testar” · 4: conjunto de testes + limiares por caso de uso, rastros de execução e um experimento definido |

### C. Casos de uso: 25%

| ID | Critério | O que observar | 2 vs 4 |
| --- | --- | --- | --- |
| C1 | Portfólio | 3–5 casos de uso, priorizados, com o mais arriscado marcado com ★ | 2: lista sem prioridade · 4: prioridade clara, caso mais arriscado escolhido e projetado primeiro |
| C2 | História e fluxo | Usuário, gatilho, resultado, valor; onde uma pessoa decide; o que acontece quando uma etapa falha; autonomia por etapa | 2: apenas o caminho sem falhas · 4: caminhos de falha e autonomia por etapa explícitos |
| C3 | Catálogo de componentes e consistência | Cada componente listado uma única vez (ID, nome, tipo), usado por um caso de uso; números, nomes e IDs coincidem na apresentação do projeto, nos casos de uso, no resumo de uma página e no pitch | 2: catálogo com divergências · 4: total consistência entre todas as entregas |

### D. Apresentação e protótipo: 15%

| ID | Critério | O que observar | 2 vs 4 |
| --- | --- | --- | --- |
| D1 | Pitch e resumo de uma página | 5 slides, com títulos que expressam conclusões; números (linha de base, meta, limiares); resumo que cabe em uma página, ≤ 3 riscos com salvaguardas; termina com uma decisão (o quê, quem, até quando) | 2: títulos descritivos, sem pedido de decisão · 4: narrativa clara, com números e uma decisão concreta |
| D2 | Protótipo | Aborda o caso de uso mais arriscado; comprova 1–2 conceitos ao vivo (resposta fundamentada, verificação de esquema, ataque bloqueado, avaliação com limiar) | 2: demonstração do caminho fácil · 4: comprova o conceito mais arriscado, com evidências |

## Cálculo da pontuação

- **% da seção** = soma das pontuações da seção ÷ (4 × número de critérios da seção)
- **% total** = Σ (peso da seção × % da seção)
- **Nota /20** = % total × 20 (opcional)

| Seção | Critérios | Pontuação máxima | Peso |
| --- | :--: | :--: | :--: |
| A. Problema e solução | 3 | 12 | 25% |
| B. Uso de IA generativa e design do sistema | 4 | 16 | 35% |
| C. Casos de uso | 3 | 12 | 25% |
| D. Apresentação e protótipo | 2 | 8 | 15% |
| **Total** | **12** | **48** | **100%** |

Exemplo: A 9/12 (75%), B 10/16 (62,5%), C 8/12 (66,7%), D 6/8 (75%) → 0,25·75 + 0,35·62,5 + 0,25·66,7 + 0,15·75 = **68,5%** → **13,7/20**.

## Perguntas e respostas: questões para aprofundamento

Faça uma ou duas por grupo; registre as respostas na página do grupo. Elas contribuem para A3, B1, B3 e B4.

1. Por que usar IA aqui, por que esta abordagem (IA generativa ou modelo específico para a tarefa) e qual alternativa mais simples foi descartada?
2. Qual premissa, se estiver errada, inviabiliza todo o projeto?
3. A revisão humana é efetiva ou apenas uma formalidade?
4. O que acontece quando o sistema erra? Alguém perceberia?
5. O que muda quando o uso cresce de 50 para 50.000 casos? O valor ainda compensa o custo?
