# Paper sketches: Justiciano

The first low-fidelity proposal of **Justiciano**, drawn by hand on paper and digitized with a phone camera. Guillermo Salgado drew the four phone screens of the guided consultation and the settlement analysis; Benjamin Fonseca drew the four screens of the analysis result, referral, case tracking and intake. The sketches are in Spanish, the language of the product, and are kept as photographed. They came before the [digital wireframes](../wireframes/README.md) and the [high-fidelity views](../../surface/views/README.md).

| Sketch | File | Author | Purpose |
| --- | --- | --- | --- |
| [Guided consultation: start](#guided-consultation-start) | [`01-guided-consultation-start.jpg`](01-guided-consultation-start.jpg) | Guillermo Salgado | Home screen with four topics and a free-text field. |
| [Guided consultation: verified answer](#guided-consultation-verified-answer) | [`02-guided-consultation-answer.jpg`](02-guided-consultation-answer.jpg) | Guillermo Salgado | A medical leave answer with confidence and sources. |
| [Settlement analysis: data](#settlement-analysis-data) | [`03-settlement-analysis-data.jpg`](03-settlement-analysis-data.jpg) | Guillermo Salgado | Step 2 of 3: review the data read from the settlement. |
| [Settlement analysis: results](#settlement-analysis-results) | [`04-settlement-analysis-results.jpg`](04-settlement-analysis-results.jpg) | Guillermo Salgado | Step 3 of 3: offered versus possible amounts and a recommendation. |
| [Legal orientation intake](#legal-orientation-intake) | [`05-legal-orientation-intake.jpg`](05-legal-orientation-intake.jpg) | Benjamin Fonseca | Choose the case, attach a document and describe the situation. |
| [Analysis result](#analysis-result) | [`06-analysis-result.jpg`](06-analysis-result.jpg) | Benjamin Fonseca | Certainty level, plain-language diagnosis, legal bases and limits. |
| [Referral to the competent authority](#referral-to-the-competent-authority) | [`07-referral-to-competent-authority.jpg`](07-referral-to-competent-authority.jpg) | Benjamin Fonseca | Case summary for the authority, backup folder and next steps. |
| [Case tracking](#case-tracking) | [`08-case-tracking.jpg`](08-case-tracking.jpg) | Benjamin Fonseca | Timeline, legal deadline and a checklist for the appointment. |

The team photographed the settlement data sketch four times and the results sketch twice. The repository keeps the sharpest photo of each.

## Guided consultation: start

A phone screen with a menu, the app name and a profile icon. A notice states that the guidance cites its sources and does not replace a lawyer. Under the question *¿Qué está pasando en tu trabajo?* (what's going on at work?), four cards offer *Finiquito* (severance settlement), *Horas extra* (overtime), *Despido* (dismissal) and *Licencia médica* (medical leave), each with a one-line description in the worker's words. A text field with a microphone and send button invites the worker to tell their situation, and a button below offers to talk to the Labor Inspectorate.

![Guided consultation start sketch](01-guided-consultation-start.jpg)

## Guided consultation: verified answer

A medical leave consultation. The worker's question, *my boss says he won't pay my medical leave*, is followed by an answer block that opens with *Es simple* (it's simple), a confidence level drawn as dots with a *why?* link, and sources that cite a law article and a Labor Directorate ruling. Two buttons offer the next step and talking to the Inspectorate, and two chips suggest follow-up questions about deadlines and rejection.

![Guided consultation verified answer sketch](02-guided-consultation-answer.jpg)

## Settlement analysis: data

Step 2 of a three-step flow: document, your data, result. A card confirms that the settlement PDF was read and asks the worker to check the data, with a link to change the file. The fields are the start and end dates, the monthly salary, the reason for termination and the pending vacation days. **Analizar mi finiquito** (analyze my settlement) is the main action, and a link saves the analysis for later.

![Settlement analysis data sketch](03-settlement-analysis-data.jpg)

## Settlement analysis: results

Step 3 shows the reviewed settlement. A table compares what the employer offers with what could correspond to the worker, item by item, and marks the difference in the total. *¿Qué te recomendamos?* (what do we recommend?) offers three options: review and sign, sign with a reservation of rights, or consult before signing, which is selected. A medium confidence level with a law citation precedes three actions: see the step-by-step calculation, talk to the Labor Inspectorate and save a summary of the case. The footer states that this is guidance, not legal advice.

![Settlement analysis results sketch](04-settlement-analysis-results.jpg)

## Legal orientation intake

A form that starts with a legal notice. The worker chooses what to review (dismissal, settlement proposal or rejected medical leave), uploads a file or photo whose legibility is checked, describes the situation in their own words and answers quick questions: the dismissal date and whether they already signed anything. The action is **Verificar situación con asistente** (check the situation with the assistant).

![Legal orientation intake sketch](05-legal-orientation-intake.jpg)

## Analysis result

The result of the intake. A normative certainty bar reads 85 %, based on explicit grounds in the Labor Code. A plain-language diagnosis starts with an alert not to sign. Three verified legal bases cite Labor Code articles, and a box states the assistant's limits, such as not being able to audit pension contributions without the AFP certificate. The recommended actions are to see how to word it and to move to the formal referral flow.

![Analysis result sketch](06-analysis-result.jpg)

## Referral to the competent authority

A notice says that the case requires institutional action. A summary for the authority lists the worker, the reason for dismissal, the estimated difference to claim and the remaining business days. A digital backup folder holds the settlement and a memo of facts and legal articles, with a button to download the file as PDF. Three options continue the process: file a digital claim, request labor guidance or contact the labor defense office.

![Referral to the competent authority sketch](07-referral-to-competent-authority.jpg)

## Case tracking

A tracking screen with the case and its status, a timeline of completed and pending steps, a legal deadline bar with 44 business days left and a warning for the case of no agreement, and a checklist for the appointment day. The actions are to add a calendar reminder and to update the status or record the result.

![Case tracking sketch](08-case-tracking.jpg)

## From paper to HD

The paper sketches are mobile-first. The digital wireframes kept their tone and topics but moved to a desktop layout and covered only the consultation, profile and privacy. The high-fidelity set returns to the sketches: Justiciano is designed as a mobile app with a desktop version, and every sketched screen has an HD counterpart.

| Sketch | HD view | What changed |
| --- | --- | --- |
| Guided consultation: start | [Mi asistente](../../surface/views/README.md#my-assistant) | Six topics instead of four: the sketched four plus *Mi contrato* and *Otro tema*. The Inspectorate button becomes **Hablar con la Dirección del Trabajo**, and the microphone stays in the composer. |
| Guided consultation: verified answer | [Conversación](../../surface/views/README.md#conversation) | The confidence dots, *¿Por qué?* link, sources and follow-up chips carry over. The HD example is a severance question, so the medical leave answer stays as a topic entry point. |
| Legal orientation intake | [Analizar finiquito · Documento](../../surface/views/README.md#settlement-analysis) | Becomes step 1 of the settlement analysis, so the intake and the data review share one stepper. |
| Settlement analysis: data | [Analizar finiquito · Tus datos](../../surface/views/README.md#settlement-analysis) | Adds the 30-day notice question, which changes the amount owed. *Fecha de entrega* becomes *Fecha de ingreso* (start date), which the calculation needs. |
| Settlement analysis: results and analysis result | [Analizar finiquito · Resultado](../../surface/views/README.md#settlement-analysis) | The two result sketches merge into one screen: comparison table, confidence level, recommendations, verified legal bases and the assistant's limits. The 85 % certainty becomes a four-level scale with a word, which is easier to read and does not suggest false precision. |
| Referral to the competent authority | [Derivación](../../surface/views/README.md#referral-to-the-labor-directorate) | Adds the estimated difference and remaining days to the summary, keeps the PDF download, and names real channels: Mi DT, the phone line, the local office and free representation by the Legal Aid Corporation. |
| Case tracking | [Mi caso](../../surface/views/README.md#case-tracking) | Becomes a tab of the app. The case is stored only on the device, so the privacy page explains it and the delete action includes it. |
