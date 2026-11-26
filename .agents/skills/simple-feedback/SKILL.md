---
name: simple-feedback
description: Turn the instructor's free-form notes (English or Portuguese) about one project group into a short, direct feedback page in American English, asking about any section left blank. Run with /simple-feedback.
argument-hint: <notes about one group>
disable-model-invocation: true
---

# simple-feedback

Organizes **the user's own view** of one group into the template below. It does not score against `presentation/project/review/instructions.md` and does not add judgments the notes do not contain.

Notes: $ARGUMENTS

## Steps

1. If the notes are empty, ask the user to paste them.
2. Identify the group. Match it to `presentation/project/groups.md` and to the numbered file in `presentation/project/review/` (e.g. `01-mms.md`) for the number and slug. If members are missing from the notes, take them from `groups.md` and say so.
3. Map every statement in the notes to one section of the template. Input may be English or Portuguese; write the output in **American English**: plain, direct, one idea per bullet, no filler.
4. List the sections that are still empty. Ask about all of them in one `AskUserQuestion` call (up to 4 questions per call; repeat for the rest). Each question names the group and the section; offer `Leave blank` and `Mark "Not covered"` as options; the user types the content through "Other". Never invent content, a grade, or a number.
5. Write `project_eval/<NN>-<slug>.md` (repo root). If it exists, show the diff of what would change and ask before overwriting.
6. Print the final page in the reply.

## Template

Keep the headings and order exactly. Drop the `> ` hints. A section the user chose to leave blank stays with `_Not covered._` only if they chose that option; otherwise remove its body but keep the heading.

```markdown
# <Group name>

## Members

- <Name> (<student number, if known>)

## Summary

<1–2 sentences: what they built and the overall verdict.>

### Grade

<Exactly as the user gave it, e.g. 16/20 or 3/4.>

### Strengths

- <...>

### Improvements

- <...>

## Problem and Solution

- **Clarity:** <is the problem bounded and the solution clear?>
- **Metrics:** <baseline → target, how it is measured>

## AI Coverage

> How well the solution covered: tools, agents, workflows, guardrails, evaluators, observability. Write only the items the notes mention.

- **Tools:** <...>
- **Agents / workflows:** <...>
- **Guardrails:** <...>
- **Evaluators:** <...>
- **Observability:** <...>

## Presentation

- <pitch, slides, demo>
```

## Rules

- Content comes only from the notes and the user's answers. Rephrase for clarity; never strengthen or soften a judgment.
- AI Coverage sub-items with nothing in the notes are asked about in step 4 like any other blank section.
- Dates, if any, follow the repo rule: UTC, `YYYY-MM-DD-HH-mm-ss`.
