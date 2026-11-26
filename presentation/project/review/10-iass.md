---
metadata:
  update: false
---

# 10 · IASS: project review

> Scale 0–4 · criteria and formula in [instructions.md](instructions.md)

| Member | Student number |
| --- | --- |
| Alberto Araujo | 20261589 |
| Filipe Ribeiro | 20261614 |

**Project:** Social Security clinical dossiers: prepare current medical evidence before fit-for-work commissions, leaving the determination to doctors.

**Reviewer:** AI-assisted draft; pending instructor validation · **Review timestamp (UTC):** 2026-11-24-19-29-27

**Evidence:** [Presentation transcript](../transcriptions.md), search for “Alberto and Felipe”.

**Attribution:** Confirmed by the introduction of Alberto and Felipe and the Social Security topic.

**Status:** Provisional transcript-only review. Scores describe evidence captured in speech, not verified implementation or final document grades. **NE** means not assessable from this source, not zero. D1 assesses the pitch only; written deliverables and visual layout remain unverified. Totals and the final grade remain pending wherever a criterion is NE.

## A. Problem & Solution (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| A1 | Bounded business problem | 3 | A specific commission-review bottleneck, with a reported ten-minute examination baseline and more than 300,000 annual examinations. |
| A2 | Success metrics: baseline → target, method | 3 | Ten to five minutes and doubled capacity are proposed; an A/B comparison includes outcome disagreements. Reported financial benefits remain projections with ambiguous currency/fee transcription. |
| A3 | Solution hypothesis & big picture | 3 | A pre-commission collection/synthesis workflow and economic rationale are explained. Legal and data-access dependencies are acknowledged, but ownership and operating cost need detail. |
| | **Subtotal** | **9/12** | Complete section, provisional. |

## B. GenAI Usage & System Design (35%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| B1 | Right AI for each task | 3 | Known tasks are explicitly code-routed; GenAI synthesizes documents and a separate formula estimates recovery time. |
| B2 | Context & tools | 3 | Medical reports, prior decisions and other system data feed a dossier prepared the previous night, with source links restored after masking. Access and freshness guarantees need verification. |
| B3 | Guardrails & accountability | 3 | Doctors decide; GDPR, re-identification and legal review are explicitly raised. Detailed enforcement, output validation and EU AI Act treatment are not established. |
| B4 | Evals & observability | 2 | A planned comparison has an ATC/head doctor review divergent outcomes. No completed test set, clinical-quality thresholds or full traces are shown. |
| | **Subtotal** | **11/16** | Complete section, provisional. |

## C. Use Cases (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| C1 | Portfolio: prioritised, riskiest ★ | NE | Several use cases are mentioned but only dossier preparation is described; portfolio size, priority and riskiest designation cannot be assessed. |
| C2 | Story & flow | 3 | Collection, masking, synthesis, source consultation and physician decision form a clear flow. Missing/conflicting-record recovery is not detailed. |
| C3 | Component catalog & consistency | NE | The transcript does not establish the component catalog or cross-deliverable consistency. |
| | **Subtotal** | **3 assessed; 2 NE** | Incomplete; NE is not scored as zero. |

## D. Presentation & Prototype (15%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| D1 | Pitch & one-pager | 2 | The presentation makes a quantified case for a proof of concept, but savings figures need verification and a dated, owned decision ask is not captured; one-pager unavailable. |
| D2 | Prototype | 2 | A synthetic-data demo shows an agenda, dossier, source documents and final determination. It does not prove summary fidelity or the safety of faster examinations. |
| | **Subtotal** | **4/8** | Complete section, provisional. |

## Summary

| Section | Weight | Points | % | Weighted |
| --- | :--: | :--: | :--: | :--: |
| A. Problem & Solution | 25% | 9/12 | 75.00% | 18.75 pp |
| B. GenAI Usage & System Design | 35% | 11/16 | 68.75% | 24.06 pp |
| C. Use Cases | 25% | 3 assessed; 2 NE | Pending | Pending |
| D. Presentation & Prototype | 15% | 4/8 | 50.00% | 7.50 pp |
| **Total** | **100%** | **27 assessed; 2 NE** | Pending | **Pending** |

**Grade:** Pending /20 — do not normalise the assessed subset into a final grade.

## Strengths

- Medical decisions stay with doctors, with access to underlying evidence.
- The proposed comparison checks outcome disagreement as well as time savings.

## Improvements

- Define summary-fidelity and omission thresholds before evaluating time savings.
- Specify missing/conflicting evidence handling, accountable review and privacy controls.
- Reconcile financial assumptions and split the larger system into connected, testable workflows.

## Q&A notes

Questions and feedback below are paraphrased from the transcript; feedback is not presented as an implemented change.

| Question asked / feedback | Answer quality / notes |
| --- | --- |
| How will the pilot compare outcomes? | Usual ten-minute reviews are compared with five-minute dossier-assisted reviews; an ATC/head doctor investigates divergent decisions. |
| Instructor feedback: how should the larger system be structured? | Use connected phases and workflows, considering specialised tools where appropriate. |

## Final comment

A substantial, well-motivated proposal. A proof of concept must establish evidence fidelity and decision quality before treating reduced examination time or projected savings as achieved.
