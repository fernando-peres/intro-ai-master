---
metadata:
  update: false
---

# 07 · Ceilia & Laura: project review

> Scale 0–4 · criteria and formula in [instructions.md](instructions.md)

| Member | Student number |
| --- | --- |
| Laura Portilheiro | 20261249 |
| Cecília Jardin | 20261256 |

**Project:** DeliveryX: classify food-delivery complaints, apply coded compensation policies and draft sourced proposals for support approval.

**Reviewer:** AI-assisted draft; pending instructor validation · **Review timestamp (UTC):** 2026-11-24-19-29-27

**Evidence:** [Presentation transcript](../transcriptions.md), search for “I call it DeliveryX”.

**Attribution:** Confirmed by the introduction of Laura and Cecília and subsequent speaker references.

**Status:** Provisional transcript-only review. Scores describe evidence captured in speech, not verified implementation or final document grades. **NE** means not assessable from this source, not zero. D1 assesses the pitch only; written deliverables and visual layout remain unverified. Totals and the final grade remain pending wherever a criterion is NE.

## A. Problem & Solution (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| A1 | Bounded business problem | 3 | A specific support process for delivery complaints, with a fictional nine-minute baseline and monthly cost illustration. |
| A2 | Success metrics: baseline → target, method | 3 | Nine to four minutes is targeted through a four-week, ten-agent, 500-real-complaint pilot. Prototype speed is not operational validation. |
| A3 | Solution hypothesis & big picture | 3 | The seven-step workflow distinguishes classification, policy computation and approval. A staged pilot is specified; running cost and assumption ownership need confirmation. |
| | **Subtotal** | **9/12** | Complete section, provisional. |

## B. GenAI Usage & System Design (35%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| B1 | Right AI for each task | 3 | LLM classification/explanation is separated from coded order checks and compensation calculations. |
| B2 | Context & tools | 3 | Order ownership, policy sources, photos/receipts and compensation limits are described; permission enforcement and schema need the artifacts. |
| B3 | Guardrails & accountability | 3 | Coded caps, a 0.6 confidence escalation threshold, manager approval and injection safeguards address concrete risks. Statements about approving every versus almost every reply need reconciliation; regulation is not captured. |
| B4 | Evals & observability | 3 | Ten compensation tests and eleven malicious-instruction tests reportedly passed; a decision log is shown. Held-out evaluation, complete traces and explicit quality gates need confirmation. |
| | **Subtotal** | **12/16** | Complete section, provisional. |

## C. Use Cases (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| C1 | Portfolio: prioritised, riskiest ★ | 2 | A pilot use case is prioritised and complaint variants are demonstrated; a full 3–5-case portfolio and explicit riskiest marker are not clear. |
| C2 | Story & flow | 3 | Quality complaints request photos; missing items follow a different route. Low confidence and high amounts escalate to people. |
| C3 | Component catalog & consistency | NE | Component IDs and consistency across deck, one-pager and use-case documents are unavailable. |
| | **Subtotal** | **5 assessed; 1 NE** | Incomplete; NE is not scored as zero. |

## D. Presentation & Prototype (15%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| D1 | Pitch & one-pager | 3 | The pitch gives a time target and a phased four-week pilot. Decision ownership and one-pager compliance remain unverified. |
| D2 | Prototype | 3 | The demo shows quality and missing-item cases with sourced compensation and approval. A blocked attack is discussed but not successfully demonstrated in the captured exchange. |
| | **Subtotal** | **6/8** | Complete section, provisional. |

## Summary

| Section | Weight | Points | % | Weighted |
| --- | :--: | :--: | :--: | :--: |
| A. Problem & Solution | 25% | 9/12 | 75.00% | 18.75 pp |
| B. GenAI Usage & System Design | 35% | 12/16 | 75.00% | 26.25 pp |
| C. Use Cases | 25% | 5 assessed; 1 NE | Pending | Pending |
| D. Presentation & Prototype | 15% | 6/8 | 75.00% | 11.25 pp |
| **Total** | **100%** | **32 assessed; 1 NE** | Pending | **Pending** |

**Grade:** Pending /20 — do not normalise the assessed subset into a final grade.

## Strengths

- Policy calculations are kept in code with explicit escalation thresholds.
- The demo distinguishes complaint types and makes supporting policy visible.

## Improvements

- Run the suggested A/B comparison using real support cases and people.
- Clarify refund versus compensation limits and exactly which replies require human approval.
- Publish the test cases and outcomes, including failed attacks and previously observed errors.

## Q&A notes

Questions and feedback below are paraphrased from the transcript; feedback is not presented as an implemented change.

| Question asked / feedback | Answer quality / notes |
| --- | --- |
| What is the problem in a few words? | Slow complaint handling consumes support time and keeps customers waiting. |
| Instructor feedback: how should the pilot be evaluated? | Compare the existing process with the assistant using real cases and refine the rules for human involvement. |

## Final comment

A practical support prototype with explicit policy controls. The next step is operational evidence and an unambiguous approval policy.
