# Accessibility Evaluation

We reviewed the [corrected views](../corrected-views/README.md) of the whole product against WCAG at level AA. The [style guide](../style-guide/README.md#accessibility) adopts WCAG 2.0 AA, the bar used for Chilean state websites. We also checked some criteria of versions 2.1 and 2.2, because most of our users are on a phone.

**What this evaluation is:** a measurement of the designs in Figma on December 22, 2026: 20 mobile screens (559 texts, including the four [error screens](../../human-ai/error-design.md#screens)) and 14 desktop screens (742 texts).

**What it is not:** a test with assistive technology or with people with disabilities. Designs have no keyboard, focus or code, so those criteria are [listed as pending](#pending-until-there-is-code).

## Who needs it

| Situation | Relation to our users | Design response |
| --- | --- | --- |
| Low vision, or reading small print | Joseph is 42 and reads a dense document on a phone | Text size *A*, *A+*, *A++*, and high contrast |
| Color blindness | The result uses orange and green | Every color has a text or an icon with the same meaning |
| Limited reading, or stress | A person who was just dismissed | Plain words, one step per screen, visible progress |
| Limited hand precision, or one hand busy | Anyone who holds the phone and the paper at the same time | Large buttons at the bottom of the screen |
| Difficulty typing | Explaining a problem in writing | Voice input in the chat and in *Cuéntanos tu situación* |

## Results

| Criterion | Level | Result | Evidence |
| --- | --- | --- | --- |
| 1.4.3 Text contrast (4.5:1) | AA | **Passes** | Every text passes. The lowest ratio is 4.66:1 on mobile and 4.61:1 on desktop. |
| 1.4.11 Contrast of controls (3:1) | AA (2.1) | **Fixed in this review** | The borders of the mobile form fields had 2.05:1. They now have 8.86:1. On desktop they have 3.45:1. |
| 1.4.1 Use of color | A | **Passes** | *Podrían faltar*, *Listo*, *Ahora* and *Después* are written. Selected options also have a filled circle. |
| 1.4.4 Resize text | AA | **Partial** | Both versions have a control: the toolbar on desktop and the *Aa* button on mobile. The screens at the larger sizes are not designed, so we cannot confirm that nothing is cut. |
| 2.5.8 Target size (24 px) | AA (2.2) | **Partial** | Main buttons are 60 px high and icon buttons 44 px on mobile. On desktop, toolbar and icon buttons are 38 px or more. **The links in the footer of the mobile home page are 20 to 23 px high.** |
| 3.3.2 Labels or instructions | A | **Passes** | Every field has a visible label, and difficult ones have a help text. |
| 3.3.1 Error identification | A | **Passes** | [Value to confirm](../../human-ai/error-screens/uncertain-value.png) names the field and says what to do. |
| 3.3.4 Error prevention (legal, data) | AA | **Passes** | Data is reviewed before the calculation, and deleting asks for confirmation. |
| 2.4.8 Location | AAA | **Passes** | Steps, breadcrumbs on desktop and the active tab on mobile. |
| 3.2.3 Consistent navigation | AA | **Passes** | The menu and the back button are always in the same place. |
| 1.4.12, 1.4.10 Spacing and reflow | AA (2.1) | **Pending** | Needs a coded version. |

### Text size

Body text is 14 to 16 px. The smallest text is 12 px, used in a few places such as the tab labels. It has enough contrast, but it is the first thing to enlarge if a user has difficulty reading.

## Corrections

| Problem | Status |
| --- | --- |
| Mobile had no control for text size and contrast, a gap we declared in Milestone 1 | **Fixed:** the *Aa* button opens [reading settings](../corrected-views/mobile/assistant-text-size.png) |
| Low contrast in the borders of mobile form fields | **Fixed** in *Tus datos*, *Cuéntanos tu situación* and *Mi perfil laboral* |
| Meaning that depended on color in the result | **Fixed** after the [heuristic evaluation](../heuristic-evaluation/README.md) (problem 3) |
| Small links in the footer of the mobile home page | **Open:** give each one a height of 44 px |
| Screens at the larger text sizes | **Open:** design *Resultado* in *A++*, because it has the most figures |
| High contrast screens | **Open:** the control exists, but its colors are not defined for the corrected views |

## Pending until there is code

The next version must be tested with a keyboard, a screen reader (TalkBack on Android and NVDA on Windows) and text at 200%. These are the points where this product can fail:

| Element | What it needs |
| --- | --- |
| Progress of the review | Announce *Paso 2 de 3, Tus datos* when the step changes |
| New answer in the chat | Announce it without moving the focus |
| Amounts in the result | Read each amount with its label: *Te ofrecen, 120.000 pesos* |
| Covered data | Read *Dato tapado*, and never the hidden value |
| Collapsible sections | Say whether they are open or closed |
| Disabled button *Confirma tu sueldo* | Explain why it is disabled, and let the user reach the field from it |
| Dialogs | Move the focus inside, close with Escape and return to the button |
