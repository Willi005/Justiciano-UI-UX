# Error and Uncertainty Design

The [settlement review](README.md) will make mistakes. For each one we ask what it costs the worker and what the screen does about it. The most dangerous errors are the ones the worker cannot see, so those get the strongest response.

## Error matrix

| # | Error | Type | Cost to the worker | Can the worker notice it? | Designed response |
| --- | --- | --- | --- | --- | --- |
| **E1** | The document cannot be read | Input failure | **Low.** Loses time and may give up. | Yes | Says so, explains how to take a better photo, and offers to type the data. It never fills in a guess. |
| **E2** | A value is read wrong, such as a salary of $850.000 instead of $650.000 | Wrong reading | **High.** Every amount changes, and the worker could claim too much or accept too little. | Hardly, if it looks normal | When unsure, it shows the possible values with none selected, and the review cannot continue until the worker chooses. When it is sure, the worker still checks every value. |
| **E3** | It finds no difference, but there is one | False reassurance | **Very high.** The worker signs and may lose the right to claim. | **No** | Never says that the settlement is correct. It says what was compared, what was not, and keeps the option to consult. |
| **E4** | It has no reliable legal source, or could invent one | Unsupported answer | **High.** The worker acts on a rule that does not exist or does not apply. | **No** | Articles come only from a reviewed list. Without a match, it says it did not find one and offers to save the question, on the device, for the consultation. |
| **E5** | It leaves a name or RUT uncovered | Missed detection | **Medium.** Personal data is exposed. | Yes, in the preview | Shows the document as it will be read before continuing, with *Tapar otro dato* to cover more. |

## Screens

The images are exports of the Figma screens. The interface is in Spanish for Chilean workers. All data is an example.

| E1. The document cannot be read | E2. A value needs confirmation |
| --- | --- |
| <img src="error-screens/unreadable-document.png" alt="Screen that says the photo could not be read, with three tips and the options to take another photo or type the data" width="300"> | <img src="error-screens/uncertain-value.png" alt="Screen that asks the worker to choose the right salary between two values or enter another, with the main button disabled" width="300"> |
| *"No adivinamos"* states the rule. There are two ways forward, and typing the data does not depend on the AI. | The doubtful value moves to the top. No value is preselected, because a default would be accepted without reading. |

| E3. No differences found | E4. No legal source found |
| --- | --- |
| <img src="error-screens/no-differences.png" alt="Result that found no differences and warns that this does not mean everything is correct" width="300"> | <img src="error-screens/no-legal-source.png" alt="Chat answer that says it did not find an article and offers to add the question to the summary" width="300"> |
| The notice is gray, not green, so it does not look like an approval. Color does not explain the limit, so what was compared and what was not appear together, before the options. | It says why it cannot answer and turns the doubt into a question for the consultation. The question is saved only on the device, and only if the worker wants. |

| E5. Personal data left uncovered |
| --- |
| <img src="../surface/corrected-views/mobile/settlement-document-2.png" alt="Preview of the settlement with the name, RUT and employer covered, and an option to cover another value" width="300"> |
| The worker sees exactly what will be read, before it is read. |

Figma: [E1][e1], [E2][e2], [E3][e3], [E4][e4], [E5][e5]

## How uncertainty is shown

The [heuristic evaluation](../surface/heuristic-evaluation/README.md) (problem 10) found that a *high confidence* level contradicted the notice that the amounts were not verified. We removed the levels and now follow four rules:

1. **Words, not percentages.** *Podrían faltar* and *Es una estimación* say what is uncertain. A percentage would suggest a precision we cannot support.
2. **Doubt appears where it matters.** It is next to the value or answer it affects, not only in a general notice.
3. **Every doubt has a next step:** choose, correct, or ask the Labor Directorate.
4. **Not finding is not the same as being fine.** The two are never shown with the same color or words.

## Limits

- These screens exist for mobile only. On desktop the same content would use the layout of the matching corrected view.
- Three of them can be reached inside the [mobile demo](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=fixed&scaling=scale-down&hide-ui=1). *No differences* opens only from its own link, because the example settlement does have a difference. Direct links: [unreadable document](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-3400&starting-point-node-id=224%3A3400&content-scaling=fixed&scaling=scale-down&hide-ui=1) | [value to confirm](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-3450&starting-point-node-id=224%3A3450&content-scaling=fixed&scaling=scale-down&hide-ui=1) | [no differences](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-3529&starting-point-node-id=224%3A3529&content-scaling=fixed&scaling=scale-down&hide-ui=1) | [no legal source](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-3612&starting-point-node-id=224%3A3612&content-scaling=fixed&scaling=scale-down&hide-ui=1).
- The system can also be wrong while being sure. The only defense against that case is the worker's own check in *Tus datos*, which the [evaluation plan](evaluation-plan.md) tests with a hidden error.

[e1]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=218-4064
[e2]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=218-4155
[e3]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=218-4248
[e4]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=218-4371
[e5]: https://www.figma.com/design/SNEOfKfuUR2SSU99PG6IjP/?node-id=193-680
