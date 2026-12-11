"""Builds the board's demo data from the demo CSV files.

Reads demo/es/directorio/datos/*.csv and demo/en/directory/data/*.csv (columns exactly as
templates/storage.md) and writes, next to this script:

  tablero-demo.es.json, tablero-demo.en.json
      {"tabs": {"<tab key>": [[headers...], [row]...]}}, the same shape as get_values results.
  tablero-config.demo.es.json, tablero-config.demo.en.json
      a demo configuration for the page (mode demo, today = demo-today, tab names and states
      from templates/vocabulary.md), ready to publish as tablero-config.json.

Usage:
    python tablero/build-demo.py [package-root] [output-dir]

Defaults: the package root is the folder above this script; the output dir is this script's folder.
A missing CSV is reported and its tab is left out (the page shows it empty).
"""
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)
OUT = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else HERE

SETS = {
    'es': {
        'data': os.path.join('demo', 'es', 'directorio', 'datos'),
        'company': os.path.join('demo', 'es', 'directorio', '_config', 'empresa.md'),
        'design': os.path.join('demo', 'es', 'directorio', '_config', 'diseno.md'),
        'claude': os.path.join('demo', 'es', 'directorio', 'CLAUDE.md'),
        'files': {'freelancers': 'freelancers', 'certificaciones': 'certifications',
                  'producciones': 'productions', 'candidatos': 'candidates',
                  'propuestas': 'proposals', 'uso': 'usage', 'estado': 'state'},
        'directory': 'Faro Norte Producciones',
    },
    'en': {
        'data': os.path.join('demo', 'en', 'directory', 'data'),
        'company': os.path.join('demo', 'en', 'directory', '_config', 'company.md'),
        'design': os.path.join('demo', 'en', 'directory', '_config', 'design.md'),
        'claude': os.path.join('demo', 'en', 'directory', 'CLAUDE.md'),
        'files': {'freelancers': 'freelancers', 'certifications': 'certifications',
                  'productions': 'productions', 'candidates': 'candidates',
                  'proposals': 'proposals', 'usage': 'usage', 'state': 'state'},
        'directory': 'North Beacon Productions',
    },
}
TAB_KEYS = ['freelancers', 'certifications', 'productions', 'candidates', 'proposals', 'usage', 'state']
STATE_KEYS = ['stageToStaff', 'stageProposed', 'stageApproved', 'stageConfirmed', 'stageInProduction',
              'stageClosed', 'stageUnfilled', 'decisionProposed', 'decisionApproved', 'decisionDiscarded',
              'proposalPending', 'proposalApproved', 'proposalDiscarded', 'resultGood', 'resultNoChange',
              'resultFailed', 'usageQuestion', 'usageSweep', 'usageAudit', 'usageBrief', 'usageRequestOpen',
              'usageRequestUpdate', 'usageRequestClose', 'usageCard', 'usageSetup', 'usageFailure', 'usageBoard',
              'runWeekly', 'runLog', 'runSession']
DASHES = ('\u2014', '\u2013')


def kebab(name):
    return re.sub(r'([A-Z])', lambda m: '-' + m.group(1).lower(), name)


def vocabulary():
    """{key: (es, en)} from the dictionary table of templates/vocabulary.md."""
    path = os.path.join(ROOT, 'templates', 'vocabulary.md')
    out = {}
    if not os.path.exists(path):
        print('warning: no vocabulary at', path, '(states and tab names left to the page defaults)')
        return out
    rx = re.compile(r'^\|\s*`([a-z0-9-]+)`\s*\|\s*`([^`]*)`\s*\|\s*`([^`]*)`\s*\|')
    for line in open(path, encoding='utf-8'):
        m = rx.match(line)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3))
    return out


def timezone(path):
    try:
        text = open(path, encoding='utf-8').read()
    except OSError:
        return 'UTC'
    m = re.search(r'\b([A-Z][a-z]+(?:_[A-Z][a-z]+)*/[A-Z][A-Za-z_]+)\b', text)
    return m.group(1) if m else 'UTC'


def design(path):
    """The tokens of the demo's design file: the first fenced json block. None when there is none."""
    try:
        text = open(path, encoding='utf-8').read()
    except OSError:
        print('warning: no design file', path, '(the page uses its neutral theme)')
        return None
    m = re.search(r'```json\s*(\{.*?\})\s*```', text, re.S)
    if not m:
        print('warning: no json block in', path)
        return None
    return json.loads(m.group(1))


def directory_name(path, fallback):
    try:
        for line in open(path, encoding='utf-8'):
            if line.startswith('# '):
                return line[2:].strip()
    except OSError:
        pass
    return fallback


def read_csv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        rows = [[c.strip() for c in r] for r in csv.reader(f)]
    rows = [r for r in rows if any(c for c in r)]
    for r in rows:
        for c in r:
            if any(d in c for d in DASHES):
                print('warning: em or en dash in', os.path.basename(path), ':', c[:60])
    return rows


def main():
    vocab = vocabulary()
    li = {'es': 0, 'en': 1}
    for lang, spec in SETS.items():
        folder = os.path.join(ROOT, spec['data'])
        tabs = {}
        if not os.path.isdir(folder):
            print('warning: no demo data folder', folder)
        else:
            for name in sorted(os.listdir(folder)):
                base, ext = os.path.splitext(name)
                if ext.lower() != '.csv':
                    continue
                key = spec['files'].get(base)
                if not key:
                    print('warning: unknown file skipped', os.path.join(folder, name))
                    continue
                tabs[key] = read_csv(os.path.join(folder, name))
        for k in TAB_KEYS:
            if k not in tabs:
                print('warning: %s demo has no %s CSV' % (lang, k))
        demo_path = os.path.join(OUT, 'tablero-demo.%s.json' % lang)
        with open(demo_path, 'w', encoding='utf-8', newline='\n') as f:
            json.dump({'tabs': tabs}, f, ensure_ascii=False, indent=1)
        print('ok', demo_path, {k: max(len(v) - 1, 0) for k, v in tabs.items()})

        states = {}
        for k in STATE_KEYS:
            v = vocab.get(kebab(k))
            if v:
                states[k] = v[li[lang]]
            else:
                print('warning: vocabulary has no', kebab(k))
        tab_names = {}
        for k in TAB_KEYS:
            v = vocab.get('tab-' + k)
            if v:
                tab_names[k] = v[li[lang]].split('#', 1)[-1]
        today = vocab.get('demo-today', ('', ''))[li[lang]]
        company = os.path.join(ROOT, spec['company'])
        cfg = {
            'lang': lang,
            'directory': directory_name(os.path.join(ROOT, spec['claude']), spec['directory']),
            'mode': 'demo',
            'today': today,
            'timezone': timezone(company),
            'spreadsheetId': '',
            'tabs': tab_names,
            'states': states,
            'links': {'brief': ''},
        }
        tokens = design(os.path.join(ROOT, spec['design']))
        if tokens:
            cfg['design'] = tokens
        cfg_path = os.path.join(OUT, 'tablero-config.demo.%s.json' % lang)
        with open(cfg_path, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(cfg, f, ensure_ascii=False, indent=1)
        print('ok', cfg_path)


if __name__ == '__main__':
    main()
