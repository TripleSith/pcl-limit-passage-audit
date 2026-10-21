# -*- coding: utf-8 -*-
"""Descarga ediciones previa y actual de manuscritos reparados de openai/math, concatena fuentes
y resume el diff (verdad de referencia para el integrador; NO para los lectores)."""
import json, urllib.request, os, re, difflib, subprocess
os.chdir('C:/xampp/htdocs/NSatack/fuentes/openai-math')
PAIRS = {
 '233': ('preprints/The-joint-scaling-limit-of-critical-Ashkin-Teller-currents-September-25-2026',
         'preprints/The-joint-scaling-limit-of-critical-Ashkin-Teller-currents-October-6-2026'),
 '232a': ('preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-September-25-2026',
          'preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-October-6-2026'),
 '232b': ('preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-September-25-2026',
          'preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026'),
 '376': ('preprints/Incompressible-Box-Transport-and-Finite-Computation-September-27-2026',
         'preprints/Incompressible-Box-Transport-and-Finite-Computation-October-6-2026'),
}
API = 'https://api.github.com/repos/openai/math/contents/'
inc_re = re.compile(r'\\(?:input|include|subfile)\{([^}]+)\}')

def listing(d):
    return json.load(urllib.request.urlopen(API + d.replace(' ', '%20')))

def fetch_dir(d, out):
    for it in listing(d):
        if it['type'] == 'dir':
            fetch_dir(it['path'], out)
        elif it['name'].endswith(('.tex', '.bib', '.bbl', '.sty', '.cls', '.pdf')):
            os.makedirs(out, exist_ok=True)
            dst = os.path.join(out, it['name'])
            if not os.path.exists(dst):
                urllib.request.urlretrieve(it['download_url'], dst)

def concat(out):
    files = sorted(f for f in os.listdir(out) if f.endswith('.tex'))
    main = [f for f in files if f in ('main.tex', 'paper.tex', 'article.tex', 'manuscript.tex')] or files[:1]
    order = []
    if main:
        m = open(os.path.join(out, main[0]), encoding='utf-8', errors='ignore').read()
        for inc in inc_re.findall(m):
            base = os.path.basename(inc); base = base if base.endswith('.tex') else base + '.tex'
            if base in files and base not in order and base not in main: order.append(base)
    rest = [f for f in files if f not in order and f not in main]
    seq = main + order + rest
    with open(os.path.join(out, 'ALL.tex'), 'w', encoding='utf-8') as fh:
        for f in seq:
            fh.write('\n%%%%%%%%%% FILE: ' + f + ' %%%%%%%%%%\n')
            fh.write(open(os.path.join(out, f), encoding='utf-8', errors='ignore').read())
    return seq, sum(1 for _ in open(os.path.join(out, 'ALL.tex'), encoding='utf-8'))

def words(p):
    s = open(p, encoding='utf-8', errors='ignore').read()
    s = re.sub(r'%.*', '', s)
    return re.findall(r"[A-Za-z][A-Za-z'\-]+", s)

for key, (prev, cur) in PAIRS.items():
    for tag, d in (('prev', prev), ('cur', cur)):
        out = f'src/{key}_{tag}'
        try:
            fetch_dir(d, out)
        except Exception as e:
            print(key, tag, 'ERR', e); continue
        # pdf also at top level of the preprint dir
        for it in listing(d):
            if it['type'] == 'file' and it['name'].endswith('.pdf'):
                dst = os.path.join(out, it['name'])
                if not os.path.exists(dst): urllib.request.urlretrieve(it['download_url'], dst)
        seq, n = concat(out)
        print(key, tag, seq, 'lines', n)
    a = words(f'src/{key}_prev/ALL.tex'); b = words(f'src/{key}_cur/ALL.tex')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    with open(f'src/{key}_DIFF-integrador.md', 'w', encoding='utf-8') as fh:
        fh.write(f'# Diff prev->cur {key} (SOLO INTEGRADOR)\n\n')
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal' or (i2 - i1) + (j2 - j1) < 12: continue
            fh.write(f'## {tag} prev[{i1}:{i2}] cur[{j1}:{j2}]\n')
            fh.write('PREV: ' + ' '.join(a[i1:i2])[:1500] + '\n\nCUR: ' + ' '.join(b[j1:j2])[:1500] + '\n\n')
    print(key, 'diff written; prev words', len(a), 'cur words', len(b))
