# High-fidelity views: Justiciano

High-fidelity (HD) views of **Justiciano**, built from the [low-fidelity wireframes](../../skeleton/wireframes/README.md) with the [surface style guide](../style-guide/README.md). The views are linked HTML pages, so together they form a navigable prototype: open [`onboarding.html`](onboarding.html) in a browser and follow the flow. The interface copy is in Spanish for Chilean workers, while this documentation stays in English; each interface label below is quoted in Spanish with its English meaning. Responses, saved states and contact channels are sample content, and nothing is sent anywhere. It is a proposal for the team to validate.

| View | Files | Purpose |
| --- | --- | --- |
| [Onboarding](#onboarding) | [`onboarding.html`](onboarding.html) · [`onboarding.png`](onboarding.png) | Public landing page that explains the service, its limits and how to start. |
| [My assistant](#my-assistant) | [`assistant.html`](assistant.html) · [`assistant.png`](assistant.png) | Main screen: start a consultation from a topic or a free-text question. |
| [Conversation](#conversation) | [`conversation.html`](conversation.html) · [`conversation.png`](conversation.png) | A consultation with a cited answer, its limits and a route to the Labor Directorate. |
| [Referral to the Labor Directorate](#referral-to-the-labor-directorate) | [`referral.html`](referral.html) · [`referral.png`](referral.png) | **New.** Prepare a summary, documents and a channel to take the case to the Labor Directorate. |
| [My work profile](#my-work-profile) | [`profile.html`](profile.html) · [`profile.png`](profile.png) | Optional work context to make guidance more relevant. |
| [Privacy and data](#privacy-and-data) | [`privacy.html`](privacy.html) · [`privacy.png`](privacy.png) · [`privacy-delete.png`](privacy-delete.png) | What is shared, why, and how to control or delete it. |
| [Mobile](#mobile) | [`assistant-mobile.png`](assistant-mobile.png) · [`conversation-mobile.png`](conversation-mobile.png) · [`menu-mobile.png`](menu-mobile.png) | The same views at 390 px wide. |

All app views share one shell: a 272 px sidebar, a header and a main area. Styles live in [`assets/justiciano.css`](assets/justiciano.css) and use only the style guide tokens, plus four tints and a danger red that are marked as Justiciano decisions in the file. Prototype behavior (text size, contrast, switches, dialogs and the mobile menu) is in [`assets/justiciano.js`](assets/justiciano.js).

## Language

The views are written in neutral Chilean Spanish with the informal *tú*, the register of the wireframes' friendly tone. Legal terms use the words workers meet on their documents: *finiquito* (severance settlement), *liquidación de sueldo* (pay slip), *causal de despido* (legal reason for dismissal), *ministro de fe* (authorized official) and *RUT* (national ID number).

| Spanish label | English meaning |
| --- | --- |
| Mi asistente | My assistant |
| Iniciar una consulta | Start a consultation |
| Mi perfil laboral | My work profile |
| Privacidad y datos | Privacy and data |
| Tú tienes el control | You're in control |
| Respuesta citada | Cited answer |
| Revísalo con un profesional | Check with a professional |
| Caso para la Dirección del Trabajo | Labor Directorate case |
| Preparar mi derivación | Prepare my referral |

## Flow

```text
Onboarding ──► My assistant ──► Conversation ──► Referral to the Labor Directorate
                    ▲   sidebar on every app view   │
                    ├──► My work profile            │
                    └──► Privacy and data ◄─────────┘ ("You're in control" in the header)
```

The sidebar links **Mi asistente**, **Mi perfil laboral** and **Privacidad y datos** on every app view. The header's **Tú tienes el control** cue opens the control section of Privacy and data, and the sidebar's profile card opens My work profile.

## Changes from Lo-Fi

Each change below is deliberate. The first four resolve the [open points](../../structure/README.md#open-points) of the navigation flow.

| Change | Views | Reason |
| --- | --- | --- |
| New referral view, reached from a **Caso para la Dirección del Trabajo** card under the answer | Conversation, Referral | The flow ended at the cited answer. The brief expects a referral to the competent authority, and William's journey ends at the Labor Directorate. |
| New **Licencia médica** (medical leave) topic | My assistant | Benjamin's scenario had no entry point among the four topics. |
| One name for each item: **Mi asistente**, **Iniciar una consulta** | All | The landing page said *Your assistant* and *Start a consultation* while the app said *My assistant* and *New consultation*. Consistent labels follow Nielsen's consistency and standards heuristic. |
| **Tú tienes el control** links to Privacy and data; *Your personal space* becomes a **Perfil laboral** card that links to My work profile | All app views | Both looked interactive but had no destination. |
| Privacy and data joins the main navigation | All app views | The flow defines three sections; grouping them in one menu makes them equally easy to find. |
| **Otro tema** (something else) topic | My assistant | Gives people who can't classify their problem a starting point besides the empty text field. |
| Trust strip: cites the rule, says when it's unsure, knows its limits | My assistant | States the product's verification promise where the first question is asked. |
| **Revísalo con un profesional** callout and **Respuesta citada** badge | Conversation | Communicates uncertainty and limits, a requirement of the brief, with icon and text, not color alone. |
| Several sources, suggested follow-ups and feedback buttons | Conversation | Shows that an answer may rest on more than one article, helps people continue, and collects a signal on answer quality. |
| Citation reads **Código del Trabajo · Art. 177** | Conversation | Article 177 belongs to the Labor Code, as noted in the style guide. |
| Product preview replaces the image placeholders, and the oversized wordmark is removed | Onboarding | The first screen shows what an answer looks like instead of a decorative image, and the headline states the value. |
| **Lo que Justiciano hace, y lo que no** (what it does and doesn't do) section | Onboarding | States the limits before the first question: no legal representation, no complaints filed, no ID number. |
| Numbered section states, a field-based progress meter, help text and a saved-state message | My work profile | Shows how far the person is, why each section matters, and that saving worked. |
| **En resumen** (at a glance) summary, share and avoid lists, and a delete confirmation dialog | Privacy and data | The key facts are readable in seconds, and the destructive action asks for confirmation and states what will be lost. |
| Accessibility toolbar in every header | All | Text size and contrast controls from the government kit, kept between views. |
| Responsive layout with a drawer menu below 992 px | All | Workers are likely to consult from a phone. |
| Interface copy in Spanish, with *RUT* instead of *ID number* | All | The wireframes used English placeholder copy; the product serves Chilean workers, and the rubric's Spanish-speaking audience reviews the printed views. |
| Weekly hours example reads 42 | My work profile | The 40-hour law (Law 21,561) lowers the weekly limit to 42 hours from April 2026, so the old 44-hour example would be out of date. |

## Onboarding

A public page for first-time visitors. A dark toolbar carries the text size and contrast controls, and the header links the three app sections and an **Iniciar una consulta** button. The hero, **Tus derechos, con claridad** (your rights, made clear), states the value in plain language, offers **Iniciar una consulta** and **Cómo funciona** (how it works), and lists three trust cues: no sign-up, no ID number, and citations of the Labor Code. A sample answer with a citation chip and a check badge replaces the image placeholder.

Below, **Cómo funciona** explains the three steps, a new section lists what Justiciano does and does not do, a blue band invites the first question, and the FAQ uses accordions with one open item and a link that continues each answer in the app. The footer links the privacy policy and the Labor Directorate and states that the guidance is not legal representation.

![Onboarding in high fidelity](onboarding.png)

## My assistant

The first screen of the app. The greeting and headline translate the wireframe copy: **Hablemos de tus derechos laborales** (let's talk about your labor rights). Six topic cards offer a starting point: the four original topics, **Licencia médica** and **Otro tema**. Each card is one link with an icon, title and description. The free-text composer follows, with **Adjuntar documento** (attach document), a reminder to avoid names and ID numbers, and the permanent notice that Justiciano can make mistakes. A strip at the bottom states how answers are built.

The sidebar holds **Iniciar una consulta**, the three sections, the empty list of conversations, the **Este espacio es tuyo** (this space is yours) reassurance with a link to the privacy page, and the optional work profile card.

![My assistant in high fidelity](assistant.png)

## Conversation

A consultation about a severance settlement. The worker's message sits on the right. The answer carries a **Respuesta citada** badge, a short explanation, a checklist of the amounts to verify and two citation chips that open the Labor Code. A **Revísalo con un profesional** callout states what the assistant can't know, and a **Caso para la Dirección del Trabajo** card offers **Preparar mi derivación**. The demo note, feedback buttons, three suggested follow-up questions and the composer close the view. The conversation appears, selected, in the sidebar.

![Conversation in high fidelity](conversation.png)

## Referral to the Labor Directorate

A new view that closes the flow. A breadcrumb leads back to the conversation. The page explains that Justiciano doesn't file anything and guides three steps: review a summary built from the consultation, gather documents with a checklist, and choose a channel. The channels are the online portal Mi DT, the Labor Directorate phone line 600 450 4000 and the local Labor Inspectorate office, as listed on [dt.gob.cl](https://www.dt.gob.cl/portal/1628/w3-article-63060.html) on December 5, 2026. A side panel lets the worker download or copy the summary and states that nothing is sent for them.

![Referral to the Labor Directorate in high fidelity](referral.png)

## My work profile

The optional form, shown with its first section completed. Each section has a number that turns into a check when it is complete, a one-line reason, and help text under fields that raise doubts, such as the company alias or approximate pay. The side panel shows a 40 % meter based on filled fields, the state of each section with anchor links, and the **Comparte con tranquilidad** (share with peace of mind) tip. **Borrar información** (clear information) is a red text action, apart from the primary **Guardar mi perfil** (save my profile) button, and a message confirms the last save.

![My work profile in high fidelity](profile.png)

## Privacy and data

The plain-language policy. Three **En resumen** cards summarize it: no RUT, kept only in this session, delete anytime. A sticky table of contents marks the current section. **Lo que eliges compartir** (what you choose to share) separates useful data from data better left out. **Tú tienes el control**, the destination of the header cue, holds the session history switch, a shortcut to edit the profile and a separate danger zone to delete all session data. The view ends with **Ir a mi asistente** (go to my assistant).

![Privacy and data in high fidelity](privacy.png)

Deleting asks for confirmation in a dialog that lists what will be removed, keeps **Cancelar** first and names the action **Borrar todo** (delete everything).

![Delete confirmation in Privacy and data](privacy-delete.png)

## Mobile

Below 992 px the sidebar becomes a drawer opened from the menu button, and the header keeps the logo and the **Tú tienes el control** cue. Topic cards stack in one column with the icon beside the text, and buttons in the referral card take the full width.

| My assistant | Conversation | Menu |
| --- | --- | --- |
| ![My assistant on mobile](assistant-mobile.png) | ![Conversation on mobile](conversation-mobile.png) | ![Menu drawer on mobile](menu-mobile.png) |

## Accessibility

The views follow the style guide's accessibility rules. Text uses colors that reach 4.5:1, badges pair an icon and a word with color, every interactive element shows a 3 px orange focus ring, and sizes are in rem so the toolbar can scale them. The views also add a skip link, landmarks and labels, a `role="switch"` for session history, an `alertdialog` that closes with Escape, and links that announce when they open a new tab. No audit with assistive technology has been done yet.

## Regenerate

The PNG previews are rendered by [`scripts/render_views.py`](../../scripts/README.md#surface-hd-views).
