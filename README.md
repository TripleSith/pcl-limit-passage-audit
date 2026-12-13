# Limit-passage audit protocol (PCL) — evaluation corpus

**Author:** Dario Giménez (independent researcher, Montevideo). **Assistance:** Claude Fable 5.1
(Anthropic); external reviews of the two mathematical notes with ChatGPT (OpenAI).
**License:** CC BY 4.0 for text, MIT for scripts. **Language of the corpus:** Spanish (this README
and the validation report are in English).

## What this is

A reading protocol for long proofs in analysis. Every passage to a limit is recorded as a tuple
R = (X_n, τ, S_n, P, label, certificate): the finite objects, the mode of convergence, the
distinguished structure (an origin, an axis, a singular point, a terminal time), the property used,
whether the property is used before (*pre*) or after (*post*) the limit, and the mechanism that
carries it across. The decision rule is narrow: an **objection** is a *post* record with no
certificate, reported with four mandatory data (the record, the property, the later step that uses
it, the absence of certificate). Anything with fewer than four data is a suspicion, not an objection.

The protocol was applied by AI readers working blind on text extracted from PDFs, with every
objection independently verified (numerical model, PDF check, second implementation) before being
recorded. Full description: `PROCEDIMIENTO.md` (14 catalogued operations, 7 verdict types, step
6 "what the proof sacrifices / what it uses in excess", step 7 input/output model, step 8
adversarial review). Short version: `PROCEDIMIENTO-facil.pdf`.

## Validation summary

See `VALIDATION.en.md` for the full table. In short:

| Class | Cases | Outcome |
|---|---|---|
| Historical proofs with a known limit error | Cauchy 1821, Ampère 1806, Dirichlet 1857, Lebesgue 1905, Whitehead 1934, Lifshitz–Khalatnikov 1963 | Erroneous step located in each |
| Specificity controls (error not of limit type) | Kempe 1879; OpenAI's withdrawn *Algebraicity of Weil classes on split abelian eightfolds* (pre-withdrawal source, sign error) | Kempe: declared out of scope, no verdict. Weil: 0 limit objections in 62 records, and the unverified sign convention named by the withdrawal notice marked "verify statement" |
| Negative with a non-trivial certificate | Sacks–Uhlenbeck / Parker (bubbling) | Real certificate recognized, no objection |
| Modern proofs later withdrawn or publicly refuted, read blind | Chae 2007, Li 2008, Otelbaev 2013, Djitte 2025, Xiong–Zhang 2025 | Erroneous step located; three exact matches with the published refutation (Li, Otelbaev, Djitte) |
| Live preprints, read blind | Ri 2026, Mishra 2025, Ramm 2017, Ramm 2020 | One verified objection with an infinite family of counterexamples (Ri); one hypothesis satisfied only by u₀ = 0 (Mishra); one declared conditional link (Ramm 2017); one verified objection on a published disputed paper (Ramm 2020) |
| Unrefuted modern proofs, read blind (no final objection) | OpenAI 2026 (Lean formalization released), Gallagher–Koch–Planchon 2013, Tao 2016, Constantin–Ignatova–Vicol 2026, Córdoba–Martínez-Zoroa 2025, Palasek 2026, Alpöge–Buckmaster–Coiculescu 2026 (declared Lean formalization), seventeen model-generated openai/math manuscripts (Mumford–Shah 366, infinity-harmonic 377, De Giorgi dim 8 375, six-vertex GFF 225, double-dimer CLE₄ 226, Haldane gap 268 ×2, pointwise multiple ergodic averages 154 ×4, universal computation with Navier–Stokes forcing 376, trilinear Hilbert transform L³ bound 086, critical local smoothing for the 3D wave equation 079, Bochner–Riesz multipliers in ℝ³ 078, Schrödinger pointwise convergence at the exact Sobolev endpoint 080 ×2) | **0 objections** in 3793 records; three non-limit items published by an external automatic referee on 086 were not flagged by the blind readers (measured boundary of the method); a handful of verified typographical inconsistencies (e.g. constants in Tao 2016 §6; a sign in an intermediate display of CMZ p. 13) |
| Author-corrected editions, read blind with pre-registered ground truth (positive control) | Previous editions of openai/math 233 (Ashkin–Teller), 232a/232b (Lipschitz heights), 376 (box transport), corrected 6 October 2026 | **All 9 repaired locations** among the items the segment readers flagged (the reader's first item in 4 of 9 segments; 45 flagged items in all; chronology verified from the session transcript), 642 records, 0 objections; the repaired steps had been classified as delegated to an external citation or to a constant not exhibited; the four corrected sections, read blind as negatives: 208 records, 0 objections; a second pre-registered case (taming paper, a cited corollary applied outside its hypotheses) was located by the "attributed statement" column |

Two short mathematical results came out of step 6 applied to the OpenAI construction, both
conditional on Constantin–Ignatova–Vicol (arXiv:2609.20803) and on the blowup recorded in their
Appendix A, and neither refuting the OpenAI proof:

- *A quasianalytic obstruction for flat forcing at the singular point of the OpenAI Navier–Stokes
  construction*, doi:10.5281/zenodo.22925482.
- *Rotation invariance of the curl of the force replaces analyticity in the regularity theorem of
  Constantin, Ignatova and Vicol* (answers their Remark 2.5), doi:10.5281/zenodo.23021281, registered
  28 September 2026. The same theorem was proved independently, by the same route, by Ingimarson,
  Kukavica and Xu (arXiv:2610.25531, 18 October 2026), who do not cite the note.

## Layout

- `PROCEDIMIENTO.md`, `nota-metodologica.md`, `documento-tecnico.md`: the protocol, its
  rationale, and the technical record.
- `RESUMEN-HALLAZGOS.md`: table of all cases with outcome and value.
- `controles/FICHA-*.md`: one uniform sheet per case (identification, preparation, inventory,
  critical record, verdict). `controles/control-*.md`: the full control reports.
- `controles/*.py` + `controles/salida-*.txt`: verification scripts and their outputs (step 7).
- `controles/informes/`: the blind readers' reports, verbatim, and the integrator's checks.
- `auditoria/`: the section-by-section audit of the OpenAI manuscript (185 records).
- `teorema/`, `nota/`: the two mathematical notes (Markdown and LaTeX/PDF).
- `paper/`: the methodological article (Markdown, LaTeX source, PDF), version 1.0.
- `VALIDATION.md`: the validation report in English (all classes, one table per class).
- `notes/ri-2026-note.md`: the short note on the counting error in arXiv:2601.15685.
- `controles/MANIFIESTO-corridas.md`, `controles/PROMPTS-lectores.md`: run manifest (95 agent launches with UTC time and instruction hash) and the verbatim instructions given to every reader.
- `divulgacion/`: an explanation for the general public, in Spanish.
- `web/index.html`: a one-page overview written on 1 October 2026 (figures as of that date).

Third-party PDFs and text extractions are not redistributed; each sheet gives the arXiv or DOI
reference and the exact page/equation numbers used.

## How to check our claims in fifteen minutes

1. **Ri 2026, estimate (3.12).** Run `python controles/ri_check_v2.py`; read the n = 16 table and the family n_m in `notes/ri-2026-note.md`; compare with (2.2), (3.1), (3.8), (3.12) of arXiv:2601.15685v1. The analytic family needs no computer.
2. **A sign in Córdoba–Martínez-Zoroa, Lemma 2.6.** Run `python controles/cmz_c0_sign_check.py` and compare with p. 13 of arXiv:2410.22920v3 (two printed slips that cancel; the conclusion is correct).
3. **A positive control.** Open `controles/informes/oai-prev-verdad-integrador.md` (repair locations and chronology) and any report `controles/informes/oai-*prev-tramo*.md`; check that the repaired location is among the items of its section (b).
4. **A reader error we caught late.** `controles/FICHA-oai-079.md` records, with the computation, a reader observation that we had taken on trust and withdrew on 10 November 2026.

Objections to anything in this corpus are welcome as issues, with the four data the protocol asks for: the record, the property, the later step that uses it, and the missing certificate.

## Reproducing a check

```bash
python controles/ri_check_v2.py
python controles/cmz_c0_sign_check.py
```

Each script is self-contained (numpy/scipy/mpmath where noted) and prints the numbers quoted in
the corresponding sheet.

## Honest limits

- Across 24 selected manuscripts without known refutation the workflow produced no final objection: a descriptive outcome, not an estimate of a false-positive rate (correctness labels not independently established, dependent entries, adjudication not blinded). Three of the exact matches concern public refutations that may be in the readers' training data; for Chae, Xiong–Zhang, Ri and the verified typographical inconsistencies we did not locate public descriptions, which makes recall less likely but cannot rule out prior exposure.
- The readers are AI models; results vary between runs. What is fixed is the registry format and
  the four-data rule, which is what makes a reported objection checkable by a human.
- The two mathematical notes have been reviewed adversarially (five passes with AI systems) and
  checked against the cited unique-continuation theorem; neither note has been reviewed by a human
  expert. The statement of the second has an independent proof by specialists (arXiv:2610.25531); the
  first has no external confirmation. The authors they answer have been informed.
- The author is not a specialist in the audited proofs and does not present himself as one. He went
  through the Ri computation himself with the PDF in hand; no external specialist has confirmed it.
  Everything here is stated so that it can be checked without relying on him.
- The author of the live preprint with the verified objection (Ri 2026) was contacted on 30 September
  2026 and had not replied as of 7 December 2026; the authors of Constantin–Ignatova–Vicol were informed
  on 28 September 2026 and had not replied as of the same date. The other courtesy letters of the
  corpus were also sent and remain unanswered. Dates are recorded in the sheets.

## Context (October–December 2026)

Tao's "Math 2.0" (Caltech, 9–10 October 2026) describes an era of proof abundance in which validation is
the scarce resource and proposes, among the sustainable uses of AI, "ablation studies" and exploring "the
neighborhood of a theorem". This protocol is a validation and digestion instrument of that kind, and its
sixth step is an ablation study. Hales (on Tao's blog, 9 October) asks for a human audit of statement
fidelity before any Lean proof is accepted; Bastounis–Circelli–Hansen (arXiv:2610.08144) document two
mismatches between the Lean code and the text of the OpenAI Navier–Stokes proof. The limit audit of the
natural-language text in this corpus is the complementary third reading. Details and sources:
`controles/informes/contexto-publicacion-21-10.md` (Spanish).

Since then (sources in `controles/informes/contexto-publicacion-07-12.md`): Alpöge and Buckmaster
released a manuscript and Lean formalization claiming blow-up for Navier–Stokes without force
(20 November 2026), which, if it stands, makes constraints on the force a statement about a class of
constructions and no longer about the Millennium question; a proof of the generalized Riemann
hypothesis was released as Lean code only, which this protocol cannot read, since it audits
natural-language text; and a forum for commenting on individual openai/math manuscripts (MathHelm)
opened. As of 7 December 2026 the openai/math changelog records no proof repair or withdrawal after
7 October for the manuscripts read here.

## Citation

Giménez, D. (2026). *Limit-passage audit protocol (PCL): evaluation corpus*, version 1.3, 7 December 2026. Zenodo. doi:10.5281/zenodo.25155466

Repository: https://github.com/TripleSith/pcl-limit-passage-audit

Machine-readable metadata: `CITATION.cff`, `.zenodo.json`. License: `LICENSE.md`.
