# Justiciano UXD

User experience design process for Justiciano: verified AI-assisted labor rights guidance, developed for the Human-Computer Interface Design course at the University of La Frontera (UFRO), Temuco, Chile.

## Milestone 2 at a glance

**Try the demo in Figma, no account needed:** [mobile, on a phone](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=responsive&scaling=min-zoom&hide-ui=1) | [mobile, on a computer](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=fixed&scaling=scale-down&hide-ui=1) | [desktop](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=198%3A361&node-id=198-362&starting-point-node-id=198%3A362&content-scaling=responsive&scaling=min-zoom&hide-ui=1)

| To review | Go to |
| --- | --- |
| Final interfaces, on mobile and desktop | [Corrected views](surface/corrected-views/README.md) |
| What changed since Milestone 1 | [Summary of changes](#14-changes-since-milestone-1), [twelve problems and their corrections](surface/heuristic-evaluation/README.md#problems-and-corrections) |
| AI feature and its behavior | [Settlement review, step by step](human-ai/README.md#intelligent-behavior-step-by-step) |
| Why it is needed | [Persona, journey moment and why AI](human-ai/README.md#why-this-feature) |
| Audit with the 18 guidelines | [HAI self-audit](human-ai/hai-audit.md) |
| Errors and uncertainty | [Error matrix](human-ai/error-design.md#error-matrix) and [its screens](human-ai/error-design.md#screens) |
| Autonomy | [Autonomy contract](human-ai/README.md#autonomy-contract) |
| Evaluation of the product | [Heuristic evaluation](surface/heuristic-evaluation/README.md) and [accessibility](surface/accessibility/README.md) |
| Evaluation of the AI | [Wizard of Oz plan](human-ai/evaluation-plan.md), planned and not run |
| Use of AI by the team | [AI Usage Log](annex/ai-usage-log.md#milestone-2) |
| Milestone 1 deliverables | [Strategy](#3-strategy), [Scope](#4-scope), [Structure](#5-structure), [Skeleton](#6-skeleton) and [Surface](#7-surface) |
| Annexes in PDF | [List of annexes](#9-annex) |

## Index

1. [Introduction](#1-introduction)
   - [1.1. The Problem](#11-the-problem)
   - [1.2. Our Solution](#12-our-solution)
   - [1.3. Process and UX Elements](#13-process-and-ux-elements)
   - [1.4. Changes since Milestone 1](#14-changes-since-milestone-1)
2. [Team & Roles](#2-team--roles)
3. [Strategy](#3-strategy)
   - [3.1. Value Proposition Canvas](#31-value-proposition-canvas)
   - [3.2. UX Personas](#32-ux-personas)
   - [3.3. Benchmarking](#33-benchmarking)
4. [Scope](#4-scope)
   - [4.1. Scope Delimitation](#41-scope-delimitation)
   - [4.2. Customer Journey Map](#42-customer-journey-map)
5. [Structure](#5-structure)
   - [5.1. Navigation Flow](#51-navigation-flow)
6. [Skeleton](#6-skeleton)
   - [6.1. Paper Sketches](#61-paper-sketches)
   - [6.2. Low-Fi Wireframes](#62-low-fi-wireframes)
7. [Surface](#7-surface)
   - [7.1. Style Guide](#71-style-guide)
   - [7.2. High-Fi Views](#72-high-fi-views)
   - [7.3. Heuristic Evaluation](#73-heuristic-evaluation)
   - [7.4. Corrected Views](#74-corrected-views)
   - [7.5. Accessibility](#75-accessibility)
8. [Human-AI Layer](#8-human-ai-layer)
   - [8.1. The AI Feature](#81-the-ai-feature)
   - [8.2. Errors and Uncertainty](#82-errors-and-uncertainty)
   - [8.3. Autonomy Contract](#83-autonomy-contract)
   - [8.4. HAI Self-Audit](#84-hai-self-audit)
   - [8.5. Evaluation Plan](#85-evaluation-plan)
9. [Annex](#9-annex)
   - [9.1. AI Usage Log](#91-ai-usage-log)

## 1. Introduction

### 1.1. The Problem

**Initiative 16: Verified AI-assisted labor rights guidance** addresses a trust problem. Conversational AI may give plausible but incorrect answers about dismissals, severance settlements, or medical leave, and acting on them can have legal consequences. The course classifies this initiative in the **labor** domain with **high UX complexity**.

The representative scenario is a worker who receives a severance settlement they do not understand and needs to decide whether to sign it or seek help. Read the [project brief](docs/project-brief.md) for the translated assignment context, design requirements, and selected problem.

### 1.2. Our Solution

**Justiciano** is an assistant concept that explains labor rights in plain language, cites the applicable rules, communicates uncertainty and its own limits, and guides people to the Labor Directorate when their case requires official assistance. Workers can start from a topic or a free-text question without creating a profile or sharing an ID number.

The assistant is a design concept: this repository documents the process, from research to low-fidelity wireframes, a navigable high-fidelity prototype and the [design of its AI behavior](#8-human-ai-layer). Nothing is implemented yet.

**Try the demo in Figma:** [mobile, on a phone](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=responsive&scaling=min-zoom&hide-ui=1) | [mobile, on a computer](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=fixed&scaling=scale-down&hide-ui=1) | [desktop](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=198%3A361&node-id=198-362&starting-point-node-id=198%3A362&content-scaling=responsive&scaling=min-zoom&hide-ui=1)

### 1.3. Process and UX Elements

Each technique belongs to one layer of Garrett's Elements of User Experience, and the sections of this README follow the same order, from the most abstract layer to the most concrete.

| Technique | Garrett layer | Why this layer | Deliverable |
| --- | --- | --- | --- |
| Value Proposition Canvas | Strategy | Defines user needs and the product's objectives. | [3.1](#31-value-proposition-canvas) |
| UX Personas | Strategy | Describes who the users are and what they need. | [3.2](#32-ux-personas) |
| Benchmarking | Strategy | Positions the product against existing services and their patterns. | [3.3](#33-benchmarking) |
| Scope delimitation | Scope | Decides which flows and features the product includes, and which it leaves out. | [4.1](#41-scope-delimitation) |
| Customer Journey Map | Scope | Turns the persona's needs into stages and requirements for the in-scope features. | [4.2](#42-customer-journey-map) |
| Navigation flow | Structure | Defines how the screens connect, the interaction design and the information architecture. | [5.1](#51-navigation-flow) |
| Paper sketches | Skeleton | First layout of each screen's elements, drawn by hand. | [6.1](#61-paper-sketches) |
| Low-Fi wireframes | Skeleton | Interface, navigation and information design of each screen without visual style. | [6.2](#62-low-fi-wireframes) |
| Style guide | Surface | Visual design: color, typography and components. | [7.1](#71-style-guide) |
| High-Fi views | Surface | The sensory design of each in-scope screen: a first version, and the final one corrected after the evaluation. | [7.2](#72-high-fi-views), [7.4](#74-corrected-views) |
| Heuristic and accessibility evaluation | Surface | Finds the problems of the finished screens, which are then corrected. | [7.3](#73-heuristic-evaluation), [7.5](#75-accessibility) |
| Human-AI layer | Scope, Structure and Surface | Extends the product: what the AI may do (Scope), how it behaves and responds to errors (Structure), and the screens that show it (Surface). | [8](#8-human-ai-layer) |

### 1.4. Changes since Milestone 1

Another course team evaluated the design in a cross-review. The comments we received on Milestone 1 pointed to the same problems, so both are answered together.

| What was observed | What changed | Where |
| --- | --- | --- |
| Too much text and long screens | Shorter copy, a three-step form and collapsible sections | [Problems 1, 2, 4 and 5](surface/heuristic-evaluation/README.md#problems-and-corrections) |
| No way back, and unclear location | Back button, breadcrumbs and one menu for all views | [Problems 7 and 12](surface/heuristic-evaluation/README.md#problems-and-corrections) |
| A *high confidence* level that contradicted the warnings | The levels were replaced with plain statements of what is not known | [Problem 10](surface/heuristic-evaluation/README.md#problems-and-corrections), [uncertainty rules](human-ai/error-design.md#how-uncertainty-is-shown) |
| Personal data asked for and forbidden at the same time | Names and RUT are covered before the document is read | [Problem 11](surface/heuristic-evaluation/README.md#problems-and-corrections) |
| Colors and labels that could be misread | One color per meaning, always with text, and no labels that look like buttons | [Problems 3, 6, 8 and 9](surface/heuristic-evaluation/README.md#problems-and-corrections) |

We also corrected four points that we found ourselves:

- **Text size and contrast on mobile.** Milestone 1 declared this gap. The *Aa* button now solves it. See the [accessibility evaluation](surface/accessibility/README.md).
- **Days left to claim.** The example showed 44 business days because it did not count Saturdays. The Labor Directorate [counts Monday to Saturday](https://dt.gob.cl/portal/1628/w3-article-60507.html), so the corrected views show 40.
- **One main persona.** The Customer Journey followed William, but the AI feature serves Joseph. The [new map](#42-customer-journey-map) follows Joseph.
- **Team roles and persona sources.** Both were pending in this README and are now stated in sections [2](#2-team--roles) and [3.2](#32-ux-personas).

## 2. Team & Roles

| Name | Course role | Responsibilities |
| --- | --- | --- |
| Jaime Ignacio Diaz | Instructor | Course instructor. |
| Guillermo Salgado | Project Manager (*Jefe de Proyecto*) | Leads the project, coordinates visits, and is responsible for presentations, team cohesion and overall planning. |
| Jose Villablanca | Analyst (*Analista*) | Conceptualizes the users' needs and keeps the notes. The course also assigns interviews to this role; this project has [not run any](#32-ux-personas). |
| Benjamin Fonseca | Designer (*Diseñador*) | Produces the formal deliverable models and consolidates the [AI Usage Log](annex/ai-usage-log.md). |

## 3. Strategy

Deliverables are in [`strategy/`](strategy/).

### 3.1. Value Proposition Canvas

We mapped workers' jobs, pains, and desired gains to the product's proposed features, pain relievers, and benefits. The canvas links needs such as understanding a settlement, handling medical leave, and knowing when to contact the Labor Inspectorate to plain-language guidance, legal citations, honesty about uncertainty, and referral to the competent authority.

The canvas proposed to show a confidence level. After the evaluation, the design replaced it with plain statements of what is not known ([1.4](#14-changes-since-milestone-1)).

![Value Proposition Canvas for verified AI-assisted labor rights guidance](strategy/value-proposition/value-proposition.png)

### 3.2. UX Personas

We created three personas to describe distinct labor rights situations and the information each worker needs. Their goals and frustrations frame the language, trust cues, and referral paths the interface must support.

**Joseph is the main persona.** The [Customer Journey](#42-customer-journey-map), the [AI feature](#81-the-ai-feature) and the demo follow his case. Benjamin and William are secondary: they explain why the assistant also covers medical leave and overtime.

**Data sources.** The personas were created in the second workshop of the course. The activity asked for invented profiles aimed at the focus of the application, so each one represents a labor problem that Justiciano covers: medical leave, overtime and a severance settlement. There were no interviews or surveys. Their needs are design hypotheses.

| Persona | Situation | Main need |
| --- | --- | --- |
| Benjamin | A retail worker navigating his first medical leave | Simple, step-by-step guidance without legal jargon |
| William | A cargo transport driver checking unpaid overtime | Reliable information and a discreet route to a complaint |
| Joseph | A warehouse worker reviewing a severance settlement after dismissal | Understand the calculation before deciding whether to sign |

#### Benjamin

![Benjamin UX persona: a retail worker navigating his first medical leave](strategy/ux-personas/1.png)

#### William

![William UX persona: a cargo transport driver checking unpaid overtime](strategy/ux-personas/2.png)

#### Joseph

![Joseph UX persona: a warehouse worker reviewing a severance settlement](strategy/ux-personas/3.png)

### 3.3. Benchmarking

We compared Dirección del Trabajo (DT), SUSESO, and ChileAtiende to identify useful patterns for understandable, verifiable labor rights guidance. The study covers fourteen dimensions and nine annotated public screenshots observed on October 5, 2026. It distinguishes observed features, documented capabilities, and design hypotheses for the proposed product.

The [full benchmarking report](strategy/benchmark/benchmark.pdf) follows APA 7 for the body, citations, and references, with an adapted UFRO institutional cover. Read the [analysis](strategy/benchmark/README.md), [comparison matrix](strategy/benchmark/comparison-matrix.md), or [editable LaTeX sources](strategy/benchmark/latex/README.md).

[![Cover of the English benchmarking report](strategy/benchmark/report-cover.png)](strategy/benchmark/benchmark.pdf)

![Feature comparison map for the three reference services and the proposed product](strategy/benchmark/feature-map.png)

## 4. Scope

Deliverables are in [`scope/`](scope/).

### 4.1. Scope Delimitation

Justiciano is limited to **one main flow and two secondary flows**. The main flow carries the brief's core challenge: a cited answer that states its limits, and a referral to the competent authority as part of the journey, not as an exit. The secondary flows are the two tasks that the personas and the Customer Journey show cannot be solved by a conversation alone.

| Flow | Path | HD views | Who it serves | Why it is in scope |
| --- | --- | --- | --- | --- |
| **Main:** consultation to cited answer to referral | My assistant → Conversation → Referral to the Labor Directorate. In the settlement example, the conversation offers the analysis first, and the referral comes after the result | [My assistant](surface/corrected-views/README.md#my-assistant), [Conversation](surface/corrected-views/README.md#conversation), [Referral](surface/corrected-views/README.md#referral-to-the-labor-directorate) | Joseph, and also William (overtime) and Benjamin (medical leave) | The brief asks to show the legal basis, state the limits, separate guidance from legal advice and make referral part of the main journey. Joseph's Customer Journey starts here, in Search, and returns to it in Guidance. |
| **Secondary 1:** settlement analysis | Document → Your data → Result, then Referral | [Document](surface/corrected-views/README.md#settlement-analysis-document), [Your data](surface/corrected-views/README.md#settlement-analysis-your-data), [Result](surface/corrected-views/README.md#settlement-analysis-result) | Joseph | The [representative user story](docs/project-brief.md#representative-user-story) is a worker who does not understand a settlement and must decide whether to sign. Comparing amounts item by item needs a structured flow, not a chat answer. |
| **Secondary 2:** case tracking | Referral or settlement result → My case | [My case](surface/corrected-views/README.md#my-case) | Joseph, William | The Follow-up stage of the Customer Journey asks for continuity, and the 60 business day deadline to claim after a dismissal (Labor Code, Art. 168) is easy to miss. |

Three screens support these flows without being flows of their own. **Onboarding** is the entry point and states the limits before the first question. **My work profile** is optional context for the main flow. **Privacy and data** answers the brief's privacy needs and William's need for discretion. Medical leave and overtime are topics of the main flow, not separate flows: they open a consultation with a cited answer.

**Out of scope, and why:**

| Excluded | Reason |
| --- | --- |
| Accounts, sign-in and RUT | Anonymous use lowers the barrier to ask and protects workers who fear retaliation, such as William. The case is kept only on the device. |
| Filing a complaint or claim inside the app | Only the Labor Directorate and the courts can receive them. Justiciano prepares the referral and links to the official channels. |
| Legal representation, lawyers or live human chat | The brief asks to separate general guidance from legal advice. The referral points to the Labor Directorate and the Legal Aid Corporation (CAJ) instead. |
| Dedicated flows for medical leave appeals, overtime calculation or other topics | Each would add a flow beyond the course limit of two secondary flows. They are covered as consultations in the main flow, and the settlement analysis was chosen because it is the representative user story. |
| Referral to authorities other than the Labor Directorate, such as SUSESO or COMPIN for medical leave | The Labor Directorate is the authority in Joseph's journey and the brief. Other authorities would need their own channels and requirements. |
| Real document reading, calendar reminders and notifications | They depend on implementation and integrations, which this design project does not cover. The prototype shows them with sample content, and the [Human-AI layer](human-ai/README.md) defines how they should behave. |
| Employer or HR features | The product is designed for workers; employers have different needs and incentives. |

The [navigation flow](structure/README.md) draws every screen in scope, labeled by flow.

### 4.2. Customer Journey Map

We mapped Joseph's journey from the day he receives his settlement to the day he decides what to do with it. The map has twelve actions across Search, Verification, Guidance and Follow-up, with an emotional curve, value, barriers and opportunities. The journey is a proposal and its emotions are hypotheses to validate.

The **key moment** is in Verification: he is asked to sign and cannot check the amounts. This is where the [AI feature](#81-the-ai-feature) helps.

Each stage is supported by final screens: **Search** by Home, My assistant and the Conversation, **Verification** by the settlement analysis, **Guidance** by its three options and the Referral, and **Follow-up** by My case. Read the [stage-by-stage mapping](scope/customer-journey/README.md#journey-stages-and-final-screens).

[![Joseph's Customer Journey](scope/customer-journey/customer-journey-joseph.png)](scope/customer-journey/customer-journey-joseph.pdf)

In Milestone 1 the map followed William and his unpaid overtime. We changed it so that the persona, the journey and the AI feature tell the same case. The [previous map](scope/customer-journey/README.md#previous-map) is kept for reference.

## 5. Structure

Deliverables are in [`structure/`](structure/).

### 5.1. Navigation Flow

The onboarding page leads to four sections: My assistant, My case, My work profile, and Privacy and data. The tab bar on mobile and the sidebar on desktop link them on every app screen. The diagram covers every screen in scope and labels each column with its flow: the main flow from a consultation to a cited answer and the referral, the settlement analysis and case tracking as secondary flows, and the two supporting views. Blue pills mark the Customer Journey stage that each screen serves. Read the [diagram explanation](structure/README.md) or the [SVG version](structure/navigation-flow.svg).

![Navigation flow of Justiciano](structure/navigation-flow.png)

## 6. Skeleton

Deliverables are in [`skeleton/`](skeleton/).

### 6.1. Paper Sketches

Our first low-fidelity proposal was drawn by hand on paper as phone screens: a guided consultation, a three-step settlement analysis, an analysis result, a referral to the competent authority, a case tracker and an intake form. Read the [description of each sketch and how it evolved to HD](skeleton/paper-sketches/README.md).

![Paper sketch of the guided consultation start screen](skeleton/paper-sketches/01-guided-consultation-start.jpg)

### 6.2. Low-Fi Wireframes

The main view is **My assistant**, where a worker starts a consultation from one of four topics or from a free-text question. The permanent notice under the input states that Justiciano can make mistakes and does not replace professional advice.

![My assistant low-fidelity wireframe](skeleton/wireframes/assistant.png)

The remaining views are available in the [wireframes directory](skeleton/wireframes/README.md):

- [Conversation](skeleton/wireframes/README.md#conversation): a consultation with a cited answer.
- [Onboarding](skeleton/wireframes/README.md#onboarding): the public page that introduces the service.
- [My work profile](skeleton/wireframes/README.md#my-work-profile): optional context about the worker's job.
- [Privacy and data](skeleton/wireframes/README.md#privacy-and-data): what is shared and how to control it.

## 7. Surface

Deliverables are in [`surface/`](surface/).

### 7.1. Style Guide

To make Justiciano feel familiar to Chilean workers, the high-fidelity style follows the Chilean government's digital design kit, the open framework behind gob.cl sites: primary blue, Roboto body text, Roboto Slab titles, square corners and an accessibility toolbar. Justiciano is not a government service, so it does not use the government logo, brand typeface or header band. Every color and type value cites its source, and our deviations are listed. See the [full guide as an image](surface/style-guide/style-guide.png) or read its [explanation](surface/style-guide/README.md).

![My assistant in high fidelity, styled with the guide](surface/views/desktop/assistant.png)

### 7.2. High-Fi Views

> **First version.** These are the views of Milestone 1, kept to compare before and after. The final design is in [7.4](#74-corrected-views).

Justiciano is a mobile app with a desktop version, so the high-fidelity set has ten views, each designed for mobile (390 px) and desktop (1440 px). They cover the wireframes and every paper sketch, including the new settlement analysis, referral to the Labor Directorate and case tracking. The views are linked HTML pages. GitHub shows their code, so to use them download the repository and open `surface/views/mobile.html` or `surface/views/onboarding.html` in a browser. The interface copy is in Spanish for Chilean workers; the documentation stays in English. The redesign also resolves the four [open points](structure/README.md#open-points) of the navigation flow, and every deliberate change from Lo-Fi is listed with its reason in the [views explanation](surface/views/README.md#changes-from-lo-fi).

![Mobile HD views in iPhone-style frames](surface/views/mobile-gallery-iphone.png)

The **Settlement analysis result** compares the amounts item by item and shows the legal bases, the limits of the analysis and a route to the Labor Directorate. This version also showed a confidence level, which the evaluation found contradictory and the final design removed.

![Settlement analysis result on desktop](surface/views/desktop/settlement-result.png)

Every view, with its mobile and desktop images, is described in the [views directory](surface/views/README.md).

### 7.3. Heuristic Evaluation

Another course team inspected the design with Nielsen's heuristics and found twelve problems. Each one has a correction in the [corrected views](#74-corrected-views); the HTML prototype still shows the previous design. Read the [list of problems and corrections](surface/heuristic-evaluation/README.md).

### 7.4. Corrected Views

This is the **final design**. After the evaluation it is simpler: less text on each screen, shorter steps and one clear next action. It covers mobile and desktop.

![Corrected mobile views in iPhone-style frames](surface/corrected-views/corrected-mobile-gallery.png)

![My assistant after the corrections, on desktop](surface/corrected-views/desktop/assistant.png)

See every corrected screen in the [corrected views directory](surface/corrected-views/README.md), or try the navigable demo in Figma: [mobile, on a phone](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=responsive&scaling=min-zoom&hide-ui=1), [mobile, on a computer](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=fixed&scaling=scale-down&hide-ui=1) or [desktop](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=198%3A361&node-id=198-362&starting-point-node-id=198%3A362&content-scaling=responsive&scaling=min-zoom&hide-ui=1).

### 7.5. Accessibility

We measured contrast, text size and touch targets in the 34 corrected screens. All text passes the AA contrast level. The review also found a weak border in the mobile form fields, now fixed, and three open points. Tests with a keyboard and a screen reader need a coded version. Read the [accessibility evaluation](surface/accessibility/README.md).

## 8. Human-AI Layer

Deliverables are in [`human-ai/`](human-ai/).

### 8.1. The AI Feature

Justiciano has one AI feature: **settlement review**. It reads the settlement, asks the worker to confirm the data, and shows what could be missing. AI reads and explains. Fixed rules calculate the amounts, so the AI never produces a figure.

The *Conversation* view leads to this feature and follows the same rule for its sources: it cites only reviewed articles, and says so when it finds none. The behavior, the autonomy contract and the evaluation plan focus on the settlement review; the audit also covers the views it affects.

It serves [Joseph](#joseph), who does not know whether his settlement is fair, at the **Verification** stage of the journey, where a plausible but wrong answer does the most harm. Read the [behavior step by step and its justification](human-ai/README.md).

**See it working in the demo:** [mobile, on a phone](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=responsive&scaling=min-zoom&hide-ui=1) | [mobile, on a computer](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=fixed&scaling=scale-down&hide-ui=1) | [desktop](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=198%3A361&node-id=198-362&starting-point-node-id=198%3A362&content-scaling=responsive&scaling=min-zoom&hide-ui=1)

### 8.2. Errors and Uncertainty

We designed the response to five errors. The most serious ones are those the worker cannot notice, such as a review that finds nothing wrong when something is.

| The document cannot be read | A value needs confirmation | No differences found | No legal source found |
| --- | --- | --- | --- |
| <img src="human-ai/error-screens/unreadable-document.png" alt="Unreadable document" width="200"> | <img src="human-ai/error-screens/uncertain-value.png" alt="Value to confirm" width="200"> | <img src="human-ai/error-screens/no-differences.png" alt="No differences found" width="200"> | <img src="human-ai/error-screens/no-legal-source.png" alt="No legal source found" width="200"> |

Read the [error matrix](human-ai/error-design.md) with the cost of each error and the reason for each response.

### 8.3. Autonomy Contract

The closer an action is to a signature, the less the AI does by itself.

| Does alone | Does and notifies | Asks permission | Never does |
| --- | --- | --- | --- |
| Reads the document, and calculates once the data is confirmed | Covers personal data, deletes the document, estimates the days left | Uses a doubtful value, saves the case, adds a reminder, deletes data | Signs, contacts anyone, recommends an option, says a settlement is correct |

Each action is justified by the cost of a mistake and whether it can be undone in the [full contract](human-ai/README.md#autonomy-contract).

### 8.4. HAI Self-Audit

Against the 18 guidelines of Amershi et al., the design complies with 10, partially with 5, and does not comply with 1. Two do not apply. The main gaps are explaining what is lost by signing without a reservation, and warning when the law changes. Read the [audit with its evidence](human-ai/hai-audit.md).

### 8.5. Evaluation Plan

A Wizard of Oz simulation would test whether people trust the AI the right amount, including a wrong value placed on purpose. It is planned and has not been run. Read the [plan and its script](human-ai/evaluation-plan.md).

## 9. Annex

| Annex in PDF | Source |
| --- | --- |
| [AI Usage Log](annex/pdf/ai-usage-log.pdf) | [Markdown](annex/ai-usage-log.md) |
| [HAI self-audit](annex/pdf/hai-audit.pdf) | [Markdown](human-ai/hai-audit.md) |
| [Evaluation plan](annex/pdf/evaluation-plan.pdf) | [Markdown](human-ai/evaluation-plan.md) |
| [Heuristic evaluation report](surface/heuristic-evaluation/heuristic-evaluation-report.pdf), in Spanish | Written by the reviewing team |
| [Customer Journey](scope/customer-journey/customer-journey-joseph.pdf) | [Explanation](scope/customer-journey/README.md) |
| [Benchmarking report](strategy/benchmark/benchmark.pdf) | [LaTeX](strategy/benchmark/latex/README.md) |

Supporting material is in [`annex/`](annex/): the [research notes](annex/research-notes/), the [benchmarking report in Markdown](annex/reports/), and the [Milestone 1 activity verification](annex/activity-verification.md). The [project brief](docs/project-brief.md) and the [scripts that reproduce the generated artifacts](scripts/README.md) are available in `docs/` and `scripts/`.

### 9.1. AI Usage Log

The [AI Usage Log](annex/ai-usage-log.md) declares which artifacts had generative AI assistance, with the tool and the prompt summary, and records the justified decisions for each assisted artifact: what the team accepted, corrected or rejected, and why. The candidate decisions were first discussed in the [AI Decision Worksheet](annex/ai-decision-worksheet.md). The Designer keeps the log up to date.

## Repository contents

```text
.
├── README.md
├── docs/            # Project brief
├── strategy/        # Value proposition, UX personas, benchmarking
├── scope/           # Customer journey
├── structure/       # Navigation flow
├── skeleton/        # Paper sketches and low-fidelity wireframes
├── surface/         # Style guide, views, heuristic evaluation, corrected views and accessibility
├── human-ai/        # AI feature, autonomy contract, error design, HAI audit and evaluation plan
├── annex/           # AI Usage Log, decision worksheet, annexes in PDF, research notes and reports
└── scripts/         # Reproducible artifact generators
```

The course handouts are kept locally and are not versioned.
