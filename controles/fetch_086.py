# -*- coding: utf-8 -*-
import json, os, re, urllib.request, subprocess
os.chdir('C:/xampp/htdocs/NSatack/fuentes/openai-math')
fams = json.load(open('families.json', encoding='utf-8'))
f = fams['086']
paths = [l.strip() for l in open('tree-paths.txt', encoding='utf-8') if l.strip()]
RAW = 'https://raw.githubusercontent.com/openai/math/main/'
inc_re = re.compile(r'\\(?:input|include|subfile)\{([^}]+)\}')
for i, p in enumerate(f['papers']):
    d = os.path.dirname(p['path']); out = 'src/086'
    os.makedirs(out, exist_ok=True)
    files = [q for q in paths if q.startswith(d + '/build/') and q.endswith(('.tex', '.bib', '.bbl'))]
    for q in files:
        dst = os.path.join(out, q.split('/build/')[1].replace('/', '__'))
        if not os.path.exists(dst): urllib.request.urlretrieve(RAW + q.replace(' ', '%20'), dst)
    pdfdst = os.path.join(out, 'paper.pdf')
    if not os.path.exists(pdfdst): urllib.request.urlretrieve(RAW + p['path'].replace(' ', '%20'), pdfdst)
    subprocess.run(['pdftotext', '-layout', pdfdst, os.path.join(out, 'PDF.txt')])
    texs = sorted(x for x in os.listdir(out) if x.endswith('.tex'))
    mains = [x for x in texs if x in ('main.tex', 'paper.tex', 'article.tex', 'manuscript.tex')] or texs[:1]
    m = open(os.path.join(out, mains[0]), encoding='utf-8', errors='ignore').read()
    order = []
    for inc in inc_re.findall(m):
        c = (inc if inc.endswith('.tex') else inc + '.tex').replace('/', '__')
        if c in texs and c not in order and c not in mains: order.append(c)
    seq = mains + order + [x for x in texs if x not in order and x not in mains]
    with open(os.path.join(out, 'ALL.tex'), 'w', encoding='utf-8') as fh:
        for x in seq:
            fh.write('\n%%%%%%%%%% FILE: ' + x + ' %%%%%%%%%%\n' + open(os.path.join(out, x), encoding='utf-8', errors='ignore').read())
    n = sum(1 for _ in open(os.path.join(out, 'ALL.tex'), encoding='utf-8'))
    extra = sorted({q[len(d) + 1:].split('/')[0] for q in paths if q.startswith(d + '/') and not q.startswith(d + '/build/')})
    print(out, 'tex:', seq, 'ALL.tex lines', n, 'PDF.txt lines', sum(1 for _ in open(os.path.join(out, 'PDF.txt'), encoding='utf-8', errors='ignore')), 'fuera de build:', extra)
    for k, l in enumerate(open(os.path.join(out, 'ALL.tex'), encoding='utf-8')):
        if l.startswith('%%%%%%%%%% FILE:'): print('   ', k + 1, l.strip()[16:-11])
