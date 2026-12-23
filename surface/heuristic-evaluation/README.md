# Heuristic Evaluation and Design Corrections

Another course team inspected Justiciano with Nielsen's usability heuristics and reported twelve problems. This document lists each problem with its ID, what the reviewers found, and the correction made to the design.

**Scope of the corrections.** They are applied to the **desktop** and **mobile** views in Figma, on the pages *Escritorio corregido* and [*Móvil corregido*](https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=193-361). All the screens are in the [corrected views](../corrected-views/README.md). They were made on copies of the original views, so the original composition, colors and components are kept. The desktop dialogs and the HTML prototype in [`surface/views/`](../views/README.md) still show the previous design.

**Try the corrected design in Figma:** [mobile, on a phone](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=responsive&scaling=min-zoom&hide-ui=1) · [mobile, on a computer](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=fixed&scaling=scale-down&hide-ui=1) · [desktop](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=198%3A361&node-id=198-362&starting-point-node-id=198%3A362&content-scaling=responsive&scaling=min-zoom&hide-ui=1)

## How to read the table

- **ID** is the number the reviewing team gave to each problem.
- **Criticality** is severity plus frequency, each scored from 0 to 4 by the reviewers. The maximum is 8.
- **View** links to the corrected desktop frame in Figma.

## Problems and corrections

| ID | Heuristic | Criticality | What was found | Correction | View |
| --- | --- | --- | --- | --- | --- |
| **01** | H8. Aesthetic and minimalist design | 6 | The *Document* step of the settlement analysis (mobile version) asked for everything on one long scrolling screen, which can overwhelm the user. | The step is now three short screens: type of case, attached document, and the worker's situation. The stepper shows the progress (*1 de 3*). | [Document 1][doc1], [2][doc2], [3][doc3] |
| **02** | H8. Aesthetic and minimalist design | 4 | *Your data* repeated the option to change the PDF, already available in the previous step. | The repeated file card was removed. The file is changed only where it is attached, and a back button returns to that step. | [Document 2][doc2], [Your data][data] |
| **03** | H4. Consistency and standards | 5 | In *Result*, the missing money, the possible settlement and the limits of the analysis shared the same highlight, so an amount could be misread. | Each meaning has its own color: orange for what may be missing, green for what may correspond, and gray for what cannot be reviewed. Text and icons carry the same meaning. On mobile, a written label replaces the green. | [Result][result] |
| **04** | H8. Aesthetic and minimalist design | 5 | *Privacy and data* showed the full text of every category at once. | Each category is a collapsible section with a one-line summary. Only the data controls start open. | [Privacy and data][privacy] |
| **05** | H8. Aesthetic and minimalist design | 7 | The app had too much text in general, with subtitles that could be removed or replaced with icons. | Subtitles and repeated notices were removed or shortened, and secondary detail is collapsed. In *Conversation*, the sources open on request, and the suggested questions and feedback buttons were removed. | [Assistant][assistant], [Conversation][conversation], [Referral][referral], [Profile][profile] |
| **06** | H2. Match between system and the real world | 3 | The timeline circles in *My case* looked like a checklist the user could tick. | Each milestone has its own icon and a written state: *Listo*, *Ahora* or *Después*. | [My case][case] |
| **07** | H3. User control and freedom | 8 | There was no back button in most views, especially on mobile. | On desktop, every app view has a *Volver* button in the same place in the top bar. On mobile, inner views have a back button and the main sections use a bottom tab bar. | All app views |
| **08** | H1. Visibility of system status | 4 | *Aún no está claro*, which tells the user what information is missing, was hidden in a dense list. | It is now a highlighted notice outside the list. It says what to ask during the consultation. | [Referral][referral] |
| **09** | H4. Consistency and standards | 5 | The label *Caso para la Dirección del Trabajo* looked like a button but did nothing. | The label was removed from both views. | [Conversation][conversation], [Referral][referral] |
| **10** | H2. Match between system and the real world | 7 | *Nivel de confianza: Alta* contradicted the notice that the amounts could not be verified, and the bars had no legend. | The confidence bars were replaced with plain text. *Conversation* says the amounts have not been reviewed yet, and *Result* says it is an estimate that depends on the data entered. | [Conversation][conversation], [Result][result] |
| **11** | H5. Error prevention | 7 | The app asked users not to share names or RUT but invited them to upload a settlement that contains both. The notice was small and gray. | The design covers the RUT and names automatically and shows a preview before continuing. The user can cover anything that was missed. | [Document 2][doc2] |
| **12** | H1. Visibility of system status | 6 | *Referral* was marked as *My assistant*, breadcrumbs existed only there, and the work profile showed 0 % in one view and 40 % in another. | *Referral* now belongs to *My case* in the menu and the breadcrumbs. Inner views show their path, top-level views show their name, and the profile shows 40 % everywhere. | All app views |

### Limit of correction 11

The automatic covering is a design proposal: nothing is implemented yet. It protects attached documents, but not a RUT typed directly in the chat. The sidebar reminds users that the RUT is not needed.

## Additional improvements from our own review

We also reviewed the design ourselves and improved some aspects that were not in the evaluation. The main ones are:

- Questions with a single answer use radio buttons instead of checkboxes.
- Reading text is at least 14 px, and form fields have darker borders. The [accessibility evaluation](../accessibility/README.md) has the measurements.
- Legal terms such as *causal* and *feriado proporcional* were replaced with plain words in the chat answer.
- The dismissal date is asked only once.
- *My case* shows the days left to claim, and its main button leads to the next step.
- *Referral* and *My case* use the same document list.

## Source

[Original heuristic evaluation report (PDF, in Spanish)](heuristic-evaluation-report.pdf), written by the reviewing team. It includes the individual findings, the severity and frequency scores, and the proposed usability metrics.

[doc1]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=177-866
[doc2]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=179-1336
[doc3]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=179-1438
[data]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=177-1037
[result]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=177-1203
[privacy]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=177-2033
[assistant]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=177-549
[conversation]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=177-691
[referral]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=177-1439
[profile]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=177-1829
[case]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=177-1658
