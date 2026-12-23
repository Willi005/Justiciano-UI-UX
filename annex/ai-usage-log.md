# AI Usage Log

Declaration of the generative AI assistance used in the project, as the course AI policy requires. The **Designer** consolidates and keeps this log up to date, and each team member declares the assistance used in the artifacts they produced.

This log has two parts: [Milestone 1](#summary) and [Milestone 2](#milestone-2).

> **Milestone 1: reviewed by the team.** The decisions of artifacts 1 to 10 were discussed from the candidates in the [AI Decision Worksheet](ai-decision-worksheet.md). The wording of the rows was drafted with Claude from that discussion, which this log declares as one more use of AI. Each team member reviewed the rows of the artifacts they declare. The corrections applied to the HTML views are listed in [Follow-up of the corrections](#follow-up-of-the-corrections).

## Policy

The course rules are:

1. **Mandatory declaration.** Every artifact with AI assistance is listed with its tool and its prompt or general instruction.
2. **Decision trace.** For each assisted artifact, the team documents what it accepted, what it corrected and why, with **at least three justified decisions per artifact**. An artifact generated and accepted without documented judgment is evaluated as not done by the team.
3. **Milestone restriction.** In Milestone 1, AI may only assist the iteration of the **HD interfaces**. Research, personas, canvas, flows and low-fi are the team's own production. In Milestone 2, AI is also the object of the design.

## Summary

Artifacts of Milestone 1. The ones of Milestone 2 have [their own summary](#milestone-2).

| # | Artifact | Files | Tool | Declared by | Decisions |
| --- | --- | --- | --- | --- | --- |
| 1 | [Style guide](#1-style-guide) | `surface/style-guide/` | Claude (Claude Code) | Guillermo Salgado | 3 of 3 |
| 2 | [Onboarding](#2-onboarding) | `surface/views/onboarding.html` | Claude (Claude Code) | Guillermo Salgado | 3 of 3 |
| 3 | [My assistant](#3-my-assistant) | `surface/views/assistant.html` | Claude (Claude Code) | Benjamin Fonseca | 3 of 3 |
| 4 | [Conversation](#4-conversation) | `surface/views/conversation.html` | Claude (Claude Code) | Benjamin Fonseca | 3 of 3 |
| 5 | [Settlement analysis](#5-settlement-analysis) | `surface/views/settlement-*.html` | Claude (Claude Code) | Jose Villablanca | 3 of 3 |
| 6 | [Referral to the Labor Directorate](#6-referral-to-the-labor-directorate) | `surface/views/referral.html` | Claude (Claude Code) | Jose Villablanca | 3 of 3 |
| 7 | [Case tracking](#7-case-tracking) | `surface/views/case.html` | Claude (Claude Code) | Jose Villablanca | 3 of 3 |
| 8 | [My work profile](#8-my-work-profile) | `surface/views/profile.html` | Claude (Claude Code) | Benjamin Fonseca | 3 of 3 |
| 9 | [Privacy and data](#9-privacy-and-data) | `surface/views/privacy.html` | Claude (Claude Code) | Benjamin Fonseca | 3 of 3 |
| 10 | [Figma prototype](#10-figma-prototype) | [Figma file](https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/Justiciano-%C2%B7-Prototipo-HD?node-id=0-1) | Claude (Claude Code) with the Figma connector | Guillermo Salgado | 3 of 3 |

## How to fill in a decision

Write one row per decision. Use **Accepted** when the team kept a proposal after checking it, **Corrected** when it changed the proposal, and **Rejected** when it discarded it. The reason should point to evidence from the process: a persona, a Customer Journey stage, a paper sketch, the benchmark, a heuristic, the style guide or a source.

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| Example | Corrected | A citation chip that read *Labor Directorate · Art. 177*. | Changed it to *Código del Trabajo · Art. 177*. | Article 177 belongs to the Labor Code, so the chip must name the right source to keep the answer verifiable. |

The example shows the format only. It is not counted as a decision.

## 1. Style guide

| Field | Value |
| --- | --- |
| Files | `surface/style-guide/style-guide.html`, `surface/style-guide/README.md` |
| Tool | Claude (Claude Code), with web browsing to read the government design kit |
| Prompt summary | Restyle the HD interface so it feels familiar to Chilean users, following the design guide of Mineduc or the Chilean government. |
| Team member | Guillermo Salgado |
| Date | December 5, 2026 |

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | The government *Framework kit Gobierno* as the visual base, because no Mineduc web guide was found. | Kept the kit as the base. | The benchmark showed that workers already use ChileAtiende and the Labor Directorate site, so a familiar look lowers the effort of a first visit. The risk of looking official is handled by decision 2. |
| 2 | Accepted | "Familiar, not official": the kit's palette and shapes, without the Gobierno de Chile logo, the gobCL typeface or the official header band, plus a footer line that says Justiciano is not a government service. | Kept the line between familiar and official as proposed. | The brief asks to separate guidance from authority. William fears retaliation and needs to know who he is talking to, so the product must not pass for a state service (Nielsen: match with the real world without misleading). |
| 3 | Corrected | An accessibility toolbar (text size and contrast) in every desktop header, but none on mobile. | Kept the toolbar on desktop for this milestone and recorded the missing mobile controls as an open gap in the style guide's *Deviations* section, to be added to the mobile menu in the next milestone. | The views are mobile-first and the personas mainly use a phone, so leaving the gap undocumented would contradict the guide's accessibility claim (Decree No. 1 of 2015, WCAG 1.4.4). Building the mobile controls now was out of the milestone's time. |

## 2. Onboarding

| Field | Value |
| --- | --- |
| Files | `surface/views/onboarding.html`, `surface/views/mobile/onboarding.png`, `surface/views/desktop/onboarding.png` |
| Tool | Claude (Claude Code) |
| Prompt summary | Turn the Lo-Fi wireframes into HD views and apply any layout, organization and UX good-practice improvements; then translate the interface into Spanish and design it mobile-first from the paper sketches. |
| Team member | Guillermo Salgado |
| Date | December 5–6, 2026 |

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Replace the wireframe's wordmark and image placeholders with a product preview: a sample cited answer with a citation chip and a check badge. | Kept the preview. | In the Search stage William meets conflicting sources online. Seeing a cited answer before the first question shows what makes Justiciano different. The sample is the same demo content as the conversation, so it does not promise more than the app shows. |
| 2 | Corrected | A new section, **Lo que Justiciano hace, y lo que no**, including the item *No guarda tus datos cuando termina la sesión*. | Kept the section and rewrote the item as *No guarda tus consultas al terminar la sesión. Tu caso queda solo en tu dispositivo, si tú lo activas.* | The brief asks to state the product's limits, so the section stays. The original item was false: case tracking keeps the case on the device (see [Case tracking](#7-case-tracking), decision 3). |
| 3 | Accepted | A footer with **Ayuda oficial**, the Labor Directorate link and phone line, and *No es un servicio de gobierno*. | Kept the footer. | The channels were checked on dt.gob.cl on December 5, 2026. A worker who does not want to use an AI tool still finds official help from the first page, which supports the brief's goal of referring to the competent authority. |

## 3. My assistant

| Field | Value |
| --- | --- |
| Files | `surface/views/assistant.html`, `surface/views/mobile/assistant.png`, `surface/views/mobile/menu.png`, `surface/views/desktop/assistant.png` |
| Tool | Claude (Claude Code) |
| Prompt summary | Same instructions as [Onboarding](#2-onboarding). |
| Team member | Benjamin Fonseca |
| Date | December 5–6, 2026 |

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Six topics: the paper sketch's four (*Finiquito*, *Horas extra*, *Despido*, *Licencia médica*) plus **Mi contrato** and **Otro tema**. | Kept six topics. | The wireframe had no entry point for medical leave, which left Benjamin out (open point of the navigation flow). *Otro tema* keeps the list from forcing a choice. Six short cards still fit in about one phone screen, so Hick's law is not a real cost here. |
| 2 | Accepted | **Hablar con la Dirección del Trabajo** instead of the sketch's *Hablar con la inspección del trabajo*, opening the referral screen directly. | Kept the new name and the direct link. | The Inspección is the local office of the Labor Directorate (dt.gob.cl), and the referral screen lists all its channels, including the local office. The button serves a worker who already knows they want official help, without making them write a question first. |
| 3 | Accepted | Keep the sketch's microphone in the composer next to **Adjuntar documento** and send, although dictation is not built in the prototype. | Kept the microphone as a design intention, declared as not functional. | Benjamin and other workers may find typing a long situation hard. The paper sketch already had dictation, so it is the team's idea, not the AI's. The views README now states that it is not functional, so reviewers do not expect it to work. |

## 4. Conversation

| Field | Value |
| --- | --- |
| Files | `surface/views/conversation.html`, `surface/views/mobile/conversation.png`, `surface/views/desktop/conversation.png` |
| Tool | Claude (Claude Code) |
| Prompt summary | Same instructions as [Onboarding](#2-onboarding). |
| Team member | Benjamin Fonseca |
| Date | December 5–6, 2026 |

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | A severance question, *¿Qué debe incluir mi finiquito?*, as the main example instead of the sketch's medical leave question. | Kept the severance example. | The settlement question leads to the settlement analysis and the referral, which are the main flow of the scope delimitation. A rejected medical leave goes to SUSESO or COMPIN, outside the scope, so the sketch's example would end in a referral the app cannot make. William's overtime case is still an open point for a second example. |
| 2 | Accepted | Two Labor Code chips, **Art. 177** and **Art. 163**, and no Labor Directorate ruling (*Dictamen*), which the sketch had. | Kept the two articles after checking them, and did not add a ruling. | Art. 177 sets the formalities of the settlement and Art. 163 the severance pay for years of service, so both fit the question. The team could not verify a specific ruling for this answer, and a citation the worker cannot check would break the promise of verifiable answers. |
| 3 | Accepted | A checklist of the amounts to verify inside the answer, with a **Respuesta citada** badge, instead of the sketch's plain paragraph that opened with *Es simple:*. | Kept the checklist. | Benjamin needs jargon-free, step-by-step guidance, and in the Verification stage the worker compares each item with the paper in hand. A list can be checked line by line; a paragraph cannot. |

## 5. Settlement analysis

| Field | Value |
| --- | --- |
| Files | `surface/views/settlement-intake.html`, `surface/views/settlement-data.html`, `surface/views/settlement-result.html` and their mobile and desktop PNGs |
| Tool | Claude (Claude Code) |
| Prompt summary | Design the screens of the paper sketches that the HD set did not have yet, mobile-first, with a desktop version: the settlement analysis in three steps from sketches 03, 04, 05 and 06. |
| Team member | Jose Villablanca |
| Date | December 6, 2026 |

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Corrected | Merge sketch 05's intake into step 1 of the settlement stepper, keeping its case types, including *Licencia médica rechazada*. | Kept the merge and removed *Licencia médica rechazada* from the case types. | One flow is simpler for Joseph (Nielsen: visibility of system status). A rejected medical leave is decided by SUSESO or COMPIN, which the scope delimitation leaves out, and the settlement calculation does not apply to it. |
| 2 | Accepted | *Fecha de ingreso* (start date) instead of the sketch's *Fecha de entrega*, plus a question on whether the 30-day notice was given. | Kept both fields. | The team checked the sketch: *Fecha de entrega* meant the date the settlement was handed over, which the calculation does not use. The years of service need the start date (Art. 163), and the notice decides whether the substitute pay applies (Art. 161 and 162). |
| 3 | Rejected | Radio cards for the three options with a **Recomendado** pill on *Consultar antes de firmar*, preselected, under the title *¿Qué te recomendamos?* | Removed the pill and the preselection, and renamed the section **¿Qué puedes hacer?** | A recommended option reads as legal advice, which the brief says the product must not give. The worker chooses (Nielsen: user control and freedom), and the confidence level and the difference callout already give the reasons to consult before signing. |

## 6. Referral to the Labor Directorate

| Field | Value |
| --- | --- |
| Files | `surface/views/referral.html`, `surface/views/mobile/referral.png`, `surface/views/desktop/referral.png` |
| Tool | Claude (Claude Code), with web browsing to check the Labor Directorate channels |
| Prompt summary | Same instructions as [Onboarding](#2-onboarding); then align the view with paper sketch 07. |
| Team member | Jose Villablanca |
| Date | December 5–6, 2026 |

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | A summary for the authority without the worker's name, adding the topic, the question, what was learned and what is still unclear. | Kept the summary without the name. | William fears retaliation and the privacy policy asks not to share names or RUT. The worker identifies themselves directly to the Labor Directorate when they file through Mi DT, by phone or in person, so the app does not need to hold that data. |
| 2 | Accepted | Three channels checked on dt.gob.cl (Mi DT, the 600 450 4000 line, the local office) and a note on free representation by the Legal Aid Corporation (CAJ), instead of the sketch's three actions. | Kept the channels and the CAJ note. | The sketch's *Defensoría laboral* maps to the CAJ's labor defense offices, and its *reclamo digital* is Mi DT, so the meaning is the same with names the worker can find. The channels were checked on December 5, 2026. |
| 3 | Corrected | A **Recomendado** badge and a highlighted border on Mi DT. | Removed the badge and the highlight. Mi DT stays first in the list, but the three channels look equal. | William's step 8 is to choose a discreet channel, and for him that is the online one, but other workers prefer the phone or going in person. Marking one channel as recommended would decide for them. |

## 7. Case tracking

| Field | Value |
| --- | --- |
| Files | `surface/views/case.html`, `surface/views/mobile/case.png`, `surface/views/desktop/case.png` |
| Tool | Claude (Claude Code) |
| Prompt summary | Same instructions as [Settlement analysis](#5-settlement-analysis), from paper sketch 08. |
| Team member | Jose Villablanca |
| Date | December 6, 2026 |

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Move the legal deadline above the timeline, against the sketch's order (case, timeline, deadline, checklist). | Kept the deadline first. | Missing the 60 business days of Art. 168 is the main risk after a dismissal. The history matters less than what is still pending (Follow-up stage, step 12). |
| 2 | Corrected | A deadline bar of 16 of 60 days with a note that the count is an estimate, without the sketch's warning for the case of no agreement (*si no hay trato…*). | Added the warning back: *Si no hay acuerdo con tu empleador, este es el plazo para demandar ante el tribunal. Reclamar en la Dirección del Trabajo suspende el plazo.* | The warning was the team's own content in sketch 08 and tells the worker what the deadline is for. Art. 168 says that a claim at the Labor Directorate suspends the deadline, which a worker needs to know before deciding. |
| 3 | Corrected | The note *Tu caso se guarda solo en este dispositivo*, which contradicted Onboarding (*No guarda tus datos cuando termina la sesión*) and Privacy (*no se guardan al recargar la página*). | Took the case note as the true statement and corrected the other two texts: consultations and the profile last the session, and only the case stays on the device if the worker turns it on. | A tracking screen that forgets the case would not support the Follow-up stage. Three different statements about the same data would break the trust the privacy page is meant to build. |

## 8. My work profile

| Field | Value |
| --- | --- |
| Files | `surface/views/profile.html`, `surface/views/mobile/profile.png`, `surface/views/desktop/profile.png` |
| Tool | Claude (Claude Code) |
| Prompt summary | Same instructions as [Onboarding](#2-onboarding). |
| Team member | Benjamin Fonseca |
| Date | December 5–6, 2026 |

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Start date as month and year (*MM/AAAA*) instead of a full date, with help text such as *Un monto aproximado está bien*. | Kept month and year. | Data minimization: the profile only adapts the answers, and month and year are enough for that. The settlement analysis still asks for the full date, because the calculation needs it. |
| 2 | Accepted | A weekly hours placeholder of *42* instead of the wireframe's *40*. | Kept 42. | Law 21,561 sets 42 hours from April 2026 and 40 hours from April 2028, so 42 is the current legal maximum. A placeholder of 40 would suggest a limit that is not yet in force. |
| 3 | Corrected | **Borrar información** as a red link, apart from **Guardar mi perfil**, but without a confirmation. | Added a confirmation dialog, *¿Borrar tu perfil laboral?*, with **Cancelar** and **Borrar perfil**, that says the conversations and the case are kept. | Clearing cannot be undone (Nielsen: error prevention), and the privacy page already asks for confirmation before deleting. The same kind of action should behave the same way in both places (consistency and standards). |

## 9. Privacy and data

| Field | Value |
| --- | --- |
| Files | `surface/views/privacy.html`, `surface/views/mobile/privacy.png`, `surface/views/mobile/privacy-delete.png`, `surface/views/desktop/privacy.png`, `surface/views/desktop/privacy-delete.png` |
| Tool | Claude (Claude Code) |
| Prompt summary | Same instructions as [Onboarding](#2-onboarding). |
| Team member | Benjamin Fonseca |
| Date | December 5–6, 2026 |

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Corrected | A paragraph *Un propósito claro* whose first sentence was still in English. | Translated the sentence: *Tu perfil y tus consultas se usan solo para que las respuestas se ajusten a tu situación.* | The interface is in Spanish for Chilean workers, and the Figma file already had the sentence in Spanish (see [Figma prototype](#10-figma-prototype), decision 3). |
| 2 | Accepted | Three **En resumen** cards: *Sin RUT*, *Solo en tu dispositivo*, *Borra cuando quieras*. | Kept the cards after checking them against what the demo stores. | William needs discretion and reads the page in seconds. The card *Solo en tu dispositivo* already said that consultations last the session and that the case is kept only if the worker asks for it, which is the statement the team chose (see [Case tracking](#7-case-tracking), decision 3). |
| 3 | Accepted | A confirmation dialog for **Borrar mis datos** that lists what will be removed, with **Cancelar** first. | Kept the dialog. | Deleting cannot be undone (Nielsen: error prevention). Listing the conversation, the profile and the case tells the worker exactly what they lose, and putting **Cancelar** first protects against an accidental tap on a phone. |

## 10. Figma prototype

| Field | Value |
| --- | --- |
| Files | [Figma file](https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/Justiciano-%C2%B7-Prototipo-HD?node-id=0-1) with the desktop and mobile pages, the component page and two prototype flows. |
| Tool | Claude (Claude Code) with the Figma connector |
| Prompt summary | Move the HD views into Figma as a navigable prototype for desktop and mobile; then fix the fixed and scrolling layers that the team found while testing it. |
| Team member | Guillermo Salgado |
| Date | December 6, 2026 |

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Turn the repeated sidebar and tab bar into component sets with variants and use instances in each view. | Kept the components and fixed the scroll bug they caused. | Components keep the navigation the same on every screen, and a change is made once. The bug (instances that lost their fixed position) was a setting, fixed in decision 2, not a reason to drop the components. |
| 2 | Corrected | Fixed and scrolling layers set in the layer settings: mobile header, tab bar and bottom actions fixed; content scrolling. | Kept the layer settings and added a check in the prototype player: each team member plays the desktop and the mobile flow before signing this log. | The team found the tab bar stuck mid-screen and the header floating while testing. The AI checked the fix only in the layer settings, so the team must confirm it where users will see it. |
| 3 | Corrected | A Spanish version of the *Un propósito claro* sentence in Figma, while `privacy.html` kept it in English. | Made the repository the source of truth: the HTML now has the Spanish sentence, and Figma is updated from the HTML views. | The PNGs and the README are generated from the HTML, so the HTML must be right first. Two versions of the same text would drift again with every change. |

## Follow-up of the corrections

The worksheet asks that every **Corrected** or **Rejected** decision be applied to the artifacts, so the log matches them.

| Decision | HTML and README | PNG previews | Figma |
| --- | --- | --- | --- |
| Style guide 3: mobile toolbar gap | Added to `surface/style-guide/README.md` | Not affected | Not affected |
| Onboarding 2: storage item | `onboarding.html` | Re-rendered | Updated on the desktop and mobile pages |
| Settlement analysis 1: medical leave option removed | `settlement-intake.html`, views README | Re-rendered | Updated on the desktop and mobile pages |
| Settlement analysis 3: no recommended option | `settlement-result.html`, views README | Re-rendered | Updated on the desktop and mobile pages |
| Referral 3: no recommended channel | `referral.html`, views README | Re-rendered | Updated on the desktop and mobile pages |
| Case tracking 2: no-agreement warning | `case.html`, views README | Re-rendered | Updated on the desktop and mobile pages |
| Case tracking 3: storage statements | `privacy.html` (*Sobre esta versión*), `onboarding.html` | Re-rendered | Updated on the desktop and mobile pages |
| My work profile 3: clear confirmation | `profile.html`, views README | Re-rendered | Updated on the desktop and mobile pages |
| Privacy and data 1 and Figma 3: Spanish sentence | `privacy.html` | Re-rendered | Already in Spanish |
| Figma 2: play both flows | Not affected | Not affected | Done: both flows played in the prototype player |

Regenerate the PNGs with `scripts/render_views.py` (it needs network access for Google Fonts) and copy the same changes into the Figma file.

## Other artifacts

The policy allows AI assistance only on the HD interfaces in Milestone 1. The team declares here whether any other artifact had assistance, so the log is complete and honest.

| Artifact | Layer | AI assistance |
| --- | --- | --- |
| Value Proposition Canvas | Strategy | Yes, limited. The team made the canvas and its diagram. Claude checked the content and adjusted the wording; the team reviewed the changes. |
| UX Personas | Strategy | No. Produced by the team without AI. The personas are fictional profiles the team invented in the class workshop, based on the type of person who could use the app. |
| Benchmarking report, matrix and generation scripts | Strategy | Yes, limited. The team made the report, the matrix and the scripts. Claude only helped with the wording. |
| Scope delimitation | Scope | Yes. Claude drafted the structure of the section and its first text, including the exclusions table; the team completed, reviewed and adjusted the content to its own decisions. |
| Customer Journey Map | Scope | Yes, limited. The team completed the diagram, adjusted it to its case and uploaded it. Claude only added the table that links each journey stage to its HD screen. |
| Navigation flow and its generation script | Structure | Yes, limited. The team designed the flow and the generation script. Claude helped only with the diagram, regenerating it to include the HD views. |
| Paper sketches | Skeleton | No. Drawn by hand by the team. |
| Low-fi wireframes | Skeleton | No. Produced by the team without AI. |
| Repository documentation (README files) | All | Yes. Claude helped create the sections; the team wrote the content of the repository, except the sections Claude drafted for this milestone (roles, techniques-to-Garrett layers and the views README), which the team reviewed. |

## Milestone 2

> **Milestone 2: reviewed by the team.** The three members answered each decision in a form on December 22, 2026. The reasons of artifacts 13 to 17 are their answers, translated from Spanish and linked to their evidence with Claude, except decision 13.1, which was approved during the work. Decision 13.3 and artifact 18 came after the form: the team reviewed the new map and approved it. The text of the artifacts was drafted with Claude.

| # | Artifact | Files | Tool | Declared by | Decisions |
| --- | --- | --- | --- | --- | --- |
| 11 | [Corrected desktop views](#11-corrected-desktop-views) | `surface/corrected-views/desktop/`, Figma page *Escritorio corregido* | Claude (Claude Code) with the Figma connector | Guillermo Salgado | 4 |
| 12 | [Corrected mobile views and demo](#12-corrected-mobile-views-and-demo) | `surface/corrected-views/mobile/`, Figma pages *Móvil corregido*, *Móvil demo corregido* and *Escritorio demo corregido* | Claude (Claude Code) with the Figma connector | Guillermo Salgado | 3 |
| 13 | [AI feature and autonomy contract](#13-ai-feature-and-autonomy-contract) | `human-ai/README.md` | Claude (Claude Code) | Guillermo Salgado | 4 |
| 14 | [Error design and its screens](#14-error-design-and-its-screens) | `human-ai/error-design.md`, `human-ai/error-screens/` | Claude (Claude Code) with the Figma connector | Benjamin Fonseca | 3 |
| 15 | [HAI self-audit](#15-hai-self-audit) | `human-ai/hai-audit.md` | Claude (Claude Code) | Benjamin Fonseca | 3 |
| 16 | [Accessibility evaluation](#16-accessibility-evaluation) | `surface/accessibility/README.md` | Claude (Claude Code) with the Figma connector | Jose Villablanca | 3 |
| 17 | [Evaluation plan](#17-evaluation-plan) | `human-ai/evaluation-plan.md` | Claude (Claude Code) | Guillermo Salgado | 3 |
| 18 | [Joseph's Customer Journey](#18-josephs-customer-journey) | `scope/customer-journey/customer-journey-joseph.pdf` | Claude (Claude Code) | Guillermo Salgado | 3 |

All of them were made on December 22, 2026. The heuristic evaluation report was written by the reviewing team. Claude helped to turn it into the [table of problems and corrections](../surface/heuristic-evaluation/README.md).

### 11. Corrected desktop views

**Prompt summary:** analyze the heuristic evaluation, look for our own mistakes, and correct all the views on a new Figma page.

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Corrected | A first set of desktop views rebuilt from scratch, which lost visual quality. | Work on copies of the original views and keep their composition, colors and components. | The evaluation asked to correct problems, not to change the identity defined in the [style guide](../surface/style-guide/README.md). |
| 2 | Corrected | A *Conversación* view with suggested questions, *¿te sirvió?* buttons and a notice about the RUT. | Removed the three. The RUT is handled in the background, and *¿te sirvió?* stays as an idea for the future, asked only from time to time. | The view was still overloaded, which is problem 5 of the evaluation (criticality 7). The cost is a lost feedback channel, recorded in [G15 of the audit](../human-ai/hai-audit.md#over-time). |
| 3 | Rejected | A *Recomendado* label and a blue background on *Consultar antes de firmar*. | Removed both, so the three options look the same. | It repeated a proposal already rejected in [Milestone 1](#5-settlement-analysis): a recommended option reads as legal advice. |
| 4 | Accepted | Leave out of the repository the screens for dismissal, overtime, medical leave and contract, which the team had asked to explore. | Kept them only in Figma, as exploration. | The course limits the scope to one main flow and two secondary ones ([4.1](../README.md#41-scope-delimitation)). |

### 12. Corrected mobile views and demo

**Prompt summary:** design the mobile app only for the settlement flow, simple and consistent with desktop. Then build a responsive desktop demo and, later, a mobile demo that works on a phone.

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Remove the side menu on mobile, because it repeated the tabs at the bottom. | Kept a single navigation. | The team asked for a mobile app that is simple to use, and repeated options add load (problem 5). |
| 2 | Accepted | The main action fixed at the bottom of each screen, and an *Aa* button for text size and contrast. | Kept both. The team asked to confirm that the *Aa* button was not missing, and it is in the 20 mobile screens. | The main action stays within reach of the thumb, and the button closes the accessibility gap declared in [Milestone 1](#1-style-guide). |
| 3 | Accepted | For the demo, a fixed sidebar, a top bar that stretches and centered content. | Kept it as the navigable version. | The team had seen the previous prototype stick to the left or leave black bands on a monitor. |

### 13. AI feature and autonomy contract

**Prompt summary:** choose one bounded AI feature, justify it from the personas and the journey, and define what it does alone and what it never does.

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Use the settlement review as the only AI feature. | Kept it. | It is the representative user story and the flow with the most complete screens. |
| 2 | Accepted | Leave the amounts to fixed rules and use AI only to read and explain. | Kept it. | The amounts must come from rules we can check, because Joseph cannot tell an invented figure from a correct one. |
| 3 | Corrected | Say openly that the journey is William's and that using it for Joseph is an assumption. | Accepted at first. Then we asked to focus on one persona, and replaced the map with [Joseph's journey](../scope/customer-journey/README.md). | The feature reviews Joseph's settlement, so mixing two personas made the case hard to follow. |
| 4 | Accepted | Never let the app say that a settlement is correct. | Kept it, even if the answer feels less helpful. | The app reviews only a part. Saying that everything is correct could lead someone to sign with an error we did not see. |

### 14. Error design and its screens

**Prompt summary:** design the errors the AI can make, their cost and their screens, starting from the corrected mobile views.

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Block the review until the doubtful value is chosen, with no option preselected. | Kept the block, although it adds a step. | One more step costs little compared with calculating everything on a salary that was read wrong. |
| 2 | Corrected | Show *No encontramos diferencias* in gray and not in green. | Kept the gray, and added what was reviewed and what was not next to each other. | Color alone does not explain the limit. |
| 3 | Corrected | Answer *Prefiero no adivinar* when there is no legal source. | Kept the answer and the referral. The question is saved only on the device, and only if the person asks for it. | It follows the rule of [case tracking](#7-case-tracking) (decision 3): something is kept only if the worker asks for it. |

### 15. HAI self-audit

**Prompt summary:** evaluate our own design with the 18 guidelines, with visible evidence for each judgement.

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Mark G18 as *does not comply*, and five guidelines as partial. | Kept the judgements without softening them. | The results show what is missing and give us a concrete list of improvements. |
| 2 | Accepted | Mark G13 as *not applicable* because we chose not to learn from users. | Kept it. | Not learning from the user is a privacy decision, because William fears retaliation. |
| 3 | Accepted | Put the warning about signing without a reservation first in the list of fixes. | Kept that order. | It goes first because signing without a reservation can cost money that is very hard to recover later. |

### 16. Accessibility evaluation

**Prompt summary:** measure contrast, text size and touch targets in all the corrected views, and fix what can be fixed.

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Darken the borders of the mobile form fields. | Kept the change. | The border did not reach the minimum contrast (2.05:1 against 3:1), and it was hard to see where to write. |
| 2 | Accepted | Count Saturdays in the days left to claim: 40 instead of 44. | Kept the correction. | Saturday counts as a business day ([Labor Directorate](https://dt.gob.cl/portal/1628/w3-article-60507.html)), and showing extra days could make someone miss the deadline. |
| 3 | Accepted | Declare the keyboard and screen reader criteria as pending. | Kept them pending. | We cannot mark as passed tests that we have not done. |

### 17. Evaluation plan

**Prompt summary:** plan how to test the AI behavior with users through a Wizard of Oz simulation.

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Accepted | Hide a wrong value on purpose, and explain it at the end. | Kept it. | The error shows whether the person checks. We explain it at the end so that nobody leaves with false information. |
| 2 | Accepted | Reuse completion, efficiency and SEQ from the reviewers' report. | Kept them, and added error detection and false reassurance. | The three measure the use, and the two new ones let us evaluate the trust in the AI. |
| 3 | Accepted | Publish the plan without results. | Kept it as a plan until sessions are run. | We publish only the plan because there are no sessions or results yet. |

### 18. Joseph's Customer Journey

**Prompt summary:** focus the project on one persona, and make the journey match the case of the AI feature.

| # | Type | What the AI proposed | What the team decided | Why (evidence) |
| --- | --- | --- | --- | --- |
| 1 | Corrected | Keep William's map and declare its use for Joseph as an assumption (decision 13.3). | Asked for a single persona, Joseph, in the journey, the repository and the presentation. | Two personas in one case were confusing, and the feature reviews Joseph's settlement. |
| 2 | Accepted | Draw the new map with the format and the four stages of [William's map](../scope/customer-journey/README.md#previous-map). | Kept it. | The journey of the previous map can still be recognized, now with Joseph's case. |
| 3 | Accepted | Place the key moment when he is asked to sign, and end with Joseph deciding, without saying if he signs. | Reviewed both points and kept the map as it was. | It follows the [autonomy contract](../human-ai/README.md#autonomy-contract): the app never recommends signing or not signing. |
