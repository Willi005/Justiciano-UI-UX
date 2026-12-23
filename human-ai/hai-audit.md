# HAI Self-Audit

We checked the [settlement review](README.md) and the views it affects against the 18 *Guidelines for Human-AI Interaction* of [Amershi et al. (2019)][paper]. Each judgement points to something visible in the design. Since nothing is implemented, *complies* means that **the design** complies.

**Result:** 10 comply, 5 partial, 1 does not comply, 2 not applicable

## Initially

| # | Guideline | Judgement | Evidence |
| --- | --- | --- | --- |
| G1 | Make clear what the system can do | **Complies** | [Document 1][doc1] explains the three steps under *Cómo funciona* before asking for anything. [Home][home] says what Justiciano does and does not do. |
| G2 | Make clear how well the system can do what it can do | **Partial** | [Conversation][conv] warns *Justiciano puede equivocarse*, and [Result][result] says *Es una estimación*. **Missing:** how often it is wrong, which we cannot know without an implementation. |

## During interaction

| # | Guideline | Judgement | Evidence |
| --- | --- | --- | --- |
| G3 | Time services based on context | **Complies** | [Conversation][conv] offers the review right after the question about a settlement, and it never interrupts. |
| G4 | Show contextually relevant information | **Complies** | [Result][result] shows the worker's own amounts, the days left to claim and only the articles that apply. |
| G5 | Match relevant social norms | **Partial** | The copy is respectful, in plain Chilean Spanish, and does not blame the employer or the worker: [Result][result] says *Podrían faltar*, and [Your data][data] says *Corrige lo que no esté bien*. **Missing:** no worker has confirmed that the tone is right. |
| G6 | Mitigate social biases | **Partial** | It does not ask for name, nationality or gender. [Document 2][doc2] covers the name before reading, and *No sé* is a valid answer in [Your data][data]. **Missing:** reading has not been tested with different documents, such as handwritten ones. |

## When wrong

| # | Guideline | Judgement | Evidence |
| --- | --- | --- | --- |
| G7 | Support efficient invocation | **Complies** | The review starts with one button from [Conversation][conv], which the *Finiquito* topic in [My assistant][assistant] opens. |
| G8 | Support efficient dismissal | **Complies** | The steps have a back button and *Guardar para después*, as in [Document 2][doc2] and [Your data][data]. The review is never required to keep asking questions. |
| G9 | Support efficient correction | **Complies** | [Your data][data] lets the worker edit each value before the calculation, and [Referral][referral] has *Editar mi resumen*. |
| G10 | Scope services when in doubt | **Complies** | With an unclear value it [asks][e2]. With an unreadable photo it [stops][e1]. Without a source it [does not answer][e4]. |
| G11 | Make clear why the system did what it did | **Complies** | [Result][result] has *Ver el cálculo completo* and *Fundamentos legales*. [Your data][data] says where the values came from. |

## Over time

| # | Guideline | Judgement | Evidence |
| --- | --- | --- | --- |
| G12 | Remember recent interactions | **Complies** | [My assistant][assistant] has *Sigue donde quedaste*, and [My case][case] keeps the review and its next step. |
| G13 | Learn from user behavior | **Not applicable** | We decided not to do it. Learning would need to keep data from people who may fear retaliation, and the review is normally used once. |
| G14 | Update and adapt cautiously | **Not applicable** | The system does not adapt to each person, so there is nothing to adapt cautiously. Changes to the legal content are covered by G18. |
| G15 | Encourage granular feedback | **Partial** | The worker can correct each value. **Missing:** a way to report a wrong explanation. We removed the *¿te sirvió?* buttons to reduce the load on the screen. Asking it only from time to time is an idea for a future version. |
| G16 | Convey the consequences of user actions | **Partial** | [Value to confirm][e2] says *Con él calculamos todos los montos*, and [deleting][delete] lists what will be lost. **Missing:** [Result][result] does not explain what a worker may lose by signing without a reservation. |
| G17 | Provide global controls | **Complies** | [Privacy][privacy] lets the worker stop saving conversations, see what is stored and delete everything. |
| G18 | Notify users about changes | **Does not comply** | If a law or a formula changes, the result saved in [My case][case] stays the same without a warning. [Result][result] does not show the date of its legal content either. |

## What we would fix first

The order follows the cost of the error for the worker.

| Priority | Gap | Proposal |
| --- | --- | --- |
| 1 | G16 | Add one line to *Revisar y firmar*: signing without a reservation can limit a later claim. A labor specialist should review the wording. |
| 2 | G18 | Show the date of the review and of the legal content in *Resultado*, and warn in *Mi caso* when a saved result is out of date. |
| 3 | G15 | Add *Informar un error* inside *Ver el cálculo completo*, where it does not load the main screen. |
| 4 | G2, G5, G6 | They need evidence, not more screens. The [evaluation plan](evaluation-plan.md) covers G2 and G5. G6 needs a varied set of real documents. |

## Source

Amershi, S., Weld, D., Vorvoreanu, M., Fourney, A., Nushi, B., Collisson, P., Suh, J., Iqbal, S., Bennett, P., Inkpen, K., Teevan, J., Kikin-Gil, R., & Horvitz, E. (2019). Guidelines for Human-AI Interaction. *CHI 2019*. [Microsoft Research][paper].

[paper]: https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/
[home]: ../surface/corrected-views/mobile/onboarding.png
[assistant]: ../surface/corrected-views/mobile/assistant.png
[conv]: ../surface/corrected-views/mobile/conversation.png
[doc1]: ../surface/corrected-views/mobile/settlement-document-1.png
[doc2]: ../surface/corrected-views/mobile/settlement-document-2.png
[data]: ../surface/corrected-views/mobile/settlement-data.png
[result]: ../surface/corrected-views/mobile/settlement-result.png
[referral]: ../surface/corrected-views/mobile/referral.png
[case]: ../surface/corrected-views/mobile/case.png
[privacy]: ../surface/corrected-views/mobile/privacy.png
[delete]: ../surface/corrected-views/mobile/privacy-delete.png
[e1]: error-screens/unreadable-document.png
[e2]: error-screens/uncertain-value.png
[e4]: error-screens/no-legal-source.png
