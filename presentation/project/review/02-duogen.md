---
metadata:
  update: false
---

# 02 · DuoGen: project review

> Scale 0–4 · criteria and formula in [instructions.md](instructions.md)

| Member | Student number |
| --- | --- |
| Constanze Jürgens | 20261326 |
| Nur İpek | 20261255 |
| Luis Alves | 20261534 |

**Project:** Railwayman: a grounded knowledge assistant for railway technicians diagnosing faults at depots.

**Reviewer:** AI-assisted draft; pending instructor validation · **Review timestamp (UTC):** 2026-11-24-19-29-27

**Evidence:** [Presentation transcript](../transcriptions.md), search for “we call it Railwayman”.

**Attribution:** Strong match: Luis is named in the presentation and the three-person team follows MMs; verify against the submitted deck.

**Status:** Provisional transcript-only review. Scores describe evidence captured in speech, not verified implementation or final document grades. **NE** means not assessable from this source, not zero. D1 assesses the pitch only; written deliverables and visual layout remain unverified. Totals and the final grade remain pending wherever a criterion is NE.

## A. Problem & Solution (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| A1 | Bounded business problem | 3 | Depot technicians search scattered manuals, supplier sheets and work orders; an estimated 54 minutes per work order quantifies the problem. |
| A2 | Success metrics: baseline → target, method | 3 | 54 to 15 minutes is explicitly a target, not a proven saving; validation with real technicians and trains is proposed. |
| A3 | Solution hypothesis & big picture | 3 | A retrieval workflow, safety checks and technician decision are explained; roughly two cents per run is reported. Critical assumption ownership is not explicit. |
| | **Subtotal** | **9/12** | Complete section, provisional. |

## B. GenAI Usage & System Design (35%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| B1 | Right AI for each task | 3 | Retrieval, ranking and answer generation are separated. The proposed LLM reranker is explicitly not running in the demo. |
| B2 | Context & tools | 3 | Approved documents, train relevance, revision/page metadata and past work orders are used. Permission and update procedures need confirmation. |
| B3 | Guardrails & accountability | 3 | Input, execution and output checks reject unsafe requests and unsupported answers; technician judgment remains central. Regulatory treatment is not clear. |
| B4 | Evals & observability | 3 | 42 scenarios reportedly passed; 50 gold rules and other test counts are mentioned. Traces show workflow and model information, but exact suites, thresholds and experiment criteria need reconciliation. |
| | **Subtotal** | **12/16** | Complete section, provisional. |

## C. Use Cases (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| C1 | Portfolio: prioritised, riskiest ★ | 3 | Fault diagnosis is explicitly highest value and riskiest; knowledge transfer, past cases, conflicts and future photo input are discussed. |
| C2 | Story & flow | 3 | The demo includes clarification, source retrieval and blocked requests, with the technician deciding what to do. |
| C3 | Component catalog & consistency | NE | Cross-deliverable IDs and the complete catalog are unavailable in the transcript. |
| | **Subtotal** | **6 assessed; 1 NE** | Incomplete; NE is not scored as zero. |

## D. Presentation & Prototype (15%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| D1 | Pitch & one-pager | 3 | The pitch gives a target, unit cost and next-stage field validation. The one-pager and exact slide structure are unverified. |
| D2 | Prototype | 3 | The transcript records a diagnosis demo, clarification, source context and a blocked injection trace; numerical safety evidence still needs the test artifacts. |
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

- Safety controls and execution traces are central to the design.
- The team distinguishes reported test results from unproven field time savings.

## Improvements

- Reconcile the different test counts and publish per-dimension acceptance thresholds.
- Assign an owner to document approval, freshness and revision conflicts.
- Test a voice interface alongside photo input with technicians in the field.

## Q&A notes

Questions and feedback below are paraphrased from the transcript; feedback is not presented as an implemented change.

| Question asked / feedback | Answer quality / notes |
| --- | --- |
| What problem and solution are being proposed? | The team explained faster diagnosis, less dependence on individual knowledge and a documented retrieval assistant. |
| Does the displayed workflow change with execution? | Yes: the team said a post-run observability component records the trace used by the display. |
| What devices do technicians use? | Phones or tablets; voice input was suggested alongside the planned image feature. |

## Final comment

A strong safety-focused prototype with useful trace visibility. Field validation and a clearly documented evaluation suite are the principal remaining evidence needs.
