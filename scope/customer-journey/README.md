# Definitive Customer Journey

Definitive submission provided by the team: **Customer Journey · William.pdf**. It replaces the earlier journey versions. The profile is William, the cargo driver of the [second UX persona](../../strategy/ux-personas/2.png). The journey, the README and the persona title all use *William*; only the persona's description still reads *Guillermo* (see [Naming](#naming)). The supplied PDF's name and content are preserved.

[View the definitive PDF](Customer%20Journey%20%C2%B7%20William.pdf) · [PNG preview](definitive.png) · [UX persona](../../strategy/ux-personas/2.png).

[![William's definitive Customer Journey](definitive.png)](Customer%20Journey%20%C2%B7%20William.pdf)

## Reading the journey

The English map represents the driver's search for guidance about hours he considers unpaid and his preparation for a Labor Directorate consultation. It contains twelve actions, an emotional curve, and rows for value, barriers, and opportunities.

| Stage | Document actions |
| --- | --- |
| Search | Review payslips; ask a colleague; search online and encounter conflicting sources. |
| Verification | Describe transport, working hours, and payments; review the cited rule and confidence; identify missing information and limits. |
| Guidance | Organize documents; choose a discreet DT channel; prepare the consultation. |
| Follow-up | Contact DT; save the summary and receipt; review pending items and resume guidance. |

The key moment is identifying the applicable working time rule, with its citation and confidence, before interpreting payment. The document explicitly states that the journey is proposed, emotions are hypotheses, and outcomes are not guaranteed.

## Journey stages and HD screens

Each stage of the journey has at least one [high-fidelity view](../../surface/views/README.md) that supports it. The same stages are marked on the [navigation flow](../../structure/README.md) as blue pills. The mapping states what the design intends to support; it has not been tested with users.

| Stage | Journey actions | HD screens | How the screen supports the stage |
| --- | --- | --- | --- |
| Search | 1. Reviews his payslips; 2. Asks a colleague; 3. Searches online and finds conflicting sources | [Onboarding](../../surface/views/README.md#onboarding), [My assistant](../../surface/views/README.md#my-assistant) | A starting point without an account or RUT, the *Horas extra* (overtime) topic in the worker's words, and a statement of what Justiciano does and does not do. |
| Verification | 4. Describes transport type, hours and pay; 5. Sees the cited rule and confidence; 6. Spots missing information and limits | [Conversation](../../surface/views/README.md#conversation), [My work profile](../../surface/views/README.md#my-work-profile) | The profile holds the job context; the answer shows the *Respuesta citada* badge, citation chips, the *Nivel de confianza* and the *Revísalo con un profesional* limits. This is the key moment of the journey. |
| Guidance | 7. Organizes payslips and documents; 8. Chooses a discreet DT channel; 9. Prepares his inquiry | [Referral to the Labor Directorate](../../surface/views/README.md#referral-to-the-labor-directorate) | A case summary, a document checklist and the three Labor Directorate channels, so William can choose the most discreet one. |
| Follow-up | 10. Contacts the Labor Inspectorate; 11. Saves the summary and receipt; 12. Reviews pending items and returns | [Referral](../../surface/views/README.md#referral-to-the-labor-directorate), [Case tracking](../../surface/views/README.md#case-tracking), [Privacy and data](../../surface/views/README.md#privacy-and-data) | The referral downloads or copies the summary; *Mi caso* keeps the timeline, deadline and pending checklist; Privacy and data shows that the case stays on the device. |

The settlement analysis is not part of William's journey. It serves Joseph's scenario and the [representative user story](../../docs/project-brief.md#representative-user-story), and it joins the same Guidance and Follow-up screens through the referral and case tracking.

## Naming

The persona image [`2.png`](../../strategy/ux-personas/2.png) is titled **William** but its description begins *Guillermo has been working overtime…*. The personas use English names (Benjamin, William, Joseph), and the Customer Journey PDF, its file name and every README use William, so **William** is the intended name. The image is the team's own artifact and is left unchanged here. **To do (team):** correct the description in the persona source file and export `2.png` again.

## Files

The **user-provided PDF is the submission source** and is preserved without modification. `definitive.png` renders its single page for direct display on GitHub. The Google drawing link and older copies were removed from the current submission; Git preserves their history.

Reproduce the preview with Poppler:

```bash
pdftoppm -png -singlefile -scale-to 2800 'scope/customer-journey/Customer Journey · William.pdf' scope/customer-journey/definitive
```

Run from the repository root. A new version should replace the PDF and regenerate the image so both represent the same submission.
