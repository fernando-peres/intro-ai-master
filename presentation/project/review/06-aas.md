---
metadata:
  update: false
---

# 06 · AAS: project review

> Scale 0–4 · criteria and formula in [instructions.md](instructions.md)

| Member | Student number |
| --- | --- |
| Ana Leal | 20261503 |
| Sonia Contreras | 20261327 |

**Project:** Construction paperwork workflow: gather attendance and insurance evidence, identify missing documents and draft requests for manager approval.

**Reviewer:** AI-assisted draft; pending instructor validation · **Review timestamp (UTC):** 2026-11-24-19-29-27

**Evidence:** [Presentation transcript](../transcriptions.md), search for “I have already opened 6”.

**Attribution:** Tentative: Ana and Sonia are called to prepare before this segment, and the later roll call suggests they have presented. Individual speakers are not clearly identified; confirm AAS attribution.

**Status:** Provisional transcript-only review. Scores describe evidence captured in speech, not verified implementation or final document grades. **NE** means not assessable from this source, not zero. D1 assesses the pitch only; written deliverables and visual layout remain unverified. Totals and the final grade remain pending wherever a criterion is NE.

## A. Problem & Solution (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| A1 | Bounded business problem | 3 | A business owner handles construction-site document requests across multiple businesses; hours of manual searching are described, although the timing statements are inconsistent. |
| A2 | Success metrics: baseline → target, method | 2 | A reduction to under ten minutes is claimed; repeatable timing, sample size and separation of waiting time from active work are not given. |
| A3 | Solution hypothesis & big picture | 3 | A workflow links attendance, certificates and drafts. Trustworthy, accessible records are explicitly the key assumption; an owner and running cost are not established. |
| | **Subtotal** | **8/12** | Complete section, provisional. |

## B. GenAI Usage & System Design (35%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| B1 | Right AI for each task | 3 | An n8n workflow uses Gemini for extracting email/PDF content and deterministic steps for validation and approval. |
| B2 | Context & tools | 2 | Attendance confirmations, dated certificates and business-specific insurance are relevant context. Access controls, source freshness and a formal schema need confirmation. |
| B3 | Guardrails & accountability | 2 | Manager approval gates outgoing requests; wrong dates, wrong insurance and filing errors are identified. Privacy controls and coded validation details are not fully shown. |
| B4 | Evals & observability | 2 | Two scenarios and six validations are reported; approval/rejection events are logged. Coverage, quality thresholds and full model traces are not established. |
| | **Subtotal** | **9/16** | Complete section, provisional. |

## C. Use Cases (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| C1 | Portfolio: prioritised, riskiest ★ | 3 | Three use cases cover client requests, scheduled requirements and renewed-document filing; client requests are explicitly riskiest and selected for the demo. |
| C2 | Story & flow | 3 | The demo distinguishes pending attendance from a missing certificate, preserves the unaffected worker result and pauses for approval. |
| C3 | Component catalog & consistency | NE | The complete component catalog and consistency across deliverables are not evidenced. |
| | **Subtotal** | **6 assessed; 1 NE** | Incomplete; NE is not scored as zero. |

## D. Presentation & Prototype (15%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| D1 | Pitch & one-pager | 2 | The pitch links an operational problem to a target and demo; a costed pilot, named decision ask and one-pager compliance are not established. |
| D2 | Prototype | 3 | Two scenarios show changed evidence, missing-document handling and human approval in the selected risky workflow; broader validation remains limited. |
| | **Subtotal** | **5/8** | Complete section, provisional. |

## Summary

| Section | Weight | Points | % | Weighted |
| --- | :--: | :--: | :--: | :--: |
| A. Problem & Solution | 25% | 8/12 | 66.67% | 16.67 pp |
| B. GenAI Usage & System Design | 35% | 9/16 | 56.25% | 19.69 pp |
| C. Use Cases | 25% | 6 assessed; 1 NE | Pending | Pending |
| D. Presentation & Prototype | 15% | 5/8 | 62.50% | 9.38 pp |
| **Total** | **100%** | **28 assessed; 1 NE** | Pending | **Pending** |

**Grade:** Pending /20 — do not normalise the assessed subset into a final grade.

## Strengths

- A concrete problem grounded in existing business operations.
- The demo tests changing evidence and approval gates rather than only a complete-document happy path.

## Improvements

- Confirm the group attribution before finalising this review.
- Measure active handling and external waiting time separately; expand beyond two scenarios.
- Define document validity, provenance and access checks; use contract-specific requirement templates where available.

## Q&A notes

Questions and feedback below are paraphrased from the transcript; feedback is not presented as an implemented change.

| Question asked / feedback | Answer quality / notes |
| --- | --- |
| Could document requirements be templated per company? | The presenter said this is possible when the contract specifies which documents must be delivered each month. |

## Final comment

A practical workflow with a useful two-scenario demonstration. Confirm the attribution and strengthen document controls and measurable pilot evidence.
