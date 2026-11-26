---
metadata:
  update: false
---

# 05 · Rubik cube: project review

> Scale 0–4 · criteria and formula in [instructions.md](instructions.md)

| Member | Student number |
| --- | --- |
| Dömötör Nagy | 20261248 |

**Project:** Mortgage application document checks: combine GenAI content review with coded formal checks before branch-staff approval.

**Reviewer:** AI-assisted draft; pending instructor validation · **Review timestamp (UTC):** 2026-11-24-19-29-27

**Evidence:** [Presentation transcript](../transcriptions.md), search for “Hungarian market practice”.

**Attribution:** Tentative: the solo Hungarian-market presentation appears to match Dömötör Nagy / Rubik cube, but the speaker is not clearly named. Confirm before using these scores.

**Status:** Provisional transcript-only review. Scores describe evidence captured in speech, not verified implementation or final document grades. **NE** means not assessable from this source, not zero. D1 assesses the pitch only; written deliverables and visual layout remain unverified. Totals and the final grade remain pending wherever a criterion is NE.

## A. Problem & Solution (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| A1 | Bounded business problem | 3 | Branch staff validate mortgage documents before underwriting; illustrative scale is 1,000 applications, 180 minutes of work and nearly 900 return loops. |
| A2 | Success metrics: baseline → target, method | 2 | Baseline figures are described as approximate, not fully real. A quantified target and measurement method are not captured. |
| A3 | Solution hypothesis & big picture | 2 | An upload/validation workflow and human approval are clear; costs, a decisive assumption and its owner are not established. |
| | **Subtotal** | **7/12** | Complete section, provisional. |

## B. GenAI Usage & System Design (35%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| B1 | Right AI for each task | 3 | GenAI handles semantic content while code checks IDs and page completeness, a justified task-level split. |
| B2 | Context & tools | 3 | Purchase contracts, registry proof and policy evidence feed distinct checks. Approved policy versions are considered; access controls and freshness procedures need confirmation. |
| B3 | Guardrails & accountability | 3 | Input/output checks, audit evidence and human approval are described. Injection blocking is claimed but not demonstrated in the captured demo; regulation is not explicit. |
| B4 | Evals & observability | 2 | Backtesting includes matching and mismatching IDs; an audit report is shown. Test-set breadth, thresholds and model/prompt traceability are unclear. |
| | **Subtotal** | **11/16** | Complete section, provisional. |

## C. Use Cases (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| C1 | Portfolio: prioritised, riskiest ★ | NE | Three validation rules are shown, but they are not necessarily three user-level use cases. The portfolio and risk priority cannot be established. |
| C2 | Story & flow | 3 | Upload, evidence-based findings and human acceptance are explained; missing clauses, mismatched IDs and missing pages supply failure examples. |
| C3 | Component catalog & consistency | NE | The component catalog and cross-document consistency are not available. |
| | **Subtotal** | **3 assessed; 2 NE** | Incomplete; NE is not scored as zero. |

## D. Presentation & Prototype (15%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| D1 | Pitch & one-pager | 2 | The problem and prototype are clear, but a target, costed pilot and decision ask are not captured. The one-pager is unavailable. |
| D2 | Prototype | 3 | The demo shows semantic and deterministic checks with evidence and human approval. Explicit riskiest-case selection and quantified results need verification. |
| | **Subtotal** | **5/8** | Complete section, provisional. |

## Summary

| Section | Weight | Points | % | Weighted |
| --- | :--: | :--: | :--: | :--: |
| A. Problem & Solution | 25% | 7/12 | 58.33% | 14.58 pp |
| B. GenAI Usage & System Design | 35% | 11/16 | 68.75% | 24.06 pp |
| C. Use Cases | 25% | 3 assessed; 2 NE | Pending | Pending |
| D. Presentation & Prototype | 15% | 5/8 | 62.50% | 9.38 pp |
| **Total** | **100%** | **26 assessed; 2 NE** | Pending | **Pending** |

**Grade:** Pending /20 — do not normalise the assessed subset into a final grade.

## Strengths

- A useful division between semantic document analysis and deterministic validation.
- Concrete discrepancy examples and policy evidence support reviewer decisions.

## Improvements

- Confirm the group attribution before finalising this review.
- Set target handling time and return-loop reduction, with a representative evaluation set.
- Follow the session feedback: define interfaces between successive workflows as the broader process grows.

## Q&A notes

Questions and feedback below are paraphrased from the transcript; feedback is not presented as an implemented change.

| Question asked / feedback | Answer quality / notes |
| --- | --- |
| Do you work in this area? | The presenter said they are a policy manager, not a coder. |
| Instructor feedback: how could this develop further? | Model the wider process as connected workflows with specific objectives and human validation at each phase. |

## Final comment

A convincing document-checking concept, subject to confirming the presenter identity. Quantified outcomes, evaluation thresholds and a bounded pilot would strengthen the proposal.
