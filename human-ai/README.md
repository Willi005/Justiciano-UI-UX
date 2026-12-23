# Human-AI Layer

Justiciano has one AI feature: **settlement review** (*Análisis de finiquito*). This page describes what it does, why the project needs it, and what it may do without asking. The feature is designed, not implemented: the prototype shows it with sample data.

**Try it in the Figma demo:** [mobile, on a phone](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=responsive&scaling=min-zoom&hide-ui=1) · [mobile, on a computer](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=224%3A2227&node-id=224-2228&starting-point-node-id=224%3A2228&content-scaling=fixed&scaling=scale-down&hide-ui=1) · [desktop](https://www.figma.com/proto/SNEOfKfuUR2SSU99PG6IjP/?page-id=198%3A361&node-id=198-362&starting-point-node-id=198%3A362&content-scaling=responsive&scaling=min-zoom&hide-ui=1)

| Document | Content |
| --- | --- |
| This page | [The feature](#the-feature), [its justification](#why-this-feature) and the [autonomy contract](#autonomy-contract) |
| [Error and uncertainty design](error-design.md) | Five errors the AI can make, their cost, and the screen that responds to each one |
| [HAI self-audit](hai-audit.md) | Our design against the 18 guidelines of Amershi et al. |
| [Evaluation plan](evaluation-plan.md) | How we would test the AI behavior with users, using a Wizard of Oz simulation |

## The feature

The worker attaches a severance settlement. Justiciano reads it, asks the worker to check what it read, and compares the amounts offered with the amounts that could correspond by law. The result is an estimate with its legal bases and its limits, never an instruction to sign or not to sign.

The [Conversation](../surface/corrected-views/README.md#conversation) view is the way in. It follows the same rule for its sources ([E4](error-design.md#error-matrix)), but this layer focuses on the settlement review. The audit also covers the views it affects.

| | |
| --- | --- |
| **Input** | A settlement as a PDF or photo, plus two short questions about the situation |
| **Output** | Four amounts compared, the articles behind them, what could not be reviewed, and three options |
| **Who decides** | The worker, at every step |
| **Not included** | Other documents, other topics, legal advice, or contact with the employer or the authorities |

### Intelligent behavior, step by step

Only part of the feature uses AI. We separated the tasks that need interpretation from the ones that need exact results.

| Step | What happens | Done by | When it is not sure | Screen |
| --- | --- | --- | --- | --- |
| 1. Cover | Finds names and RUT and covers them before reading the rest | AI | The worker sees the preview and covers what was missed | [Document 2](../surface/corrected-views/mobile/settlement-document-2.png) |
| 2. Read | Finds the dates, salary, vacation days, reason for dismissal and amounts, whatever the format of the document | AI | It does not guess: it asks for another photo, or shows the possible values | [Your data](../surface/corrected-views/mobile/settlement-data.png) |
| 3. Confirm | Checks and corrects each value | **Worker** | *No sé* (I don't know) is a valid answer | [Your data](../surface/corrected-views/mobile/settlement-data.png) |
| 4. Calculate | Applies the formulas of the Labor Code to the confirmed values | Fixed rules, no AI | A missing value leaves that item out and says so | [Result](../surface/corrected-views/mobile/settlement-result.png) |
| 5. Explain | Writes the difference in plain words and links the articles, chosen only from a reviewed list | AI, limited to the list | With no matching article, it says so and refers the question | [Result](../surface/corrected-views/mobile/settlement-result.png) |

The AI never produces an amount. A language model can write a wrong figure with the same confidence as a right one, so the figures come from rules that can be checked with *Ver el cálculo completo*.

## Why this feature

### The persona: Joseph

[Joseph](../strategy/ux-personas/3.png) is a warehouse worker who was dismissed and received a settlement he does not understand. The feature answers his profile directly:

| What the persona says | What the feature does |
| --- | --- |
| Goal: understand whether the calculation is correct | Compares each amount and shows the calculation |
| Goal: decide confidently whether to sign | Shows three options with the same visual weight |
| Frustration: does not understand legal terms | Uses plain words and keeps the articles one tap away |
| Frustration: fears losing money by signing | Puts the possible difference first, before the options |
| Frustration: cannot afford a lawyer | It is free, and leads to the free service of the Labor Directorate |

His situation is also the [representative user story](../docs/project-brief.md#representative-user-story) of the project.

### The journey moment: Verification

Our [Customer Journey](../scope/customer-journey/README.md) follows **William** and his unpaid overtime, not Joseph. We did not map a journey for Joseph. We use William's map because both share the same critical stage: before acting, they need to know which rule applies and what is still unknown. The map marks this as its key moment, and names its main barrier: *a plausible but wrong answer could push him toward a wrong decision*.

| Verification action in the map | Without the feature | With the feature |
| --- | --- | --- |
| 4. Describes his situation | Has to know which facts matter and type them | The facts are read from the document, and he only checks them |
| 5. Sees the cited rule and confidence | Gets a general answer that does not use his amounts | Sees his own amounts, the article and the word *estimación* |
| 6. Spots missing information and limits | Does not know what he does not know | *Lo que no podemos revisar* names it and says where to get it |

Using William's map for Joseph is an assumption. The [evaluation plan](evaluation-plan.md) includes a question to test it.

### Why AI is the right means

| Alternative | Why it is not enough |
| --- | --- |
| A form with a calculator | The worker would have to find and type each value from a document they do not understand, which is the original problem. We keep this option as a way out when reading fails. |
| A chat answer | It would mix reading, calculating and explaining in one text that is hard to check. |
| A person at the Labor Directorate | It is the best answer for a difficult case, and the feature leads there. It needs a separate consultation, so the worker arrives better prepared. |
| **AI to read and explain, rules to calculate** | Settlements have no single format, so reading them needs interpretation. The calculation does not, so it stays outside the AI. |

The risk is known. Stanford researchers found that general chatbots gave false information in 58% to 82% of legal queries, and that specialized legal tools still did so in more than 17% ([Stanford HAI][hai]). This is why the feature asks for confirmation, limits its sources and has a designed response for [each error](error-design.md).

## Autonomy contract

Two questions decide each level: **how much does a mistake cost the worker**, and **can it be undone**.

| Level | Action | Cost of a mistake | Reversible | Where it is seen |
| --- | --- | --- | --- | --- |
| **Does alone** | Reads the attached document | Low: nothing is used until the worker confirms | Yes, by editing or changing the file | *Tus datos* |
| **Does alone** | Calculates and explains, after confirmation | Medium: it can influence the decision | Yes, by correcting a value and repeating | *Resultado* |
| **Does and notifies** | Covers names and RUT | Medium: something may stay visible | Yes, before continuing | *Así lo leeremos*, *Tapar otro dato* |
| **Does and notifies** | Deletes the document when the session ends | Low: the worker has the original | Yes, by attaching it again | *Se borra al cerrar la sesión* |
| **Does and notifies** | Estimates the days left to claim | High: a missed deadline can end the claim | Only if noticed in time, so it always asks to confirm with the Labor Directorate | *Mi caso* |
| **Asks permission** | Uses a value it could not read well | High: every amount depends on it | Yes, but the worker may not notice | [Value to confirm](error-screens/uncertain-value.png) |
| **Asks permission** | Saves the case or a question, only on the device | Medium: someone else may see the phone | Yes, from *Privacidad* | *Guardar resumen del caso* |
| **Asks permission** | Adds a reminder to the calendar | Medium: it leaves the app and may be visible | Yes, but outside the app | *Agregar recordatorio* |
| **Asks permission** | Deletes all the data | High: the case is lost | **No**, so it lists what will be deleted first | [Delete confirmation](../surface/corrected-views/mobile/privacy-delete.png) |
| **Never does** | Signs, accepts or rejects a settlement | Very high: it has legal effects | No | |
| **Never does** | Contacts the employer or files a claim | Very high: it can expose the worker | No | *Justiciano no hace trámites por ti* |
| **Never does** | Recommends one option over the others | High: it would read as legal advice | No, once signed | *¿Qué puedes hacer?* |
| **Never does** | Says that a settlement is correct | High: the worker may stop checking | No, once signed | [No differences](error-screens/no-differences.png) |

The rule behind the table: **the closer an action is to a signature, the less the AI does by itself.**

## What an implementation must respect

The screens make promises that a future version has to keep:

- *Tu documento no sale de aquí* means that covering and reading must run on the device. If that is not possible, the text must change before launch.
- The list of articles needs a person responsible for it and a visible review date.
- The formulas need tests against cases solved by a labor specialist.

[hai]: https://hai.stanford.edu/news/ai-trial-legal-models-hallucinate-1-out-6-or-more-benchmarking-queries
