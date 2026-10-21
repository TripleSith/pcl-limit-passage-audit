# -*- coding: utf-8 -*-
"""Audita colisiones de basename usando UNA llamada al arbol recursivo del repo; descarga por raw (sin limite de API)."""
import json, urllib.request, os, collections, subprocess
os.chdir('C:/xampp/htdocs/NSatack/fuentes/openai-math')
RAW = 'https://raw.githubusercontent.com/openai/math/main/'
if not os.path.exists('tree-main.json'):
    urllib.request.urlretrieve('https://api.github.com/repos/openai/math/git/trees/main?recursive=1', 'tree-main.json')
tree = json.load(open('tree-main.json', encoding='utf-8'))
print('truncated:', tree.get('truncated'), 'entries:', len(tree['tree']))
paths = [t['path'] for t in tree['tree'] if t['type'] == 'blob']
fams = json.load(open('families.json', encoding='utf-8'))
targets = {}
for n in ('366', '377', '375', '225', '226', '268', '154'):
    ps = fams[n]['papers']
    for i, p in enumerate(ps):
        out = 'src/' + n if len(ps) == 1 else f'src/{n}_{i+1}'
        targets[out] = os.path.dirname(p['path'])
targets.update({
 'src/233_prev': 'preprints/The-joint-scaling-limit-of-critical-Ashkin-Teller-currents-September-25-2026',
 'src/233_cur': 'preprints/The-joint-scaling-limit-of-critical-Ashkin-Teller-currents-October-6-2026',
 'src/232a_prev': 'preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-September-25-2026',
 'src/232a_cur': 'preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-October-6-2026',
 'src/232b_prev': 'preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-September-25-2026',
 'src/232b_cur': 'preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026',
 'src/376_prev': 'preprints/Incompressible-Box-Transport-and-Finite-Computation-September-27-2026',
 'src/376_cur': 'preprints/Incompressible-Box-Transport-and-Finite-Computation-October-6-2026',
 'src/376_11': 'preprints/Universal-Computation-with-Eventually-Stationary-Navier-Stokes-Forcing-September-27-2026',
 'src/taming_prev': 'preprints/Taming-implies-compatibility-on-four-manifolds-September-23-2026',
 'src/taming_cur': 'preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026',
})
for out, d in targets.items():
    texs = [p for p in paths if p.startswith(d + '/build/') and p.endswith('.tex')]
    names = collections.Counter(os.path.basename(p) for p in texs)
    dups = [n for n, c in names.items() if c > 1]
    extra = sorted({p[len(d)+1:].split('/')[0] for p in paths if p.startswith(d + '/') and not p.startswith(d + '/build/')})
    local = set(f for f in os.listdir(out) if f.endswith('.tex')) if os.path.isdir(out) else set()
    missing = [os.path.basename(p) for p in texs if os.path.basename(p) not in local]
    print(f'{out}: {len(texs)} tex en repo; dups={dups}; faltan localmente={missing}; fuera de build={extra}')
# verification/ de 268 por raw
for i in (0, 1):
    d = os.path.dirname(fams['268']['papers'][i]['path'])
    vf = [p for p in paths if p.startswith(d + '/verification/')]
    out = f'src/268_{i+1}/verification'
    if vf:
        os.makedirs(out, exist_ok=True)
        for p in vf:
            dst = os.path.join(out, p.split('/verification/')[1].replace('/', '__'))
            if not os.path.exists(dst):
                try: urllib.request.urlretrieve(RAW + p.replace(' ', '%20'), dst)
                except Exception as e: print('ERR', p, e)
        print(f'268_{i+1} verification: {len(vf)} archivos ->', sorted(os.listdir(out))[:12])
    else:
        print(f'268_{i+1}: sin verification/')
