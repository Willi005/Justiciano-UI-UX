# Corrected Views

These are the Justiciano views after the [heuristic evaluation](../heuristic-evaluation/README.md), for desktop (1440 px) and mobile (390 px). They were designed in Figma on copies of the [original high-fidelity views](../views/README.md), which are kept to compare before and after. The interface copy is in Spanish for Chilean workers.

- **What changed and why:** [problems and corrections](../heuristic-evaluation/README.md#problems-and-corrections).
- **Mobile demo:** open it [on a phone](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=responsive&scaling=min-zoom&hide-ui=1) to use the full screen, or [on a computer](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=fixed&scaling=scale-down&hide-ui=1) to see it at phone size.
- **Desktop demo:** [open it in a browser](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=198%3A361&node-id=198-362&starting-point-node-id=198%3A362&content-scaling=responsive&scaling=min-zoom&hide-ui=1). It adapts to the width of the window.
- **What the demos cover:** the settlement flow, from the home page to the referral. The mobile one also includes three situations of the [error design](../../human-ai/error-design.md); the fourth, *No differences*, opens from [its own link](../../human-ai/error-design.md#limits). Every active button responds. The ones outside the settlement flow open a short panel instead, such as the full calculation, the documents to gather or a notice that the option is not in the demo.
- **What the demos simulate:** the data is an example. Typing, dictation, the larger text sizes, high contrast, the PDF download, copying, calls, reminders and saved changes do not work; a panel says so.
- **Figma source:** [desktop views](https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=177-361) and [mobile views](https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=193-361).

## Mobile views

![Corrected mobile views in iPhone-style frames](corrected-mobile-gallery.png)

To scroll inside each phone, download the repository and open [`mobile.html`](mobile.html) in a browser, because GitHub shows only its code. The mobile views apply the corrections with their own layout:

- The main action stays at the bottom of the screen, within reach of the thumb.
- Inner views have a back button. The four main sections use a bottom tab bar instead.
- Text size and high contrast open from the *Aa* button.

## Screens

The images are exports at double resolution. Click one to see it in full size.

### Home

*Inicio*. Shorter copy, and what Justiciano does and does not do before starting.

| Mobile | Desktop |
| --- | --- |
| <img src="mobile/onboarding.png" alt="Home on mobile" width="260"> | <img src="desktop/onboarding.png" alt="Home on desktop" width="620"> |

### My assistant

*Mi asistente*. Six topics in plain words, or a free question.

| Mobile | Desktop |
| --- | --- |
| <img src="mobile/assistant.png" alt="My assistant on mobile" width="260"> | <img src="desktop/assistant.png" alt="My assistant on desktop" width="620"> |

### Conversation

*Conversación*. One answer, its sources on request, and one next step. It says the amounts have not been reviewed yet.

| Mobile | Desktop |
| --- | --- |
| <img src="mobile/conversation.png" alt="Conversation on mobile" width="260"> | <img src="desktop/conversation.png" alt="Conversation on desktop" width="620"> |
| <img src="mobile/conversation-sources.png" alt="Conversation with the sources open on mobile" width="260"> | <img src="desktop/conversation-sources.png" alt="Conversation with the sources open on desktop" width="620"> |

### Settlement analysis: document

*Documento*. The long form is now three short screens. Names and RUT are covered before the document is read.

| Mobile | Desktop |
| --- | --- |
| <img src="mobile/settlement-document-1.png" alt="Document, step 1 of 3 on mobile" width="260"> | <img src="desktop/settlement-document-1.png" alt="Document, step 1 of 3 on desktop" width="620"> |
| <img src="mobile/settlement-document-2.png" alt="Document, step 2 of 3 on mobile" width="260"> | <img src="desktop/settlement-document-2.png" alt="Document, step 2 of 3 on desktop" width="620"> |
| <img src="mobile/settlement-document-3.png" alt="Document, step 3 of 3 on mobile" width="260"> | <img src="desktop/settlement-document-3.png" alt="Document, step 3 of 3 on desktop" width="620"> |

### Settlement analysis: your data

*Tus datos*. The data read from the document, ready to correct, without asking for the file again.

| Mobile | Desktop |
| --- | --- |
| <img src="mobile/settlement-data.png" alt="Your data on mobile" width="260"> | <img src="desktop/settlement-data.png" alt="Your data on desktop" width="620"> |

### Settlement analysis: result

*Resultado*. The possible difference first, then where it comes from, what to do, and what could not be reviewed. The three options have the same visual weight, because a recommended one would read as legal advice.

| Mobile | Desktop |
| --- | --- |
| <img src="mobile/settlement-result.png" alt="Result on mobile" width="260"> | <img src="desktop/settlement-result.png" alt="Result on desktop" width="620"> |

### Referral to the Labor Directorate

*Derivación*. Three collapsible steps: review the summary, gather documents, and choose how to make contact.

| Mobile | Desktop |
| --- | --- |
| <img src="mobile/referral.png" alt="Referral on mobile" width="260"> | <img src="desktop/referral.png" alt="Referral on desktop" width="620"> |
| <img src="mobile/referral-step-3.png" alt="Referral with the contact options open on mobile" width="260"> | <img src="desktop/referral-steps-2-3.png" alt="Referral with the contact options open on desktop" width="620"> |

### My case

*Mi caso*. The days left to claim, and a timeline with a written state for each milestone.

| Mobile | Desktop |
| --- | --- |
| <img src="mobile/case.png" alt="My case on mobile" width="260"> | <img src="desktop/case.png" alt="My case on desktop" width="620"> |

### Work profile

*Mi perfil laboral*. Optional sections, one open at a time, with visible progress.

| Mobile | Desktop |
| --- | --- |
| <img src="mobile/profile.png" alt="Work profile on mobile" width="260"> | <img src="desktop/profile.png" alt="Work profile on desktop" width="620"> |

### Privacy and data

*Privacidad y datos*. One-line summaries, with only the data controls open.

| Mobile | Desktop |
| --- | --- |
| <img src="mobile/privacy.png" alt="Privacy and data on mobile" width="260"> | <img src="desktop/privacy.png" alt="Privacy and data on desktop" width="620"> |

### When the AI is not sure

Four more mobile screens show what happens when the AI cannot read, doubts, finds nothing or has no source. They are in the [error design](../../human-ai/error-design.md#screens).

### Mobile dialogs

| Reading settings | Delete confirmation |
| --- | --- |
| <img src="mobile/assistant-text-size.png" alt="Text size and contrast settings on mobile" width="260"> | <img src="mobile/privacy-delete.png" alt="Confirmation before deleting all data on mobile" width="260"> |

## Limits

- The topics other than settlement appear in *My assistant*, but their flows are [out of scope](../../README.md#41-scope-delimitation).
- The [HTML prototype](../views/README.md) still shows the previous design.
- The amounts, dates and documents are examples. The days left to claim are 40 here and 44 in the previous design, which did not count Saturdays.
