# -*- coding: utf-8 -*-
"""Descarga fuentes+PDF de directorios concretos de openai/math y concatena ALL.tex; diff prev->cur para Taming."""
import json, urllib.request, os, re, difflib, subprocess
os.chdir('C:/xampp/htdocs/NSatack/fuentes/openai-math')
API = 'https://api.github.com/repos/openai/math/contents/'
RAW = 'https://raw.githubusercontent.com/openai/math/main/'
DIRS = {
 '376_11': 'preprints/Universal-Computation-with-Eventually-Stationary-Navier-Stokes-Forcing-September-27-2026',
 'weil_withdrawn': 'preprints/Algebraicity-of-Weil-classes-on-split-abelian-eightfolds-September-18-2026',
 'taming_prev': 'preprints/Taming-implies-compatibility-on-four-manifolds-September-23-2026',
 'taming_cur': 'preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026',
}
inc_re = re.compile(r'\\(?:input|include|subfile)\{([^}]+)\}')

def listing(d):
    return json.load(urllib.request.urlopen(API + d.replace(' ', '%20')))

def fetch_dir(d, out):
    for it in listing(d):
        if it['type'] == 'dir':
            fetch_dir(it['path'], out)
        elif it['name'].endswith(('.tex', '.bib', '.bbl', '.sty', '.cls', '.pdf', '.md')):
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

for key, d in DIRS.items():
    out = 'src/' + key
    try:
        fetch_dir(d, out)
    except Exception as e:
        print(key, 'ERR', e); continue
    seq, n = concat(out)
    pdfs = [f for f in os.listdir(out) if f.endswith('.pdf')]
    if pdfs:
        subprocess.run(['pdftotext', '-layout', os.path.join(out, pdfs[0]), os.path.join(out, 'PDF.txt')])
    print(key, seq, 'lines', n, 'pdf', pdfs)
    rd = os.path.join(out, 'README.md')
    if os.path.exists(rd):
        print('  README:', open(rd, encoding='utf-8', errors='ignore').read()[:600].replace('\n', ' | '))

a = words('src/taming_prev/ALL.tex'); b = words('src/taming_cur/ALL.tex')
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
with open('src/taming_DIFF-integrador.md', 'w', encoding='utf-8') as fh:
    fh.write('# Diff prev->cur Taming (SOLO INTEGRADOR)\n\n')
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal' or (i2 - i1) + (j2 - j1) < 12: continue
        fh.write(f'## {tag} prev[{i1}:{i2}] cur[{j1}:{j2}]\n')
        fh.write('PREV: ' + ' '.join(a[i1:i2])[:1200] + '\n\nCUR: ' + ' '.join(b[j1:j2])[:1200] + '\n\n')
print('taming diff written; prev words', len(a), 'cur words', len(b))
