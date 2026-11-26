---
metadata:
  update: false
---

# 01 · MMs: project review

> Scale 0–4 · criteria and formula in [instructions.md](instructions.md)

| Member | Student number |
| --- | --- |
| Marco Sato | 20261299 |
| Marina Moeser | 20261254 |


## A. Problem & Solution (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| A1 | Bounded business problem | 3 | A specific distributor support process, with a reported four-hour response delay and team at 95% capacity; figures come from a fictional company. |
| A2 | Success metrics: baseline → target, method | 2 | Four hours to 30 minutes reported in simulation; an earlier one-hour target also appears. No timed operational measurement is established. |
| A3 | Solution hypothesis & big picture | 2 | AI reading/sorting and drafting are separated from approval. Saved capacity is explained, but cost, assumption ownership and the underlying architecture need clarification. |
| | **Subtotal** | **7/12** | Complete section, provisional. |

## B. GenAI Usage & System Design (35%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| B1 | Right AI for each task | 3 | GenAI is limited to language tasks in a workflow. The later discussion confuses a task-specific model with LLM testing; the presenters clarify that they tested generated replies. |
| B2 | Context & tools | 2 | Company policies, credit rules and message inputs are described; schema, source freshness and access controls are not established. |
| B3 | Guardrails & accountability | 2 | Team-lead review catches two credit errors. Human approval does not establish zero residual risk; enforcement details and regulatory treatment are not evidenced. |
| B4 | Evals & observability | 2 | 48 invented messages, two credit errors and an 8/10 credit result are reported. Denominators, independent test data, acceptance thresholds and trace coverage remain unclear. |
| | **Subtotal** | **9/16** | Complete section, provisional. |

## C. Use Cases (25%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| C1 | Portfolio: prioritised, riskiest ★ | 2 | Orders, credits and food-safety cases are discussed, but a prioritised 3–5-case portfolio and explicit riskiest selection are not established. |
| C2 | Story & flow | 3 | Read, classify, draft and approve steps are clear; risky credits receive review. The proposed later automatic replies need an explicit release gate. |
| C3 | Component catalog & consistency | NE | A complete component catalog and consistency across the submitted documents cannot be checked from speech. |
| | **Subtotal** | **5 assessed; 1 NE** | Incomplete; NE is not scored as zero. |

## D. Presentation & Prototype (15%)

| ID | Criterion | Score (0–4) | Notes |
| --- | --- | :--: | --- |
| D1 | Pitch & one-pager | 3 | The pitch includes numbers and a six-week pilot with two agents. One-pager format and slide-title requirements cannot be checked. |
| D2 | Prototype | 2 | The later demonstration discusses recorded test outputs and errors, but does not clearly prove a live safety gate or traceable end-to-end run. |
| | **Subtotal** | **5/8** | Complete section, provisional. |

## Summary

| Section | Weight | Points | % | Weighted |
| --- | :--: | :--: | :--: | :--: |
| A. Problem & Solution | 25% | 7/12 | 58.33% | 14.58 pp |
| B. GenAI Usage & System Design | 35% | 9/16 | 56.25% | 19.69 pp |
| C. Use Cases | 25% | 5 assessed; 1 NE | Pending | Pending |
| D. Presentation & Prototype | 15% | 5/8 | 62.50% | 9.38 pp |
| **Total** | **100%** | **26 assessed; 1 NE** | Pending | **Pending** |

**Grade:** Pending /20 — do not normalise the assessed subset into a final grade.

## Strengths

- A bounded operational problem and a clear role for human approval.
- The team disclosed synthetic data, observed errors and a worse second test run.

## Improvements

- Separate model errors from errors caught by people; report counts, denominators and held-out results.
- Specify the update mechanism: more usage does not by itself demonstrate that a model learns or becomes error-free.
- Document the workflow, costs and release conditions before allowing automatic replies.

## Q&A notes

Questions and feedback below are paraphrased from the transcript; feedback is not presented as an implemented change.

| Question asked / feedback | Answer quality / notes |
| --- | --- |
| Is the aim quality, cost reduction or growth? | The team described faster, better responses and redeploying saved staff capacity toward growth. |
| What is the greatest implementation challenge? | They identified the lack of real customer data and difficulty selecting representative test messages. |
| How were errors measured; are there traces? | They described an 8/10 credit result and a scoring formula. The observability question has no clear answer in the transcript. |

## Final comment

A useful small experiment with a plausible workflow. The main next step is a reproducible evaluation that separates generated errors, reviewer corrections and measured business impact.
