# Surface style guide: Justiciano

High-fidelity visual language for **Justiciano**, built on the Chilean government's digital design kit so that the interface feels familiar to people who already use public services such as ChileAtiende or the Labor Directorate. It translates the [low-fidelity wireframes](../../skeleton/wireframes/README.md) into colors, typography and components. It is a proposal for the team to validate.

| File | Purpose |
| --- | --- |
| [`style-guide.html`](style-guide.html) | Interactive guide: palette, typography, layout tokens, components, the applied screen and accessibility rules. GitHub shows the code of an HTML file, not the page. To use one, download the repository and open the file in a browser. |
| [`style-guide.png`](style-guide.png) | Full-page preview of the guide. |
| [`assistant-hd.png`](assistant-hd.png) | The **My assistant** wireframe rendered with the guide. |

![My assistant in high fidelity](assistant-hd.png)

## Basis

We looked for a public design guide from the Ministry of Education (Mineduc) and found none for websites. Chilean ministries share the central government's identity, so the guide uses the government's **Framework kit Gobierno**, the open component library behind gob.cl sites, distributed through [Kit Digital](https://kitdigital.gob.cl). The Ministry of Finance [announced](https://www.hacienda.cl/subsecretaria/noticias/subsecretaria-berner-encabezo-lanzamiento-de-kit-para-estandarizar-diseno-de) the kit in August 2024 to standardize color, typography, spacing and components across central government platforms.

**Familiar, not official.** Justiciano borrows the kit's palette, typefaces and component shapes, but it is not a government service. It does not use the Gobierno de Chile logo, the gobCL brand typeface, ministry names or the official header band.

## Color

Hex values come from the kit's source file `src/scss/abstracts/_variables.scss` (package [`@gobdigital-cl/gob.cl`](https://www.npmjs.com/package/@gobdigital-cl/gob.cl) 3.0.10, MIT license) and its published color page. Contrast against white was computed for this guide with the WCAG 2.x formula.

| Kit name | Hex | Contrast on white | Use in Justiciano |
| --- | --- | --- | --- |
| `primary` | `#006FB3` | 5.35:1 | Actions, links, active navigation, citation edge |
| `tertiary` | `#0A132D` | 18.36:1 | Toolbar, footer, referral badge, logo text |
| `secondary` | `#FE6565` | 2.89:1 | Decorative accents only, never text |
| `accent` | `#A8B7C7` | 2.05:1 | Borders of cards, inputs, chips and dividers |
| `neutral` | `#EEEEEE` | Background | Worker's message bubble, hover fills |
| `black` | `#111111` | 18.88:1 | Titles |
| `gray-a` | `#4A4A4A` | 8.86:1 | Paragraphs and secondary text |
| `gray-b` | `#8A8A8A` | 3.45:1 | Icons only |
| `green` | `#2D717C` | 5.58:1 | "Cited answer" badge, privacy reassurance |
| `orange` | `#E0701E` | 3.23:1 | Border of the "check with a professional" badge |
| `orange-light` | `#FFA11B` | 9.06:1 on tertiary | Keyboard focus ring |
| `gray-100` | `#F8F9FA` | Background | Sidebar and section backgrounds |

The usage of black, gray-a, gray-b, white and accent follows the kit's own usage table. Body text is `#212529`, the kit's default.

## Typography

The kit uses **Roboto** for all text and **Roboto Slab** for titles only. Both are free under the Open Font License.

| Style | Font | Size | Weight |
| --- | --- | --- | --- |
| H1 | Roboto Slab | 2.4rem | 400 |
| H2 | Roboto Slab | 1.6875rem | 400 |
| H3 | Roboto Slab | 1.4375rem | 400 |
| H4 | Roboto | 1.25rem | 300 |
| Body | Roboto | 1rem | 400 |
| Small | Roboto | .8125rem | 400 |

## Layout and shape

Square corners (`$border-radius: 0`), a 1.25rem pill radius for badges, 60 px buttons, a 1140 px container and breakpoints at 375, 576, 768, 992 and 1200 px all come from the kit. The 272 px sidebar is our decision, from the wireframe proportions.

## Components

| Component | Wireframe element | Basis |
| --- | --- | --- |
| Primary and outline buttons | **New consultation**, **Save my profile** | Kit buttons |
| Pill label | **Your consultation today** | Kit `button-pill` |
| Sidebar navigation | Sidebar items | Kit colors; active item adds a 4 px primary edge |
| Topic card | Four topic cards | Kit card borders (`accent`) and shadow color |
| Citation chip | Source chip under each answer | Justiciano pattern with kit tokens |
| Status badges | Demo response note | Justiciano pattern: cited answer, check with a professional, Labor Directorate case |
| Composer | Free-text field and **Attach document** | Justiciano pattern with kit tokens |
| Privacy reassurance | **This space is yours.** | Justiciano pattern with kit tokens |
| Accessibility toolbar | None | Kit toolbar: text size 16, 20 and 24 px, contrast mode |

## Accessibility

Chilean state websites must follow the technical standard approved by [Decree No. 1 of 2015](https://www.bcn.cl/leychile/navegar?i=1078308). Justiciano is not a state site, but it adopts the same bar. Text uses only colors that reach 4.5:1, states never depend on color alone, every interactive element shows a 3 px focus ring, and all sizes are in rem so the toolbar can scale them.

## Deviations and unverified points

- **Small text.** The kit sets small text to .6875rem (11 px). We raise it to .8125rem (13 px) because the disclaimer and source notes carry legal meaning.
- **H4 weight.** The kit's typography page lists 400 and its source sets 300. We follow the source.
- **RGB values.** The kit's color page lists RGB values for `tertiary` and `accent` that do not match their hex codes. We use the hex codes, which match the source.
- **Brand colors.** The source also defines brand colors (`#0F69B4`, `#E22C2C`, `#001C41`) that are not part of the component palette. We do not use them.
- **Graphic standards manual.** The kit's graphic standards manual v3 and its 2025 visual communication manual could not be opened from our environment, so no value here is taken from them.
- **WCAG level.** The requirement of WCAG 2.0 level AA comes from a [secondary summary](https://law.ungovr.org/accessibility/cl) of the decree, not from its text.
- **Mobile accessibility controls.** The original mobile views have no control for text size and contrast. The [corrected views](../corrected-views/README.md#mobile-dialogs) add it with the *Aa* button. What is still open is in the [accessibility evaluation](../accessibility/README.md).
- **Citation copy.** The wireframe chip reads *Labor Directorate · Art. 177*. Article 177 belongs to the Labor Code, so the guide reads *Labor Code · Art. 177*.

## Regenerate

The PNG previews are rendered by [`scripts/render_style_guide.py`](../../scripts/README.md#surface-style-guide).

## Sources

1. Gobierno de Chile. *Framework kit Gobierno*. [framework.digital.gob.cl](https://framework.digital.gob.cl/typography.html)
2. División de Gobierno Digital. *@gobdigital-cl/gob.cl* 3.0.10. [npmjs.com](https://www.npmjs.com/package/@gobdigital-cl/gob.cl)
3. Gobierno de Chile. *Kit Digital*. [kitdigital.gob.cl](https://kitdigital.gob.cl)
4. Ministerio de Hacienda (2024). *Subsecretaria Berner encabezó lanzamiento de kit para estandarizar diseño de plataformas web del gobierno*. [hacienda.cl](https://www.hacienda.cl/subsecretaria/noticias/subsecretaria-berner-encabezo-lanzamiento-de-kit-para-estandarizar-diseno-de)
5. Decree No. 1 of 2015, technical standard for systems and websites of State bodies. [bcn.cl](https://www.bcn.cl/leychile/navegar?i=1078308)
