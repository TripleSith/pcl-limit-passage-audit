# -*- coding: utf-8 -*-
import json, urllib.request, os, re, sys
os.chdir('C:/xampp/htdocs/NSatack/fuentes/openai-math')
fams = json.load(open('families.json', encoding='utf-8'))
wanted = sys.argv[1:] or ['366', '377', '375']

def fetch_dir(d, out):
    items = json.load(urllib.request.urlopen('https://api.github.com/repos/openai/math/contents/' + d.replace(' ', '%20')))
    for it in items:
        if it['type'] == 'dir':
            fetch_dir(it['path'], out)
        elif it['name'].endswith(('.tex', '.bib', '.bbl', '.sty', '.cls')):
            os.makedirs(out, exist_ok=True)
            dst = os.path.join(out, it['name'])
            if not os.path.exists(dst):
                urllib.request.urlretrieve(it['download_url'], dst)

inc_re = re.compile(r'\\(?:input|include|subfile)\{([^}]+)\}')
for n in wanted:
    for i, p in enumerate(fams[n]['papers']):
        out = 'src/' + n if len(fams[n]['papers']) == 1 else 'src/' + n + '_' + str(i + 1)
        d = os.path.dirname(p['path']) + '/build'
        try:
            fetch_dir(d, out)
        except Exception as e:
            print(n, 'ERR', e); continue
        files = sorted(f for f in os.listdir(out) if f.endswith('.tex'))
        main = [f for f in files if f in ('main.tex', 'paper.tex', 'article.tex', 'manuscript.tex')] or files[:1]
        order = []
        if main:
            m = open(os.path.join(out, main[0]), encoding='utf-8', errors='ignore').read()
            for inc in inc_re.findall(m):
                base = os.path.basename(inc)
                base = base if base.endswith('.tex') else base + '.tex'
                if base in files and base not in order and base not in main:
                    order.append(base)
        rest = [f for f in files if f not in order and f not in main]
        seq = main + order + rest
        with open(os.path.join(out, 'ALL.tex'), 'w', encoding='utf-8') as fh:
            for f in seq:
                fh.write('\n%%%%%%%%%% FILE: ' + f + ' %%%%%%%%%%\n')
                fh.write(open(os.path.join(out, f), encoding='utf-8', errors='ignore').read())
        nlines = sum(1 for _ in open(os.path.join(out, 'ALL.tex'), encoding='utf-8'))
        print(n, out, 'files:', seq, '-> ALL.tex lines:', nlines)
