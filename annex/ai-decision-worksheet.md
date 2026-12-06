# AI Decision Worksheet: Milestone 1

Working material for the decision trace of the [AI Usage Log](ai-usage-log.md). For each AI-assisted artifact, it lists candidate differences between the team's Lo-Fi work (the [paper sketches](../skeleton/paper-sketches/README.md) and the [digital wireframes](../skeleton/wireframes/README.md)) and the AI's HD output (the [style guide](../surface/style-guide/README.md), the [HD views](../surface/views/README.md) and the Figma prototype), with the evidence the team can use to judge each one.

> **Status: candidates only.** Nothing here is a decision. The rubric evaluates an artifact accepted without documented judgment as not done by the team, so this worksheet does not say whether a change should be accepted, corrected or rejected. The team reviews each candidate, decides, and writes the decision in the log in its own words.

## How to use this worksheet

1. For each artifact, read the candidates and open the Lo-Fi and HD files side by side.
2. Choose **at least three** candidates per artifact. Candidates that point to a problem are useful too: a **Rejected** or **Corrected** row shows judgment more clearly than an **Accepted** one.
3. Check the evidence yourselves. The columns name where to look, not what to conclude.
4. Write the decision in the matching section of [`ai-usage-log.md`](ai-usage-log.md), with the type, what the AI proposed, what the team decided and why.
5. If the team corrects something, change the HTML view, regenerate its PNGs and update the Figma file, so the log matches the artifacts.

Each table has the same columns:

| Column | Content |
| --- | --- |
| Lo-Fi | What the paper sketch or wireframe had. |
| HD (AI) | What the AI proposed or changed. |
| Evidence to weigh | Process evidence that bears on the change: persona, Customer Journey stage, heuristic, style guide, scope, legal source or benchmark. Some evidence points in more than one direction. |
| Question for the team | The decision the team must take. |

The personas are **Benjamin** (first medical leave), **William** (unpaid overtime, the Customer Journey persona) and **Joseph** (severance settlement after dismissal). The journey stages are **Search**, **Verification**, **Guidance** and **Follow-up**, as in the [Customer Journey README](../scope/customer-journey/README.md#journey-stages-and-hd-screens).

## 1. Style guide

Lo-Fi source: the grayscale [wireframes](../skeleton/wireframes/README.md). HD output: [`surface/style-guide/`](../surface/style-guide/README.md).

| # | Lo-Fi | HD (AI) | Evidence to weigh | Question for the team |
| --- | --- | --- | --- | --- |
| 1 | No visual identity: grayscale boxes and a generic sans-serif. | The government's *Framework kit Gobierno* as the base, because no Mineduc web guide was found. | The prompt asked for the Mineduc or government guide. Familiarity with ChileAtiende and the Labor Directorate (benchmark) can build trust; a government look may also suggest that Justiciano is an official service. | Is the government kit the right base, or should Justiciano look more independent? |
| 2 | No logo or official marks. | "Familiar, not official": the kit's palette and shapes, but no Gobierno de Chile logo, gobCL typeface or official header band. A footer line on Onboarding says it is not a government service. | Nielsen: match with the real world versus the risk of misleading users; the brief's need to separate guidance from authority. | Is the line between "familiar" and "official" clear enough for a worker such as William? |
| 3 | Bold sans-serif titles, rounded pill badges. | Roboto Slab for titles, Roboto for text, square corners (`border-radius: 0`) and 60 px buttons, all from the kit. | The kit's source file; readability on a phone at 390 px; the paper sketches' tone. | Do the kit's typefaces and shapes fit a calm, plain-language product? |
| 4 | Small disclaimer text with no size rule. | Small text raised from the kit's 11 px to 13 px because disclaimers carry legal meaning. | The style guide's *Deviations* section; WCAG 1.4.4 resize text; the brief's need to state limits. | Is the deviation from the kit justified? |
| 5 | No accessibility controls. | An accessibility toolbar (text size 16, 20 and 24 px and a contrast mode) in every desktop header, from the kit. | Decree No. 1 of 2015; WCAG 2.0 AA (taken from a secondary summary, as the guide notes); Benjamin's need for simple guidance. The toolbar does not appear on mobile. | Should the toolbar stay desktop-only, appear on mobile, or be removed? |
| 6 | Grayscale only, no states. | Status colors outside the kit: green for *Respuesta citada*, orange for *Revísalo con un profesional*, plus four tints and a danger red marked as Justiciano decisions in `justiciano.css`. | WCAG 1.4.1 use of color: the guide pairs every color with a shape and a word. The added colors are not from the kit. | Are the added colors consistent enough with the kit to keep? |

## 2. Onboarding

Lo-Fi source: [`skeleton/wireframes/onboarding.png`](../skeleton/wireframes/onboarding.png). No paper sketch. HD output: [`surface/views/onboarding.html`](../surface/views/onboarding.html).

| # | Lo-Fi | HD (AI) | Evidence to weigh | Question for the team |
| --- | --- | --- | --- | --- |
| 1 | A large *JUSTICIANO* wordmark and three image placeholders. | The wordmark is removed and the hero image becomes a product preview: a sample cited answer with a citation chip and a check badge. | Search stage: William meets conflicting sources online, and a preview shows a cited answer before the first question. The sample answer is fixed demo content. | Does the preview set the right expectation, or does it promise more than a demo can show? |
| 2 | One CTA, *Learn my rights*, and a separate *Start a consultation* in the header. | Two hero CTAs, **Iniciar una consulta** and **Cómo funciona**, and three trust cues: *Sin registro*, *Sin RUT*, *Cita el Código del Trabajo*. | Nielsen: consistency and standards (the navigation flow's *Names* open point); William's fear of retaliation (no account, no RUT). | Are two CTAs and three cues clear, or do they compete? |
| 3 | No statement of limits beyond the footer. | A new section, **Lo que Justiciano hace, y lo que no**, with four items each. | The brief asks to separate guidance from legal advice and state limits. One item, *No guarda tus datos cuando termina la sesión*, conflicts with case tracking, which is kept on the device (see [Case tracking](#7-case-tracking) and [Privacy](#9-privacy-and-data)). | Keep the section? Does the "does not keep your data" item need correcting? |
| 4 | Gray CTA band, *You don't need to have it all figured out to start*. | The band becomes primary blue with **Hacer mi primera pregunta**. | Style guide color roles; visual hierarchy against the hero CTA. | Is a third CTA on the page helpful or redundant? |
| 5 | FAQ with an image placeholder on the left and *Tell us your situation* under the list. | The image is replaced by a **¿Tu pregunta es otra?** card, and the severance question reads **¿Qué debe incluir mi finiquito?** | Joseph's scenario; the conversation view uses the same question, which links the FAQ to the app. | Do the FAQ questions match what the personas would ask first? |
| 6 | Footer: privacy link and *AI-powered guidance, not legal representation*. | Footer adds **Ayuda oficial** with the Labor Directorate link and phone line, and *No es un servicio de gobierno*. | The referral's verified channels (dt.gob.cl, December 5, 2026); style guide item 2 above. | Should the landing page point to official help before the user tries the app? |

## 3. My assistant

Lo-Fi sources: paper sketch [01](../skeleton/paper-sketches/01-guided-consultation-start.jpg) and [`skeleton/wireframes/assistant.png`](../skeleton/wireframes/assistant.png). HD output: [`surface/views/assistant.html`](../surface/views/assistant.html).

| # | Lo-Fi | HD (AI) | Evidence to weigh | Question for the team |
| --- | --- | --- | --- | --- |
| 1 | Sketch: four topics (*Finiquito*, *Horas extra*, *Despido*, *Licencia médica*). Wireframe: four different topics (contract, dismissal and severance, hours, pay). | Six topics: the sketch's four plus **Mi contrato** and **Otro tema**, with the sketch's descriptions in the worker's words. | The navigation flow's *Medical leave* open point (Benjamin had no entry point); William's overtime scenario; Hick's law and the extra scroll on a phone. | Are six topics right, or should the list go back to four? |
| 2 | Sketch: a notice at the top, *Orientación con fuentes citadas. No reemplaza a un abogado*. | The notice moves below the composer as *Justiciano puede equivocarse…*, and a strip at the bottom explains how answers are built. | The brief's need to state limits; visibility before the first question versus clutter above the topics. | Should the notice stay at the top, as sketched, or below the composer? |
| 3 | Sketch: **Hablar con la inspección del trabajo** button. | **Hablar con la Dirección del Trabajo**, which opens the referral screen directly. | The Inspección is the local office of the Labor Directorate (dt.gob.cl); main flow in the scope delimitation; Nielsen: match with the real world. | Which name will workers recognize, and should the button skip the conversation? |
| 4 | Sketch: menu icon, app name and a profile icon in the header. | Menu, logo and a privacy shield that opens **Tú tienes el control**; the profile moves to a tab. | The navigation flow's *Assumed destinations* open point; William's need for discretion. | Is a shield a clear enough icon for "privacy controls"? |
| 5 | Wireframe: desktop sidebar only. Sketch: phone screen. | Mobile-first with a bottom tab bar (**Asistente**, **Mi caso**, **Perfil**, **Privacidad**) and the desktop sidebar kept above 992 px. | The sketches are phone screens; personas who mainly use a phone; Fitts's law for thumb reach. | Are four tabs the right sections, and is the order right? |
| 6 | Sketch: microphone and send next to the text field. Wireframe: **Attach document** only. | The composer keeps both: **Adjuntar documento**, microphone and send, plus a reminder to avoid names and RUT. | Dictation for workers who find typing hard (Benjamin); the microphone is not functional in the prototype. | Keep dictation in the design even though it is not built? |

## 4. Conversation

Lo-Fi sources: paper sketch [02](../skeleton/paper-sketches/02-guided-consultation-answer.jpg) and [`skeleton/wireframes/chat.png`](../skeleton/wireframes/chat.png). HD output: [`surface/views/conversation.html`](../surface/views/conversation.html).

| # | Lo-Fi | HD (AI) | Evidence to weigh | Question for the team |
| --- | --- | --- | --- | --- |
| 1 | Sketch: a medical leave question (*my boss says he won't pay my medical leave*). | The example becomes a severance question, *¿Qué debe incluir mi finiquito?* | Benjamin's medical leave scenario versus Joseph's settlement flow; the Customer Journey is William's overtime case, which neither example shows. | Which persona's question should the main example show? |
| 2 | Sketch: the answer opens with *Es simple:* and plain lines. | The answer has a **Respuesta citada** badge, a short explanation and a checklist of the amounts to verify. | Benjamin's need for jargon-free, step-by-step guidance; Verification stage, step 5 (sees the cited rule). | Is the checklist format clearer than the sketched paragraph? |
| 3 | Sketch: sources are a law article and a Labor Directorate ruling (*Dictamen*). | Two Labor Code chips, **Art. 177** and **Art. 163**; no ruling. | Labor Directorate rulings are an official interpretation source; the legal accuracy of each article should be checked. | Should the HD answer also cite a ruling, as sketched? |
| 4 | Sketch: confidence dots with *¿por qué?* placed before the sources. | **Nivel de confianza** with four dots, the word *Alta* and **¿Por qué?**, placed after the sources and the professional callout. | The brief's requirement to communicate uncertainty; WCAG 1.4.1 (dots plus a word). | Should confidence come before or after the sources? |
| 5 | Sketch: **Siguiente paso** and **Hablar con la inspección** buttons inside the answer. | A separate **Caso para la Dirección del Trabajo** card with **Analizar mi finiquito** and **Preparar mi derivación**, plus a **Revísalo con un profesional** callout. | Scope: the referral as part of the main journey; Nielsen: recognition rather than recall. | Do the two actions make the next step clearer, or add weight to every answer? |
| 6 | Sketch: two follow-up chips and a three-dot menu. | Three follow-up chips, feedback buttons (useful, not useful, copy) and a demo note; the three-dot menu is gone. | Feedback as a quality signal; the sketch's header menu had no defined content. | Keep the feedback buttons? Is anything lost without the header menu? |

## 5. Settlement analysis

Lo-Fi sources: paper sketches [03](../skeleton/paper-sketches/03-settlement-analysis-data.jpg), [04](../skeleton/paper-sketches/04-settlement-analysis-results.jpg), [05](../skeleton/paper-sketches/05-legal-orientation-intake.jpg) and [06](../skeleton/paper-sketches/06-analysis-result.jpg). HD output: `surface/views/settlement-intake.html`, `settlement-data.html` and `settlement-result.html`.

| # | Lo-Fi | HD (AI) | Evidence to weigh | Question for the team |
| --- | --- | --- | --- | --- |
| 1 | Sketch 05 is a separate intake (*Orientación legal laboral*) with a legal notice and the action **Verificar situación con asistente**. | The intake becomes step 1, **Documento**, of the settlement stepper. The top legal notice is replaced by **Cómo funciona** and a privacy box, and the action becomes **Continuar**. | One flow for Joseph; Nielsen: visibility of system status (stepper). The intake also offered *Licencia médica rechazada*, which the scope sends to authorities outside the Labor Directorate (SUSESO, COMPIN). | Should the intake stay a general entry or become part of the settlement flow? Should *Licencia médica rechazada* stay as an option? |
| 2 | Sketch 03: *Fecha de entrega*, end date, salary, reason and vacation days. | *Fecha de ingreso* (start date) replaces *Fecha de entrega*, and a new question asks whether the 30-day notice was given. | The calculation needs the start date (years of service) and notice (Labor Code, Art. 161 and 162). The team should confirm what *Fecha de entrega* meant in the sketch. | Was the sketch's field a mistake or a different date the team needs? |
| 3 | Sketch 06: a normative certainty bar at **85 %**. Sketch 04: *Confianza media* with dots. | A four-level scale with a word (*Media*), shown at the top of the result with **¿Por qué media?**. | The paper-to-HD table: a percentage suggests false precision. Consistency with the conversation's scale. | Which form of confidence will Joseph understand and trust? |
| 4 | Sketch 04: hatched cells mark *hay diferencia*. | Differences are marked with a tint and a triangle, with a legend; a callout above the table states *Podrían faltar $703.333*. | WCAG 1.4.1 use of color; the hatch pattern is also not color-dependent. Joseph's need to understand the calculation before signing. | Is a summary callout above the table helpful, or does it push the table down? |
| 5 | Sketch 04: three recommendation options as boxes; **Ver cálculo paso a paso** as a button. | Radio cards with a **Recomendado** pill on *Consultar antes de firmar*; the step-by-step calculation becomes a link that expands under the table. | Nielsen: user control and freedom (the worker chooses); the risk that a preselected option reads as legal advice. | Should the app mark one option as recommended? |
| 6 | Sketches 04 and 06 are two result screens: amounts and recommendation, then diagnosis, legal bases, limits and actions. | One merged result screen with a new deadline card (**44 días hábiles**, Art. 168) at the top, plus legal bases and the AFP limit. | Length of the merged screen on mobile (about three phone heights); the 60-day deadline as the main risk after a dismissal. The sample amounts are not verified. | Keep one long screen or split it? Who on the team confirms the calculation rules? |

## 6. Referral to the Labor Directorate

Lo-Fi source: paper sketch [07](../skeleton/paper-sketches/07-referral-to-competent-authority.jpg). HD output: [`surface/views/referral.html`](../surface/views/referral.html).

| # | Lo-Fi | HD (AI) | Evidence to weigh | Question for the team |
| --- | --- | --- | --- | --- |
| 1 | Title *Derivación a instancia competente* and an alert, *Acción institucional requerida*. | Title **Lleva tu caso a la Dirección del Trabajo** and a statement that Justiciano does not file anything. | Scope: the Labor Directorate is the only authority in scope; the brief's need to separate guidance from action. The alert tone is softer. | Does the HD title lose the urgency the sketch had? |
| 2 | Summary for the authority: worker, reason for dismissal, estimated difference, remaining business days. | The summary drops the worker's name and adds the topic, the question, what was learned and what is still unclear, plus an optional free-text field. | Privacy: no names or RUT; William's need for discretion; Guidance stage, step 9 (prepares his inquiry). The authority will need the worker's identity at some point. | Should the summary include the worker's name, as sketched? |
| 3 | A *carpeta digital de respaldo* with the settlement and a memo of facts and legal articles, and **Descargar expediente en PDF**. | A document checklist (settlement, contract, pay slips, dismissal letter) and **Descargar resumen (PDF)** and **Copiar resumen**. | Guidance stage, step 7 (organizes documents); the memo of legal articles is not generated in HD. | Is the generated memo needed, or is the checklist enough? |
| 4 | Three options: file a digital claim, request labor guidance, contact the labor defense office (*Defensoría laboral*). | Three verified channels (Mi DT, the 600 450 4000 line, the local office) and a note on free representation by the Legal Aid Corporation (CAJ). | dt.gob.cl and ChileAtiende, checked on December 5, 2026; the sketch's *Defensoría laboral* maps to the CAJ's labor defense offices. | Do the HD channels match what the sketch meant? |
| 5 | No recommended option. | **Recomendado** on Mi DT. | William's step 8 (chooses a *discreet* channel); some workers may prefer to go in person or by phone. | Should one channel be marked as recommended? |
| 6 | No follow-up action. | **Seguir mi caso** links to case tracking. | Follow-up stage; secondary flow 2 in the scope delimitation. | Is the link to case tracking in the right place? |

## 7. Case tracking

Lo-Fi source: paper sketch [08](../skeleton/paper-sketches/08-case-tracking.jpg). HD output: [`surface/views/case.html`](../surface/views/case.html).

| # | Lo-Fi | HD (AI) | Evidence to weigh | Question for the team |
| --- | --- | --- | --- | --- |
| 1 | A screen reached with a back button (*Seguimiento de trámite laboral*). | **Mi caso** becomes a main tab of the app. | Follow-up stage, step 12 (reviews pending items and returns); one case at a time in the demo. | Does case tracking deserve a permanent tab? |
| 2 | Order: case and status, timeline, legal deadline, checklist. | Order: case, status pill, legal deadline, timeline, checklist. | The deadline is the main risk (Art. 168); the sketch put the history first. | Which order helps the worker most? |
| 3 | Deadline bar with *Faltan 44 días hábiles* and a warning for the case of no agreement (*si no hay trato…*). | The bar reads 16 of 60 days with a note that the count is an estimate; the no-agreement warning is not shown. | Labor Code, Art. 168; the brief's need to communicate uncertainty. The sketch's warning content is lost. | Should the no-agreement warning come back? |
| 4 | Timeline with generic completed and pending steps. | Concrete steps: consultation, settlement analysis, Labor Directorate consultation, signing or claim. | The flow of the scope delimitation; the steps assume the settlement path. | Do the steps fit William's overtime case, which has no settlement? |
| 5 | **Actualizar estado / Registrar resultado**. | **Actualizar estado** only. | The sketch let the worker record the outcome; Follow-up step 11 (saves the summary and receipt). | Is recording the result needed? |
| 6 | No storage note. | *Tu caso se guarda solo en este dispositivo*, linked to Privacy and data. | This contradicts Onboarding's *No guarda tus datos cuando termina la sesión* and Privacy's *no se guardan al recargar la página*. | Which statement is true for the design, and which copy must change? |

## 8. My work profile

Lo-Fi source: [`skeleton/wireframes/profile.png`](../skeleton/wireframes/profile.png). No paper sketch. HD output: [`surface/views/profile.html`](../surface/views/profile.html).

| # | Lo-Fi | HD (AI) | Evidence to weigh | Question for the team |
| --- | --- | --- | --- | --- |
| 1 | Checkbox icons before each section title. | Numbered sections that turn into a check when complete, a one-line reason under each title and a **Completo** pill. | Nielsen: visibility of system status; Verification stage, step 4 (describes his job). | Do numbers suggest a required order in an optional form? |
| 2 | A 0 % bar with no rule. | A 40 % meter based on filled fields (*4 de 10 campos*), with a list of section states. | The meter's rule is explicit; a percentage may push people to share more than needed. | Should an optional, privacy-first form show a completion percentage at all? |
| 3 | Start date as *mm/dd/yyyy*, pay as an approximate amount. | Start date as *MM/AAAA* (month and year only), and help text such as *Un monto aproximado está bien*. | Data minimization; the settlement analysis still asks for the full start date. | Is month and year enough for the profile? |
| 4 | Weekly hours placeholder *40 hours per week*. | Placeholder *42*. | Law 21,561: 42 hours from April 2026, 40 hours from 2028. | Keep 42, or show no example to avoid suggesting a value? |
| 5 | **Clear information** as a plain link. | **Borrar información** in red, apart from **Guardar mi perfil**, and a saved-state message with the time. | Nielsen: error prevention; style guide danger color, which is not from the kit. | Does clearing need a confirmation, as the privacy delete has? |
| 6 | Side panel after the form. | On mobile, the side panel comes first, before the sections. | Mobile scroll length; the panel explains that the profile is optional before the worker starts. | Should the panel come first or last on mobile? |

## 9. Privacy and data

Lo-Fi source: [`skeleton/wireframes/privacy-policy.png`](../skeleton/wireframes/privacy-policy.png). No paper sketch. HD output: [`surface/views/privacy.html`](../surface/views/privacy.html).

| # | Lo-Fi | HD (AI) | Evidence to weigh | Question for the team |
| --- | --- | --- | --- | --- |
| 1 | Policy text only. | Three **En resumen** cards: *Sin RUT*, *Solo en tu dispositivo*, *Borra cuando quieras*. | Readability in seconds; William's need for discretion. | Are the three cards accurate given what the demo really stores? |
| 2 | A paragraph listing what can be shared and what to avoid. | Two boxes: **Útil de compartir** and **Mejor no incluir**. | Nielsen: recognition rather than recall; the wireframe's text is kept in the paragraph above. | Is the list format clearer? |
| 3 | *A clear purpose*: profile and consultations are kept only in session memory. | Adds the exception for case tracking, kept on the device. **The first sentence of this paragraph is still in English** in `privacy.html` line 110 (the Figma file has it in Spanish). | Language consistency; the same exception contradicts *Sobre esta versión*. | Correct the sentence in the repository? Reconcile the two statements? |
| 4 | Session history switch and a *Delete all data from this session* link. | The switch shows its state (*Activado*); shortcuts to **Ver mi caso** and **Editar mi perfil**; a separate red danger zone with **Borrar mis datos**. | Nielsen: user control and freedom; error prevention. | Is the danger zone too prominent for a reassuring page? |
| 5 | Delete with no confirmation. | A confirmation dialog listing what will be removed, with **Cancelar** first and **Borrar todo** as the action. | Nielsen: error prevention; the action cannot be undone. | Is a dialog the right weight for this action? |
| 6 | *Your trust matters* label and the ID-number box in the side column. | The ID-number box moves into the summary cards; a sticky table of contents marks the current section on desktop. | Page length; navigation within a long policy. | Is anything lost by removing the side box? |

## 10. Figma prototype

Lo-Fi source: the HD views and the navigation flow; the prototype has no direct Lo-Fi counterpart, so the candidates compare the Figma file with the HTML views and the [navigation flow](../structure/README.md). HD output: the Figma file (link *to do (team)* in the log).

| # | Before | Figma (AI) | Evidence to weigh | Question for the team |
| --- | --- | --- | --- | --- |
| 1 | HTML views linked by URLs. | Two prototype flows, *Justiciano · Escritorio* and *Justiciano · Móvil*, wired with the same routes as the HTML. | The navigation flow; the rubric's request for a navigable prototype. | Do the flows cover every path in the navigation flow? |
| 2 | Repeated sidebar and tab bar markup. | The sidebar and tab bar become component sets with variants, and each view uses instances. | Consistency and maintenance. After this change the instances lost their fixed position, which caused the scroll bug the team found. | Keep the components, given the bug they caused? |
| 3 | HTML sticky header on Onboarding. | Figma cannot mark layers as sticky through the connector, so the dark toolbar and the header are fixed together; a manual step is given to use *Sticky*. | The team's test of the prototype; Figma's fixed-position limits. | Accept the approximation or apply the manual *Sticky* setting? |
| 4 | Scroll behavior not specified. | Fixed: mobile header, tab bar and bottom actions; desktop sidebar and top bar. Scrolling: content, composer and notice. Extra space at the end of each mobile screen. | The team found the tab bar stuck mid-screen and the header floating; the fix was checked in the layer settings, not in the prototype player. | Has the team played each flow to confirm the fix? |
| 5 | Delete dialog and mobile menu as interactive states in HTML. | Separate static frames (*Privacidad · Diálogo abierto*, *Mi asistente · Menú abierto*) plus overlays in the flow. | Reviewers can see states without navigating; duplicated frames can drift from the views. | Keep the static frames? |
| 6 | `privacy.html` line 110 has an English sentence. | The Figma file has the sentence in Spanish, so Figma and the repository differ. | The repository and the prototype should show the same content. | Which version is the source of truth? |

## Inconsistencies found while preparing this worksheet

These came up while comparing the artifacts. They are listed so the team can decide on them; none has been changed.

| Where | Issue |
| --- | --- |
| `surface/views/privacy.html`, line 110 | The first sentence of *Un propósito claro* is in English. |
| Onboarding, Privacy (*Sobre esta versión*) and Case tracking | Onboarding says Justiciano does not keep data after the session and Privacy says data is not kept on reload, while Case tracking and the privacy cards say the case is kept on the device. |
| Settlement analysis, step 1 | *Licencia médica rechazada* is a case type, but referral for medical leave (SUSESO, COMPIN) is out of scope. |
| Case tracking | The timeline assumes a settlement, which does not fit William's overtime journey. |
