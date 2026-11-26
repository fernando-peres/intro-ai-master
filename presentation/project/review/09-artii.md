---
metadata:
  update: false
---

# 09 · Artii: project review

> Scale 0–4 · criteria and formula in [instructions.md](instructions.md)

| Member | Student number |
| --- | --- |
| Beatriz Silva | 20261250 |
| Ricardo Fernandes | 20261322 |

**Project:** Livestock sale timing: combine weight forecasting, farm-scoped retrieval and a conversational dashboard to identify animals ready for review.

**Reviewer:** AI-assisted draft; pending instructor validation · **Review timestamp (UTC):** 2026-11-24-19-29-27

**Evidence:** [Presentation transcript](../transcriptions.md), search for “right time to sell an animal”.

**Attribution:** Confirmed by the introduction of Beatriz and Ricardo.

**Status:** Provisional transcript-only review. Scores describe evidence captured in speech, not verified implementation or final document grades. **NE** means not assessable from this source, not zero. D1 assesses the pitch only; written deliverables and visual layout remain unverified. Totals and the final grade remain pending wherever a criterion is NE.

## A. Problem & Solution (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| A1 | Bounded business problem | 3 | Farmers use scattered weight spreadsheets; late sales increase feed and operating costs. The task and user are clearly bounded. |
| A2 | Success metrics: baseline → target, method | 3 | Estimated out-of-target animals should fall from 15% to 10%; two–three hours of work should fall to at most 30 minutes. A roughly six-month small-farm pilot is proposed. |
| A3 | Solution hypothesis & big picture | 2 | Forecasting and a conversational layer are outlined. Data quality is a critical dependency, but cost, assumption ownership and predictive validation are unclear. |
| | **Subtotal** | **8/12** | Complete section, provisional. |

## B. GenAI Usage & System Design (35%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| B1 | Right AI for each task | 3 | Task-specific prediction is separated from generated explanations; additional classification/reranking choices are not fully justified. |
| B2 | Context & tools | 3 | Farm-specific access, retrieval, schema checks and weak-evidence rejection are described. Freshness and permission implementation need verification. |
| B3 | Guardrails & accountability | 2 | Profile checks, output checks and human validation during the pilot are proposed. Privacy terminology is unclear in transcription; regulation and enforced controls need confirmation. |
| B4 | Evals & observability | 2 | Historical-data comparisons, trap/error checks and user feedback are planned, without reported results, acceptance thresholds or detailed traces. |
| | **Subtotal** | **10/16** | Complete section, provisional. |

## C. Use Cases (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| C1 | Portfolio: prioritised, riskiest ★ | 2 | The weekly sale-readiness list is selected as riskiest/most important; the wider prioritised portfolio is not enumerated. |
| C2 | Story & flow | 3 | Farmer query, scoped data, forecast, output check and human review are described; weak evidence stops the flow. Recovery details are limited. |
| C3 | Component catalog & consistency | NE | The catalog and consistency across written deliverables cannot be assessed. |
| | **Subtotal** | **5 assessed; 1 NE** | Incomplete; NE is not scored as zero. |

## D. Presentation & Prototype (15%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| D1 | Pitch & one-pager | 2 | Targets and a pilot are given; a concrete approval owner, costed ask and one-pager requirements are not established. |
| D2 | Prototype | 2 | The demo shows a weight dashboard, filters and animal queries; forecast accuracy and a blocked access/data-quality failure are not demonstrated. |
| | **Subtotal** | **4/8** | Complete section, provisional. |

## Summary

| Section | Weight | Points | % | Weighted |
| --- | :--: | :--: | :--: | :--: |
| A. Problem & Solution | 25% | 8/12 | 66.67% | 16.67 pp |
| B. GenAI Usage & System Design | 35% | 10/16 | 62.50% | 21.88 pp |
| C. Use Cases | 25% | 5 assessed; 1 NE | Pending | Pending |
| D. Presentation & Prototype | 15% | 4/8 | 50.00% | 7.50 pp |
| **Total** | **100%** | **27 assessed; 1 NE** | Pending | **Pending** |

**Grade:** Pending /20 — do not normalise the assessed subset into a final grade.

## Strengths

- A concrete business problem with a suitable dashboard and conversational interface.
- Predictive modeling is distinguished from language interaction.

## Improvements

- Validate predictions on held-out periods and track stale/missing weight data.
- Demonstrate farm-isolation and weak-evidence checks with failing cases.
- Use the instructor’s suggestion to surface relevant animals and next actions proactively.

## Q&A notes

Questions and feedback below are paraphrased from the transcript; feedback is not presented as an implemented change.

| Question asked / feedback | Answer quality / notes |
| --- | --- |
| Why include conversation alongside the dashboard? | The team explained that farmers in the field can query animal identifiers quickly on a phone or tablet. |
| Instructor feedback: what should the interface do next? | Proactively show relevant animals and actions for the day, evolving toward conversational business intelligence. |

## Final comment

A useful interface and plausible business hypothesis. The key missing evidence is forecast quality and reliable handling of stale or restricted data.
