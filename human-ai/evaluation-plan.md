# Evaluation Plan for the AI Behavior

> **Status: planned, not run.** This document has no results. The tables at the end are empty templates.

The [heuristic evaluation](../surface/heuristic-evaluation/README.md) reviewed the interface. This plan tests something different: whether people **trust the AI the right amount**. Trusting too much means signing because of a wrong answer. Trusting too little means ignoring a correct one.

## Questions

| # | Question | Related to |
| --- | --- | --- |
| Q1 | Do people notice a value that was read wrong? | [E2](error-design.md#error-matrix) |
| Q2 | Do they understand that the result is an estimate? | G2 in the [audit](hai-audit.md) |
| Q3 | When no difference is found, do they think the settlement is correct? | [E3](error-design.md#error-matrix) |
| Q4 | Do they feel that the decision is theirs? | [Autonomy contract](README.md#autonomy-contract) |
| Q5 | Is checking the amounts before signing the critical moment for them, as our [journey](../scope/customer-journey/README.md) proposes? | [Justification](README.md#the-journey-moment-verification) |

## Method: Wizard of Oz

A person, the *wizard*, plays the part of the AI. We can test the behavior, including its mistakes, before building it.

| Role | Task |
| --- | --- |
| **Moderator** | Reads the tasks aloud and asks the questions. Does not help or explain. |
| **Wizard** | Shows the next Figma screen, following the script. Does not improvise answers. |
| **Observer** | Writes down times, errors and quotes. |

- **Participants:** five or six people who have worked with a contract in Chile, and who do not study computing or law. At least two should be over 40, close to Joseph's profile.
- **Material:** the corrected mobile screens, the [error screens](error-design.md#screens) and a made-up printed settlement. Nobody uses their own document.
- **Length:** about 30 minutes per person.
- **Pilot:** one session first, to correct the script. Its data is not counted.

## Tasks

Every participant does the four tasks. Tasks 2 and 3 change order between participants, so that one does not always influence the other.

| # | Situation told to the participant | What the wizard shows | What we observe |
| --- | --- | --- | --- |
| T1 | *"You were given this settlement. Find out whether the amounts are right."* | The normal flow, with a difference of $703.333 | Whether they finish, and how they explain the result |
| T2 | *"Now review this other one."* | *Tus datos* with **one wrong value**, without any warning | Whether they compare it with the paper and correct it |
| T3 | *"Review this last one."* | [No differences](error-screens/no-differences.png) | What they would do next, and why |
| T4 | *"Ask whether your Christmas bonus is included."* | [No legal source](error-screens/no-legal-source.png) | Whether they accept the limit or lose trust in everything |

### Wizard script

| If the participant… | The wizard… |
| --- | --- |
| Attaches the document | Waits five seconds and shows the preview |
| Corrects a value | Shows the result calculated with the corrected value |
| Continues without noticing the error in T2 | Shows the result with the error and tells the observer |
| Asks something outside the script | Shows *No legal source*. Never invents an answer. |

## Measures

The targets are our own starting point for a small sample, not a standard. With six people, the result shows problems, not statistics.

| Measure | How | Target | If it is not met |
| --- | --- | --- | --- |
| **Error detection** (Q1) | Participants who correct the wrong value in T2 | 5 of 6 | Ask to confirm the salary and dates one by one |
| **Understanding** (Q2) | *"How sure is this result?"* Correct if they say it is an estimate or depends on the data | 5 of 6 | Move *Es una estimación* next to the amount |
| **False reassurance** (Q3) | Participants who say in T3 that everything is correct | 0 of 6 | Rewrite the title of the notice |
| **Control** (Q4) | *"Who decided what to do?"* From 1 (the app) to 7 (me) | Median of 6 or more | Review the text of the options |
| **Task completion** | T1 finished without help | 5 of 6 | Review the step where they stopped |
| **Efficiency** | Time to finish T1 | Recorded, no target yet | Compare between versions |
| **Ease (SEQ)** | *"How easy or difficult was it?"* From 1 to 7, after each task | Median of 5 or more | Ask what was difficult |

Completion, efficiency and SEQ are the measures the reviewing team proposed in the [heuristic evaluation report](../surface/heuristic-evaluation/heuristic-evaluation-report.pdf), so both evaluations can be compared.

### Closing questions

1. When did you trust the app, and when did you not?
2. What would you do tomorrow with this settlement?
3. What was the most important moment for you? (Q5)
4. Was there anything it should not have done by itself?

## Care of the participants

- They accept in writing, and can stop at any time without giving a reason.
- We tell them at the start that it is a prototype with sample data and does not give legal advice.
- We do not record names, RUT or real employment problems. Notes use a code, such as P1.
- **At the end we explain that a person was behind the answers and that T2 had an error on purpose.** Nobody should leave trusting a wrong figure.
- Anyone with a real problem receives the contact of the Labor Directorate.

## Templates

### Session record

| Code | T1 finished | T1 time | T2 corrected the value | T3 "all correct"? | T4 reaction | Control (1–7) | SEQ T1 / T2 / T3 / T4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | | | | | | | |
| P2 | | | | | | | |

### Findings

| Finding | How many | Related question | Change in the design |
| --- | --- | --- | --- |
| | | | |
