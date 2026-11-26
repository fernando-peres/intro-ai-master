---
metadata:
  update: false
---

# 04 · unAImed: project review

> Scale 0–4 · criteria and formula in [instructions.md](instructions.md)

| Member | Student number |
| --- | --- |
| Francisco Leite | 20180557 |
| Ali Baydoun | 20261257 |

**Project:** Compass: a curated mental-health and psychosocial-support guidance assistant with citations, version checks and fixed routing for sensitive questions.

**Reviewer:** AI-assisted draft; pending instructor validation · **Review timestamp (UTC):** 2026-11-24-19-29-27

**Evidence:** [Presentation transcript](../transcriptions.md), search for “introducing Compass”.

**Attribution:** Confirmed: Francisco and Ali are introduced as unAImed immediately before this presentation.

**Status:** Provisional transcript-only review. Scores describe evidence captured in speech, not verified implementation or final document grades. **NE** means not assessable from this source, not zero. D1 assesses the pitch only; written deliverables and visual layout remain unverified. Totals and the final grade remain pending wherever a criterion is NE.

## A. Problem & Solution (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| A1 | Bounded business problem | 3 | Staff search long, versioned guidance to support reports and replies; a 20-minute search baseline is stated. Financial figures are inconsistent in the transcript. |
| A2 | Success metrics: baseline → target, method | 3 | Targets include under three minutes, 100% sensitive routing, at most 10% false alerts, at least 90% supported answers and zero outdated versions; measurement protocols are not fully specified. |
| A3 | Solution hypothesis & big picture | 3 | A code-routed workflow and curated library are explained. Library maintenance is assigned to the guidance team; build and monthly costs are stated. |
| | **Subtotal** | **9/12** | Complete section, provisional. |

## B. GenAI Usage & System Design (35%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| B1 | Right AI for each task | 3 | A workflow is chosen explicitly over an agent. Sensitive responses use a fixed protocol; GenAI handles supported guidance answers. |
| B2 | Context & tools | 3 | Curated, versioned documents, citations, personal-data masking and low-evidence abstention are described; access rules and output schema need verification. |
| B3 | Guardrails & accountability | 3 | Sensitive routing and citation/version checks address concrete risks. The instructor identifies the need for an output safeguard if classification misses a sensitive input; regulation is not established. |
| B4 | Evals & observability | 3 | Copilot reportedly failed three of six cases. The prototype exercises current versions, no evidence and sensitive routing; broad adversarial coverage and full traces are not demonstrated. |
| | **Subtotal** | **12/16** | Complete section, provisional. |

## C. Use Cases (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| C1 | Portfolio: prioritised, riskiest ★ | 3 | Four use cases are clearly identified; sensitive routing is explicitly first and riskiest. |
| C2 | Story & flow | 3 | The flow distinguishes sensitive and ordinary queries, abstention and conflicting guidance; users retain responsibility for subsequent action. |
| C3 | Component catalog & consistency | NE | The complete catalog and consistency across deliverables cannot be assessed from the transcript. |
| | **Subtotal** | **6 assessed; 1 NE** | Incomplete; NE is not scored as zero. |

## D. Presentation & Prototype (15%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| D1 | Pitch & one-pager | 3 | A global-lead/central-IT decision is requested for a six-week, 30-user, three-country pilot, with 20K build and 1.2K monthly costs. Currency and inconsistent savings claims need checking; one-pager unverified. |
| D2 | Prototype | 3 | Three demo questions exercise version rejection, no evidence and fixed sensitive routing. This supports the risky concept but does not establish comprehensive classifier safety. |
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

- A clear workflow with an owned library-maintenance dependency.
- Specific quality targets and a demo that includes abstention and sensitive routing.

## Improvements

- Add an output safety check for sensitive queries missed at input, as suggested in the session.
- Test paraphrases and adversarial inputs with independently reviewed labels.
- Reconcile the monthly/yearly savings figures and document the measurement method.

## Q&A notes

Questions and feedback below are paraphrased from the transcript; feedback is not presented as an implemented change.

| Question asked / feedback | Answer quality / notes |
| --- | --- |
| Instructor feedback: how is a missed sensitive classification contained? | An output safeguard was recommended. The transcript does not establish that this additional check was implemented. |

## Final comment

A clear, risk-aware proposal with a concrete pilot ask. The critical validation task is sensitive-query detection and containment when that detection fails.
