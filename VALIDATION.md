# Evaluation report (10 November 2026; first version 1 October 2026; file name kept from earlier versions)

All cases were processed with the same registry template and the same decision rule. "Blind" means
the AI readers received the extracted text and the protocol only, with no information on the
paper's status or on any known refutation; authors remain recognizable from the text, so blindness
is relative. Every objection was verified independently (numerical model, PDF check, second
implementation) before being recorded; the verification artefacts are listed per case.

## 1. Cases with a known limit-type error (historical)

| Case | Error located by the protocol | Verification |
|---|---|---|
| Cauchy 1821 (sum of continuous functions) | Record 3: ∀∃ used as ∃∀; missing certificate = uniform convergence | `cauchy_abel.py` (Gibbs, Si(π)) |
| Ampère 1806 (differentiability) | Limit of difference quotient without certificate; "except isolated points" hides a uniformity | `ampere_weierstrass.py` |
| Dirichlet 1857 (principle) | Infimum not attained; certificate = compactness + lower semicontinuity | `dirichlet_weierstrass.py` |
| Lebesgue 1905 (projections) | Commuting projection with decreasing intersection; the union is absolved | `lebesgue_suslin.py` |
| Whitehead 1934 (Poincaré) | Homotopy used as isotopy; boolean invariant lost in the direct limit | structural |
| Lifshitz–Khalatnikov 1963 (cosmological singularity) | Uniform discarding of spatial terms at fixed exponents (УФН 80, p. 405) | checked against the Russian primary text |

Specificity control: Kempe 1879 (four colours). Zero limit records: the protocol declares itself
out of scope and gives no verdict.

Negative with a non-trivial certificate: Sacks–Uhlenbeck 1981 / Parker 1996 (bubbling of harmonic
maps). The post property (integer charge) carries a real certificate (no loss on the necks) and the
protocol records it as such: no objection.

## 2. Modern proofs later withdrawn or publicly refuted, read blind

| Case | Protocol output | Match with the published refutation |
|---|---|---|
| Chae 2007, arXiv:0711.2453v1 | Missing factor 5/6 in the integration of the comparison ODE; K > 1 for all α | The author withdrew without publishing the step; `chae_ode_check.py` |
| Li 2008, arXiv:0807.0090v1 (Riemann hypothesis) | Reader's record #1: h extended by zero from the ideles J to the adeles A, where J has measure zero (∏(1−1/p) = 0); record #3: (6.9) | **Exact**: Connes (p. 31) and Tao ((6.9), p. 20); `li_ideles_measure.py` |
| Otelbaev 2013 (Russian, read from page images) | (6.34), p. 56: quadratic bound in ‖z‖ claimed from bounds that give linear order; chain through Утверждение 6.3 to Theorem 6.1 | **Exact**: the author's own note of 14-02-2014 names (6.34) and Утверждение 6.3; Montgomery-Smith's published counterexample (21-01-2014) as model |
| Djitte 2025, arXiv:2507.21962v1 | Record #1: regularity H^{2s−1/2} of weak solutions assumed without certificate | **Exact**: the withdrawal note (Ros-Oton) |
| Xiong–Zhang 2025 | (2.55) and Remark 2.3 copy "norm on shrinking balls → 0" into a space with an L^∞ exponent (p₁ = ∞); scale-invariant profile with constant norm | Mechanism known (withdrawn); the concrete step was not published; `xiong_zhang_trace_check.py` |

## 3. Live preprints and disputed papers, read blind

| Case | Protocol output | Status |
|---|---|---|
| Ri 2026, arXiv:2601.15685 | (3.12) counts dyadic indices instead of integers; with j₀(2k) = ⌈log₂k⌉+2 the average (1/n)Σ b(j₀(2k)) is 3.006 at n = 2¹⁴, 3.710 at 2¹⁶, 7.761 at 2²⁵⁷; analytic family n_m = 2^{2^{2^m}−2} with average ≥ 2^{m−2} → ∞ | Four implementations (two own, one grouped, one external), PDF check, analytic proof; author contacted 30-09-2026, no reply as of 21-10-2026; separate note `notes/ri-2026-note.md` |
| Mishra 2025, arXiv:2504.10494 | Hypothesis satisfied only by u₀ = 0 (Φ ≡ 0) plus ≥ 8 further errors | `mishra_product_check.py`; courtesy letter drafted |
| Ramm 2017 | The critical ∃∀ (21) is an explicit hypothesis: declared link, no objection | Calibration case |
| Ramm 2020/2021 (published, disputed) | Classical inequality (60) with kernel (t−s)^{−5/4} has right-hand side +∞; the regularized version is a fractional derivative D^{1/4}b ~ b(0)t^{−1/4}/Γ(3/4) → ∞; ψ ~ t^{1/4}; sign of (I+B) vs (I−B)^{−1} | `ramm_hypersingular_check.py`; consistent with (and more specific than) the zbMATH review |

## 4. Proofs without known refutation, read blind (no final objection)

| Case | Records | Objections | What was flagged instead |
|---|---|---|---|
| OpenAI 2026, *Finite time blowup for Navier–Stokes* (166 pp., Lean-formalized) | 185 | 0 | One scope limitation (flat forcing, no uniformity across orders) → Theorem A; one critical link (Lemma 9.8, glyph S = ℓ² resolved from raw text) |
| Gallagher–Koch–Planchon 2013, Math. Ann. | 56 | 0 | (3.9): uniformization in τ by analogy, closable by L³ compactness of trajectories |
| Tao 2016, JAMS (arXiv v3) | 108 | 0 | (6.108) requires exp(−K¹⁰) while (6.117) gives K^{−1/4}exp(−K¹⁰/2); closable because (6.148) uses only the exponent −1/4; verified in PDF. **Antecedent found afterwards:** the same mismatch and the same repair were posted by a commenter (itaibn) on Tao's blog on 31 March 2017 and acknowledged by Tao; our reading rediscovered it. Two typos on p. 65 ((6.123) K^{−10}; "small enough") not found in the comments |
| Constantin–Ignatova–Vicol 2026, arXiv:2609.20803 | 99 | 0 | One trust perimeter (Kahane's theorem with non-conservative force, sketched) → step 6 product (Remark 2.5 answered) |
| Córdoba–Martínez-Zoroa 2025, arXiv:2410.22920v3 | 90 | 0 | Sign and sin/cos slip in the printed integration by parts, p. 13; the conclusion C₀ > 0 is correct (the limit equals π, `cmz_c0_sign_check.py`); a suspected "threshold depending on p" was the Greek β lost in extraction |
| Palasek 2026, arXiv:2605.13827v1 (shell model) | 56 | 0 | Three wording observations; the proof yields exp(−cN_k^θ) decay, more than the C^∞ claimed |
| Alpöge–Buckmaster–Coiculescu 2026, arXiv:2609.16470v1 (Lean-formalized) | 127 | 0 | "Local uniformity" in (56) is a maximum over two values; "uniformly space-time smooth" means ∀(m,k) ∃C, not ∃C ∀(m,k) |
| OpenAI 2026, openai/math 366, *Interior regularity of planar Mumford–Shah minimizers* (model-generated, not Lean-formalized) | 47 | 0 | Three wording observations; nine statements attributed to De Lellis–Focardi checked in the PDF, all match |
| OpenAI 2026, openai/math 377, *Uniform interior C^{1,α} estimates for infinity-harmonic functions* (model-generated, not Lean-formalized) | 138 | 0 | Six wording observations; five ∃∀ links closed in the text; no step uses d ≥ 3 |
| OpenAI 2026, openai/math 375, *A positive resolution of De Giorgi's conjecture in dimension eight* (model-generated, not Lean-formalized) | 259 | 0 | One declared link (M_∞ < ∞ in Thm 1.3); a harmless over-attribution to Wang–Wei (O(r⁻²) vs (log log)²); FSS statements checked for n ≤ 7 |
| OpenAI 2026, openai/math 225, *The Gaussian free field limit of the balanced six-vertex model with variance multiplier 1/arcsin(c/2)* (model-generated, not Lean-formalized) | 259 | 0 | Range of the cited DKLM theorems checked (stated for c ∈ [1,2]); Lammers–Tassy Thm 13.16 and the homotopy-coupling statement of DCKKMO checked; a Toeplitz symbol asserted without derivation and an induction left unwritten (wording) |
| OpenAI 2026, openai/math 226, *The curve scaling limit of half-plane double dimers* (model-generated, not Lean-formalized) | 85 | 0 | Three attributed statements (Basok–Izyurov §2 and Thm 4.2(2); Basok–Chelkak) checked, all match; the result is conditional, in the trust-perimeter sense, on those human inputs |
| OpenAI 2026, openai/math 268, *The periodic spin-one Haldane gap* and *A boundary-field gap for the spin-one Heisenberg chain* (model-generated, not Lean-formalized) | 136 | 0 | The uniform-in-L gap (∃γ ∀L) is closed in the text by a dyadic length–temperature pairing with no zero-temperature limit; integer certificates are specified in the text and supplied in a `verification/` folder (inspected, not executed) |
| OpenAI 2026, openai/math 154, four manuscripts on pointwise multiple ergodic averages for mixing transformations (model-generated, not Lean-formalized) | 443 | 0 | Ergodic parts (oscillation to a.e. Cauchy, Calderón transference, identification by mixing) verified line by line; the local uniform estimate is a "proof by reference" to the collection's trilinear Hilbert transform manuscript, with about ten attributed statements to verify there |
| OpenAI 2026, openai/math 376, *Universal Computation with Eventually Stationary Navier–Stokes Forcing* (companion of the box-transport paper) | 42 | 0 | The all-time guard is closed by finiteness of the branch table; existence and uniqueness by substitution and energy, no limit t → ∞ in the chain |
| OpenAI 2026, openai/math 086, *An L³ bound for the trilinear Hilbert transform* (model-generated, not Lean-formalized; the root of the ergodic-averages family) | 327 | 0 | The uniform local estimate is stated "for some q ∈ (2,3)" and fixed in §10 by one inequality with absolute exponents; Leng–Sah–Sawhney Thm 1.2 checked in the arXiv text and matches; the thirteen statements the ergodic manuscripts attribute to this text exist as attributed; the Gevrey class of kernels is a declared link. An external automatic referee (OSVerify) reports one major and two minor items; none is a limit step and none was flagged by the blind readers (see Section 5) |
| OpenAI 2026, openai/math 079, *Critical local smoothing for the three-dimensional wave equation* (model-generated, not Lean-formalized; Sogge's conjecture at the critical exponent p = 3, with the strict Bochner–Riesz range in ℝ³ and the Kakeya maximal estimate with h^{−ε} loss as stated corollaries) | 446 | 0 | Six readers. Every ∀ε ∃C_ε is obtained by compactness of exponents and contradiction in a fixed polynomial setup (Lemma 2.2), never by an induction on scales with a per-step constant; the order of iterated limits is declared once and respected in every section; the constant independent of the number of masks and the thinness power independent of the order of integration by parts are closed in the text. The two load-bearing external inputs, Guth–Wang–Zhang Thm 1.3 and Ren–Wang Thm 4.1 (in its point–line dual form), match the cited PDFs; the smooth-cutoff, Hilbert-valued and weighted extensions are the manuscript's own derivations. The Beltran–Hickman–Sogge propositions used for the Bochner–Riesz and maximal corollaries match; the restriction-to-Kakeya step (Tao 1999, Wolff 1999) was not checked and lies outside the main theorem. A reader's observation that the justification of a case exclusion was false had been recorded here without verification and was withdrawn on 10 November: the text is correct (in the stated range C₁ ≤ 1 forces c < 5/3, hence L_raw ≤ 2). No effective constant; ε = 0 out of scope, both declared |
| OpenAI 2026, openai/math 078, *Bochner–Riesz multipliers in three dimensions* (model-generated, not Lean-formalized; same strict range as the corollary of 079, by an independent route, each declared "not an input" to the other) | 365 | 0 | Five readers. The first tramo flagged a "selection principle" (a ∃∀ bound by contrapositive that requires common deterministic envelopes which "compactness alone does not supply"); the second tramo found it proved in the text by continuity in parameters. The "characteristic plane" is a zero-weight structure lying entirely on the boundary of the trace domain, identified and handled by the text with mixed-derivative signs rather than ambient a.e. differentiability; the one ∀f ∃h (affine block not uniform over profiles) is written as such and never promoted. The packet-repayment chain is finite (q cuts of fixed length 2h, both fixed before ε), not an accumulated loss over scales. Ren–Wang Thm 4.1 in discrete form matches its Definition 3.1. About ten wording observations; no rate in δ, only p = 3 direct, both declared |
| OpenAI 2026, openai/math 080, *Endpoint convergence for the planar Schrödinger equation* and *Endpoint pointwise convergence for the Schrödinger equation in higher dimensions* (two model-generated manuscripts, no catalogued Lean; the equality case s = n/(2(n+1)) of Carleson's problem, open in all human sources) | 525 | 0 | Seven readers. The text itself declares the decisive quantifier form: an estimate uniform in the frequency with no N^ε loss, as opposed to a fixed power saving; the readers classified every record accordingly and verified the uniform estimate in the text (a double induction with the inductive constant chosen once, and three absorptions of the only logarithmic factors; the frame theorem uniform in the number of scales by four identifiable mechanisms). Eleven external inputs checked in the cited PDFs and matching (Du–Zhang, He, Guth–Katz, Bourgain–Demeter, Guth 2010 and 2016, Tao 2020, BCT); the two lemmas the higher-dimensional text takes from the planar one match and are dimension-free. The higher-dimensional text proves its own buffered refined-decoupling lemma rather than importing the printed formulation that a 2026 preprint by independent researchers claims is false. One verified observation: a printed date three days before a cited preprint. Three further reader observations, recorded here earlier as substantive, were downgraded on 10 November after the integrator's check: an introductory sentence on decoupling losses is a global statement consistent with the text; an edge that must be path-independent is so by construction (a minor wording note); and whether a midpoint lemma covers pairs on opposite sides of a transition seam, which the text avoids parameter by parameter, is a reader's query the integrator did not resolve. No effective constant; a weak L^p bound for some unquantified p > 2; both declared |
| **Total** | **3793** | **0** | |

## 4 bis. Repaired editions read blind (positive controls with pre-registered ground truth)

On 7 October 2026 the openai/math collection recorded 14 corrected manuscripts. For four of them the previous edition (25/27 September) and the current one (6 October) were downloaded as LaTeX sources, diffed word by word, and the location of each repair in the previous edition was written down (`controles/informes/oai-prev-verdad-integrador.md`) before any reader report was opened. Nine blind readers then audited the previous editions by segment, without the diff or the version note. Success criterion, fixed in advance: the reader's "merits review" item falls in the same lemma or section as the repair.

| Previous edition (openai/math) | Version note (6 Oct) | Pre-registered locations | Records | Flagged by the segment reader | Level |
|---|---|---|---|---|---|
| 376 *Incompressible Box Transport and Finite Computation* (27 Sep) | "supplies effective torus-projection and common-clock decay estimates, including the projected-force and pressure bounds" | Prop 2.4 (torus projection, L400–424); input-offset force display (L5786–5804) | 165 | 2/2: Prop 2.4 "constant not exhibited, pressure not bounded in the statement" (first item of segment 1); the same proposition as the certificate of the L5802 display, "with a loss of five derivatives" (segment 2) | merits review; wording |
| 232a *Gaussian free field limits of weighted integer Lipschitz heights* (25 Sep) | "supplies the annulus proof of the circuit estimate used in the discrete argument" | Thm 2.3 (circuit estimate cited to Glazman–Lammers, App. A eq. (55), no proof) | 96 | 1/1 by both readers: "external, not reproduced", "the only crossing estimate imported into the discrete argument" | trust perimeter |
| 232b *... with two-arc boundary data* (25 Sep) | "derives the conditional cut and loop estimates from the companion weighted annulus circuit theorem" | §3 cuts (L614–784); loop-shell lemma (L1111) | 136 | 1/2 directly (loop estimates imported from Glazman–Manolescu, L630–656, first item) + the loop-shell lemma as its dependent; the use of the cut estimates grouped in segment 2 | trust perimeter, "verify statement" |
| 233 *The joint scaling limit of critical Ashkin–Teller currents* (25 Sep) | "corrects the transmission and boundary-collar arguments, replaces excursion convergence with a signed-loop-soup/GMC argument" | transmission bound (L1533–1649); kernel-exhaustion lemma, zero-boundary collar, no-crossing proposition (L6006–6216) | 245 | 4/4: transmission bound with "verify statement" on the attributed DKLM lemma (segment 1); the three segment-3 locations in one item, excursion convergence cited to ALS2023/ALS2018 whose applicability to rough domains "is asserted without verifying the hypotheses" | trust perimeter, "verify statement" |
| **Total** | | **9** | **642** | **8 direct + 1 dependent, 0 missed** | 0 objections |

Chronology and scoring, verified on 2 November 2026 from the session transcript (UTC timestamps): the
nine readers were launched on 8 October between 08:56:53 and 08:58:10; the ground-truth file was
written at 08:58:44 (no report could exist yet) and extended at 09:11:39; the reports were first read
on 9 October at 01:49:45, and the reader of segment 3 of 233 was relaunched at 01:50:09 after a
session cut. The pre-registered rule said that a reader "hits" if its most doubtful record (its first
"merits review" item) falls in a repaired location; the results section later scored any flagged
item. Both are reported here, with the denominator.

| Segment | Items flagged by the reader | Rank of the repaired location | Type |
|---|---|---|---|
| 376 s1 | 5 | 1 | direct |
| 376 s2 | 4 | 3 | direct |
| 232a s1 | 6 | 1 | direct |
| 232a s2 | 6 | 1 | direct |
| 232b s1 | 3 | 1 | direct |
| 232b s2 | 5 | 3 | direct (one item groups the cut estimates) |
| 233 s1 | 5 | 2 | direct |
| 233 s2 | 5 | 2 | dependent (no pre-registered location in the segment; the item uses the repaired passage as certificate) |
| 233 s3 | 6 | 3 | direct (one item groups three repaired locations) |

Under the strict pre-registered rule the repair is the reader's first item in 4 of 9 segments; first
or second in 6 of 9; some item in 9 of 9 (8 direct, 1 dependent), out of 45 flagged items. The nine
locations lie in four manuscripts and several hits share one alert, so these are not nine
independent detections. Items that do not coincide with a repair are not thereby false positives;
their status is undetermined.

Record counts in this section are the numbered rows of table (a) of each reader report, recounted on 10 November 2026 (642; an earlier figure of 642 summed the approximate counts the readers declared). For scale: the 45 flagged items are 7% of the 642 rows, and under a uniform random choice of the same number of rows per segment fewer than one direct hit in eight would be expected; a uniform choice is a weak null, because the protocol asks readers to list delegated certificates and the repairs were at delegated steps (a statement attributed to an external reference in three of the four manuscripts, a constant not exhibited in the fourth). The informative baseline, a reader with the same model and budget and without the protocol, was not run.


The four corrected sections were afterwards read blind as negatives (`controles/control-oai-etapa1ter-2026.md`): about 208 records, 0 objections; every new certificate exists and says what is attributed to it. The corrected annulus section of 232a proves the seed crossing estimate itself and delegates the renormalization chain to Appendix A of Glazman–Lammers, which that paper presents as a sketch ("we do not provide further details"): the repair moved the trust perimeter rather than removing it. A "merits review" item of a previous-edition reader (height comparison "neither proved nor cited" in 232b) turned out to be proved, without a label, in a segment that reader had not read: a cross-segment false alarm, recorded as such.

A second pre-registered positive control (15 October) used the previous edition of *Taming implies compatibility on four-manifolds*, whose 6 October version restricts a cone-sum equality that the previous edition deduced from a corollary of Li–Zhang applied outside its hypotheses. The defect is not a limit step. The blind reader marked exactly that citation with "verify statement" (second "merits review" item) and noted that the corollary is terminal, which is what the repair did: 46 records, 0 limit objections.

A specificity control with known ground truth was run on the pre-withdrawal source of *Algebraicity of Weil classes on split abelian eightfolds* (withdrawn by OpenAI on 6 October for a sign error in the stabilization-trace count, which voids the hypothesis of the Eliashberg–Murphy cancellation theorem). The error is not of limit type; the pre-registered expectation was zero limit objections. The blind reader, who did not know of the withdrawal, produced 62 records and 0 limit objections, and marked with "verify statement" exactly the trace signs attributed to EEMS Lemma 3.2 and the "signed double count zero" hypothesis of Eliashberg–Murphy Theorem 2.3, adding that the text never states that the four sign conventions it composes agree. The protocol cannot compute the sign; it located the link that depends on an unverified external convention.

Reading. What OpenAI rewrote on 6 October is, in every case, a step the blind readers had already classified as delegated to an external citation or to a constant not exhibited. The protocol located the delegated link; it did not, and could not, decide whether the link was broken, and the version notes do not say whether the previous text was false or merely incomplete ("corrects", "supplies", "derives", "replaces"). None of the other "merits review" items in the nine reports was touched by the repair, and none had been promoted to an objection. The "attributed statement" column with the "verify statement" mark, introduced after Córdoba–Martínez-Zoroa, located seven of the nine.

## 5. Reading of the numbers

- *Exact match* means: the record the blind reader flagged is the same equation or step that a
  published source names, with the citation in the case sheet (Connes p. 31 and Tao (6.9) for Li;
  the withdrawal note for Djitte; the author's note of 14-02-2014 for Otelbaev).
- In the five modern proofs with a published refutation, read blind, the protocol pointed at a limit
  step in each: three exact matches (Li, Otelbaev, Djitte) and two steps the refutation never
  published (Chae, Xiong–Zhang), verified here with a numerical model. In three live or disputed
  texts (Ri, Mishra, Ramm 2020) it produced objections verified with models; for Ri, an analytic
  counterexample family. It correctly declined to object in Ramm 2017 (declared hypothesis), in
  Kempe 1879 (out of scope) and in the bubbling case (real certificate).
- In 24 proofs without known refutation (seventeen of them model-generated manuscripts from the openai/math collection, read with the new "attributed statement" column and reference checks: 22 of 23 attributed external statements matched the cited PDFs exactly), 3793 limit records produced 0 objections. The four corrected sections of the repaired openai/math editions, read blind as negatives, added 208 records and 0 objections; the corrected annulus section of 232a proves the seed estimate itself and delegates the rest of the chain to an appendix that its source (Glazman–Lammers) presents as a sketch. Five reader
  "merits review" rows in this group (sign of C₀ and p-dependence in CMZ; envelope (56) and
  harmonic index in ABC; local theory in Palasek) were closed by the integrator against the PDF or
  within the text; none was promoted.
- In the four repaired openai/math editions read blind with pre-registered ground truth, the nine repaired locations were all among the readers' "merits review" items (642 records, 0 objections). This is the first positive control whose ground truth is the author's own repair rather than a third-party refutation; it measures localization of a delegated step, not detection of a false one.
- Caveats. The published refutations of Li, Otelbaev and Djitte are public and may be in the
  readers' training data, so those three matches are consistency checks rather than the main
  evidence; the steps in Chae, Xiong–Zhang and Ri, and the sign slip in CMZ are not documented anywhere we know of; the Tao constants mismatch
  turned out to have a public antecedent (blog comment, 2017), so it counts as a rediscovery. Blindness is relative (authors recognizable;
  the integrator was never blind). The catalogue and steps were amended during the campaign
  (operation 14 after Xiong–Zhang; the non-triviality check after Mishra; the orphaned-subscript
  check after CMZ); cases read before an amendment do not test it. Readers vary between runs; the
  only replication data are Mishra (two readers agreed) and ABC (two overlapping segment readers).
  Across these 24 selected manuscripts the workflow produced no final objection; this is a
  descriptive outcome on a purposive corpus, not an estimate of a false-positive rate (correctness
  labels not independently established, dependent entries, adjudication not blinded).
- A direct measure of the protocol's boundary: for the trilinear Hilbert transform manuscript, an external automatic referee (OSVerify, Stanford) published three items before our reading (a hypothesis of a bad-density chain lemma that does not state a boundary inclusion its proof uses; a predictor identity; an inverted convention in a counting mask). All three were pre-registered; the blind readers read the three passages, rated them sound, and flagged none. None is a limit step or an external citation applied outside its hypotheses. The integrator judged the "major" item a misstated hypothesis that the application supplies, i.e. a wording repair, not a gap. The protocol does not look for such defects and did not see them. A dimension not examined: Bastounis–Circelli–Hansen (arXiv:2610.08144, 6 October 2026) documented two mismatches between the Lean formalization of the OpenAI Navier–Stokes proof and its text (a derivative count in Lemma 8.6; the exponent structure of the pressure-flux bound (10.19)); the readers received the text only, so the correspondence with the Lean code is outside what was audited rather than a second measure of the same boundary. The protocol does
  not audit external references or errors that are not of limit type.
