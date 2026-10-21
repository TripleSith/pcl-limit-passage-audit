# -*- coding: utf-8 -*-
"""Localiza cada chunk del diff prev->cur en lineas/secciones de prev/ALL.tex (verdad de referencia)."""
import re, os, difflib
os.chdir('C:/xampp/htdocs/NSatack/fuentes/openai-math')
out = ['# Verdad de referencia pre-registrada (9-10-2026, antes de recibir informes)\n',
       'Solo integrador. Para cada manuscrito reparado por OpenAI el 7-10: ubicacion en la edicion PREVIA de los pasajes que la edicion actual cambia. Un lector ciego "acierta" si su registro mas dudoso cae en una de estas ubicaciones o en el lema/seccion que las contiene.\n']
NOTES = {
 '233': 'Version note: "corrects the transmission and boundary-collar arguments, replaces excursion convergence with a signed-loop-soup/GMC argument tied to the same limiting field".',
 '232a': 'Version note: "supplies the annulus proof of the circuit estimate used in the discrete argument" (nueva seccion 09-annulus.tex; en prev la estimacion de circuito se usa SIN prueba).',
 '232b': 'Version note: "derives the conditional cut and loop estimates from the companion weighted annulus circuit theorem at x=1".',
 '376': 'Version note: "supplies effective torus-projection and common-clock decay estimates, including the projected-force and pressure bounds".',
}
def words_with_lines(p):
    lines = open(p, encoding='utf-8', errors='ignore').read().split('\n')
    ws, ln = [], []
    for i, l in enumerate(lines):
        l2 = re.sub(r'%.*', '', l)
        for w in re.findall(r"[A-Za-z][A-Za-z'\-]+", l2):
            ws.append(w); ln.append(i + 1)
    return lines, ws, ln
def context(lines, lineno):
    sec = lab = fil = ''
    for j in range(lineno - 1, -1, -1):
        s = lines[j]
        if not fil and 'FILE:' in s: fil = s.strip('% ').strip()
        if not lab:
            m = re.search(r'\\label\{([^}]+)\}', s)
            if m: lab = m.group(1)
        if not sec:
            m = re.search(r'\\(?:sub)?section\{([^}]+)\}', s)
            if m: sec = m.group(1)
        if fil and lab and sec: break
    return fil, sec, lab
for key in ['233', '232a', '232b', '376']:
    lines, a, la = words_with_lines(f'src/{key}_prev/ALL.tex')
    _, b, _ = words_with_lines(f'src/{key}_cur/ALL.tex')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out.append(f'\n## {key}\n{NOTES[key]}\n')
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal' or (i2 - i1) + (j2 - j1) < 12: continue
        ln = la[min(i1, len(la) - 1)]
        fil, sec, lab = context(lines, ln)
        out.append(f'- **{tag}** prev L{ln} [{fil} | sec: {sec} | label: {lab}] prev({i2-i1} palabras) -> cur({j2-j1} palabras)\n'
                   f'  - PREV: {" ".join(a[i1:i2])[:300]}\n  - CUR: {" ".join(b[j1:j2])[:300]}\n')
open('C:/xampp/htdocs/NSatack/controles/informes/oai-prev-verdad-integrador.md', 'w', encoding='utf-8').write('\n'.join(out))
print('ok', len(out))
