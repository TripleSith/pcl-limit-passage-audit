# Auditing limit passages in long analytic proofs with AI readers: a registry protocol evaluated on withdrawn, repaired and unrefuted proofs

**Dario Giménez** — Independent researcher, Montevideo, Uruguay — dario@onland.com.uy

Version 1.3, 7 December 2026 (v0.1 of 1 October revised after one adversarial review pass; v1.0 of 21 October added the
blind rounds on the openai/math collection of 8–18 October, the positive controls on author-corrected
editions, and names the two live preprints after the courtesy period; v1.1 of 2 November integrated a second adversarial review; v1.2 integrates a final review pass that re-verified the readers' sub-objection
observations, the record counts and the two mathematical notes; v1.3 updates the correspondence and the external context to
7 December and records an independent proof, by specialists, of the statement of the second note; all reviews are recorded in the corpus; see Acknowledgments).
Prepared with the assistance of Claude Fable 5.1 (Anthropic), which served as readers and integrator's assistant; the complete package was
reviewed with ChatGPT (OpenAI) and, in the final pass, with Claude Fable 5.2 (Anthropic). The author takes
responsibility for all statements.

## Abstract

We describe a reading protocol for long proofs in analysis that records every passage to a limit as
a fixed tuple (finite objects, mode of convergence, distinguished structure, property used, pre/post
label, certificate) and raises an objection only when a property is used on the limit object without
a certificate, reported with four mandatory data. AI readers applied it blind to text segments; the
author, as integrator, checked every flagged step against the primary text and, where possible, a
numerical model. We report the outcome on 47 cases in seven classes. In five modern proofs later
withdrawn or publicly refuted, the readers pointed at a limit step, in three of them the step that a
public refutation or the author's own note names. In three live or disputed texts they produced
verified objections, one with an explicit family of counterexamples. They declined to object in a
declared-conditional proof, in two non-limit errors and in a proof with a genuine certificate. In 24
selected manuscripts without known refutation, 3793 records produced no final objection; this is a
descriptive outcome on a purposive corpus, not an estimate of a false-positive rate. On four
author-corrected openai/math editions read blind, with the repair locations recorded before any
report was opened, all nine repairs were among the items the readers flagged, four as the reader's
first item. Applied to the OpenAI Navier–Stokes construction, the step "what does the proof
sacrifice" yielded two short conditional results, deposited but not peer reviewed, on the regularity
and the symmetry of the force at the singular point; the second was proved independently, by the same
route, in a preprint by specialists posted three weeks after the deposit. We state what the numbers do
not support.

## 1. Introduction

On 8 September 2026 OpenAI announced a proof, with a Lean formalization, that the three-dimensional
Navier–Stokes equations with a smooth, compactly supported force can develop unbounded velocity in
finite time while keeping bounded energy [OpenAI]. According to Quanta Magazine, the run that produced it used on the
order of ten thousand concurrent agents, reached the result after 88 hours, was formalized by
another model in a further 17 hours, and exchanged almost five million messages; its computational
cost was estimated by OpenAI at "several million dollars" [Quanta]. Nine days after the announcement, Constantin, Ignatova and Vicol [CIV] proved that no
such construction can have a real-analytic force near the singular point: the OpenAI force does not
satisfy their hypothesis (1.6). On 20 November 2026 Alpöge and Buckmaster released a manuscript, with a
Lean formalization and a computer-assisted certificate not yet public, claiming blow-up without any
force from smooth compactly supported data [AB]; it is not audited here (Section 6.1).

A kernel check certifies a formal proposition relative to its definitions and axioms; whether that
proposition is the intended theorem is a separate human audit of statement fidelity [Hales], and a
formal proof may follow a route different from the text, as [BCH] document for the Navier–Stokes
formalization. Neither check says anything about what the statement leaves implicit: which properties of the constructed objects are lost at the limit, which
uniformities hold and which do not, what the construction cannot do. Those are natural questions
for a human reader of a 166-page manuscript. They are also, as a working hypothesis that this paper
does not claim to have tested, the questions on which long flawed proofs often fail: a property of a
finite object silently transferred to its limit.

This paper describes a protocol for reading proofs with exactly that question in mind, and reports
what it produced on a corpus of 47 cases. The protocol is deliberately narrow. It does not try to check a proof; it inventories
its limit passages and asks, for each property used after a limit, where the certificate is. The
reading was done by AI language models, in parallel on text segments, blind to the status of the
paper; the integrator (the author, working interactively with the same model) checked every flagged
step against the PDF and, where possible, against a numerical model. The corpus was assembled to observe
two things: whether the readers point at the step in proofs known to fail, and what they report on
proofs with no known flaw. Section 6 states how far those observations go.

**Contributions.** (i) A registry format and a decision rule (Section 2) that reduce "suspicion" to
"objection" only when four data are present. (ii) An evaluation on 47 cases (Section 4), reported by
class. (iii) Two conditional results on the OpenAI construction obtained by the protocol's sixth
step (Section 5), deposited separately (Zenodo, not peer reviewed) [G1, G2]; the statement of [G2]
has since been proved independently [IKX]. (iv) A list of what
the numbers do not support (Section 6).

**Where this sits in October 2026.** Tao describes the present as an era of proof abundance in which
problem solving has become a misaligned proxy and "validation is in short supply", and proposes, among
the uses of AI that strengthen human understanding, "ablation studies" (what can still be proved after
removing some key inputs) and exploring "the neighborhood of a theorem" (what survives when hypotheses
are modified or dropped) [Tao-M2, Tao-views]. The protocol below is an instrument of validation and
digestion, not a solver: it produces a machine-readable inventory of the limit passages of a long proof,
each with its certificate or its absence, and its sixth step ("what does the proof sacrifice, what does
it use in excess") is an ablation study in a sense close to Tao's; the two conditional results of Section 5
are what it returned on the OpenAI construction. The advisory group formed before the openai/math release
asked for machine-readable links between natural-language and formal proofs and for people to digest the
results, and wrote after it that the release "is the beginning, not the completion, of the process of
human understanding" [AGMAI]; the registry format of Section 2 is one concrete form such a digest can
take. A human audit of OpenAI's August results reached a similar conclusion on method, recommending that
confidence rest on formal checking, human reconstruction, independent use and a public, correctable
record [SS]; this corpus is such a record for seventeen manuscripts of the October release.

**What this is not.** Not an automatic proof checker, not a claim that the OpenAI proof is wrong (we
found no objection in 185 records), and not a claim of superiority over the agent run or over the
expert analysis of [CIV]: the three efforts asked different questions of the same object and saw
different things. Our results extend [CIV]; the chronology is OpenAI, then [CIV], then [G1], then
[G2].

## 2. The protocol

### 2.1 Distinguished structure and the guiding example

Let P_n be the path with vertices 0, …, n. Its mean degree is 2 − 2/(n+1) → 2, while deg(0) = 1 for
every n. Rooted at 0 the limit is the half-line ℕ, where the origin keeps degree 1; rooted at a
uniformly random vertex (Benjamini–Schramm) the limit is the two-sided path ℤ, where every vertex has
degree 2. Both limits exist and differ. In general the identity

    lim F(X_n) = F(lim X_n)

can fail when F depends on a *distinguished structure* S_n ⊂ X_n (an origin, an axis, a boundary, a
singular point, a terminal time) that the mode of convergence does not preserve. We say S_n has
*null weight* in a mode of convergence τ, relative to a class of admissible perturbations, if two
admissible sequences agreeing outside S_n have the same τ-limit whenever either has one: a point in
L^p; a core of radius r_n → 0 in L^p, 1 ≤ p < ∞, under a uniform amplitude bound (not in L^∞, where
φ(x/r_n) keeps its norm); the boundary of a graph in the mean degree. The size of the support alone
does not control a norm.

### 2.2 The registry

Every passage to a limit in a proof is recorded as

    R = (X_n, τ, S_n, P, label, certificate),

where P is a property each X_n satisfies on S_n; the label is **pre** if P is used only on the
finite objects (for instance to build X_{n+1}) and **post** if some later step applies P to the limit
object; the certificate is the mechanism carrying P across the limit: a direct proof for the limit,
or a rigidity mechanism (identity theorem, unique continuation, conservation, lower
semicontinuity, compactness plus uniqueness, monotonicity, a uniform bound ∃C ∀n, invariance).

An audit is *closed with respect to limits* when every post record it identified is linked to a
certificate whose applicability has been checked, or to an explicitly declared external dependency.
The status is relative to the recorded inventory, which may omit passages, and does not certify the
proof: an annotated certificate can be false, circular or inapplicable. The corpus reported here
used the verdicts of Section 2.5; a finer status vocabulary ("certificate located", "applicability
checked", "internal proof reviewed", "external dependency not reviewed", "obligation pending",
"inference contradicted") is the natural refinement and was added to the protocol after the campaign.

An example. The critical record of the Ri 2026 case (Section 4.3) reads: X_n, the sums over k ≤ n
of the weights b(j₀(2k)); τ, n → ∞ with a bound required to be uniform in n; S_n, the dyadic windows
where the underlying weight exceeds 1; P, "the average over k ≤ n is at most 3"; label post, because the
bound feeds (3.14), (3.15), the absorption (3.29) and the uniform estimate (3.30); certificate, none:
the text counts dyadic indices where it must count integers. Those are the four data of the objection.

### 2.3 The quantifier form

Order-by-order constructions produce bounds of the form

    ∀m ∃C_m : |∂^m f| ≤ C_m,

which suffice for C^∞ and no more. Quasianalytic (Denjoy–Carleman) classes require ∃C, A ∀m with
|∂^m f| ≤ C A^m M_m. Every claim of uniformity in a proof is recorded with its quantifier form, and
every ∃∀ claim over an infinite family is treated as a *critical link* audited separately. Bounds of
the first form alone establish neither membership in nor exclusion from a given Denjoy–Carleman
class; the exclusion in Section 5 comes from flatness and a non-vanishing statement, not from the
bounds.

### 2.4 The catalogue of operations

Readers search the text for fourteen operations that can erase structure: passage to a limit in a
parameter; infinite series or sums with cutoffs of increasing scale (which may leave a flat trace);
diagonal limits; averages; extension by zero or smooth gluing, including extension by zero to an
ambient space in which the original set has measure zero; renormalization by subtraction; exchange
of limit with derivative or integral; rescaling toward a point; weak convergence; homogenization or
coarse-graining; localization by cutoffs; integration constants fixed by regularity on a
distinguished set; uniformity claims; and an infinite exponent in one variable (sup norms, L^∞ in
one direction, weak L^p), which removes absolute continuity. The catalogue was not frozen during
the campaign; Section 4.1 records which items were added after which case.

### 2.5 Verdicts and the four-data rule

- **Objection**: a post record without certificate, reported with four mandatory data: the record,
  the property, the later step that invokes it, and the absence of a certificate. With fewer than
  four, it is a suspicion.
- **Scope limitation**: a pre property that is lost, or a property never claimed that is lost; the
  proof stands, but it does not extend in that direction.
- **Harmless**: a lost pre property with no later use.
- **Out of scope**: no limit records at all (the protocol gives no verdict on the proof).
- **Declared link**: the critical ∃∀ is stated by the authors as a hypothesis of the theorem, or made explicit in the statement of a
  lemma; in the second case the lemma's proof remains a proof obligation inside the audit, and the
  link is "declared" only in the sense that the uniformity is written down.
- **Wording observation**: the certificate exists in the text but is invoked by analogy ("as in the
  proof of Lemma X") without the step that changes.
- **Trust perimeter**: post records whose certificate is an external citation, counted separately;
  the protocol does not audit references.
- **Merits review** (reader level): a row the reader cannot close from the text. It is promoted to an
  objection or closed by the integrator against the PDF; it is never recorded as is.

What is *not* a certificate: "holds for each n", "holds at each fixed scale", "the average
converges", "holds at every derivative order", "follows from the methods of [ref]", and dominated
convergence invoked for a norm with a supremum without an integrable majorant of that supremum.

### 2.6 Steps

0. Preparation: identify the *interface* (the intermediate statement on which all final conclusions
   depend), list the chained final conclusions, check that the limit object is not trivial, split
   the text into segments.
1. Inventory per segment (parallel readers): one row per passage, with line and verbatim phrase;
   nothing invented; corrupted text flagged, not reconstructed. Any dependence of a constant or a
   threshold on the iteration index is checked in the PDF before being classified (a lost Greek
   letter leaves its subscript orphaned: "β_p" reads as "p").
2. Pre/post labelling (integrator): for every property, find all its uses.
3. Certificates (integrator).
4. Critical links: re-integrate every comparison ODE, recompute every constant on which a condition
   K < 1 depends, check that solution-dependent changes of variables are not identically the
   original inequality.
5. Verdict.
6. Exploit the scope limitations: can "no construction of this type has property P" be proved,
   using published rigidity theorems in the degenerate case?
7. Minimal input/output model: a computable one-variable model with one input satisfying the
   hypothesis of the critical link and one not, to see the limit fail.
8. Adversarial review of anything to be published; known results are called known, conditional
   results conditional on the first page.
9. Record and close.

## 3. Execution with AI readers

Texts of the PDF-only cases were extracted with `pdftotext` in layout and raw modes; the openai/math
manuscripts were read from their LaTeX sources, and Otelbaev 2013 from rendered page images.
Extraction loses Greek letters,
inequality signs and composite exponents; readers were instructed to flag corrupted passages and to
use the raw file only to recover reading order. Each segment (between about 1200 and 2400 lines)
went to one reader (a Claude Fable 5.1 agent) with the protocol document, the template, the fixed
instructions and the example of a previous report; readers received no information on the paper's
status and were instructed not to search outside the text. Reports were saved verbatim. The
integrator, the author working interactively with the same model, labelled, searched for
certificates, and checked every "merits review" row against rendered PDF pages, writing a numerical
model where a constant or a sign was in doubt. No objection entered the record without a
verification artefact distinct from the reader's report: a numerical model where the step is
computable, otherwise a check against the primary text (Whitehead 1934; Lifshitz–Khalatnikov 1963,
against the Russian original).

Three limits of this setup matter for reading the results. Blindness is relative: authors are
recognizable from the text, and the integrator was never blind. AI readers are not deterministic:
a second run produces a different inventory; the only replication data in this corpus are of three kinds: in Mishra
2025 two readers of the same text independently flagged the same hypothesis, satisfied only by
u₀ = 0; in Ri 2026 the readers of two overlapping segments flagged the same mechanism from different
sides (the count in (3.12); the gain/loss cancellation in the windows); in
Alpöge–Buckmaster–Coiculescu 2026 two segment readers overlapped on one uniformity and one closed
what the other left open. No systematic repeat runs were made. And a limit specific to AI
readers: the published refutations of Li 2008, Otelbaev 2013 and Djitte 2025 are public and may be
part of the readers' training data, so an exact match on those cases cannot be distinguished from
recall. For the rest of the corpus we did not locate public descriptions of the objections, which makes
recall less likely but does not rule out prior exposure: the steps located in Chae 2007 and
Xiong–Zhang 2025 were never published; the Ri 2026 objection has no public refutation; and the
verified sign slip in Córdoba–Martínez-Zoroa 2025 is not, to our knowledge, documented anywhere. The constants mismatch we found in Tao 2016 turned out, on a later check of the blog
comments, to have been posted by a reader in March 2017 and acknowledged by the author; we count
it as a rediscovery, and as a reminder that antecedent checks must be done in a browser, not
through a summarizer. We therefore treat the
three exact matches as consistency checks, not as the main evidence. What is fixed across runs is
the registry format and the four-data rule, which make any reported objection checkable by anyone.

## 4. Evaluation

### 4.1 Corpus and its evolution

Forty-seven cases in seven classes, all selected by the author. (a) Six historical arguments with a
known limit-type error (Cauchy 1821, Ampère 1806, Dirichlet 1857, Lebesgue 1905, Whitehead 1934,
Lifshitz–Khalatnikov 1963). (b) Two specificity controls with a non-limit error: Kempe 1879 and the pre-withdrawal source of
OpenAI's *Algebraicity of Weil classes on split abelian eightfolds* (withdrawn 6 October 2026 for a sign
error in a stabilization-trace count), read blind with the error location pre-registered. (c)
One negative with a non-trivial certificate (bubbling of harmonic maps, Sacks–Uhlenbeck 1981 /
Parker 1996). (d) Five modern proofs later withdrawn or publicly refuted, read blind (Chae 2007, Li 2008,
Otelbaev 2013, Djitte 2025, Xiong–Zhang 2025); three of them (Li, Otelbaev, Djitte) with a public
localization of the error, two (Chae, Xiong–Zhang) withdrawn without one. (e) Four live preprints or disputed papers, read
blind (Ri 2026, Mishra 2025, Ramm 2017, Ramm 2020/21). (f) Twenty-four proofs
without known refutation, read blind except for OpenAI 2026, where blindness is nominal (it was the
first text audited and the motivation of the project): OpenAI 2026, Gallagher–Koch–Planchon 2013,
Tao 2016, Constantin–Ignatova–Vicol 2026, Córdoba–Martínez-Zoroa (arXiv:2410.22920v3, 2025),
Palasek 2026, Alpöge–Buckmaster–Coiculescu 2026, and three model-generated manuscripts of the
openai/math collection (6 October 2026) without Lean formalization: planar Mumford–Shah regularity
(family 366), interior C^{1,α} estimates for infinity-harmonic functions in d ≥ 3 (377), and De
Giorgi's conjecture in dimension eight (375), and two scaling limits in probability, the balanced
six-vertex height field to a Gaussian free field for 0 < c ≤ 2 (225) and half-plane double-dimer
loops to nested CLE₄ (226), the two Haldane-gap manuscripts (268), the four manuscripts on
pointwise multiple ergodic averages for mixing transformations (154), and the companion of the
box-transport paper on universal computation with eventually stationary Navier–Stokes forcing
(376), the L³ bound for the trilinear Hilbert transform (086), the root of the dependency graph
of the ergodic-averages family, and the two harmonic-analysis manuscripts on critical local
smoothing for the three-dimensional wave equation (079) and on Bochner–Riesz multipliers in three
dimensions (078), which claim the same strict Bochner–Riesz range by routes each declares
independent of the other, and the two manuscripts on pointwise convergence for the Schrödinger
equation at the exact Sobolev endpoint s = n/(2(n+1)) in the plane and in dimension n ≥ 3 (080). (g) Four previous editions of openai/math manuscripts
that the collection's history file records as corrected on 6 October 2026 (Ashkin–Teller currents,
two papers on integer Lipschitz heights, incompressible box transport), read blind with the repair
locations pre-registered from the source diff before any report was opened; the four corrected
sections were afterwards read blind as negatives. A fifth case in this class is the previous edition of
*Taming implies compatibility on four-manifolds*, whose repair concerns a cited corollary applied
outside its hypotheses rather than a limit step. One further candidate (Kulik 2026) was discarded
because the text could not be located and is not counted. The full table with verification
artefacts is in the accompanying evaluation report (`VALIDATION.md` in the corpus).

Class (d) was chosen among proofs whose known error is of limit type; those five cases therefore
measure the ability to find a limit error knowing that there is one, not the ability to discriminate.
Discrimination rests on classes (b), (c), (f) and on Ramm 2017; the Weil-classes case is the only
one where a known non-limit error was present in a text the readers processed (one reader read the
first 2106 of 6537 source lines in full and consulted the rest for dependencies). Class (g) is the only positive
control whose ground truth is the authors' own repair rather than a third-party refutation; its
version notes say "corrects", "supplies", "derives", "replaces" and do not say whether the previous
text was false or merely incomplete, so class (g) measures localization of a delegated step.

The catalogue and the steps were amended during the campaign: operation 14 (infinite exponent in
one variable) was added after Xiong–Zhang 2025; the non-triviality check of the limit object in
step 0 after Mishra 2025; the orphaned-subscript check in step 1 after
Córdoba–Martínez-Zoroa; and the measure-theoretic form of operation 5 (extension by zero to an
ambient space of measure zero) was written down with Li 2008. The OpenAI audit predates the campaign
and used the earlier version. Cases read before an amendment do not test it.

### 4.2 Outcomes

| Class | Cases | Outcome |
|---|---|---|
| (a) historical errors | 6 | Erroneous step located in each (the counterexample used only as the verification model, documented as such for Cauchy) |
| (b) specificity | 2 | Kempe: zero limit records, out of scope, no verdict. Weil classes: 62 records, 0 limit objections; the reader marked for review exactly the trace-sign attribution and the "signed double count zero" hypothesis that the withdrawal notice names |
| (c) genuine certificate | 1 | Certificate recognized: no objection |
| (d) withdrawn or publicly refuted, blind | 5 | A limit step flagged in each: exact match with the public localization of the error in Li, Otelbaev, Djitte; in Chae and Xiong–Zhang, withdrawn without a public localization, a step verified here with a numerical model |
| (e) live/disputed, blind | 4 | One verified objection with an infinite counterexample family (Ri); one hypothesis satisfied only by u₀ = 0 (Mishra 2025); one declared conditional link, no objection (Ramm 2017); one verified objection consistent with, and more specific than, the zbMATH review (Ramm 2020/21) |
| (f) no known refutation, blind | 24 | **0 objections in 3793 records**; five reader "merits review" rows in the first seven, all closed by the integrator; in the first five openai/math manuscripts audited, 22 of 23 attributed external statements checked exactly in the cited PDFs, one harmless over-attribution; in the two harmonic-analysis manuscripts (079, 078) the load-bearing inputs (Guth–Wang–Zhang, Ren–Wang) match the cited PDFs and every cross-segment link flagged by a reader was closed in another segment; in the two Schrödinger-endpoint manuscripts (080) the decisive form, a bound uniform in the frequency with no N^ε loss, is declared by the text itself and was verified record by record, and eleven external inputs match the cited PDFs; verified typographical inconsistencies and wording observations |
| (g) repaired editions, blind, pre-registered | 5 | **All nine repaired locations among the items the segment readers flagged** (the reader's first item in 4 of 9 segments, first or second in 6, some item in 9; eight directly, one as a dependent; 45 flagged items in all; details and chronology in the evaluation report), 642 records, 0 objections; in every case classified as an external certificate not reproduced, an attributed statement to verify, or a constant not exhibited. The four corrected sections, read blind as negatives: 208 records, 0 objections; the corrected annulus proof of 232a supplies the seed estimate and delegates the renormalization chain to an appendix its source presents as a sketch. In the taming paper the reader marked the Li–Zhang citation behind the repaired cone equality with "verify statement" (46 records, 0 limit objections) |

*Where the repairs were.* In the six openai/math texts of this corpus that their authors corrected or
withdrew (the four of class (g), the taming paper, the Weil-classes manuscript), the defect named by the
version note or the withdrawal notice sits at a delegated step: a statement attributed to an external
reference in five of them (a circuit estimate; loop and cut estimates; a transmission bound and an
excursion-convergence input; a corollary on cones; a trace-sign convention) and a constant not exhibited
in the sixth. Six selected texts support no rate. They suggest an order of reading for model-generated
manuscripts, the trust perimeter first, and they explain the hits of class (g): the protocol asks readers
to list delegated certificates, and that is where the authors' repairs were. Under a uniform random choice
of the same number of rows per segment, fewer than one direct hit in eight would be expected (45 flagged
items among 642 rows); the informative comparison, a reader with the same model and budget and without
the protocol, was not run.

*Exact match* means that the record the blind reader flagged is the same equation or step that a
published source names, with the citation in the case sheet: Connes (p. 31) and Tao ((6.9)) for Li;
the withdrawal note for Djitte; the author's own note of 14 February 2014, which names (6.34) and
Assertion 6.3, for Otelbaev.

### 4.3 Four cases in detail

**Li 2008 (Riemann hypothesis via an adelic trace formula; arXiv:0807.0090v1, later versions not
audited).** The blind reader's first record was the line where a function h on the ideles J is
extended by zero to the adeles A and then integrated over A. The ideles have measure zero in the
adeles (∏_p(1−1/p) = 0, Mertens); every integral over A of the extension vanishes. This is Connes's
objection (p. 31 of the preprint), and the reader's third record, equation (6.9), is Tao's. The
measure-theoretic form of this operation is now listed in the catalogue; it was written down with
this case. The match was obtained outside PDE and outside the analysis the catalogue was built on,
with the caveat of Section 3 on training data.

**Otelbaev 2013 (Russian; read from page images).** Fifty-four rendered pages, 37 records. The
reader's objection: inequality (6.34), p. 56, asserts a bound quadratic in ‖z‖ from bounds that only
give linear order, and the chain Assertion 6.3 → Theorem 6.1 depends on it. The author's note of 14
February 2014 names exactly (6.34) and Assertion 6.3; Montgomery-Smith's published counterexample in
ℓ₂ (21 January 2014) refutes the abstract Theorem 6.1 and served as the input/output model.

**Ri 2026 (claimed global regularity for Leray–Hopf solutions, live preprint).** Estimate (3.12)
bounds the part of Σ_{k≤n} b(j₀(2k)) with j₀(2k) in a dyadic set S by |S|·max b, where (3.8) gives
j₀(2k) = ⌈log₂k⌉+2. Each dyadic index l ∈ S corresponds to 2^{l−3} values of k, so the number of
terms is Σ_{l∈S} 2^{l−3}, not |S|. Computing the average from the definitions gives 3.006 at n = 2¹⁴,
3.710 at 2¹⁶ and 7.761 at 2²⁵⁷, while the argument needs it bounded; along n_m = 2^{2^{2^m}−2} half
the indices have j₀ = 2^{2^m} and the average is ≥ 2^{m−2} → ∞. Verified by two own implementations,
a third grouped one, an independent reproduction by a second AI system (OpenAI), a PDF check of
(3.8), (3.11), (3.12), and the analytic family; a second external AI review (October 2026)
reproduced the numbers and the family; the author of this paper followed the step-by-step guide with the
PDF in hand, as a non-specialist; no verification by an external specialist has been reported. The author
of the preprint was informed on 30 September 2026, with the script attached, and had not replied as
of 7 December 2026 (the preprint remains at version 1); the two-week courtesy period having elapsed, the
case is named here, in the corpus and in a separate short note (`notes/ri-2026-note.md`). The theorem
claimed in the preprint, global regularity of Leray–Hopf solutions without force, is also incompatible
with the blow-up claimed in [AB]; that bears on the conclusion and not on where the argument fails, and
the objection above does not depend on it.

**Córdoba–Martínez-Zoroa (the base result of the "blowup with smooth forcing" family).** The
reader applied Frullani's integral to the printed computation of the sign of the constant C₀ (Lemma
2.6, p. 13) and obtained the opposite sign. On the PDF, the integration by parts is printed with
"+2∫h₁h₂|h|^{−4} sin(h₁+h₂) g" where the correct expression is "−2∫h₁h₂|h|^{−4} cos(h₁+h₂) g", and
the positivity of C_{K₁,K₂} is applied with the indices in the order opposite to its hypothesis; the
two slips cancel. A one-line model in polar coordinates gives the limit exactly:
(2π/√2)∫₀^∞ J₁(√2R) dR = π > 0. Verified typo, correct conclusion, no objection. A second suspicion,
a threshold "depending only on p" used uniformly in p in Section 4, was the letter β lost in
extraction ("depending only on β_p, β_{p+1}, …" on p. 49): a declared link, not a gap. Both were
classified "merits review" by the reader and closed by the integrator.

### 4.4 Unrefuted proofs: no final objection

Across 24 selected manuscripts without a known refutation, the workflow produced 3793 registry
entries and no final objection. (As of 7 December 2026 the changelog of openai/math records no proof
repair or withdrawal after 7 October for the manuscripts of that collection read here.) These are descriptive outcomes on a purposive corpus, not estimates
of false-positive rates: correctness labels were not independently established for these
manuscripts, entries within a text are dependent, and adjudication by the integrator was not blinded.
The zero is consistent with two readings that the data do not separate, that the texts are correct
at their limit passages and the readers did not fabricate objections, or that a limit error exists
and was missed; the sensitivity side of the evidence is in classes (a), (d) and (g), which have ground
truth. Two of the 24 come with a Lean formalization (OpenAI 2026, released with the manuscript;
Alpöge–Buckmaster–Coiculescu 2026, declared in the arXiv comment and not checked here), which bears on
the formal statement, not on the text. The five reader rows marked "merits review" among the first
seven texts (those outside openai/math) were: the sign of C₀ and
the p-dependence in Córdoba–Martínez-Zoroa (closed against the PDF); the finiteness of the a-priori
envelope (56) and the uniformity in the harmonic index in Alpöge–Buckmaster–Coiculescu (closed
within the text and against the PDF); and the identification with the local theory in Palasek
(closed as a trust perimeter). In a flawed proof the same rows would have been promoted if the
PDF had not closed them; the integrator, who knew the papers' status, is the weak point of this
outcome, and the artefacts for each closure are in the case sheets.

What the readers flagged instead was small and, where checked, mostly real. In Tao 2016 (arXiv v3; the published JAMS
version was not checked), the bound (6.108) in the conclusion of Proposition 6.12 asks for
exp(−K¹⁰) while Proposition 6.13 delivers (6.117) with K^{−1/4}exp(−K¹⁰/2); relaxing the five
transition bounds (6.17), (6.32), (6.56), (6.71), (6.108) to exp(−K¹⁰/2) closes the induction
because (6.148) is written with the exponent −1/4. A reader had posted the same mismatch and
repair on the author's blog in 2017 (Section 3); the two typos on p. 65 that accompany it were not
found there. In Gallagher–Koch–Planchon 2013 (arXiv v3)
the uniformization in τ of (3.9) is invoked by analogy. In Alpöge–Buckmaster–Coiculescu the
finiteness of the a-priori envelope (56) is justified by "local uniformity" when in the iteration
it is a maximum over two values. The readers also recorded the quantifier form of every regularity
claim: in the three forced-blowup constructions (OpenAI 2026, Córdoba–Martínez-Zoroa,
Alpöge–Buckmaster–Coiculescu) the force is C^∞ by series with cutoffs of increasing scale, order by
order (∀m ∃C_m), no Denjoy–Carleman class is claimed or follows, and "uniformly space-time smooth"
means uniform in t up to the singular time, not uniform across orders; in Palasek 2026 the proof
gives exp(−cN_k^θ) decay in frequency, more than the C^∞ stated.

Not everything the readers reported below the objection level was right. Two such claims were found
false: in a previous edition of 232b a height comparison reported as "neither proved nor cited" is
proved in a section outside the reader's segment; and in the local-smoothing manuscript (079) a reader
reported that the justification of a case exclusion was false, which entered our records unverified
and was withdrawn in the final review pass (within the stated range, C₁ ≤ 1 forces c < 5/3 and hence
L_raw ≤ 2, as the text says). Objections and "merits review" rows were all verified before being
recorded; wording observations were recorded as reported, and only those named in the evaluation report
were re-verified in that pass, which also downgraded two of the four recorded for the Schrödinger
manuscripts. The protocol now requires that any observation asserting that a step of an audited text is
false be verified like an objection.

## 5. Step 6 on the OpenAI construction

The OpenAI audit (185 records, four segments) produced no objection, one critical ∃∀ link (Lemma
9.8, where a glyph S read as ℓ² had to be resolved from the raw extraction) closed within the text,
and one scope limitation: the force is flat at the singular point (all space-time derivatives vanish
there, equation (10.6) of [OpenAI]), and the manuscript establishes no bound uniform across derivative orders, nor claims one. [CIV] proved that the force cannot vanish identically on any backward cylinder at the
singular point (their Corollary 2.3) and cannot be real analytic. Combining flatness with the
Denjoy–Carleman theorem gives:

**Theorem A [G1].** Assuming the conclusion of [CIV, Corollary 2.3] for the OpenAI force and its
flatness at the singular point ([OpenAI], (10.6)), that force
belongs to no quasianalytic Denjoy–Carleman class in any space-time neighbourhood of the singular
point, not even on the half-neighbourhood t ≤ 1.

The same step applied to [CIV] itself (99 records, no objection) found that analyticity enters their
Theorem 1.1 at exactly one place, the identity theorem propagating symmetry from a shrinking core to
the fixed ball. Their Remark 2.5 asks whether analyticity can be replaced by rotation invariance of
curl f. It can:

**Theorem [G2].** In [CIV, Theorem 1.1], hypothesis (1.6) (real analyticity of the force in space)
can be replaced by rotation invariance of curl f, with all other hypotheses unchanged. The
difference F = u − R_θ u solves a homogeneous linearized Stokes system once the gradient part of
f − R_θ f is absorbed into the pressure; Fabre's unique continuation theorem [Fabre, Theorem 1.4]
propagates vanishing from an open space-time set, whose existence on each compact time interval follows from the core hypothesis by Baire category,
density in time and continuity giving the rest (details in [G2], not re-verified here). Consequently, at a singular point satisfying the remaining
hypotheses, curl f cannot be rotation invariant on any backward cylinder. For the OpenAI force this
is conditional on the blowup statement (A.13) and the properties recorded in [CIV, Appendix A],
which [CIV] report were compared against the released Lean code by Armstrong and Kuusi.

Both results are short and combine classical tools. They were reviewed adversarially with AI
systems (three passes for Theorem A; five for the second result, four of them with a second
system), and the cited unique-continuation theorem was checked in Fabre's original; neither note has
been reviewed by a human expert.

The statement of [G2] now has an independent proof by specialists. On 18 October 2026 Ingimarson,
Kukavica and Xu posted a preprint [IKX] that answers the same remark of [CIV] with the same theorem
and by the same route: the equation for u − R_φ u with the gradient part of the force difference
absorbed into the pressure, [Fabre, Theorem 1.4], and a Baire category argument for the time thickness
of the core. They add two remarks that [G2] does not contain (invariance under a single rotation of
irrational angle suffices; the analyticity hypothesis of [CIV] can be localized to a shell). [G2] was
registered at Zenodo on 28 September 2026 (DataCite record of the DOI) and sent that day to the authors
of [CIV]; [IKX] does not cite it, and we have no indication that its authors knew of it. We read this as
independent work. It is the only external confirmation, so far, of a statement produced by this
workflow, and it confirms the statement and the route, not our write-up; Theorem A has no such
confirmation. The authors of [CIV] had not replied as of 7 December 2026; version 2 of their preprint
(29 September) leaves Remark 2.5 unchanged, and our antecedent search of 3 October, recorded in the
corpus, predates [IKX]. The results refute nothing: they say what the construction
sacrifices, the regularity and the symmetry of the force at the singular point, conditionally on
the properties the construction is stated to have.

## 6. What the numbers do and do not support

- **Supported.** In blind modern proofs later withdrawn or refuted the readers flagged a limit step,
  three times the publicly named one; in live texts it produces objections that survive numerical and
  analytic verification; it did not emit an objection on 3793 records of twenty-four proofs without known
  refutation; on four author-corrected editions read blind it located all nine repaired steps as
  delegated certificates; its step 6 produces statements on proofs in which it found no objection.
- **Not supported.** A false-positive *rate*, or the correctness of the 24 unrefuted texts: the
  zero objections are descriptive outcomes on a purposive corpus whose correctness labels were not
  independently established, whose entries are dependent, and whose adjudication was not blinded.
  Nor a differential efficacy of the protocol over an ordinary reading with the same models and
  budget: that would need a controlled comparison with a frozen criterion and blind external
  adjudication of a sample, which was not done. Defects that are not
  limit steps: in the trilinear Hilbert transform manuscript an external automatic referee had
  published three such items (an index-boundary hypothesis, an algebraic identity, an inverted
  convention); pre-registered, read and rated sound by the blind readers, flagged by none.
  Expert review of the two notes (the statement of [G2] has an independent proof [IKX]; Theorem A
  has none). That the exact matches are more than recall of public
  refutations (Section 3). Anything about errors that are not of limit type (Kempe 1879 was
  declared out of scope). Anything about the references a proof cites without reproducing.
  Superiority over the agent run or over [CIV]: the agents were tasked with constructing a blowup,
  not with characterizing the force, and [CIV] found the first obstruction.
- **Artefacts to know about.** Text extraction loses Greek letters and inequality signs; one
  reader's "critical link" was an orphaned subscript. Readers vary between runs and were not
  systematically repeated. Authors are recognizable, and the integrator was never blind. Cases were
  selected by the author, and the protocol changed during the campaign (Section 4.1).

### 6.1 Related developments (October–December 2026) and the measured boundary

Two independent instruments have, since the first draft, found defects in texts of this corpus that this
protocol does not look for. An automatic referee (OSVerify, Stanford), which as of 7 December reports five major
and thirteen minor items over eleven openai/math preprints, each verified by human experts [OSV], published
three items on the trilinear Hilbert transform manuscript (086) before our reading: an index-boundary
hypothesis, an algebraic identity, an inverted counting convention. They were pre-registered; the blind readers
read the three passages, rated them sound and flagged none. Bastounis, Circelli and Hansen documented two
mismatches between the Lean formalization of the OpenAI Navier–Stokes proof and its natural-language text, a
derivative count (m+5 against m+4 in Lemma 8.6) and the exponent structure of a pressure-flux bound (10.19),
and argue that faithful autoformalization is in general harder than the halting problem [BCH]; our 185-record
audit of the same natural-language text found its limit passages certified and did not look at the Lean code.
None of these five items is a passage to a limit. The two findings have different standing for this
protocol. The OSVerify items concern the same text the readers received and were not flagged: that is a
measured boundary. The BCH mismatches concern the correspondence between two representations, and the
readers received only one of them, the text: that is a dimension this audit did not examine, not a
second measurement of the same boundary (the quantities involved, derivative counts and exponents, are
also the kind of bookkeeping the protocol does not audit). The three readings of the OpenAI proof,
kernel check with statement audit [Hales], formal/informal comparison [BCH], and limit audit of the
text (this work), ask different questions; whether they are complementary in practice is a hypothesis
this corpus motivates and does not test.

The context moved again before this version. On 20 November 2026 Alpöge and Buckmaster released a
79-page manuscript with a Lean formalization claiming blow-up for the equations without force [AB], and
Alpöge a proof of the generalized Riemann hypothesis released only as Lean code, which Tao lists as the
least digested of the results announced that day [Tao-Nov]. Two consequences for this work. If the
unforced result stands, constraints on the force of forced constructions, the subject of [CIV], [G1],
[G2] and [IKX], no longer bear on the Millennium question itself and remain statements about a class of
constructions. And a proof that exists only as formal code has no text for this protocol to read: the
limit audit applies to natural-language manuscripts and to nothing else. A forum where researchers
comment under their real names on individual manuscripts of the openai/math collection opened in
November [MathHelm]; reader reports of the kind kept in this corpus are raw material for that sort of
digestion, and whether they are of use there is untested.

On disclosure and responsibility the practice here follows the norms Tao has proposed [Tao-views]: every use of
AI is disclosed (the readers are AI systems; the integrator is the author; the two notes were reviewed with a
second system), and the author, who is not a specialist in the audited proofs nor in the analysis used in
the two notes and does not present himself as one, can explain the protocol and the corpus and went through
the Ri computation himself; this is why every claim is stated so that it can be checked without relying on him. All results here are attributed to the
complete human–AI workflow (blind readers, integrator with reference checks and numerical models),
not to the readers alone nor to a fixed catalogue; "sound" in a reader's report means "no pending
obligation identified within the scope of the registry", not that an unreviewed computation is
correct. We note, without engaging it here, that a case
for total opposition to AI in mathematics has been made and accepted for publication [Weinreich]; this paper
reports a practice, its outcomes on a described corpus and its known failures, which is the kind of
evidence that debate needs.

## 7. Reproducibility

The corpus (protocol, 33 case sheets covering the 47 cases, readers' reports verbatim, integrator
checks, verification scripts with outputs, the two mathematical notes, the note on Ri 2026 and this
article) is deposited at Zenodo (doi:10.5281/zenodo.25155466, version 1.3; the DOI is reserved
before circulation and inserted here) and on GitHub (https://github.com/TripleSith/pcl-limit-passage-audit). Third-party PDFs are not redistributed; each sheet gives arXiv or DOI references and exact
page and equation numbers. Scripts are self-contained Python (numpy/scipy/mpmath). Each case sheet records the source
version and access date, the segments and their line ranges, the reader model (Claude Fable 5.1
agents) and instructions, and the integrator's verification artefacts; the readers' reports are kept
verbatim. The instructions given to every agent, verbatim, and a run manifest (launch time, segment,
requested report, hash of the instruction) extracted from the session log are in
`controles/PROMPTS-lectores.md` and `controles/MANIFIESTO-corridas.md`. Per-run time, cost and token
logs were not kept and are not reconstructed.

## Acknowledgments and disclosure

This work was carried out with the assistance of Claude Fable 5.1 (Anthropic) within Claude Code,
which served as the blind readers (as background agents), as the interactive integrator, and as the
first adversarial reviewer of this draft (16 corrections applied). The second mathematical note
[G2] was also reviewed with ChatGPT (OpenAI). The complete preliminary package was then reviewed with
ChatGPT (14 points; the point-by-point reply is in the corpus), and a final pass with Claude Fable 5.2
re-verified the readers' sub-objection observations, the record counts and the two mathematical notes;
it withdrew one observation that had been recorded from a reader without verification and corrected one
record count (642, not 631, rows in the class (g) readings). All verifications against PDFs and all decisions on
what to claim are the author's, who takes responsibility for the text. Version 1.3 (7 December 2026) was
prepared with Claude Fable 5.2: it updates the correspondence status and the external context, and adds the
comparison of [G2] with [IKX].

## References

- [OpenAI] OpenAI, *Finite time blowup for Navier–Stokes*, manuscript and Lean formalization, 8 September 2026.
- [Quanta] K. Kakaes, *AI Has Solved One of Math's $1 Million Millennium Prize Problems*, Quanta Magazine, 8 September 2026, https://www.quantamagazine.org/ai-has-solved-one-of-maths-1-million-millennium-prize-problems-20260908/ (figures: "10,000 or so" agents, "After 88 hours", "an additional 17 hours", "almost 5 million messages", cost "several million dollars" as an estimate attributed to S. Bubeck; the article gives no token figures). Token counts and dollar figures circulated by secondary press are not used here.
- [CIV] P. Constantin, M. Ignatova, V. Vicol, *Regularity of asymptotically axisymmetric solutions to the 3D Navier–Stokes equations with analytic forcing*, arXiv:2609.20803 (2026).
- [G1] D. Giménez, *A quasianalytic obstruction for flat forcing at the singular point of the OpenAI Navier–Stokes construction*, Zenodo, doi:10.5281/zenodo.22925482 (2026).
- [G2] D. Giménez, *Rotation invariance of the curl of the force replaces analyticity in the regularity theorem of Constantin, Ignatova and Vicol*, Zenodo, doi:10.5281/zenodo.23021281 (registered 28 September 2026).
- [IKX] B. Ingimarson, I. Kukavica, Q. Xu, *Regularity of asymptotically axisymmetric Navier–Stokes flows with rotationally invariant curl of the force*, arXiv:2610.25531v1 (18 October 2026).
- [AB] L. Alpöge, T. Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, manuscript (79 pages, version of 20 November 2026) and Lean formalization, https://github.com/tristanbuckmaster/navier-stokes/ (consulted 7 December 2026).
- [Tao-Nov] T. Tao, *Unforced Euler singularity, unforced Navier–Stokes singularity, and the Generalized Riemann Hypothesis*, blog post, 20 November 2026, https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/
- [MathHelm] MathHelm scientific committee, *Introducing MathHelm: a place to discuss AI-generated papers*, guest post on T. Tao's blog, 13 November 2026; https://mathhelm.org/
- [Fabre] C. Fabre, *Uniqueness results for Stokes equations and their consequences in linear and nonlinear control problems*, ESAIM Contrôle Optim. Calc. Var. 1 (1996) 267–302.
- [Chae] D. Chae, *Global regularity for the 3D Navier–Stokes and the 3D Euler equations*, arXiv:0711.2453v1 (15 November 2007); withdrawn by the author the next day.
- [Li] X.-J. Li, *A proof of the Riemann hypothesis*, arXiv:0807.0090v1 (2008); v4 withdrawn July 2008; later versions (2024–2025) not audited.
- [Otelbaev] M. Otelbaev, *Existence of a strong solution of the Navier–Stokes equation*, Mathematical Journal (Almaty) 13 (2013), no. 4; author's note of 14 February 2014; S. Montgomery-Smith, counterexample, 21 January 2014.
- [Djitte] S. M. Djitte, *Pohozaev-like identity for the regional fractional Laplacian*, arXiv:2507.21962v1 (2025); withdrawn (v3, July 2026) with a note naming the invalid step.
- [XZ] S. Xiong, L. Zhang, *On the regularity of Navier–Stokes equations in critical space*, arXiv:2507.03881v1 (2025); withdrawn 3 March 2026 ("contains errors, pending major revision").
- [Ri] M.-H. Ri, *Global regularity for the Navier–Stokes equations with application to global solvability for the Euler equations*, arXiv:2601.15685 (2026).
- [Mishra] R. Mishra, *Global Well-Posedness of the 3D Navier–Stokes Equations in the Limiting Case: Infinitely Nested Logarithmic Improvements*, arXiv:2504.10494 (2025).
- [Ramm17] A. G. Ramm, arXiv:1705.07455 (2017).
- [Ramm20] A. G. Ramm, *Navier–Stokes equations paradox*, Reports on Mathematical Physics (2021), with the hypersingular-integral note of 2020; zbMATH review.
- [Tao] T. Tao, *Finite time blowup for an averaged three-dimensional Navier–Stokes equation*, J. Amer. Math. Soc. 29 (2016) 601–674, https://www.ams.org/jams/2016-29-03/S0894-0347-2015-00838-4/ and arXiv:1402.0290v3 (version audited).
- [GKP] I. Gallagher, G. S. Koch, F. Planchon, *A profile decomposition approach to the L^∞_t(L³_x) Navier–Stokes regularity criterion*, Math. Ann. 355 (2013); arXiv:1012.0145v3 (version audited).
- [Tao-M2] T. Tao, *Math 2.0*, public lecture, Caltech, 9 October 2026; slides and blog post of 10 October 2026, https://terrytao.wordpress.com/2026/10/10/math-2-0/
- [Tao-views] T. Tao, *Terence Tao on AI: a living summary*, https://teorth.github.io/tao-web/ai-views.html (consulted 21 October 2026); see also *Mathematics in the age of AI*, arXiv:2608.16753 (2026).
- [Hales] T. Hales, *What mathematicians should know about the Lean theorem prover: questions of reliability and AI*, guest post on T. Tao's blog, 9 October 2026.
- [BCH] A. Bastounis, F. Circelli, A. C. Hansen, *Navier–Stokes lost in translation: why Lean verification of AI autoformalisation does not guarantee correct natural language proofs*, arXiv:2610.08144 (6 October 2026).
- [AGMAI] Advisory Group on Mathematics and Artificial Intelligence, *General guidelines for the responsible release of AI-generated mathematics* (29 September 2026) and *On OpenAI's release of mathematical results* (6 October 2026), https://agmai.org/
- [OSV] OSVerify, *One-sided verification under limited expert review*, case studies on openai/math preprints, https://osverify.github.io/ (consulted 21 October and 7 December 2026).
- [SS] M. Sienicki, K. Sienicki, *A human audit of OpenAI's AI-generated mathematical proofs*, arXiv:2608.14673v3 (2026).
- [Weinreich] M. Weinreich, *The crisis of AI-generated mathematics*, arXiv:2608.02859v2 (18 October 2026), to appear in Notices Amer. Math. Soc.
- [CMZ] D. Córdoba, L. Martínez-Zoroa, *Finite time singularities of smooth solutions for the 2D incompressible porous media (IPM) equation with a smooth source*, arXiv:2410.22920v3 (2025).
- [Palasek] S. Palasek, *Finite-time blow-up in an elementary model of the 3D Navier–Stokes equations*, arXiv:2605.13827v1 (2026).
- [ABC] L. Alpöge, T. Buckmaster, M. P. Coiculescu, *Extending the Córdoba–Martínez-Zoroa IPM blow-up to uniformly space-time smooth forcing*, arXiv:2609.16470v1 (2026).
- Historical sources: A.-L. Cauchy, *Cours d'analyse de l'École Royale Polytechnique* (1821), Ch. VI, Thm 1; A.-M. Ampère, *Recherches sur quelques points de la théorie des fonctions dérivées*, J. École Polytechnique 6, cahier 13 (1806) 148–181; B. Riemann, *Theorie der Abel'schen Functionen*, J. reine angew. Math. 54 (1857) 115–155 (Dirichlet's principle; Weierstrass 1870); H. Lebesgue, *Sur les fonctions représentables analytiquement*, J. Math. Pures Appl. (6) 1 (1905) 139–216 (Suslin 1917); J. H. C. Whitehead, *Certain theorems about three-dimensional manifolds (I)*, Quart. J. Math. Oxford 5 (1934) 308–320; E. M. Lifshitz, I. M. Khalatnikov, *Problems of relativistic cosmology*, Usp. Fiz. Nauk 80 (1963) 391–438 [Sov. Phys. Usp. 6 (1964) 495–522]; A. B. Kempe, *On the geographical problem of the four colours*, Amer. J. Math. 2 (1879) 193–200; J. Sacks, K. Uhlenbeck, *The existence of minimal immersions of 2-spheres*, Ann. of Math. 113 (1981) 1–24; T. H. Parker, *Bubble tree convergence for harmonic maps*, J. Differential Geom. 44 (1996) 595–633. Exact page and equation numbers are in the case sheets.
