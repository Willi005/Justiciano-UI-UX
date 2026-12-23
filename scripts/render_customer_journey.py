"""Render Joseph's Customer Journey to PDF and PNG with Chromium and Poppler."""
from html import escape
from pathlib import Path
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'scope' / 'customer-journey'
CHROMIUM = os.environ.get('CHROMIUM_PATH', 'chromium')
WIDTH, HEIGHT = 1290, 1400
LEFT, RIGHT, TOP, BOTTOM = 92, 1248, 284, 720
STAGES = ['Search', 'Verification', 'Guidance', 'Follow-up']
COLUMN, GAP = 280, 12

# (emotion, emoji, action, distance from the top of the chart, label below (1) or above (-1), label shift)
ACTIONS = [
    ('Worried', '😟', 'Receives the settlement', 250, -1, 0),
    ('Confused', '😕', 'Asks a former coworker', 290, -1, 0),
    ('Frustrated', '😣', 'Searches online, finds conflicting answers', 340, 1, 0),
    ('Afraid', '😨', 'Is asked to sign without being sure', 368, 1, 0),
    ('Attentive', '🧐', 'Checks the data read from his document', 250, 1, 30),
    ('Relieved', '😌', 'Compares each amount and sees the limits', 150, -1, 0),
    ('Thoughtful', '🤔', 'Reviews his three options', 205, 1, 0),
    ('Focused', '🙂', 'Gathers his documents', 170, -1, 0),
    ('Prepared', '😊', 'Prepares his question', 130, -1, 0),
    ('Hopeful', '😃', 'Contacts the Labor Directorate', 95, -1, 0),
    ('Impatient', '😐', 'Waits and watches the deadline', 180, 1, 0),
    ('In control', '😎', 'Decides what to do with the settlement', 85, -1, -6),
]
KEY_ACTION = 3

ROWS = {
    'Value': [
        ['<b>Expected:</b> a clear answer about what a settlement must include',
         '<b>Proposed:</b> a short cited answer, with no account and no RUT'],
        ['<b>Expected:</b> know if the amounts are right before signing',
         '<b>Proposed:</b> each amount offered next to the one that could correspond',
         'A result shown as an estimate, with its articles and limits'],
        ['<b>Expected:</b> know what he can do, without paying a lawyer',
         '<b>Proposed:</b> three options with the same weight, and a summary for his consultation'],
        ['<b>Expected:</b> not to miss the deadline',
         '<b>Proposed:</b> the days left to claim and the next step in one place'],
    ],
    'Barriers': [
        ['Legal terms he does not understand', 'Sources that say different things', 'He cannot afford a lawyer'],
        ['He does not know which rule applies to each amount', 'He fears losing money by signing',
         'A plausible but wrong answer could push him toward a wrong decision'],
        ['He does not know which documents he needs', 'Guidance could be taken as legal advice'],
        ['Waiting for the Labor Directorate', 'The deadline keeps running', 'Papers can get lost'],
    ],
    'Opportunities': [
        ['Start from his problem, in his own words', 'Say from the start what the assistant cannot know'],
        ['Read the document for him, and let him correct it', 'Calculate with fixed rules, not with AI',
         'Say what could not be reviewed'],
        ['Give a document checklist and the free official channels', 'Never recommend signing or not signing'],
        ['Show the legal deadline and a timeline', 'Keep the case only on his device, if he asks for it'],
    ],
}


def stage_left(index):
    return LEFT + index * (COLUMN + GAP)


def build_html():
    points = [(stage_left(i // 3) + 46 + (i % 3) * 94, TOP + a[3]) for i, a in enumerate(ACTIONS)]
    path = f'M{LEFT} {points[0][1] - 12} L{points[0][0]} {points[0][1]}'
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        middle = (x0 + x1) / 2
        path += f' C{middle} {y0} {middle} {y1} {x1} {y1}'
    path += f' L{RIGHT} {points[-1][1] - 4}'
    svg, labels = [], []
    key_left = stage_left(KEY_ACTION // 3)
    svg.append(f'<rect x="{LEFT}" y="{TOP}" width="{RIGHT - LEFT}" height="{BOTTOM - TOP}" fill="#fff" stroke="#1e1b4b"/>')
    svg.append(f'<rect x="{key_left - 6}" y="{TOP + 1}" width="{COLUMN + GAP}" height="{BOTTOM - TOP - 2}" fill="#fff8e6"/>')
    for i in range(1, 4):
        svg.append(f'<path d="M{stage_left(i) - 6} {TOP} V{BOTTOM}" stroke="#d9dbea"/>')
    for x, y in points:
        svg.append(f'<path d="M{x} {y} V{BOTTOM}" stroke="#4b5563" stroke-dasharray="2 4"/>')
    svg.append(f'<path d="{path}" fill="none" stroke="#c026d3" stroke-width="2.6"/>')
    for i, ((x, y), (emotion, emoji, action, _, side, shift)) in enumerate(zip(points, ACTIONS)):
        svg.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#86198f" stroke="#fff" stroke-width="2"/>'
                   f'<text x="{x}" y="{y + 3.6}" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">{i + 1}</text>'
                   f'<text transform="translate({x - 2} {TOP - 36}) rotate(-45)" font-size="11.5" fill="#1e1b4b">{emotion}</text>')
        labels.append(f'<div class="emoji" style="left:{x - 14}px;top:{TOP - 32}px">{emoji}</div>')
        place = f'bottom:{HEIGHT - y + 16}px' if side < 0 else f'top:{y + 16}px'
        labels.append(f'<div class="action" style="left:{x - 43 + shift}px;{place}">{escape(action)}</div>')
    key_x = points[KEY_ACTION][0]
    labels.append(f'<div class="key" style="left:{key_x - 40}px;top:{TOP + 22}px">Key moment</div>')
    svg.append(f'<path d="M{key_x} {TOP + 50} V{points[KEY_ACTION][1] - 14}" stroke="#d97706" stroke-width="2"/>')
    svg.append(f'<text transform="translate({LEFT - 8} {TOP + 80}) rotate(-90)" font-size="9" fill="#6b7280">SATISFACTION</text>'
               f'<text transform="translate({LEFT - 8} {BOTTOM - 2}) rotate(-90)" font-size="9" fill="#6b7280">FRUSTRATION</text>')
    stages = ''.join(f'<div class="stage" style="left:{stage_left(i)}px">{s}</div>' for i, s in enumerate(STAGES))
    cells, titles = '', ''
    for r, (title, columns) in enumerate(ROWS.items()):
        top = 806 + r * 172
        titles += f'<div class="side" style="top:{top}px;height:160px">{title}</div>'
        for i, items in enumerate(columns):
            cells += (f'<ul style="left:{stage_left(i)}px;top:{top}px">'
                      + ''.join(f'<li>{item}</li>' for item in items) + '</ul>')
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Customer Journey · Joseph</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=block" rel="stylesheet"><style>
@page{{size:{WIDTH}px {HEIGHT}px;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{width:{WIDTH}px;height:{HEIGHT}px;background:#f7f7fc;font-family:Poppins,sans-serif;color:#1e1b4b;position:relative;overflow:hidden;-webkit-print-color-adjust:exact}}
header{{position:absolute;left:40px;top:34px}}header b{{color:#047857;font-size:12px;font-weight:600}}h1{{font-size:36px;line-height:1.25;color:#4338ca}}header p{{font-size:11.5px;color:#4b5563;line-height:1.7}}
svg,.emoji,.action,.key,.stage,.side,ul,footer{{position:absolute}}svg{{left:0;top:0}}svg text{{font-family:Poppins,sans-serif}}
.emoji{{width:28px;text-align:center;font-size:20px;line-height:26px}}.action{{width:86px;background:#e0e7ff;border-radius:3px;padding:5px 4px;font-size:9.5px;line-height:1.35;text-align:center}}
.key{{width:80px;background:#fbbf24;border-radius:3px;font-size:11px;font-weight:700;text-align:center;padding:6px 0}}
.stage{{top:744px;width:{COLUMN}px;height:42px;background:#ccfbf1;border-radius:4px;display:grid;place-items:center;font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.4px;color:#134e4a}}
.side{{left:44px;width:30px;writing-mode:vertical-rl;transform:rotate(180deg);text-align:center;line-height:30px;font-size:10.5px;font-weight:700;text-transform:uppercase;letter-spacing:.8px}}
ul{{width:{COLUMN}px;height:160px;background:#fff;border:1px solid #1e1b4b;border-radius:5px;padding:12px 14px 8px 28px;font-size:11.2px;line-height:1.5}}li{{margin-bottom:5px}}
footer{{left:{LEFT}px;top:1330px;width:{RIGHT - LEFT}px;background:#eef2ff;border:1px solid #1e1b4b;border-radius:5px;padding:9px 16px;font-size:11.5px}}footer b{{color:#047857}}</style></head><body>
<header><b>Verified AI-assisted labor rights guidance</b><h1>Customer Journey · Joseph</h1><p>Scenario: Joseph was dismissed and received a severance settlement. He needs to know if the amounts are right before signing.</p><p>Proposed journey. Emotions are hypotheses; outcomes are not guaranteed.</p></header>
<svg width="{WIDTH}" height="{HEIGHT}">{''.join(svg)}</svg>{''.join(labels)}
<div class="side" style="top:210px;height:70px">Emotions</div><div class="side" style="top:{TOP}px;height:{BOTTOM - TOP}px">Actions &amp; activities</div>{stages}{titles}{cells}
<footer><b>Key moment:</b> knowing if the amounts are right, with the law behind them and what is still unknown, before signing.</footer></body></html>'''


if __name__ == '__main__':
    pdf = OUTPUT / 'customer-journey-joseph.pdf'
    with tempfile.TemporaryDirectory() as folder:
        page = Path(folder) / 'journey.html'
        page.write_text(build_html())
        subprocess.run([CHROMIUM, '--headless', '--no-pdf-header-footer', '--virtual-time-budget=15000',
                        f'--print-to-pdf={pdf}', str(page)], check=True, stderr=subprocess.DEVNULL)
    subprocess.run(['pdftoppm', '-png', '-singlefile', '-scale-to', '2800', str(pdf), str(pdf.with_suffix(''))], check=True)
    print('Generated the Customer Journey (PDF/PNG).')
