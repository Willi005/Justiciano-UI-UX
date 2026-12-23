"""Render the Markdown annexes to PDF with Chromium. The Markdown files are the source."""
from pathlib import Path
from urllib.parse import urljoin
import os
import re
import subprocess
import tempfile

import markdown

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'annex' / 'pdf'
CHROMIUM = os.environ.get('CHROMIUM_PATH', 'chromium')
REPOSITORY = 'https://github.com/Willi005/Justiciano-UI-UX/blob/main/'
SOURCES = ['annex/ai-usage-log.md', 'human-ai/hai-audit.md', 'human-ai/evaluation-plan.md']

STYLE = '''
@page { size: A4; margin: 17mm 15mm }
body { font: 10pt/1.5 Roboto, Arial, sans-serif; color: #111; margin: 0 }
h1, h2, h3 { font-family: "Roboto Slab", Georgia, serif; font-weight: 500; line-height: 1.25; break-after: avoid }
h1 { font-size: 23pt; margin: 0 0 10pt } h2 { font-size: 15pt; margin: 20pt 0 6pt } h3 { font-size: 12pt; margin: 14pt 0 4pt }
a { color: #0a5fa8 } code { font-size: 8.5pt; overflow-wrap: anywhere }
blockquote { margin: 10pt 0; padding: 2pt 12pt; border-left: 3pt solid #006fb3; background: #f3f7fa }
table { border-collapse: collapse; width: calc(100% - 1pt); font-size: 8.5pt; line-height: 1.4; margin: 8pt 0 }
th, td { border: .6pt solid #b8c2cc; padding: 4pt 5pt; text-align: left; vertical-align: top }
th { background: #eef3f7 } tr { break-inside: avoid } thead { display: table-header-group }
'''


def github_slug(text, _separator):
    return re.sub(r'[^\w\- ]', '', text.strip().lower()).replace(' ', '-')


def render(source):
    path = ROOT / source
    body = markdown.markdown(path.read_text(), extensions=['tables', 'fenced_code', 'toc'],
                             extension_configs={'toc': {'slugify': github_slug}})
    # Relative links only work inside the repository, so in the PDF they point to GitHub.
    body = re.sub(r'href="(?!https?:|#|mailto:)([^"]+)"',
                  lambda m: f'href="{urljoin(REPOSITORY + source, m[1])}"', body)
    fonts = 'https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,400;0,700;1,400&family=Roboto+Slab:wght@500&display=block'
    page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Justiciano: {path.stem}</title>'
            f'<link rel="stylesheet" href="{fonts}"><style>{STYLE}</style></head><body>{body}</body></html>')
    OUTPUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        html = Path(folder) / 'page.html'
        html.write_text(page)
        subprocess.run([CHROMIUM, '--headless', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                        f'--user-data-dir={folder}/profile', f'--print-to-pdf={OUTPUT / (path.stem + ".pdf")}',
                        html.as_uri()], check=True, capture_output=True)


if __name__ == '__main__':
    for item in SOURCES:
        render(item)
