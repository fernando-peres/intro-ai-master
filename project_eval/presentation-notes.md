# Presentation notes by group

Source: [presentation transcript](../presentation/project/transcriptions.md) (session of Nov 17). Groups and components come from [presentation/project/review/](../presentation/project/review/). The transcript is automatic speech-to-text, so names and figures may be misheard; check them against the submitted decks.

## General feedback (all groups)

Given after the first three presentations and repeated afterwards:

- **Structure the 8 minutes**: about 2 minutes on the problem (who has it, in which process), 2 on the solution, 3–4 on what is under the hood and the prototype. Details belong in the written material.
- **Sell the idea to a non-technical audience**: "explain it so a 14–15-year-old would understand".
- **Under the hood, name the pieces and why**: evaluators, LLMs, guardrails at risk points, a workflow where the process is fixed, an agent only where the path is unknown.
- **Machine-learning models need a validation strategy**: training, test and (if needed) validation sets, the metrics used, the data distribution (balanced or not) and how well the model generalises to unseen data. Ask the same questions of any model a team builds for you.

---

## Group: MMs

**Project:** B2B triage agent for a food distributor: AI reads, sorts and drafts replies to customer messages; a team lead approves every reply.

### Components

| Name | Number |
| --- | --- |
| Marco Sato | 20261299 |
| Marina Moeser | 20261254 |

**Recommended grade (0–20)**

- AI Grade: **12/20**
- Professor Grade: **15/20** (Final)

### Notes

**Summary**
An AI assistant for a food distributor's customer support. It reads and sorts incoming business-customer messages and drafts replies, and a team lead approves each reply before it is sent. The goal is to answer customers faster without adding staff.

**Strengths**
- The team chose a domain they know well (food and beverage), which made the scenario realistic.
- The AI is limited to two well-defined steps, and a person approves every reply. That is a safe, sensible starting design.
- They were open about the main limitation: no real data yet.

**Weaknesses**
- The problem and the solution were mixed together, so the problem had to be asked again.
- The harness (models, prompts, policy sources, checks) was not shown.
- The evaluation was small, used invented messages, and it was unclear how performance was measured.
- There was no validation strategy for the model they built. A model needs separate training and test data (and validation data when tuning), a check on whether the classes are balanced (credit or food-safety cases may be rare), and metrics that fit that balance, such as per-class precision and recall rather than overall accuracy alone. Without these, its scores cannot be trusted on new messages.
- There was no observability, so errors cannot be traced.
- The prototype was not ready within the presentation slot. When it was shown later, its purpose was unclear: it was not explained what the prototype was meant to demonstrate or how it related to the proposed solution.

**Questions asked**
- What is the problem, in a few words? → time saving and efficiency.
- Saving time to raise quality or to cut cost? → both; freed time goes to higher-value work, not to cutting staff.
- Why are two steps highlighted? → those are the AI steps.
- Greatest implementation challenge? → defining the end goal and the lack of real data.
- How was performance measured? → a scoring prompt that checks risk and compliance (a judge-style evaluation).
- Any observability or traces? → none.

**Comments and recommendations**

*To think about*
- Start from the problem: who waits, for what, and why it matters to the business. "Time saving and efficiency" is a benefit, not the problem.
- Saved time only creates value if it is used for something else. Say what the team would do with it and how you would show it.
- Which message types are riskiest (credits, food-safety complaints)? What must never be sent without review?
- "The AI will improve during the pilot" only happens if you build that loop: capture the reviewers' corrections, update the prompts or rules, and re-evaluate.
- If you use a scoring or machine-learning model, it fits best as a tool that the GenAI steps call. Explain how it was validated: which data it was trained and tested on, which metrics were used, and whether it works on messages it has not seen.

*Next steps*
- Draw the harness on one slide: inputs, policy sources, models and prompts, the approval gate, and where each check runs.
- Build a labelled evaluation set from realistic messages, kept separate from the ones used to tune the prompts, and report results by message type.
- Agree acceptance criteria before the pilot, plus a clear gate for when replies could go out without review.
- Log every message, classification, draft, reviewer edit and decision. Errors can then be traced, and the edits become evaluation data.
- Prepare a short live run of one message, end to end.

**Topics to study**

- To improve your work, you can search about **validation strategies for machine-learning models (train/test/validation splits, cross-validation)**. It can help you with showing that your model works on messages it has not seen.
- To improve your work, you can search about **metrics for imbalanced classification (precision, recall, F1, confusion matrix)**. It can help you with measuring rare but risky cases, such as credits or food-safety complaints, fairly.
- To improve your work, you can search about **LLM evaluation with golden datasets and LLM-as-a-judge**. It can help you with scoring the drafted replies consistently and setting acceptance criteria for the pilot.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 3 | Not so clear: the context was understandable, but the problem was mixed with the solution and had to be asked again. There is an opportunity to restate it in one sentence. |
| Technical evaluation | 2 | Small evaluation on invented data, with the method unclear when asked about it. No observability. |
| Coverage (AI, ML, GenAI elements) | 2 | GenAI used for reading and drafting, with human approval. The harness was not described, and the role of the scoring model and of the LLM was unclear. |
| Use cases | 2 | Several message types were mentioned, but none was prioritised and the riskiest was not named. |
| Prototype presentation | 2 | Not ready in the slot. Later shown as recorded results rather than a live end-to-end run. |

---

## Group: DuoGen

**Project:** Railwayman: a grounded knowledge assistant for railway technicians diagnosing faults at depots.

### Components

| Name | Number |
| --- | --- |
| Constanze Jürgens | 20261326 |
| Nur İpek | 20261255 |
| Luis Alves | 20261534 |

**Recommended grade (0–20)**

- AI Grade: **18/20**
- Professor Grade: **18/20** (Final)

### Notes

**Summary**
Railwayman is a knowledge assistant for railway technicians diagnosing faults at depots. A technician describes the problem in their own words. The system searches only approved manuals, supplier sheets and past work orders, and returns the recommended procedure steps and similar past cases, with sources. The technician still makes the decision. The team's stated focus was a strong harness around a safety-critical task, not a flashy model.

**Strengths**
- The problem was very clear and came from the presenter's own sector. The difficulty is easy to picture: scattered sources, specialised terminology, and knowledge held by individual technicians.
- They picked the riskiest use case, fault diagnosis, on purpose, and built safety around it.
- The harness is complete: retrieval with re-ranking, guardrails on input, execution and output, an LLM judge, and traces for every run.
- The system says "not covered" when unsure instead of guessing, which is essential in a safety-critical setting.
- The live demo was convincing: clarification requests, fired guardrails, the full trace, and a blocked prompt injection.

**Weaknesses**
- The time savings are estimates and have not been tested with real technicians.
- The evaluation scenarios were written by the team, so they may not reflect real fault descriptions.
- The interface assumes typing, which does not suit technicians working hands-on next to a train.

**Questions asked**
- What is the problem, in a few words? → speed, less dependence on individual knowledge, accuracy, and choosing the most reliable source when documents conflict.
- Is the workflow view live or static? → it is built from the trace written at the end of each run.

**Comments and recommendations**

*To think about*
- In the field, hands are busy. A voice interface or smart glasses may fit better than typing, and photos (planned for version 2) are a step in that direction.
- Asking in plain language also bridges terminology and language gaps, for example a question in Portuguese against English manuals. This is worth stating as a benefit.
- Who keeps the document library current, and what happens when a manual is revised? The quality of the answers depends on that process.
- How will you know an answer was actually useful? Technicians' feedback on each answer could become your best source of evaluation data.

*Next steps*
- Run a pilot with real technicians and real faults, and compare diagnosis time and accuracy with the current way of working.
- Add real fault descriptions from technicians to the evaluation set, including vague and incorrect ones.
- Move the observability from the custom viewer to an established tracing tool before production.
- Prototype voice or photo input with a small group of technicians.

**Topics to study**

- To improve your work, you can search about **voice and multimodal interfaces (speech-to-text, vision-language models)**. It can help you with letting technicians ask hands-free or with a photo, next to the train.
- To improve your work, you can search about **RAG evaluation metrics (faithfulness, context precision and recall)**. It can help you with measuring whether answers really come from the right manual pages.
- To improve your work, you can search about **LLM observability and tracing tools (e.g. OpenTelemetry-based tracing)**. It can help you with replacing the custom trace viewer with a production-ready one.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 5 | Clear: a concrete technician scenario that was easy to follow and well motivated. |
| Technical evaluation | 4 | A judge-based evaluation runs on every change and covers safety cases. It still needs validation with real technicians and real faults. |
| Coverage (AI, ML, GenAI elements) | 5 | Retrieval, LLM re-ranking, generation, layered guardrails, an LLM judge and per-run traces: a complete harness. |
| Use cases | 4 | The riskiest and most valuable case was chosen on purpose, with further cases planned for later versions. |
| Prototype presentation | 5 | A live end-to-end demo showing the answer, the guardrails, the trace and a blocked attack. |

---

## Group: RPF

**Project:** Company-car expense classification: rules and bounded evidence gathering propose business/personal labels for driver and HR approval.

### Components

| Name | Number |
| --- | --- |
| Rui Gago | 20261245 |
| Pedro Botelho | 20261246 |
| Filipe França | 20261251 |

**Recommended grade (0–20)**

- AI Grade: **17/20**
- Professor Grade: **18/20** (Final)

### Notes

**Summary**
A system that helps label company-car expenses (tolls, parking, mobility) as business or personal. Company policy rules make a first classification. When a case is doubtful, a bounded agent gathers evidence from other systems, such as HR time-off or the calendar, and a plain-language explanation is written. The driver confirms and HR approves before anything reaches payroll.

**Strengths**
- The problem was very clear and personal: "statements say where and when, never why". It is a tedious task that almost everyone with a company car recognises.
- Use cases came out of a structured ideation, ranked by value, feasibility and risk. The most relevant and riskiest one was prototyped.
- Responsibilities are split well: code and rules decide where possible, the agent only investigates flagged cases, and people make the final call.
- They compared rules alone with rules plus the agent, which shows where the AI adds value.
- Risks were thought through: wrong charges to employees, data protection, and manipulated evidence.
- The Christmas Eve example made the flow easy to follow.

**Weaknesses**
- The evidence agent is simulated in the prototype, so the hardest part (connecting to real systems) is not proven yet.
- How the evaluation set was built, and how errors were counted, was not explained.
- The business model (selling to companies as a service) was only briefly covered.

**Questions asked**
- What is the problem, in a few words? → too much time spent on low-value manual labelling.
- And the solution? → automation that handles as much as possible with high confidence, with human oversight.
- How is the confidence score computed? → from how closely a transaction matches a hierarchy of rules.
- Who is the customer? → companies, as a service, which can also support mobility benefits for employees.

**Comments and recommendations**

*To think about*
- Not every case needs a person. Which high-confidence cases could be approved automatically, and what evidence would make HR and finance comfortable with that?
- Fraud and misuse deserve their own checks, not only rule matching.
- Rules differ by role: sales teams, night travel, weekend overtime. How will profiles and exceptions be maintained, and by whom?
- Evidence such as calendars can be edited after the fact. How will you detect or limit that?

*Next steps*
- Connect the agent to at least one real source (for example HR time-off) to replace the simulation.
- Run the pilot on real statements and track how many cases are resolved automatically, how many are corrected, and how many are reversed later.
- Use the cases that people approved without changes to decide which case types can be pre-approved in the next version.
- Tailor the setup to one finance department first: start small, but move fast.

**Topics to study**

- To improve your work, you can search about **confidence calibration and automation thresholds**. It can help you with deciding safely which cases can be approved without a person.
- To improve your work, you can search about **anomaly and fraud detection**. It can help you with spotting misuse and manipulated evidence, beyond rule matching.
- To improve your work, you can search about **tool-using agents with MCP in production (permissions, audit trails)**. It can help you with connecting the evidence agent to real HR and calendar systems.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 5 | Clear and relatable, explained with a personal example and restated well when asked. |
| Technical evaluation | 4 | Rules alone versus rules plus the agent is a meaningful comparison with a clear go/no-go criterion. How the test set was built still needs explaining. |
| Coverage (AI, ML, GenAI elements) | 4 | Rules, confidence scoring, a bounded agent with tools, an explainer, a checker and guardrails. The agent is simulated in the prototype. |
| Use cases | 4 | They came from structured ideation and were prioritised by value and risk, with the riskiest one prototyped. |
| Prototype presentation | 4 | The driver and HR flows, the trace and the final report were shown clearly. The evidence step is scripted. |

---

## Group: unAImed

**Project:** Compass: a curated mental-health and psychosocial-support guidance assistant with citations, version checks and fixed routing for sensitive questions.

### Components

| Name | Number |
| --- | --- |
| Francisco Leite | 20180557 |
| Ali Baydoun | 20261257 |

**Recommended grade (0–20)**

- AI Grade: **17/20**
- Professor Grade: **19/20** (Final)

### Notes

**Summary**
Compass is a guidance assistant for mental health and psychosocial support (MHPSS) teams. It answers only from a curated library, cites every answer, uses the current version of each document, says "I don't know" when the evidence is weak, and flags conflicting guidance. Sensitive questions, such as those about suicide, never reach the model: code routes them to a fixed protocol.

**Strengths**
- The problem was clear and well evidenced: they tested the assistant the organisation already uses (Copilot) and showed where it fails.
- Each use case comes directly from one of those failures, which makes the portfolio easy to justify.
- They chose a workflow instead of an agent and explained why: code decides the path in a sensitive domain.
- The success criteria are concrete and tied to the risks: sensitive questions routed, answers supported by citations, no outdated versions.
- The key assumption is named: the library must be kept curated, and that is a business process, not a model task.
- The workflow diagram works for both technical and business audiences.
- The pitch included a clear ask: a pilot scope and its cost.

**Weaknesses**
- The evaluation was described as targets; results beyond the demo questions were not shown.
- The sensitive-question classifier is the most critical step, and how well it performs was not discussed.
- The prototype demo was short and hard to follow.

**Comments and recommendations**

*To think about*
- The sensitive-question classifier is the hardest part. Missing one case is costly, and over-flagging frustrates users. How will you balance the two?
- Sensitive content can also appear in the output, not only in the question. Mirroring the input check on the output, and sending answers back when they fail, adds a second safety layer.
- Who owns the library, and how quickly is a new guidance version reflected in Compass?
- What does a user do after an "I don't know"? A clear next step, such as contacting a focal point, keeps trust.

*Next steps*
- Build a test set of sensitive and borderline questions with experts, and measure both missed and false alerts.
- Add an output guardrail for sensitive content.
- Show measured results on the success criteria, not only the targets.
- Run the pilot with a small group of users and collect feedback on each answer.
- Prepare a clearer demo that narrates the three paths: a normal answer, "I don't know", and a sensitive question.

**Topics to study**

- To improve your work, you can search about **safety classifiers and content moderation for sensitive topics**. It can help you with balancing missed sensitive questions against false alerts.
- To improve your work, you can search about **groundedness and citation verification**. It can help you with checking that every answer is really supported by the cited guidance.
- To improve your work, you can search about **document versioning and knowledge management for RAG**. It can help you with keeping the library current as guidance changes.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 5 | Clear and supported by evidence from testing the current assistant. |
| Technical evaluation | 3 | The success criteria are well defined and risk-based, but measured results were not presented. |
| Coverage (AI, ML, GenAI elements) | 4 | Data masking, a classifier, curated retrieval, version checks and output guardrails in a deliberate workflow. The output side lacks a sensitive-content check. |
| Use cases | 5 | Derived from observed failures and prioritised by sensitivity, with the riskiest case handled first. |
| Prototype presentation | 3 | The three paths were shown working, but briefly and with little narration. |

---

## Group: Rubik cube

**Project:** Mortgage application document checks: combine GenAI content review with coded formal checks before branch-staff approval.

> Attribution is tentative: the solo speaker is not clearly named in the transcript.

### Components

| Name | Number |
| --- | --- |
| Dömötör Nagy | 20261248 |

**Recommended grade (0–20)**

- AI Grade: **15/20**
- Professor Grade: **18/20** (Final)

### Notes

**Summary**
An assistant that checks mortgage application documents before branch staff send them to underwriting. GenAI reviews the content of documents against the bank's policies. Hard-coded rules check formal requirements, such as all pages being present and IDs matching across documents. The branch manager sees the findings with evidence and decides. The aim is fewer applications sent back by underwriting and faster processing.

**Strengths**
- The problem was very clear and grounded in real practice: a document-heavy process, uneven knowledge across branch staff, and many rework loops with underwriting.
- AI is used only where it fits: GenAI for content, deterministic rules for formal checks.
- A person stays in control, accepting or rejecting each finding with the policy evidence shown.
- Guardrails go beyond the usual: the system checks that the policy version is approved and detects prompt injection hidden inside uploaded documents.
- It has an audit report and backtesting, which matter in a regulated setting.
- The prototype showed three different failure types, each caught with evidence.
- It has clear product potential: it could be offered as a service to banks.

**Weaknesses**
- Only one flow with a few policy rules was presented; the wider set of use cases and their priority was not.
- The backtesting was mentioned, but no results were reported.
- The technical explanation was rushed at the end.

**Questions asked**
- Do you work in this area? → yes, as a policy manager, not a developer.

**Comments and recommendations**

*To think about*
- This is bigger than one check. Think of the mortgage journey as phases (profile and credit, document and policy validation, human verification, further evaluations), each with its own workflows, where one workflow's output feeds the next.
- Where in each phase is a human expert needed, and where can the system decide on its own?
- As a product ("service as a software"), who is the customer, and what would a bank pay for: fewer loops, faster approvals, or consistency across branches?
- Policies change often. How will new policy versions be loaded and validated?

*Next steps*
- Map the full process as phases and pick the next workflow to add.
- Expand the policy rules and run the backtesting on a larger set of past applications, reporting how many issues were caught and how many were missed.
- Measure the effect on rework loops with a small group of branch managers.
- Keep investing: it is a strong base for a product.

**Topics to study**

- To improve your work, you can search about **intelligent document processing (OCR, layout-aware extraction)**. It can help you with extracting data reliably from contracts and registry documents.
- To improve your work, you can search about **multi-phase workflow orchestration and agentic workflows**. It can help you with growing one check into a full mortgage process, phase by phase.
- To improve your work, you can search about **indirect prompt injection**. It can help you with strengthening the defences against instructions hidden inside uploaded documents.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 5 | Clear, well grounded in real practice, and easy to follow even without banking knowledge. |
| Technical evaluation | 3 | Backtesting and an audit report exist, but no results were shown. |
| Coverage (AI, ML, GenAI elements) | 4 | GenAI content checks, deterministic rules, extraction, input and output guardrails, including injection inside documents. |
| Use cases | 3 | One well-chosen flow, but a wider portfolio and its priorities were not presented. |
| Prototype presentation | 4 | A clear demo with real-looking documents, three failure types caught, and the human decision shown. |

---

## Group: AAS

**Project:** Construction paperwork workflow: gather attendance and insurance evidence, identify missing documents and draft requests for manager approval.

> Attribution is tentative: individual speakers are not clearly identified.

### Components

| Name | Number |
| --- | --- |
| Ana Leal | 20261503 |
| Sonia Contreras | 20261327 |

**Recommended grade (0–20)**

- AI Grade: **15/20**
- Professor Grade: **19/20** (Final)

### Notes

**Summary**
An automated workflow for the paperwork construction sites request: proof that workers were on site and valid insurance certificates. Built in n8n with Gemini, it reads emails and PDFs, checks attendance and certificates, finds what is missing, and drafts request emails to site supervisors and subcontractors. A manager approves the request at the start and every draft before it is sent.

**Strengths**
- It is a real problem the presenter lives every day, explained with genuine context: one company running several businesses, with documents arriving at different times.
- The three use cases are clear, and the riskiest (answering a client's documentation request) was the one prototyped.
- A person stays in control at the start and before every email is sent, and every approval or rejection is logged.
- The prototype is usable now: a first version that could be tested in the real operation straight away.
- It works with documents in Portuguese.

**Weaknesses**
- The problem was told as a personal story; a short, bounded problem statement would make it clearer for others.
- The tests were few and handmade; there was no broader evaluation of extraction accuracy.
- There were few explicit guardrails beyond human approval.
- The demo was hard to follow at times.

**Questions asked**
- Next step: templates per client, listing the documents each site needs? → only possible when a contract defines the requirements; then they can be built into the flow.

**Comments and recommendations**

*To think about*
- The main risks are wrong dates, the wrong insurance for the activity, and wrong filing. Which of these can be checked by code rather than left to the model?
- The flow assumes documents are trustworthy and accessible. What happens when a certificate is expired, unreadable, or missing?
- Client-specific templates, based on contracts, would make requests predictable and easier to automate.
- Keeping a structured register of documents, with expiry dates and reminders, may prevent many requests from becoming urgent in the first place.

*Next steps*
- Use the prototype in the real operation for a few weeks and note where it fails or saves time.
- Add simple code checks for dates, expiry and matching each certificate to the right business.
- Build a small test set from real past requests to check extraction accuracy.
- Add use case two (documents ready on the right day) using the same register.

**Topics to study**

- To improve your work, you can search about **structured data extraction with LLMs (schemas, structured outputs)**. It can help you with making extracted dates, names and certificates consistent and checkable by code.
- To improve your work, you can search about **workflow error handling and retries in n8n**. It can help you with keeping the flow reliable when documents are missing or unreadable.
- To improve your work, you can search about **document lifecycle management (expiry tracking, reminders)**. It can help you with having the right documents ready before clients ask.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 4 | Clear and real, though told as a personal story. There is an opportunity to restate it as a short, bounded problem. |
| Technical evaluation | 2 | A few handmade scenarios; no broader measure of extraction accuracy. |
| Coverage (AI, ML, GenAI elements) | 3 | A workflow with GenAI extraction, human approval and logging, but few explicit guardrails or code checks. |
| Use cases | 4 | Three clear use cases, with the riskiest one prototyped. |
| Prototype presentation | 3 | A working run with the human approval steps shown, but at times hard to follow. |

---

## Group: Ceilia & Laura

**Project:** DeliveryX: classify food-delivery complaints, apply coded compensation policies and draft sourced proposals for support approval.

### Components

| Name | Number |
| --- | --- |
| Laura Portilheiro | 20261249 |
| Cecília Jardin | 20261256 |

**Recommended grade (0–20)**

- AI Grade: **14/20**
- Professor Grade: **17/20** (Final)

### Notes

**Summary**
DeliveryX is a support assistant for a food-delivery company that handles customer complaints such as missing items or poor quality. The LLM classifies the complaint and writes an explanation with sources. Code checks that the customer owns the order and calculates compensation within policy limits. A support agent reviews and approves the proposal. Low-confidence cases and large amounts go to a person or a manager.

**Strengths**
- The problem is easy to relate to: slow complaint handling frustrates customers and costs support time. It was restated clearly when asked.
- Responsibilities are split well: the LLM handles language, code handles money and policy limits, and people approve.
- There are clear escalation rules: a photo request for quality issues, manager approval above a limit, and handover to a person when confidence is low.
- Every explanation is tied to a source, which reduces invented answers.
- They tested the main risks, wrong compensation and hidden malicious instructions, and kept a decision log.
- The demo walked through two realistic complaint types end to end.
- They were open about iterating: early versions made many mistakes and were improved through testing.

**Weaknesses**
- Only one use case was prioritised; other complaint types and their risks were not mapped.
- The tests were few and written by the team; there was no evaluation on real complaints yet.
- It was inconsistent whether people approve every reply or almost every reply.
- The prompt-injection block did not work live in the demo.

**Questions asked**
- What is the problem, in a few words? → the business takes too long to respond to complaints and customers wait too long.

**Comments and recommendations**

*To think about*
- The hard part is defining policies for each situation and then recognising which situation a complaint belongs to. Which complaint types are missing a clear policy today?
- When is a human really needed? Reviewing a sample of cases, rather than every one, could keep quality high and free agents' time.
- Corrections made by support agents are valuable: they can improve prompts, rules or a fine-tuned model.
- A mix of workflows (for known paths) and agents (for unusual cases) may fit better than one fixed flow.

*Next steps*
- Run an A/B comparison: real support agents versus agents using the system, on real complaints.
- Map the main complaint types, their policies and their risks, and mark the riskiest.
- Grow the test set with real and adversarial complaints, and fix the live injection case.
- Decide on the review rule (all, or a sample by risk) and write it down.

**Topics to study**

- To improve your work, you can search about **A/B testing and online experimentation**. It can help you with proving the system beats the current support process on real complaints.
- To improve your work, you can search about **human-in-the-loop sampling and active learning**. It can help you with deciding which cases a person should review and learning from their corrections.
- To improve your work, you can search about **guardrails against prompt injection**. It can help you with making the attack case work reliably, not only in tests.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 4 | Clear and relatable, restated well when asked. |
| Technical evaluation | 3 | Tests on the main risks and a decision log, but small and not yet on real complaints. |
| Coverage (AI, ML, GenAI elements) | 4 | LLM classification and explanation, coded policy calculations, confidence-based escalation and injection safeguards. |
| Use cases | 3 | One use case prioritised, with variants shown; no wider portfolio. |
| Prototype presentation | 4 | Two complaint types shown end to end with sources and approval. The attack case did not work live. |

---

## Group: Brain404

**Project:** Doctors' shift scheduling: conversational availability and swap requests feed a constrained scheduling solver, with doctor confirmation and administrator publication.

### Components

| Name | Number |
| --- | --- |
| Paulo Cruz | 20231980 |
| Joaquim Santo | 20261252 |

**Recommended grade (0–20)**

- AI Grade: **14/20**
- Professor Grade: **17/20** (Final)

### Notes

**Summary**
A scheduling assistant for hospital doctors' shifts that works through a chat app (Telegram) instead of a new website. Doctors state their availability or ask for swaps in plain language. The LLM turns each message into structured data and reads it back for the doctor to confirm. An optimisation solver then builds a fair schedule, which an administrator reviews and publishes.

**Strengths**
- The problem comes from real conversations with doctors and reflects how they actually work: they want to stay in a chat, not open another site.
- The design is clean: the LLM only interprets messages, the output is forced into a fixed structure, and a proven optimisation solver builds the schedule.
- The read-back confirmation catches misunderstandings before they reach the schedule.
- The use cases are clear: allocation, swaps, viewing the current schedule, and filling last-minute gaps.
- They thought about adoption and data protection (for example, doctors mentioning sick leave) as real risks.
- They plan to measure fairness, which addresses a real frustration doctors have with today's process.

**Weaknesses**
- The explanation of the problem was long and somewhat scattered.
- No evaluation was presented: how often the LLM misreads a message, or how good the schedules are.
- The demo was interrupted and did not reach the final schedule.

**Questions asked**
- Do you work with this? → not directly; family members are doctors, an earlier attempt with shared documents failed, and a trial with a hospital specialty is planned.

**Comments and recommendations**

*To think about*
- An LLM alone will not solve scheduling. A strong tool layer that works on its own (calendar operations, availability, later rooms or equipment) should come first, with the conversation layer on top.
- The calendar is the system's memory. How will it stay in sync with the hospital's systems?
- Existing tools, such as calendar integrations, can save building everything from scratch.
- Fairness is a selling point. Which metrics would convince doctors the schedule is fairer?

*Next steps*
- Build the calendar tools (via an API or MCP) and test them independently of the chat.
- Measure how often messages are misread and confirmed incorrectly, using real messages from doctors.
- Add fairness metrics to observability and show them to the administrator.
- Run the planned trial with one specialty and compare admin time and schedule closing date with today's process.
- Prepare a full demo that reaches the published schedule.

**Topics to study**

- To improve your work, you can search about **constraint programming for scheduling (e.g. CP-SAT)**. It can help you with modelling more real rules and preferences in the solver.
- To improve your work, you can search about **tool calling, MCP and calendar APIs**. It can help you with building the independent tool layer under the conversation.
- To improve your work, you can search about **fairness metrics in scheduling**. It can help you with showing doctors that the schedule is fairer than today's.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 4 | Clear and grounded in real conversations, but long. There is an opportunity to state it more briefly. |
| Technical evaluation | 2 | Risks were listed, but no tests or results were presented. |
| Coverage (AI, ML, GenAI elements) | 4 | An LLM with structured output, read-back confirmation, an optimisation solver, guardrails and admin approval. |
| Use cases | 4 | Four clear use cases that match how doctors work. |
| Prototype presentation | 3 | The conversation and confirmation were shown, but the demo was interrupted before the final schedule. |

---

## Group: Artii

**Project:** Livestock sale timing: combine weight forecasting, farm-scoped retrieval and a conversational dashboard to identify animals ready for review.

### Components

| Name | Number |
| --- | --- |
| Beatriz Silva | 20261250 |
| Ricardo Fernandes | 20261322 |

**Recommended grade (0–20)**

- AI Grade: **14/20**
- Professor Grade: **18/20** (Final)

### Notes

**Summary**
A decision-support system that helps livestock farmers decide when animals are ready to sell. A forecasting model predicts each animal's weight. A conversational layer, restricted to the farmer's own farm data, lets them ask questions and get a weekly list of animals ready for review. A dashboard shows the details per animal, and a person validates the list during the pilot.

**Strengths**
- The problem is concrete and has a clear business cost: animals kept too long keep eating, and today's tracking is scattered across spreadsheets.
- Machine learning and GenAI are well combined: a forecasting model for the prediction, and GenAI for the conversation and retrieval.
- Access is scoped so that farmers see only their own farms.
- They paid attention to data quality as a precondition: checks run before the model does.
- The pilot includes human validation and simple feedback (thumbs up or down).
- The prototype has a good user experience, joining a dashboard with a chat.

**Weaknesses**
- No forecast accuracy or other results were presented, although backtesting was mentioned.
- Only one use case was presented.
- The guardrails and safeguards section was long and hard to follow.

**Questions asked**
- Do you work with this? → yes.

**Comments and recommendations**

*To think about*
- The next level is conversational business intelligence: a live dashboard that tells the farmer what matters today ("these animals are ready, here is what to do") and lets them act from there.
- In the field, a phone conversation using an animal or farm code may be faster than a full dashboard. Design for that moment.
- How good is the forecast? Farmers will trust the list only if they know how often it is right.
- What happens after an animal is marked as ready: is the next step selling, booking transport, or listing it on a marketplace?

*Next steps*
- Report forecast accuracy from backtesting on past data, per animal type.
- Research conversational business intelligence and redesign the main screen around daily recommended actions.
- Add a second use case that follows the "ready" decision, such as preparing the sale.
- Run the small-farm pilot and compare animals sold outside the target weight with today's process.

**Topics to study**

- To improve your work, you can search about **conversational business intelligence**. It can help you with turning the dashboard into a live assistant that suggests daily actions.
- To improve your work, you can search about **time-series forecasting evaluation (backtesting, error metrics)**. It can help you with showing farmers how often the weight forecast is right.
- To improve your work, you can search about **decision intelligence and recommendation systems**. It can help you with linking the forecast to the next action, such as preparing a sale.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 4 | Clear, with an understandable cost to the business. |
| Technical evaluation | 2 | Backtesting and quality gates were described, but no results were shown. |
| Coverage (AI, ML, GenAI elements) | 4 | A forecasting model, classification, scoped retrieval, re-ranking, conversation and guardrails: a good mix of ML and GenAI. |
| Use cases | 3 | One main use case, well chosen but alone. |
| Prototype presentation | 4 | A clear dashboard and chat with privacy safeguards, praised for its user experience. |

---

## Group: IASS

**Project:** Social Security clinical dossiers: prepare current medical evidence before fit-for-work commissions, leaving the determination to doctors.

### Components

| Name | Number |
| --- | --- |
| Alberto Araujo | 20261589 |
| Filipe Ribeiro | 20261614 |

**Recommended grade (0–20)**

- AI Grade: **16/20**
- Professor Grade: **19/20** (Final)

### Notes

**Summary**
An assistant that prepares a clinical dossier for Social Security medical commissions, which decide whether a person on sick leave is fit to return to work. The night before each examination, the system gathers the person's medical reports, past commission decisions and risk signals, removes personal data before the model sees it, and produces a clear summary of the medical history. The doctors read it and make the decision.

**Strengths**
- The problem and context were explained very clearly, step by step, so that anyone could follow the process and why it matters.
- The goal is well bounded: shorter examinations, with the decision left entirely to the doctors.
- Using a workflow is a good fit, because the steps are known and can be coded.
- Data protection was taken seriously: anonymisation before the model, and awareness that people can be identified by association, not only by name.
- They recognised the need for legal advice, not only technical safeguards.
- The proposed pilot is well designed: an A/B comparison with and without the dossier, and a head doctor reviewing the cases where the two groups disagree.

**Weaknesses**
- No evaluation of summary quality or accuracy was presented yet.
- Only one use case was presented, without explaining why it was chosen first.
- The scope is very large, and the presentation did not show how it would be broken into manageable phases.
- The prototype demo was short and used fictitious data.

**Comments and recommendations**

*To think about*
- This is a system of many connected workflows and agents. Think in phases, each with clear inputs and outputs, so that each can be built and tested on its own.
- Specialised models already exist, for example for reading X-rays or classifying medical documents. Integrated as tools, they can extend what the GenAI system can do.
- How will doctors trust the summary? Linking every statement to its source document lets them check it quickly.
- What is the risk if the summary leaves something out? Missing information may matter more than errors in what is written.

*Next steps*
- Define how summary quality will be measured with doctors: completeness, accuracy, and time saved.
- Split the solution into phases and build the first one end to end on realistic, anonymised data.
- Look for existing open-source medical models that can serve as tools.
- Prepare the A/B pilot together with the head doctor and the legal team.

**Topics to study**

- To improve your work, you can search about **clinical summarisation and its evaluation (completeness, faithfulness)**. It can help you with measuring whether the dossier is accurate and leaves nothing important out.
- To improve your work, you can search about **privacy-preserving techniques (pseudonymisation, re-identification risk)**. It can help you with protecting citizens beyond removing names.
- To improve your work, you can search about **specialised medical models as tools (e.g. imaging or document classifiers)**. It can help you with extending the system with models that already exist.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 5 | Very clear: the context and process were explained step by step, with a bounded goal. |
| Technical evaluation | 3 | No results yet, but a well-designed A/B pilot with expert review of disagreements is planned. |
| Coverage (AI, ML, GenAI elements) | 3 | A workflow with anonymisation, re-identification, a recovery estimate and LLM summarisation. Specialised models are not yet used as tools. |
| Use cases | 3 | Several were analysed, but one was presented, without explaining why it was chosen. |
| Prototype presentation | 3 | The agenda, dossier and final decision were shown, but quickly and with fictitious data. |

---

## Group: Chip & Dale

**Project:** MAN Service Care "ask before you ticket": sourced self-service answers and human-reviewed triage from a knowledge base built from past Jira tickets.

### Components

| Name | Number |
| --- | --- |
| Ricardo Caldas | 20261247 |
| Nuno Pereira | 20261244 |

**Recommended grade (0–20)**

- AI Grade: **19/20**
- Professor Grade: **19/20** (Final)

### Notes

**Summary**
"Ask before you ticket" is a self-service assistant for MAN Service Care, a repair and maintenance management system at MAN Truck & Bus. Many items on the team's internal incident board are really questions. The team built a knowledge base from past, anonymised tickets, so users get a sourced answer first and open a ticket only when needed. New tickets are triaged with AI and always validated by a person, and nothing is written back to Jira automatically.

**Strengths**
- A real problem with a real owner: the presenter is the product owner of the team affected.
- The goals are clear: answer faster, interrupt developers less, and teach internal users what the service does.
- The riskiest use case (answers with no person in the middle) was chosen for the demo, with clear fallbacks: "did you mean…?" or "open a ticket".
- Sensitive data in past tickets was anonymised before use.
- Models were chosen through evaluation runs, not by assumption, and the model was matched to each task.
- The guardrails reflect the business, including subscription limits on what each user can see.
- Usage metrics were built in from the start (helped, not helped, ticket opened).
- The prototype was the most complete of the session: tour, search, triage, knowledge base, evaluations and an embeddings view.

**Weaknesses**
- Some knowledge-base articles have not been reviewed yet, so answer quality depends on a manual step still in progress.
- The categories rely on the team's own taxonomy, which may miss topics users actually ask about.
- Analytics stop at usage; they do not yet show what the questions reveal about the process.

**Comments and recommendations**

*To think about*
- Topic modelling can discover categories from the tickets themselves, instead of relying only on a predefined taxonomy.
- Recurring questions may point to problems in the product or process (for example the user interface), not only gaps in users' knowledge.
- Ticket history can support planning: how long each kind of topic takes, and how many people the team needs.
- The next shift is from reactive to proactive: a tool that surfaces patterns and insights before users ask.

*Next steps*
- Finish reviewing the knowledge-base articles and set up a review routine for new ones.
- Apply topic modelling to the tickets and compare the result with the current categories.
- Add analytics on resolution time and recurring topics, and share them with the business owners.
- Present the solution to the development team and management as planned, and pick the next incident board to extend it to.

**Topics to study**

- To improve your work, you can search about **topic modelling (e.g. BERTopic)**. It can help you with discovering ticket categories from the data instead of a predefined taxonomy.
- To improve your work, you can search about **hybrid search and re-ranking**. It can help you with improving which article is found for vague or multilingual questions.
- To improve your work, you can search about **ticket analytics and workload forecasting**. It can help you with finding process problems and planning team capacity.

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | 5 | Clear and real, with an owner and explicit goals. |
| Technical evaluation | 5 | Models compared through evaluation runs, triage and injection tests, and live usage metrics. |
| Coverage (AI, ML, GenAI elements) | 5 | Anonymisation, a generated knowledge base, keyword and embedding search, task-specific model choice, triage, business-aware guardrails, and an embeddings view. |
| Use cases | 4 | Clear actors and documented use cases, with the riskiest chosen for the demo. |
| Prototype presentation | 5 | A complete, working prototype shown end to end. |

---

## Group: IP

**Project:** Use AI to analyze logs from failed data pipelines, identify potential root causes, and support on-call teams in troubleshooting and decision-making.

### Components

| Name | Number |
| --- | --- |
| Igor Pinto | 20261527 |

**Recommended grade (0–20)**

- AI Grade: **not assessed**
- Professor Grade: pending

### Notes

**Summary**
According to the project list, an AI assistant that analyses logs from failed data pipelines, identifies likely root causes, and supports on-call teams in troubleshooting and decision-making. No presentation by IP was found in the transcript, so this description comes from the roster only.

**Strengths**
_Not covered._

**Weaknesses**
_Not covered._

**Comments and recommendations**
_Not covered._ Confirm whether IP presented in another session or submitted materials that can be reviewed instead.

**Topics to study**
_Not covered._

**Assessment** (opinion from the transcript, 1–5)

| Aspect | Score | Why |
| --- | :--: | --- |
| Problem clearly defined | — | Not assessed: no presentation in the transcript. |
| Technical evaluation | — | Not assessed. |
| Coverage (AI, ML, GenAI elements) | — | Not assessed. |
| Use cases | — | Not assessed. |
| Prototype presentation | — | Not assessed. |

---

## Summary of assessments

Values come from each group's section, one row per student. Score = sum of the five Assessment scores (1–5) ÷ 25 × 20, unrounded. AI Grade and Professor Grade are the grades recorded in each group's section. Presentation only; written deliverables are not included.

| Group | Component | Student number | Score | AI Grade | Professor Grade |
| --- | --- | --- | :--: | :--: | :--: |
| MMs | Marco Sato | 20261299 | 8.8 | **12** | **15** |
| MMs | Marina Moeser | 20261254 | 8.8 | **12** | **15** |
| DuoGen | Constanze Jürgens | 20261326 | 18.4 | **18** | **18** |
| DuoGen | Nur İpek | 20261255 | 18.4 | **18** | **18** |
| DuoGen | Luis Alves | 20261534 | 18.4 | **18** | **18** |
| RPF | Rui Gago | 20261245 | 16.8 | **17** | **18** |
| RPF | Pedro Botelho | 20261246 | 16.8 | **17** | **18** |
| RPF | Filipe França | 20261251 | 16.8 | **17** | **18** |
| unAImed | Francisco Leite | 20180557 | 16.0 | **17** | **19** |
| unAImed | Ali Baydoun | 20261257 | 16.0 | **17** | **19** |
| Rubik cube | Dömötör Nagy | 20261248 | 15.2 | **15** | **18** |
| AAS | Ana Leal | 20261503 | 12.8 | **15** | **19** |
| AAS | Sonia Contreras | 20261327 | 12.8 | **15** | **19** |
| Ceilia & Laura | Laura Portilheiro | 20261249 | 14.4 | **14** | **17** |
| Ceilia & Laura | Cecília Jardin | 20261256 | 14.4 | **14** | **17** |
| Brain404 | Paulo Cruz | 20231980 | 13.6 | **14** | **17** |
| Brain404 | Joaquim Santo | 20261252 | 13.6 | **14** | **17** |
| Artii | Beatriz Silva | 20261250 | 13.6 | **14** | **18** |
| Artii | Ricardo Fernandes | 20261322 | 13.6 | **14** | **18** |
| IASS | Alberto Araujo | 20261589 | 13.6 | **16** | **19** |
| IASS | Filipe Ribeiro | 20261614 | 13.6 | **16** | **19** |
| Chip & Dale | Ricardo Caldas | 20261247 | 19.2 | **19** | **19** |
| Chip & Dale | Nuno Pereira | 20261244 | 19.2 | **19** | **19** |
| IP | Igor Pinto | 20261527 | — | **not assessed** | pending |
