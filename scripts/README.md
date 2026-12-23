# Reproducing the artifacts

Benchmark requirements: Python, `uv`, Cairo/Pango libraries, and TeX Live with `pdflatex`. Poppler supports PDF inspection. From the repository root:

```bash
uv venv .venv-artifacts
uv pip install --python .venv-artifacts/bin/python -r scripts/requirements.txt
.venv-artifacts/bin/python scripts/generate_artifacts.py
.venv-artifacts/bin/python scripts/render_benchmark.py
python scripts/build_benchmark.py
```

`generate_artifacts.py` uses original screenshots and evidence annotations. It generates nine annotated PNGs and the feature map in SVG, PNG, and PDF. `render_benchmark.py` combines the analysis and comparison matrix into standalone HTML with embedded images. `build_benchmark.py` compiles `strategy/benchmark/latex/` and produces the submission PDF with an APA 7 body and an adapted UFRO cover. The HTML renderer does not overwrite that PDF. [Formatting, sources, and editing](../strategy/benchmark/latex/README.md). These scripts do not access or modify external services.

The main README's cover preview is rendered from the report PDF with Poppler. Regenerate it after changing the report:

```bash
pdftoppm -f 1 -l 1 -png -singlefile -scale-to 1600 strategy/benchmark/benchmark.pdf strategy/benchmark/report-cover
```

## Customer Journey

`render_customer_journey.py` draws [Joseph's Customer Journey](../scope/customer-journey/README.md) from the actions, emotions and rows listed in the script. It needs Chromium, Poppler and network access for the Poppins font. Set `CHROMIUM_PATH` if Chromium has another name:

```bash
python3 scripts/render_customer_journey.py
```

The map of Milestone 1 is preserved without modification. Its preview was rendered from the PDF with Poppler.

## Annexes in PDF

`render_annexes.py` writes the [AI Usage Log](../annex/ai-usage-log.md), the [HAI self-audit](../human-ai/hai-audit.md) and the [evaluation plan](../human-ai/evaluation-plan.md) as PDF files in `annex/pdf/`. The Markdown files are the source, so run it again after changing them. It needs Chromium and network access for the fonts, and it accepts `CHROMIUM_PATH`:

```bash
.venv-artifacts/bin/python scripts/render_annexes.py
```

## Navigation flow

`generate_structure.py` draws the [navigation flow](../structure/README.md) from the sections, screens, steps and Customer Journey stages listed in the script, which follow the HD views and the scope delimitation. It writes `structure/navigation-flow.svg` and `structure/navigation-flow.png` and needs only the dependencies installed above:

```bash
.venv-artifacts/bin/python scripts/generate_structure.py
```

## Surface style guide

`render_style_guide.py` renders the [style guide](../surface/style-guide/README.md) to `surface/style-guide/style-guide.png` and `surface/style-guide/assistant-hd.png` with Playwright and Chromium. It loads Roboto and Roboto Slab from Google Fonts, so it needs network access. Set `CHROMIUM_PATH` to use an installed Chromium instead of the one Playwright downloads:

```bash
.venv-artifacts/bin/python -m playwright install chromium
.venv-artifacts/bin/python scripts/render_style_guide.py
```

## Surface HD views

`render_views.py` renders the [HD views](../surface/views/README.md) to PNG previews: the desktop set at 1440 px in `surface/views/desktop/`, the mobile set at 390 px in `surface/views/mobile/`, the delete and clear dialog states and the mobile menu state, and `surface/views/mobile-gallery-iphone.png`, the phone-frame overview built from `mobile.html`. It also renders `surface/corrected-views/corrected-mobile-gallery.png`, the same overview for the [corrected views](../surface/corrected-views/README.md); the screens in that folder are exported from Figma at 2x, not rendered by the script. Like the style guide renderer, it needs Playwright, Chromium and network access for Google Fonts, and it accepts `CHROMIUM_PATH`:

```bash
.venv-artifacts/bin/python scripts/render_views.py
```
