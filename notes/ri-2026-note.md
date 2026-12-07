# A counting error in estimate (3.12) of arXiv:2601.15685

**Dario Giménez** — Independent researcher, Montevideo, Uruguay — dario@onland.com.uy

Note of 21 October 2026, revised 2 November and 7 December 2026. Found on 26 September 2026 by two blind AI readers (Claude Fable 5.1, Anthropic) following the limit-passage audit protocol (PCL); verified by the author with two independent implementations, a PDF check and an analytic argument, and reproduced by a second AI system (OpenAI, 27 September 2026). The author of the preprint was informed on 30 September 2026 and had not replied as of 7 December 2026. This note is part of the PCL evaluation corpus (doi:10.5281/zenodo.ZENODO-CORPUS-DOI), case sheet `controles/FICHA-ri-2026.md`.

## 1. The claim and the step

M.-H. Ri, *Global regularity for the Navier–Stokes equations with application to global solvability for the Euler equations*, arXiv:2601.15685v1 (22 January 2026), asserts (Theorem 1.1) that every Leray–Hopf solution in ℝ^d, d ≥ 3, with u₀ ∈ H^s, s ≥ −1 + d/2, is globally regular, with a bound independent of the viscosity, and deduces (Theorem 4.2) global solvability for Euler. The proof rests on a uniform critical bound (3.30) whose constant must not depend on the frequency block. That constant is traced back, through (3.14), (3.15) and the absorption in (3.29), to the averaging estimate (3.12) on p. 13:

for n ≥ n₀, with j₀(2k) = ⌈log₂ k⌉ + 2 by (3.8),

 Σ_{k=1}^{n} b(j₀(2k)) ≤ 3n.

The weights come from the definitions (2.2) and (3.1): a(j) = log₂ j if j lies in one of the windows [2^{2^m} − m, 2^{2^m} + m], m ∈ ℕ, and a(j) = 1 otherwise; b(j) = 2^{−j−1} Σ_{i=1}^{j} 2^i a(i), so that b(j) = b(j−1)/2 + a(j)/2. The enlarged windows of (3.5) are [2^{2^m} − m, 2^{2^m} + 2m], and S(n) is the set of indices l ≤ n lying in them. Lemma 3.1 gives b ≤ 2 outside the enlarged windows and b(j) ≤ log₂ j inside; Lemma 3.2 bounds |S(n)| by O((log₂ log₂ n)²).

## 2. The count

The sum in (3.11) runs over the integers k = 1, …, n. The proof of (3.12) splits it into the k with j₀(2k) ∉ S(⌈log₂ n⌉ + 2), bounded by 2n using b ≤ 2, and the k with j₀(2k) ∈ S(⌈log₂ n⌉ + 2), bounded by

 |S(⌈log₂ n⌉ + 2)| · max b(j₀(2k)) ≤ |S| · log₂(⌈log₂ n⌉ + 2) ≤ n (n ≥ n₀).

The first inequality replaces "the sum over the k whose index lies in S" by "the number of indices in S times the maximum term". This cardinality argument omits the multiplicities and does not justify the bound: j₀(2k) = l for every k with 2^{l−3} < k ≤ 2^{l−2}, i.e. for 2^{l−3} values of k when the block is complete (l ≥ 3; for the last block, min(n, 2^{l−2}) − 2^{l−3} values; k = 1 gives l = 2). The number of terms in the second part is Σ_{l∈S} c_l(n) with these multiplicities, not |S|, and when ⌈log₂ n⌉ + 2 lies in a window this is a fixed fraction of n, while the terms there are of size log₂ log₂ n.

Example, n = 16 (computed from the definitions): the second part has 15 terms and sums to 23.96; the bound used in the text, |S(6)| · max b = 4 · 1.9528, is 7.81. At n = 16 the total 24.71 is still below 3n = 48; the point is that the number of terms grows like n, not like |S|.

## 3. The average is unbounded

Let A(n) = (1/n) Σ_{k=1}^{n} b(j₀(2k)). Computed from (2.2), (3.1), (3.5), (3.8) with the ceiling in j₀ (the reading printed on p. 11 and p. 13), by grouped floating-point summation (the analytic family below needs no numerics):

| n | A(n) | ⌈log₂ n⌉ + 2 in a window |
|---|---|---|
| 2^14 | 3.006 | yes (m = 2) |
| 2^16 | 3.710 | yes |
| 2^20 | 1.545 | no |
| 2^100 | 1.000 | no |
| 2^255 | 7.232 | yes (m = 3) |
| 2^257 | 7.761 | yes |
| 2^300 | 1.000 | no |

With the floor in j₀ the block endpoints shift and the values change slightly, with the same behaviour. Far from the windows A(n) equals 1 to three decimals (n = 2¹⁰⁰, 2³⁰⁰). Just past an enlarged window the average is still large: for N_m = 2^{J_m+2m−1}, whose index ⌈log₂ N_m⌉ + 2 = J_m + 2m + 1 lies outside S, the geometric tail of b (b(l) ≥ 2^{r−l−1} a(r) for l ≥ r = J_m + m) gives A(N_m) ≥ (m+2)/8, numerically 1.902 and 2.292 for m = 2, 3. The failure of (3.12) is therefore not confined to indices inside the enlarged windows.

Analytic family. Let J_m = 2^{2^m} and n_m = 2^{J_m − 2}. Exactly half of the integers 1 ≤ k ≤ n_m satisfy j₀(2k) = J_m. Since all terms in (3.1) are positive, b(J_m) ≥ 2^{−J_m−1} · 2^{J_m} a(J_m) = a(J_m)/2 = 2^{m−1}, because J_m is the centre of its window and a(J_m) = log₂ J_m = 2^m. Hence

 A(n_m) ≥ ½ b(J_m) ≥ 2^{m−2} → ∞ (m → ∞),

numerically 3.006, 6.682, 14.359 for m = 2, 3, 4. No choice of n₀ makes (3.12) valid: the bound fails for infinitely many n with a lower bound that grows.

## 4. What this does and does not imply

If (3.12) does not hold with a universal constant, C₂ in (3.15) carries a factor of order log₂ log₂ n on the blocks whose index lies in a window, the absorption in (3.29) is not uniform in the frequency, and (3.30), on which Theorems 1.1 and 4.2 rest, is not established by the argument as written. This note does not claim that Theorem 1.1 is false, nor that the method cannot be repaired with a different weight; it records that the printed proof of (3.12) counts dyadic indices where it must count integers, and gives an explicit family of counterexamples to the estimate as stated. The lesson for readers of such proofs is general: a many-to-one change of index (integers k → dyadic indices l) loses the sum unless the multiplicities are kept.

## 5. Verification record

1. Two blind readers (26 September 2026), reading lines 1–720 and 700–1395 of the extracted text separately, flagged the same mechanism from two sides: the count in (3.12) and the gain/loss cancellation in the windows.
2. Integrator's first implementation, grouped by dyadic index (`controles/ri_averaging_check.py`, output `controles/salida-ri-averaging.txt`).
3. Second implementation by direct enumeration up to n = 2^18 and exact grouped computation up to n = 2^397, including the n = 16 table, the floor/ceiling readings and the family n_m (`controles/ri_check_v2.py`, 27 September; the k = 1 term of the grouped function corrected after an external review).
4. Independent reproduction by a second AI system (OpenAI, 27 September 2026), re-derived from the definitions rather than copied from the first scripts: recurrence of order O(p) with assertions, three routes agreeing (`controles/ri_check_v3_openai.py`). The two own implementations use different logic (grouping by dyadic index; direct enumeration), so a shared transcription error would not pass unnoticed between them; the analytic family in Section 3 needs no computation at all.
5. PDF check of (2.2), (3.1), (3.5), (3.8), (3.11), (3.12) and of the uses in (3.14), (3.15), (3.29)–(3.30) on the rendered pages; a step-by-step guide for a human verification with the PDF in hand is in `controles/RI-2026-verificacion-humana.md`. The author of this note followed that guide himself; he is not a specialist in the field and does not present himself as one. No verification by an external specialist has been reported to him. A second external review (October 2026) reproduced the numbers and the analytic family and corrected the statement about the average outside the windows that an earlier draft of this note contained.

Reproduce: `python controles/ri_check_v2.py` prints every number quoted above.

## 6. Correspondence

A neutral letter, phrased as a question and with the script attached, was sent to the author of arXiv:2601.15685 on 30 September 2026. No reply had been received as of 7 December 2026, and the preprint remains at version 1. In accordance with the corpus policy (two-week courtesy period before naming a live preprint), the case is now named.

On 20 November 2026 L. Alpöge and T. Buckmaster released a manuscript, with a Lean formalization, claiming finite-time blow-up for the three-dimensional equations without force from smooth compactly supported data (https://github.com/tristanbuckmaster/navier-stokes/). If that result stands, the theorem claimed in arXiv:2601.15685 is false. That bears on the conclusion of the preprint, not on where its argument fails; the objection of this note is to one printed estimate and does not depend on it.

## References

- M.-H. Ri, *Global regularity for the Navier–Stokes equations with application to global solvability for the Euler equations*, arXiv:2601.15685v1 (2026).
- D. Giménez, *Limit-passage audit protocol (PCL): evaluation corpus*, version 1.3, Zenodo, doi:10.5281/zenodo.ZENODO-CORPUS-DOI (2026): `controles/FICHA-ri-2026.md`, `controles/control-ciego-ri-2026.md`, `controles/RI-2026-verificacion-humana.md`.

License: CC BY 4.0 (text), MIT (scripts).
