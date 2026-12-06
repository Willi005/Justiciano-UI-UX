"""Generate the navigation flow diagram from the high-fidelity views."""
from pathlib import Path
from html import escape
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'structure'
FONT_STACK = 'Liberation Sans, Arial, sans-serif'
INK = '#1F2933'
MUTED = '#6B7A85'
LINE = '#9AA7B0'
STAGE = '#0F6CBD'
SECTION, SCREEN, STEP = '#FFD12E', '#E2CCFF', '#FFC7C2'

WIDTH, HEIGHT = 1880, 1360
BOX_WIDTH, BOX_HEIGHT, GAP = 250, 52, 32
ROW = BOX_HEIGHT + GAP
SECTION_TOP, CHAIN_TOP = 150, 300
COLUMNS = {'main': 260, 'settlement': 720, 'case': 1060, 'profile': 1400, 'privacy': 1720}

# Sections of the tab bar (mobile) and sidebar (desktop): (key, label, center, width).
SECTIONS = [
    ('assistant', 'My assistant', 490, 710),
    ('case', 'My case', 1060, BOX_WIDTH),
    ('profile', 'My work profile', 1400, BOX_WIDTH),
    ('privacy', 'Privacy and data', 1720, BOX_WIDTH),
]

# Scope label written above each column, from the scope delimitation in the main README.
FLOWS = {
    'main': 'Main flow',
    'settlement': 'Secondary flow 1: settlement analysis',
    'case': 'Secondary flow 2: case tracking',
    'profile': 'Supporting view',
    'privacy': 'Supporting view',
}

# Each chain reads top to bottom from its first row: (row, label, fill, journey stage or None).
# Labels follow the HD views; stages follow William's Customer Journey.
CHAINS = {
    'main': [
        (0, 'My assistant', SCREEN, 'Search'),
        (1, 'Choose a topic or ask', STEP, None),
        (2, 'Conversation', SCREEN, 'Verification'),
        (3, 'Read the cited answer', STEP, None),
        (4, 'Check confidence and limits', STEP, None),
        (5, 'Referral to the Labor Dir.', SCREEN, 'Guidance'),
        (6, 'Review the case summary', STEP, None),
        (7, 'Gather documents, pick channel', STEP, None),
        (8, 'Start tracking my case', STEP, None),
    ],
    'settlement': [
        (0, 'Settlement: document', SCREEN, None),
        (1, 'Settlement: your data', SCREEN, None),
        (2, 'Settlement: result', SCREEN, None),
        (3, 'Compare offered and possible', STEP, None),
        (4, 'Take it to the Labor Dir.', STEP, None),
        (5, 'Save the case summary', STEP, None),
    ],
    'case': [
        (8, 'Case tracking', SCREEN, 'Follow-up'),
        (9, 'See the legal deadline', STEP, None),
        (10, 'Follow the timeline', STEP, None),
        (11, 'Update status or reminder', STEP, None),
    ],
    'profile': [
        (0, 'Work history form', SCREEN, 'Verification'),
        (1, 'Fill in the sections', STEP, None),
        (2, 'Save or clear the profile', STEP, None),
    ],
    'privacy': [
        (0, 'Privacy policy', SCREEN, None),
        (1, 'Read the summary', STEP, None),
        (2, 'Switch session history', STEP, None),
        (3, 'Delete all data (confirm)', STEP, None),
    ],
}


def top_of(row):
    return CHAIN_TOP + row * ROW


def middle_of(row):
    return top_of(row) + BOX_HEIGHT / 2


def text(x, y, label, size=15, weight='600', fill=INK, anchor='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT_STACK}" '
            f'font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(label)}</text>')


def box(center, top, label, fill, width=BOX_WIDTH):
    return (f'<rect x="{center - width / 2}" y="{top}" width="{width}" height="{BOX_HEIGHT}" rx="3" fill="{fill}"/>'
            + text(center, top + BOX_HEIGHT / 2 + 5.5, label))


def stage_tag(left, top, label):
    """A journey stage pill sitting in the gap above the top left corner of a box."""
    width = 14 + 7.6 * len(label)
    return (f'<rect x="{left}" y="{top - 25}" width="{width}" height="20" rx="10" fill="#FFFFFF" '
            f'stroke="{STAGE}" stroke-width="1.5"/>'
            + text(left + width / 2, top - 10.5, label, size=12.5, weight='600', fill=STAGE))


def connector(path, arrow=True, dashed=False):
    marker = ' marker-end="url(#arrow)"' if arrow else ''
    dash = ' stroke-dasharray="6 4"' if dashed else ''
    return f'<path d="{path}" fill="none" stroke="{LINE}" stroke-width="2"{dash}{marker}/>'


def legend(top):
    items = [(SECTION, 'Main section (tab or sidebar item)'), (SCREEN, 'Screen (HD view)'),
             (STEP, 'Step or action'), (None, 'Customer Journey stage')]
    widths = [300, 190, 170, 220]
    x = (WIDTH - sum(widths)) / 2
    parts = []
    for (fill, label), width in zip(items, widths):
        if fill:
            parts.append(f'<rect x="{x}" y="{top}" width="22" height="14" rx="2" fill="{fill}"/>')
        else:
            parts.append(f'<rect x="{x}" y="{top}" width="22" height="14" rx="7" fill="#FFFFFF" '
                         f'stroke="{STAGE}" stroke-width="1.5"/>')
        parts.append(text(x + 32, top + 12, label, size=14, weight='400', fill=MUTED, anchor='start'))
        x += width
    return ''.join(parts)


def build_svg():
    half = BOX_WIDTH / 2
    onboarding_x = 1060
    parts = [f'<rect width="{WIDTH}" height="{HEIGHT}" fill="#FFFFFF"/>',
             box(onboarding_x, 30, 'Onboarding', SECTION, width=300),
             stage_tag(onboarding_x - 150, 30, 'Search')]

    for _, label, center, width in SECTIONS:
        parts.append(box(center, SECTION_TOP, label, SECTION, width=width))

    # Onboarding opens the assistant ("Iniciar una consulta") and links every section in its header.
    rail = 118
    parts.append(connector(f'M{onboarding_x} 86 V{SECTION_TOP}'))
    for _, _, center, _ in SECTIONS:
        if center == onboarding_x:
            continue
        side = 1 if center > onboarding_x else -1
        parts.append(connector(f'M{onboarding_x} 86 V{rail - 14} Q{onboarding_x} {rail} {onboarding_x + side * 14} {rail} '
                               f'H{center - side * 14} Q{center} {rail} {center} {rail + 14} V{SECTION_TOP}'))

    # The lines between sections stand for the tab bar on mobile and the sidebar on desktop.
    edges = [(center - width / 2, center + width / 2) for _, _, center, width in SECTIONS]
    for (_, end), (start, _) in zip(edges, edges[1:]):
        parts.append(connector(f'M{end} {SECTION_TOP + 28} H{start}', arrow=False))
        parts.append(text((end + start) / 2, SECTION_TOP + 18, 'tabs', size=12.5, weight='400', fill=MUTED))


    for key, items in CHAINS.items():
        center = COLUMNS[key]
        if key != 'settlement':
            parts.append(connector(f'M{center} {SECTION_TOP + BOX_HEIGHT} V{top_of(items[0][0])}'))
        for index, (row, label, fill, stage) in enumerate(items):
            parts.append(box(center, top_of(row), label, fill))
            if stage:
                parts.append(stage_tag(center - half, top_of(row), stage))
            if index < len(items) - 1:
                parts.append(connector(f'M{center} {top_of(row) + BOX_HEIGHT} V{top_of(row) + ROW}'))

    main, settle, case = COLUMNS['main'], COLUMNS['settlement'], COLUMNS['case']
    # The Finiquito topic opens the settlement analysis.
    parts.append(connector(f'M{main + half} {middle_of(1)} H{main + half + 20} Q{main + half + 34} {middle_of(1)} '
                           f'{main + half + 34} {middle_of(1) - 14} V{middle_of(0) + 14} Q{main + half + 34} {middle_of(0)} '
                           f'{main + half + 48} {middle_of(0)} H{settle - half}'))
    parts.append(text(main + half + 40, middle_of(0) - 30, 'Finiquito topic', size=12.5, weight='400', fill=MUTED))
    # The conversation offers "Analizar mi finiquito" when the worker doubts the amounts.
    parts.append(connector(f'M{main + half} {middle_of(2)} H{main + half + 48} Q{main + half + 62} {middle_of(2)} '
                           f'{main + half + 62} {middle_of(2) - 14} V{middle_of(0) + 14} Q{main + half + 62} {middle_of(0)} '
                           f'{main + half + 76} {middle_of(0)}', arrow=False, dashed=True))
    parts.append(text(main + half + 72, middle_of(2) - 8, 'Analyze my settlement', size=12.5, weight='400', fill=MUTED,
                      anchor='start'))
    # "Llevar a la Dirección del Trabajo" joins the main flow at the referral.
    parts.append(connector(f'M{settle - half} {middle_of(4)} H{settle - half - 30} Q{settle - half - 44} {middle_of(4)} '
                           f'{settle - half - 44} {middle_of(4) + 14} V{middle_of(5) - 14} Q{settle - half - 44} {middle_of(5)} '
                           f'{settle - half - 58} {middle_of(5)} H{main + half}'))
    # "Guardar resumen del caso" and "Seguir mi caso" open case tracking.
    parts.append(connector(f'M{settle + half} {middle_of(5)} H{case - 44} Q{case - 30} {middle_of(5)} {case - 30} '
                           f'{middle_of(5) + 14} V{top_of(8)}'))
    parts.append(connector(f'M{main + half} {middle_of(8)} H{case - half}'))
    parts.append(text((main + half + case - half) / 2, middle_of(8) - 10, 'Seguir mi caso', size=12.5, weight='400',
                      fill=MUTED))

    # Scope labels sit on a white band so the section connectors pass behind them.
    for key, label in FLOWS.items():
        width = 7.4 * len(label) + 16
        parts.append(f'<rect x="{COLUMNS[key] - width / 2}" y="{CHAIN_TOP - 62}" width="{width}" height="26" fill="#FFFFFF"/>')
        parts.append(text(COLUMNS[key], CHAIN_TOP - 44, label, size=13.5, weight='700', fill=MUTED))

    parts.append(legend(HEIGHT - 52))
    description = ('Navigation structure of Justiciano. The onboarding page leads to four sections, My assistant, '
                   'My case, My work profile and Privacy and data, linked by the tab bar on mobile and the sidebar on '
                   'desktop. The main flow goes from a consultation to a cited answer and a referral to the Labor '
                   'Directorate. The settlement analysis and case tracking are secondary flows.')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="{description}">'
            f'<title>Justiciano navigation flow</title>'
            f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="#8C99A3"/></marker></defs>'
            + ''.join(parts) + '</svg>')


if __name__ == '__main__':
    OUTPUT.mkdir(exist_ok=True)
    svg = build_svg()
    (OUTPUT / 'navigation-flow.svg').write_text(svg + '\n')
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(OUTPUT / 'navigation-flow.png'), scale=2)
    print('Generated the navigation flow diagram (SVG/PNG).')
