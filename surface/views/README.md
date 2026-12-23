# High-fidelity views: Justiciano

> **First version.** These are the views of Milestone 1. The final design is in the [corrected views](../corrected-views/README.md).

High-fidelity (HD) views of **Justiciano**, built from the [paper sketches](../../skeleton/paper-sketches/README.md) and the [low-fidelity wireframes](../../skeleton/wireframes/README.md) with the [surface style guide](../style-guide/README.md). Justiciano is a mobile app with a desktop version, so every view has two designs: **mobile** at 390 px and **desktop** at 1440 px. The views are linked HTML pages, so together they form a navigable prototype. GitHub shows the code of an HTML file, not the page. To use one, download the repository and open the file in a browser. Start with [`mobile.html`](mobile.html) for the mobile set inside iPhone-style frames, or with [`onboarding.html`](onboarding.html) on desktop. The interface copy is in Spanish for Chilean workers, while this documentation stays in English; each interface label below is quoted in Spanish with its English meaning. Responses, amounts, saved states and contact channels are sample content, and nothing is sent anywhere. It is a proposal for the team to validate.

![Mobile HD views in iPhone-style frames](mobile-gallery-iphone.png)

| # | View | Page | Mobile | Desktop | Purpose |
| --- | --- | --- | --- | --- | --- |
| 1 | [Onboarding](#onboarding) | [`onboarding.html`](onboarding.html) | [PNG](mobile/onboarding.png) | [PNG](desktop/onboarding.png) | Public landing page that explains the service, its limits and how to start. |
| 2 | [My assistant](#my-assistant) | [`assistant.html`](assistant.html) | [PNG](mobile/assistant.png) | [PNG](desktop/assistant.png) | Start a consultation from a topic or a free-text question. |
| 3 | [Conversation](#conversation) | [`conversation.html`](conversation.html) | [PNG](mobile/conversation.png) | [PNG](desktop/conversation.png) | A cited answer with its confidence, limits and next steps. |
| 4 | [Settlement analysis: document](#settlement-analysis) | [`settlement-intake.html`](settlement-intake.html) | [PNG](mobile/settlement-intake.png) | [PNG](desktop/settlement-intake.png) | **New.** Choose the case, attach the document and describe the situation. |
| 5 | [Settlement analysis: your data](#settlement-analysis) | [`settlement-data.html`](settlement-data.html) | [PNG](mobile/settlement-data.png) | [PNG](desktop/settlement-data.png) | **New.** Review the data read from the settlement. |
| 6 | [Settlement analysis: result](#settlement-analysis) | [`settlement-result.html`](settlement-result.html) | [PNG](mobile/settlement-result.png) | [PNG](desktop/settlement-result.png) | **New.** Offered versus possible amounts, the worker's options and the legal bases. |
| 7 | [Referral to the Labor Directorate](#referral-to-the-labor-directorate) | [`referral.html`](referral.html) | [PNG](mobile/referral.png) | [PNG](desktop/referral.png) | **New.** A summary, a document checklist and contact channels. |
| 8 | [Case tracking](#case-tracking) | [`case.html`](case.html) | [PNG](mobile/case.png) | [PNG](desktop/case.png) | **New.** Legal deadline, timeline and a checklist for the appointment. |
| 9 | [My work profile](#my-work-profile) | [`profile.html`](profile.html) | [PNG](mobile/profile.png) | [PNG](desktop/profile.png) | Optional work context to make guidance more relevant. |
| 10 | [Privacy and data](#privacy-and-data) | [`privacy.html`](privacy.html) | [PNG](mobile/privacy.png) | [PNG](desktop/privacy.png) | What is shared, why, and how to control or delete it. |

Three extra states are rendered: the delete confirmation dialog of Privacy and data ([mobile](mobile/privacy-delete.png), [desktop](desktop/privacy-delete.png)), the clear confirmation dialog of My work profile ([mobile](mobile/profile-clear.png), [desktop](desktop/profile-clear.png)) and the open menu on mobile ([PNG](mobile/menu.png)).

Each page serves both sizes. Below 768 px it switches to the mobile layout: a bottom tab bar, a back button with the screen title on inner screens, one column, and the main actions fixed above the tab bar where the thumb reaches them. Above 992 px it shows the desktop layout with a 272 px sidebar. Styles live in [`assets/justiciano.css`](assets/justiciano.css) and use only the style guide tokens, plus four tints and a danger red that are marked as Justiciano decisions in the file. Prototype behavior (text size, contrast, switches, dialogs and the menu) is in [`assets/justiciano.js`](assets/justiciano.js).

## Language

The views are written in neutral Chilean Spanish with the informal *tú*, the register of the sketches and wireframes. Legal terms use the words workers meet on their documents: *finiquito* (severance settlement), *liquidación de sueldo* (pay slip), *causal de despido* (legal reason for dismissal), *ministro de fe* (authorized official), *reserva de derechos* (reservation of rights) and *RUT* (national ID number).

| Spanish label | English meaning |
| --- | --- |
| Mi asistente · Asistente | My assistant |
| Mi caso | My case |
| Mi perfil laboral · Perfil | My work profile |
| Privacidad y datos · Privacidad | Privacy and data |
| Iniciar una consulta | Start a consultation |
| Tú tienes el control | You're in control |
| Respuesta citada | Cited answer |
| Nivel de confianza | Confidence level |
| Revísalo con un profesional | Check with a professional |
| Caso para la Dirección del Trabajo | Labor Directorate case |
| Analizar mi finiquito | Analyze my settlement |
| Preparar mi derivación | Prepare my referral |

## Flow

```text
Onboarding ─► My assistant ─► Conversation ─► Settlement analysis ─► Referral ─► Case tracking
                   │  Finiquito topic ─────────►  (document, your data, result)
                   └─ Hablar con la Dirección del Trabajo ─────────► Referral

Tabs on mobile, sidebar on desktop: Asistente · Mi caso · Perfil · Privacidad
```

The **Finiquito** topic opens the settlement analysis directly, and the conversation offers it when the worker is unsure about the amounts. The result leads to the referral or saves the case, and the referral offers **Seguir mi caso** (track my case). The header's **Tú tienes el control** cue opens the control section of Privacy and data, and the work profile card in the desktop sidebar opens My work profile.

## Changes from Lo-Fi

Each change below is deliberate. The first four resolve the [open points](../../structure/README.md#open-points) of the navigation flow. The [paper sketches README](../../skeleton/paper-sketches/README.md#from-paper-to-hd) maps each sketch to its HD view.

| Change | Views | Reason |
| --- | --- | --- |
| New referral view, reached from the conversation, the settlement result and the assistant | Conversation, Referral | The wireframe flow ended at the cited answer. The brief expects a referral to the competent authority, and William's journey ends at the Labor Directorate. |
| Topics from the paper sketch: **Finiquito**, **Despido**, **Horas extra**, **Licencia médica**, plus **Mi contrato** and **Otro tema** | My assistant | The wireframes had no medical leave entry point for Benjamin and no overtime entry for William. The sketch named both in the worker's words. |
| One name for each item: **Mi asistente**, **Iniciar una consulta** | All | The landing page said *Your assistant* and *Start a consultation* while the app said *My assistant* and *New consultation*. Consistent labels follow Nielsen's consistency and standards heuristic. |
| **Tú tienes el control** links to Privacy and data; *Your personal space* becomes a work profile card | All app views | Both looked interactive but had no destination. |
| Mobile-first layout with a bottom tab bar, back header and actions fixed above the tabs | All | Justiciano is a mobile app, as the paper sketches show. Tabs keep the four sections one tap away, and primary actions stay within thumb reach. |
| New settlement analysis in three steps | Settlement analysis | The paper sketches define it. It answers Joseph's need to understand the calculation before deciding whether to sign. |
| New case tracking as the **Mi caso** tab | Case tracking | From the paper sketch. The 60 business day deadline to claim (Labor Code, Art. 168) is easy to miss after a dismissal. |
| **Nivel de confianza** with dots, a word and a **¿Por qué?** explanation | Conversation, Settlement result | From the paper sketches. It communicates uncertainty, a requirement of the brief, without depending on color alone. |
| **Revísalo con un profesional** callout, **Respuesta citada** badge and the assistant's limits | Conversation, Settlement result | States what the assistant can't know, such as unpaid pension contributions. |
| Microphone button in the composer | My assistant, Conversation | From the paper sketch. Dictation helps people who find typing a long situation hard on a phone. It is a design intention and is not functional in the prototype. |
| Several sources, suggested follow-ups and feedback buttons | Conversation | Shows that an answer may rest on more than one article, helps people continue, and collects a signal on answer quality. |
| Citation reads **Código del Trabajo · Art. 177** | Conversation | Article 177 belongs to the Labor Code, as noted in the style guide. |
| Product preview replaces the image placeholders, and the oversized wordmark is removed | Onboarding | The first screen shows what an answer looks like instead of a decorative image, and the headline states the value. |
| **Lo que Justiciano hace, y lo que no** (what it does and doesn't do) section | Onboarding | States the limits before the first question: no legal representation, no complaints filed, no RUT, and consultations that are not kept after the session. |
| Numbered section states, a field-based progress meter, help text and a saved-state message | My work profile | Shows how far the person is, why each section matters, and that saving worked. |
| **En resumen** (at a glance) summary, share and avoid lists, the saved case, and a delete confirmation dialog | Privacy and data | The key facts are readable in seconds. Case tracking is the only data kept after the session, so the page says where it is stored and the delete action includes it. |
| Case types limited to **Propuesta de finiquito** and **Carta de despido** | Settlement analysis | The intake sketch also offered a rejected medical leave. SUSESO or COMPIN decide it, which the scope delimitation leaves out, and the settlement calculation does not apply to it. |
| **¿Qué puedes hacer?** (what you can do) with three options, none recommended or preselected | Settlement result | A recommended option reads as legal advice, which the brief says the product must not give. The worker chooses. |
| The three referral channels look equal, with Mi DT first | Referral | Marking one channel as recommended would decide for the worker, and workers prefer different channels. |
| Warning for the case of no agreement under the legal deadline | Case tracking | From paper sketch 08. It says what the deadline is for and that a claim at the Labor Directorate suspends it (Art. 168). |
| One statement about storage: consultations and the profile last the session, and only the case stays on the device if the worker turns it on | Onboarding, Case tracking, Privacy and data | The three views said different things about the same data. |
| Confirmation dialog for **Borrar información** | My work profile | Clearing cannot be undone, and Privacy and data already asks for confirmation before deleting (consistency and standards). |
| Accessibility toolbar in every desktop header | All | Text size and contrast controls from the government kit, kept between views. |
| Interface copy in Spanish, with *RUT* instead of *ID number* | All | The wireframes used English placeholder copy; the product serves Chilean workers. |
| Weekly hours example reads 42 | My work profile | The 40-hour law (Law 21,561) lowers the weekly limit to 42 hours from April 2026. |

## Onboarding

A public page for first-time visitors. On desktop, a dark toolbar carries the text size and contrast controls, and the header links the app sections and an **Iniciar una consulta** button; on mobile, the header keeps only the logo. The hero, **Tus derechos, con claridad** (your rights, made clear), states the value in plain language, offers **Iniciar una consulta** and **Cómo funciona** (how it works), and lists three trust cues: no sign-up, no RUT, and citations of the Labor Code. A sample answer with a citation chip and a check badge replaces the image placeholder.

Below, **Cómo funciona** explains the three steps, a section lists what Justiciano does and does not do, a blue band invites the first question, and the FAQ uses accordions with one open item and a link that continues each answer in the app. The footer links the privacy policy and the Labor Directorate and states that the guidance is not legal representation.

| Mobile | Desktop |
| --- | --- |
| ![Onboarding on mobile](mobile/onboarding.png) | ![Onboarding on desktop](desktop/onboarding.png) |

## My assistant

The first screen of the app. The headline reads **Hablemos de tus derechos laborales** (let's talk about your labor rights). Six topic cards, two per row on mobile and three on desktop, offer a starting point. **Finiquito** opens the settlement analysis; the others open a consultation. The composer has **Adjuntar documento** (attach document), a microphone, a reminder to avoid names and RUT, and the permanent notice that Justiciano can make mistakes. **Hablar con la Dirección del Trabajo** opens the referral directly, as in the paper sketch, and a strip states how answers are built.

On desktop, the sidebar holds **Iniciar una consulta**, the four sections, the list of conversations, the **Este espacio es tuyo** (this space is yours) reassurance and the work profile card. On mobile, the same sections are tabs and the conversations are in the menu.

| Mobile | Desktop |
| --- | --- |
| ![My assistant on mobile](mobile/assistant.png) | ![My assistant on desktop](desktop/assistant.png) |

## Conversation

A consultation about a severance settlement. The answer carries a **Respuesta citada** badge, a short explanation, a checklist of the amounts to verify and two citation chips that open the Labor Code. A **Nivel de confianza** row reads *Alta* (high) and explains why on demand. A **Revísalo con un profesional** callout states what the assistant can't know, and a **Caso para la Dirección del Trabajo** card offers **Analizar mi finiquito** and **Preparar mi derivación**. The demo note, feedback buttons, three suggested follow-up questions and the composer close the view. On mobile, the header shows a back button and the topic.

| Mobile | Desktop |
| --- | --- |
| ![Conversation on mobile](mobile/conversation.png) | ![Conversation on desktop](desktop/conversation.png) |

## Settlement analysis

A new three-step flow from the paper sketches, with a stepper that names the current step: **Documento**, **Tus datos** and **Resultado**.

1. **Documento** (document) merges the intake sketch: the worker chooses the case type, a settlement proposal or a dismissal letter, sees the uploaded file with a **Legible** check, describes the situation and gives the dismissal date and whether they already signed anything.
2. **Tus datos** (your data) shows the data read from the settlement: start and end dates, monthly salary, pending vacation days, the legal reason for termination and whether the 30-day notice was given. **Analizar mi finiquito** runs the analysis, and **Guardar para después** (save for later) keeps it.
3. **Resultado** (result) opens with the confidence level and a callout with the possible missing amount. A table compares **Te ofrecen** (they offer) with **Podría corresponderte** (could correspond to you), marks the differences with a triangle and a tint, and expands into the step-by-step calculation. **¿Qué puedes hacer?** (what you can do) lists three options, *Revisar y firmar*, *Firmar con reserva de derechos* and *Consultar antes de firmar*, with none recommended or preselected, so the worker decides. The verified legal bases, the limits of the analysis and the remaining days to claim follow. The actions are **Llevar a la Dirección del Trabajo** and **Guardar resumen del caso**.

| | Mobile | Desktop |
| --- | --- | --- |
| Document | ![Settlement analysis document step on mobile](mobile/settlement-intake.png) | ![Settlement analysis document step on desktop](desktop/settlement-intake.png) |
| Your data | ![Settlement analysis data step on mobile](mobile/settlement-data.png) | ![Settlement analysis data step on desktop](desktop/settlement-data.png) |
| Result | ![Settlement analysis result on mobile](mobile/settlement-result.png) | ![Settlement analysis result on desktop](desktop/settlement-result.png) |

The amounts are an example for a worker dismissed for the company's needs after 3 years and 4 months, with a monthly salary of $650.000. The team should confirm the calculation rules before testing with users.

## Referral to the Labor Directorate

The page explains that Justiciano doesn't file anything and guides three steps: review a summary built from the consultation and the analysis, including the estimated difference and the remaining days, gather documents with a checklist, and choose a channel. The channels are the online portal Mi DT, the Labor Directorate phone line 600 450 4000 and the local Labor Inspectorate office, as listed on [dt.gob.cl](https://www.dt.gob.cl/portal/1628/w3-article-63060.html) on December 5, 2026. A note adds that the Legal Aid Corporation (CAJ) can represent the worker for free in an unfair dismissal claim, linking its [ChileAtiende page](https://www.chileatiende.gob.cl/fichas/325). A panel lets the worker download or copy the summary and start tracking the case.

| Mobile | Desktop |
| --- | --- |
| ![Referral on mobile](mobile/referral.png) | ![Referral on desktop](desktop/referral.png) |

## Case tracking

The **Mi caso** tab, from the paper sketch. A status pill shows the current stage. **Tu plazo legal** (your legal deadline) shows the business days left to claim, with a bar of the 60 days in Art. 168, a note that the count is an estimate and a warning: if there is no agreement with the employer, this is the deadline to sue in court, and a claim at the Labor Directorate suspends it. A timeline marks completed, current and pending steps, and a checklist prepares the appointment. The actions are **Agregar recordatorio al calendario** (add a calendar reminder) and **Actualizar estado** (update status). A note states that the case is stored only on this device, the one piece of data kept after the session.

| Mobile | Desktop |
| --- | --- |
| ![Case tracking on mobile](mobile/case.png) | ![Case tracking on desktop](desktop/case.png) |

## My work profile

The optional form, shown with its first section completed. Each section has a number that turns into a check when it is complete, a one-line reason, and help text under fields that raise doubts, such as the company alias or approximate pay. The side panel, first on mobile, shows a 40 % meter based on filled fields, the state of each section and the **Comparte con tranquilidad** (share with peace of mind) tip. **Borrar información** (clear information) is a red text action, apart from the primary **Guardar mi perfil** (save my profile) button. It opens a confirmation dialog, **¿Borrar tu perfil laboral?**, with **Cancelar** first and **Borrar perfil**, which says that the conversations and the case are kept.

| Mobile | Desktop |
| --- | --- |
| ![My work profile on mobile](mobile/profile.png) | ![My work profile on desktop](desktop/profile.png) |

![Clear confirmation on desktop](desktop/profile-clear.png)

## Privacy and data

The plain-language policy. Three **En resumen** cards summarize it: no RUT, only on your device, delete anytime. Consultations and the profile last the session, and only the case is kept on the device if the worker turns it on. On desktop, a sticky table of contents marks the current section. **Lo que eliges compartir** (what you choose to share) separates useful data from data better left out. **Tú tienes el control**, the destination of the header cue, holds the session history switch, shortcuts to the case and the profile, and a separate danger zone to delete all data. Deleting asks for confirmation in a dialog that lists what will be removed, keeps **Cancelar** first and names the action **Borrar todo** (delete everything).

| Mobile | Desktop |
| --- | --- |
| ![Privacy and data on mobile](mobile/privacy.png) | ![Privacy and data on desktop](desktop/privacy.png) |

![Delete confirmation on desktop](desktop/privacy-delete.png)

## Accessibility

The views follow the style guide's accessibility rules. Text uses colors that reach 4.5:1, badges and confidence levels pair a shape and a word with color, every interactive element shows a 3 px orange focus ring, and sizes are in rem so the toolbar can scale them. Touch targets on mobile are at least 44 px. The views also add a skip link, landmarks and labels, a stepper that announces the current step, a `role="switch"` for session history, an `alertdialog` that closes with Escape, and links that announce when they open a new tab. No audit with assistive technology has been done yet. The [accessibility evaluation](../accessibility/README.md) covers the corrected views.

## Regenerate

The PNG previews are rendered by [`scripts/render_views.py`](../../scripts/README.md#surface-hd-views).
