---
metadata:
  update: false
---

# 11 · Chip & Dale: project review

> Scale 0–4 · criteria and formula in [instructions.md](instructions.md)

| Member | Student number |
| --- | --- |
| Ricardo Caldas | 20261247 |
| Nuno Pereira | 20261244 |

**Project:** MAN Service Care “ask before you ticket”: sourced self-service answers and human-reviewed triage from a knowledge base built from past Jira tickets.

**Reviewer:** AI-assisted draft; pending instructor validation · **Review timestamp (UTC):** 2026-11-24-19-29-27

**Evidence:** [Presentation transcript](../transcriptions.md), search for “ask before you take it”.

**Attribution:** Confirmed by Ricardo and Nuno’s introduction and their MAN Service Care explanation.

**Status:** Provisional transcript-only review. Scores describe evidence captured in speech, not verified implementation or final document grades. **NE** means not assessable from this source, not zero. D1 assesses the pitch only; written deliverables and visual layout remain unverified. Totals and the final grade remain pending wherever a criterion is NE.

## A. Problem & Solution (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| A1 | Bounded business problem | 3 | A real internal incident board receives questions that interrupt developers; the team uses 203 historical tickets to bound the initial scope. |
| A2 | Success metrics: baseline → target, method | 3 | Nearly one day to one minute is targeted for first answers; helpfulness and ticket-opening behavior are logged. Median/average wording and operational measurement need clarification. |
| A3 | Solution hypothesis & big picture | 3 | Historical tickets become 75 articles feeding search, answers and triage. Reviewer roles are clear; running cost and the decisive maintained-knowledge assumption need explicit treatment. |
| | **Subtotal** | **9/12** | Complete section, provisional. |

## B. GenAI Usage & System Design (35%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| B1 | Right AI for each task | 4 | Workflow and search are chosen over an agent or training a model; BM25 is compared with hybrid retrieval and different models are evaluated for different tasks. |
| B2 | Context & tools | 3 | Anonymised tickets, sourced articles and subscription-aware responses are described. No automatic Jira writes occur; freshness, review gating and permissions need verification. |
| B3 | Guardrails & accountability | 3 | Personal/vehicle data masking, injection checks and human triage/article review address risks. Some articles are unreviewed; enforcement of publication gating and regulatory coverage remain unclear. |
| B4 | Evals & observability | 3 | Model/retrieval comparisons, triage evaluations, injection cases and usage metrics are demonstrated. Exact scores, thresholds and prompt/model version traces are not recoverable from speech. |
| | **Subtotal** | **13/16** | Complete section, provisional. |

## C. Use Cases (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| C1 | Portfolio: prioritised, riskiest ★ | 3 | Multiple use cases and three user roles are described; autonomous pre-ticket answers are explicitly the riskiest and demo focus. Full portfolio ordering needs the documents. |
| C2 | Story & flow | 3 | Answers cite sources, ambiguity prompts clarification and no match leads to a ticket; downstream triage and articles have reviewers. |
| C3 | Component catalog & consistency | NE | The component catalog and consistency across submitted artifacts cannot be verified. |
| | **Subtotal** | **6 assessed; 1 NE** | Incomplete; NE is not scored as zero. |

## D. Presentation & Prototype (15%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| D1 | Pitch & one-pager | 2 | A clear problem, target and next internal demo are presented. A specific approval ask, budget and one-pager compliance are not established. |
| D2 | Prototype | 3 | The prototype exercises search/clarification/no-result paths and exposes evaluations. Restricted access is explained, while live Jira writes are explicitly outside the POC. |
| | **Subtotal** | **5/8** | Complete section, provisional. |

## Summary

| Section | Weight | Points | % | Weighted |
| --- | :--: | :--: | :--: | :--: |
| A. Problem & Solution | 25% | 9/12 | 75.00% | 18.75 pp |
| B. GenAI Usage & System Design | 35% | 13/16 | 81.25% | 28.44 pp |
| C. Use Cases | 25% | 6 assessed; 1 NE | Pending | Pending |
| D. Presentation & Prototype | 15% | 5/8 | 62.50% | 9.38 pp |
| **Total** | **100%** | **33 assessed; 1 NE** | Pending | **Pending** |

**Grade:** Pending /20 — do not normalise the assessed subset into a final grade.

## Strengths

- A real historical dataset supports an end-to-end prototype and comparative experiments.
- Source visibility, fallback paths and human review are integrated with the workflow.

## Improvements

- Publish model/retrieval comparison results with acceptance thresholds and cost.
- Require approved articles for production answers and define freshness ownership.
- Follow the session feedback on topic modeling and analytics to distinguish training needs from service/process defects.

## Q&A notes

Questions and feedback below are paraphrased from the transcript; feedback is not presented as an implemented change.

| Question asked / feedback | Answer quality / notes |
| --- | --- |
| Instructor feedback: what could deeper ticket analytics reveal? | Repeated questions may indicate training needs or process/UI problems; topic modeling and handling-time analysis were suggested. |
| What is already happening in the development workflow? | The presenter described developer-supervised tools connected to Jira; this does not establish automatic Jira writes in this prototype. |

## Final comment

A strong, grounded prototype with useful evaluation and analytics work. Production readiness depends on curated article publication, measurable quality gates and clear operating costs.
