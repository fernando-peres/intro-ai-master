---
metadata:
  update: false
---

# 03 · RPF: project review

> Scale 0–4 · criteria and formula in [instructions.md](instructions.md)

| Member | Student number |
| --- | --- |
| Rui Gago | 20261245 |
| Pedro Botelho | 20261246 |
| Filipe França | 20261251 |

**Project:** Company-car expense classification: rules and bounded evidence gathering propose business/personal labels for driver and HR approval.

**Reviewer:** AI-assisted draft; pending instructor validation · **Review timestamp (UTC):** 2026-11-24-19-29-27

**Evidence:** [Presentation transcript](../transcriptions.md), search for “company car statement”.

**Attribution:** Confirmed by the introduction of Rui, Pedro and Felipe; transcript spelling differs from the roster.

**Status:** Provisional transcript-only review. Scores describe evidence captured in speech, not verified implementation or final document grades. **NE** means not assessable from this source, not zero. D1 assesses the pitch only; written deliverables and visual layout remain unverified. Totals and the final grade remain pending wherever a criterion is NE.

## A. Problem & Solution (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| A1 | Bounded business problem | 3 | A concrete monthly expense-labeling task for employees and HR; 30 minutes per driver and a 100-car company illustrate scale. |
| A2 | Success metrics: baseline → target, method | 3 | Targets include 30 to eight minutes and more than 70% automatic resolution. A 61% versus 82% comparison is reported, but sample size and error measurement need confirmation. |
| A3 | Solution hypothesis & big picture | 3 | Code routes rules, evidence collection, explanations and approvals. A cost below EUR 1 per vehicle is proposed; the decisive data-access assumption needs an owner. |
| | **Subtotal** | **9/12** | Complete section, provisional. |

## B. GenAI Usage & System Design (35%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| B1 | Right AI for each task | 3 | Rules precede a bounded agent for ambiguous cases; the prototype openly substitutes a fixed script for the evidence agent. |
| B2 | Context & tools | 3 | Statements, policy, leave records and possible calendar/CRM tools are specified; actual integrations and tool permissions remain unproven. |
| B3 | Guardrails & accountability | 3 | Driver and HR approval, reversals, conflict flags and employee-data risks are addressed. GDPR and a proposed impact assessment are mentioned; legal claims are not independently verified. |
| B4 | Evals & observability | 3 | Rules-only and rules-plus-evidence results and transaction traces are shown. A 0.80 routing threshold is stated; held-out and adversarial coverage remain unclear. |
| | **Subtotal** | **12/16** | Complete section, provisional. |

## C. Use Cases (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| C1 | Portfolio: prioritised, riskiest ★ | 3 | Five use cases are claimed and the most relevant/riskiest one is selected; full portfolio ordering needs the submitted documents. |
| C2 | Story & flow | 3 | The Christmas Eve example connects ambiguity, evidence, explanation and two approvals; reversal and non-response handling are discussed. |
| C3 | Component catalog & consistency | NE | The transcript cannot establish the full catalog or agreement between deliverables. |
| | **Subtotal** | **6 assessed; 1 NE** | Incomplete; NE is not scored as zero. |

## D. Presentation & Prototype (15%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| D1 | Pitch & one-pager | 3 | A three-month pilot, time target, comparison and unit-cost proposal support the pitch. One-pager layout and named decision owner are unverified. |
| D2 | Prototype | 3 | The risky classification and approval flow is demonstrated with traces; evidence gathering is simulated, so live agent/tool reliability is not proven. |
| | **Subtotal** | **6/8** | Complete section, provisional. |

## Summary

| Section | Weight | Points | % | Weighted |
| --- | :--: | :--: | :--: | :--: |
| A. Problem & Solution | 25% | 9/12 | 75.00% | 18.75 pp |
| B. GenAI Usage & System Design | 35% | 12/16 | 75.00% | 26.25 pp |
| C. Use Cases | 25% | 6 assessed; 1 NE | Pending | Pending |
| D. Presentation & Prototype | 15% | 6/8 | 75.00% | 11.25 pp |
| **Total** | **100%** | **33 assessed; 1 NE** | Pending | **Pending** |

**Grade:** Pending /20 — do not normalise the assessed subset into a final grade.

## Strengths

- A reasoned division between rules, bounded evidence collection and human decisions.
- An explicit comparison with rules alone and transparent disclosure of the simulated agent.

## Improvements

- Validate the claimed uplift on held-out transactions using real integrations.
- Calibrate confidence and measure false personal charges separately from overall success.
- Define access, evidence immutability and audit/reversal behavior before payroll integration.

## Q&A notes

Questions and feedback below are paraphrased from the transcript; feedback is not presented as an implemented change.

| Question asked / feedback | Answer quality / notes |
| --- | --- |
| How is confidence used? | A 0.80 threshold and an independent rule-conflict flag route cases for additional evidence. |
| What is the business and running-cost proposition? | A company-facing service, with a proposed running cost below EUR 1 per vehicle. |
| Could high-confidence cases be pre-approved? | The group discussed configurable automation, retaining human oversight because money moves. |

## Final comment

A well-motivated workflow with a useful baseline comparison. Its strongest claim still depends on replacing simulated evidence collection and validating classification risk.
