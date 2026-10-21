# Contexto de literatura: openai/math 079 (local smoothing crítico en ℝ³) y 078 (Bochner–Riesz en ℝ³)

Informe de agente de literatura (no lector de auditoría). Fecha: 2026-10-15. Fuentes: web (11 búsquedas + fetches) y los archivos locales `src/079/`, `src/078/` y `CONTENTS.md` de `C:/xampp/htdocs/NSatack/fuentes/openai-math/`. Toda afirmación lleva URL; cuando no encontré algo lo digo explícitamente. Etiquetas: **[H]** = probado por humanos antes del 6-10-2026; **[C]** = conjeturado/abierto antes; **[M]** = nuevo según el manuscrito (sin verificación externa).

Los manuscritos (ambos fechados 24-09-2026, publicados en el repo el 6-10-2026):

- **079** — *Critical local smoothing for the three-dimensional wave equation*. Enunciado principal (Teorema 1.1): ‖Uf‖_{L³(ℝ³×[1,2])} ≤ C_ε‖J^ε f‖_{L³(ℝ³)} ∀ε>0; Corolario 10.6: rango completo 2<p<∞, α>max{0,1−3/p}; Corolario 10.7: maximal half-wave y convergencia c.t.p. para s>1−2/p (p≥3); Teorema 11.1/Corolario 11.2: Bochner–Riesz maximal y no maximal; §11.x: estimación maximal de Kakeya en ℝ³ como consecuencia (ver §5). PDF: https://github.com/openai/math/blob/main/preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/paper.pdf
- **078** — *Bochner–Riesz multipliers in three dimensions*. Enunciado principal: ‖T_δ f‖_{L³(ℝ³)} ≤ C_δ‖f‖_{L³} ∀δ>0; por interpolación y dualidad, rango estricto completo δ>max{3|1/p−1/2|−1/2, 0}, 1≤p≤∞. PDF: https://github.com/openai/math/blob/main/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026.pdf

Entradas en CONTENTS.md (local, líneas 1947–1972): "078. The three-dimensional Bochner–Riesz conjecture. Resolves the three-dimensional Bochner–Riesz conjecture in its strict range…" y "079. Local smoothing in three dimensions. Resolves Sogge's local smoothing conjecture for the Euclidean wave equation in three spatial dimensions… In particular, the critical L³ estimate holds with every positive Sobolev loss." Ninguna de las dos lleva la marca "([Lean](…))" que sí llevan 071, 075, 076, 092, etc. Fuente: https://raw.githubusercontent.com/openai/math/main/CONTENTS.md

---

## A. Familia 079 — local smoothing crítico en ℝ³

### A1. Estado del problema antes del 6-10-2026

**Conjetura.** Sogge (1991) propuso la conjetura de local smoothing: para 2<p<∞, ‖e^{it√−Δ}f‖_{L^p(ℝⁿ×[1,2])} ≲ ‖f‖_{W^{α,p}} para α>max{0,(n−1)(1/2−1/p)−1/p}; en n=3 esto es α>max{0,1−3/p} y el exponente crítico es p=2n/(n−1)=3. [C] Referencias: Sogge, *Propagation of singularities and maximal functions in the plane*, Invent. Math. 1991, https://doi.org/10.1007/BF01245080; Mockenhaupt–Seeger–Sogge, Annals 1992 (https://doi.org/10.2307/2946549) y JAMS 1993 (https://doi.org/10.1090/S0894-0347-1993-1168960-6). (Citas tomadas del .bib local de 079 y del texto de 2502.05973: "The local smoothing problem proposed by Sogge [27], aims to establish sharp space-time L^p-Sobolev estimates for e^{it√(−Δ)} where t∈[1,2]", https://arxiv.org/pdf/2502.05973.)

**ℝ² (resuelto por humanos).** Guth–Wang–Zhang, *A sharp square function estimate for the cone in ℝ³*, arXiv:1909.10693 (v1 24-09-2019, v4 23-06-2020), Annals of Math. 192 (2020), doi:10.4007/annals.2020.192.2.6: "prove a sharp square function estimate for the cone" que da "the local smoothing conjecture for the wave equation in 2+1 dimensions". [H] https://arxiv.org/abs/1909.10693. El ingrediente fuerte es la "wave envelope estimate" (Teorema 1.3 de GWZ según el manuscrito 079, líneas 260–261 y 2519 de `src/079/ALL.tex`).

**ℝ³ (lo que se sabía).** [H]
- Decoupling ℓ² para el cono (Bourgain–Demeter, Annals 2015, doi:10.4007/annals.2015.182.1.9) da la ganancia conjeturada (con pérdida ε) para p ≥ 2(n+1)/(n−1), es decir **p≥4 en n=3**. Confirmado por la introducción de Gan–He–Li–Wu: "For d ≥ 3, the current best result with the ε-loss corresponds to the range p ≥ 2(d+1)/(d−1), which was proved by Bourgain and Demeter" (https://arxiv.org/pdf/2502.05973) y por el propio 079 (líneas 186–189 de ALL.tex: "gives the conjectured gain for p≥4 in three spatial dimensions, leaving the critical p=3 estimate beyond that range").
- Gao–Liu–Miao–Xi, *Improved local smoothing estimate for the wave equation in higher dimensions*, JFA 2023, doi:10.1016/j.jfa.2023.109879: en n=3, p=3, todo α>1/9 (Corolario 1.3 según 079, línea 239–241).
- **Gan–He–Li–Wu**, *On local smoothing estimates for wave equations*, arXiv:2502.05973 (v1 09-02-2025; v2 04-01-2026, "Main results improved; Danqing He and Xiaochun Li are now named authors"): Teorema 1.3 "Conjectures 1.1 and 1.2 are true when n≥3 and p≥p(n)" con p(n)=2+8/(3n−3) para n impar, o sea **p ≥ 10/3 en n=3**; también sharp local smoothing en variedades compactas para n impar. Fuente: https://arxiv.org/abs/2502.05973 y https://arxiv.org/html/2502.05973v2. El manuscrito 079 lo resume igual (líneas 242–252): "Theorem 1.3 of their January 2026 version gives the conjectured gain for p≥10/3, but does not include p=3. Interpolation … gives α>1/12 at p=3".
- Beltran–Hickman–Sogge, *Variable coefficient Wolff-type inequalities and sharp local smoothing estimates for wave equations on manifolds*, APDE 13 (2020), doi:10.2140/apde.2020.13.403: p≥4 para la clase de curvatura cinemática en n=3, y es sharp allí; ejemplos de Minicozzi–Sogge muestran que en variedades generales se necesita p≥10/3 (según 079, líneas 191–204).
- Rozendaal–Schippa, *Local smoothing for rough wave equations*, arXiv:2608.01440 (v1 02-08-2026): coeficientes C^{1,1}/C^r en 2 y 3 dimensiones; según 079 (líneas 205–208) da una estimación diagonal p=3 para α>2/9 en ese marco rugoso. https://arxiv.org/abs/2608.01440
- Sobre "Gan–Oh–Wang": **no encontrado** ningún preprint con esos tres autores sobre local smoothing en ℝ³ en mis búsquedas; el resultado 3D más reciente es Gan–He–Li–Wu (arriba).

**Parte abierta antes del 6-10-2026.** [C] El rango 3≤p<10/3 en n=3 (en particular el punto crítico p=3 con pérdida ε arbitraria). El propio manuscrito lo enmarca así: "The remaining fixed positive loss is the gap addressed by Theorem 1.1" (ALL.tex línea 252). El caso ε=0 (lossless) sigue abierto y 079 declara no tratarlo ("the lossless estimate α=0 is not addressed", PDF.txt).

**Insumos Kakeya/Furstenberg.** [H]
- Ren–Wang, *Furstenberg sets estimate in the plane*, arXiv:2308.08819 (v1 17-08-2023, v3 19-01-2025): "fully resolve the Furstenberg set conjecture in ℝ²"; dim ≥ min{s+t, (3s+t)/2, s+1}; da "an analogue of Elekes' bound for the discretized sum-product problem". https://arxiv.org/abs/2308.08819. 079 usa su Teorema 4.1 en forma discretizada (ALL.tex línea 3582–3612: "Discretized planar Furstenberg estimate … Furstenberg theorem of Ren and Wang [Theorem 4.1]").
- Wang–Zahl, *Volume estimates for unions of convex sets, and the Kakeya set conjecture in three dimensions*, arXiv:2502.17655 (v1 24-02-2025, única versión): "every Kakeya set in ℝ³ has Minkowski and Hausdorff dimension 3". **No** afirma la conjetura maximal de Kakeya (la página de arXiv no la menciona). https://arxiv.org/abs/2502.17655. Divulgación: Quanta 14-03-2025 https://www.quantamagazine.org/once-in-a-century-proof-settles-maths-kakeya-conjecture-20250314/; outline por Guth, arXiv:2508.05475 https://arxiv.org/pdf/2508.05475.
- "Ren–Wang–Zahl": **no encontrado** un preprint con esos tres autores (la búsqueda sólo devolvió Wang–Zahl 2022/2024/2025 y Pramanik–Yang–Zahl 2022). Shmerkin–Wang, *Dimensions of Furstenberg sets and an extension of Bourgain's projection theorem*, APDE 18 (2025), doi:10.2140/apde.2025.18.265 (del .bib de 079).

### A2. ¿Preprint humano 2025–2026 que pruebe lo mismo o algo cercano?

- **Lo mismo (p=3 en ℝ³ con pérdida ε): no encontrado.**
- **Lo más cercano:** Gan–He–Li–Wu, arXiv:2502.05973v2 (04-01-2026), p≥10/3 en ℝ³ (cita exacta arriba). Rozendaal–Schippa arXiv:2608.01440 (02-08-2026) en el marco rugoso. Ambos están citados por 079 (claves `GanHeLiWu2026`, `RozendaalSchippa2026` en `src/079/references.bib`).

### A3. Estado en la colección y comentarios públicos

- **lean/formalization.yaml**: no hay entrada para 078 ni 079, ni títulos con "Bochner-Riesz", "local smoothing" o "wave equation" (fetch de https://raw.githubusercontent.com/openai/math/main/lean/formalization.yaml, 15-10-2026; ~173 fuentes). Coincide con la ausencia de "([Lean](…))" en CONTENTS.md.
- **history.md** (https://raw.githubusercontent.com/openai/math/main/history.md): única entrada fechada 7-10-2026 con 3 retiros (Weil classes on split abelian eightfolds; Kuga–Satake for K3; rational Hodge for products of K3, por "a sign error invalidates a stabilization-trace cancellation argument"), 14 correcciones y 13 actualizaciones de citas. **Ninguna línea menciona 078, 079, Bochner–Riesz, local smoothing, wave equation, Kakeya, restriction ni Schrödinger.**
- Directorios en GitHub (fetch 15-10-2026): ambos contienen sólo `build/`, `README.md` (título, "OpenAI", "September 24, 2026", BibTeX) y el PDF; **sin aviso de retiro ni corrección**. https://github.com/openai/math/tree/main/preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026 y https://github.com/openai/math/tree/main/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026
- **OSVerify** (https://osverify.github.io/, Stanford, "One-Sided Verification Under Limited Expert Review", Nie, Ye, Liu, Wang, Ermon, Zou): muestra 4 de 11 informes de referato sobre openai/math: *Global quantum geometric Langlands at irrational level* (cases/quantum-langlands.html), *A power saving for planar unit distances* (cases/planar-unit-distances.html), *An L³ bound for the trilinear Hilbert transform* (cases/trilinear-hilbert.html), *Cylinder loop weights and planar nesting* (cases/cylinder-loop-weights-and-planar-nesting.html); índice completo en `case-studies.html#paper-referee`. **No hay página para 078 ni 079.**
- **VibeMathed** (https://vibemathed.com/): 1.284 problemas, 517 resueltos, 159 "Lean-verified"; en análisis armónico sólo aparece "Trilinear Hilbert transform, L3 case" (https://vibemathed.com/problem/trilinear-hilbert-transform-l3, "AI-discovered", 50/100). **No encontrado** entrada de local smoothing ni Bochner–Riesz (la página estaba truncada; una búsqueda web con "vibemathed" + esos términos no devolvió nada).
- **AIProofWatch**: **no encontrado** (ninguna búsqueda devolvió un sitio con ese nombre).
- **Catálogo de Hajłasz** (Pitt): https://sites.pitt.edu/~hajlasz/OpenAI_Math_Catalogue.html lista ambos manuscritos; según el fragmento de búsqueda, para el PDF de local smoothing "no entry for this PDF was found in its main-result catalogue or manuscript links as of 12 October 2026" (no pude cargar la página completa: >10 MB).
- **Comentarios de expertos sobre estos dos manuscritos en concreto: no encontrado.** Lo único temático: en *100+ reactions to 100+ solutions* (Proofs and Prompts, 08-10-2026, actualizado 14-10-2026, https://proofsandprompts.com/2026/10/08/100-reactions-to-100-solutions/) Hyunwoo Kwon menciona "the solution to the Falconer distance problem", "local smoothing estimates for wave operators" y "bounds for Kakeya maximal functions" como "central problems in harmonic analysis", sin señalar errores; Kimball Martin: "they somewhat mutedly withdrew some papers and fixed errors in others" (sin nombrar cuáles). Bochner–Riesz no se menciona en toda la página. Contexto general: Nature, *OpenAI posts 700 maths preprints online: mathematicians are up in arms* (https://www.nature.com/articles/d41586-026-03196-8, paywall/redirect; no leído); Tao en Mastodon ("fin de Math 1.0") y statement de la Association for Human Mathematics republicado en su blog el 7-10-2026 (sólo vía cobertura secundaria, p. ej. https://officechai.com/ai/terence-tao-hints-openai-wasnt-behaving-responsibly-by-simultaneously-releasing-300-math-proofs-says-its-making-math-less-fertile/ y https://blog.donweb.com/terence-tao-openai-matematica-math-1-0/). Nada de Tao, Zahl, Wang, Guth o Sogge sobre 078/079 específicamente.

### A4. Resultados externos que la prueba de 079 debería invocar (para cotejar citas)

Según `src/079/references.bib` (32 entradas) y el texto (líneas 255–262, 2493–2498): "The proof uses two external quantitative inputs: the planar Furstenberg theorem of Ren–Wang [Theorem 4.1] and the cone wave-envelope theorem of Guth–Wang–Zhang [Theorem 1.3]" (también cita GWZ Teorema 1.5, línea 2569). Cotejar:
1. GWZ arXiv:1909.10693 / Annals 192 (2020): Teorema 1.3 (wave envelope) y 1.5, "in the smooth-cutoff form used here" (línea 2519) — verificar que la forma con cutoff suave y la versión Hilbert-valued/weighted/probabilística (§3, "We prove the Hilbert-valued, weighted, and probabilistic consequences used here") estén justificadas.
2. Ren–Wang arXiv:2308.08819v3, Teorema 4.1 — 079 enuncia una "Discretized planar Furstenberg estimate" (línea 3582) y la deduce del Teorema 4.1 (línea 3612). Cotejar hipótesis de (δ,s)-sets y constantes.
3. Bourgain–Demeter 2015 Teorema 1.2 (decoupling del cono), Wolff 2000, Łaba–Wolff 2002, Garrigós–Seeger 2009 (contexto y posiblemente la parte "narrow").
4. Bennett–Carbery–Tao 2006, Bourgain–Guth 2011, Guth 2018 (polynomial partitioning / k-broad), Ou–Wang 2022 (broad–narrow para el cono).
5. Peral 1980 / Miyachi 1980 (estimaciones a tiempo fijo con pérdida 2(1/2−1/p)).
6. Para el §11 (consecuencias): Tao 1999 (*Bochner–Riesz implies restriction*, Duke, doi:10.1215/S0012-7094-99-09610-2), Wolff 1999 *Recent work connected with the Kakeya problem* §4 Prop. 4.1 (restricción ⇒ Kakeya maximal), Wang–Zahl 2502.17655 Teorema 1.1.
7. Entradas atípicas en el .bib que conviene revisar: Bateman 1909 (transformaciones conformes, Proc. LMS), Hochman–Shmerkin 2012 (local entropy averages, Annals), Bertsekas–Shreve *Mathematical issues in dynamic programming* (exposición no publicada, mit.edu), Ramsey 1930. Sugieren un argumento de entropía de registros de fase ("the entropy of a finite phase-space record", línea 255) con selección medible; cotejar que las citas se usen con el enunciado correcto.
- **No** aparecen en el .bib: Gan–Oh–Wang (no encontrado como paper), Guth–Hickman–Iliopoulou 2019, teoremas de proyección de Bourgain 2010 (sí están en 078).

### A5. Dependencias internas de 079

- Cita **078** (`OpenAIBochnerRiesz2026`) una sola vez, línea 12682: "For comparison, the separate article [Theorem 1.1 and Corollary 12.4] proves positive-order L³ boundedness and the same strict nonmaximal range by a different argument. That article is not an input to the deduction above." → dependencia **no lógica**.
- **No cita 074** (Kakeya), aunque en §11.x deduce ella misma la estimación maximal de Kakeya en ℝ³ con pérdida h^{−ε} (ec. `eq:kakeya-maximal`, líneas 12716–12737) por la cadena Bochner–Riesz ⇒ restricción (Tao 1999) ⇒ Kakeya maximal (Wolff 1999 Prop. 4.1), y señala: "Wang–Zahl already proved the Hausdorff and Minkowski dimension assertions; the maximal estimate is a stronger quantitative conclusion". Esto **duplica el enunciado principal de 074** ("The Kakeya maximal conjecture in three dimensions", CONTENTS.md línea 1847–1856) sin citarlo. Para el integrador: 079 y 074 pretenden el mismo corolario por rutas distintas.
- **No cita 077 ni 080.** (Claves OpenAI en `src/079/references.bib`: sólo `OpenAIBochnerRiesz2026`.)

---

## B. Familia 078 — Bochner–Riesz en ℝ³

### B1. Estado del problema antes del 6-10-2026

**Conjetura.** [C] T_δ acotado en L^p(ℝⁿ) sii δ>max{n|1/p−1/2|−1/2, 0} (p≠2). En n=3: δ>max{3|1/p−1/2|−1/2,0}; el exponente crítico (donde la condición es δ>0) es p=3 (y p'=3/2). Fefferman 1971 (Annals, doi:10.2307/1970864) prueba que el multiplicador de orden 0 es no acotado para p≠2.

**n=2 (resuelto por humanos).** [H] Carleson–Sjölin 1972, Studia Math., doi:10.4064/sm-44-3-287-299.

**n=3 (lo que se sabía).** [H]
- Lee 2004 (Duke, doi:10.1215/S0012-7094-04-12217-1), vía bilineal de Wolff 2001/Tao 2003: max{p,p'} ≥ 10/3 (según 078, líneas 177–184).
- Guth–Hickman–Iliopoulou, *Sharp estimates for oscillatory integral operators via polynomial partitioning*, Acta Math. 223 (2019) 251–376, arXiv:1710.10349: rango sharp para operadores de Hörmander con fase definida positiva; **las mejoras de Bochner–Riesz que declara son para n≥4**, no para ℝ³ (https://arxiv.org/abs/1710.10349; https://projecteuclid.org/journals/acta-mathematica/volume-223/issue-2/Sharp-estimates-for-oscillatory-integral-operators-via-polynomial-partitioning/10.4310/ACTA.2019.v223.n2.a2.full). Ojo: el encargo mencionaba GHI 2019 para 3D; en 3D lo relevante es Wu.
- **Wu**, *On the Bochner–Riesz operator in ℝ³*, arXiv:2008.13043 (v1 29-08-2020, v2 06-09-2020), J. Anal. Math. 2023, doi:10.1007/s11854-022-0263-y: "We improve the Bochner-Riesz conjecture in" ℝ³ a max{p, p/(p−1)} ≥ 3.25 = 13/4. https://arxiv.org/abs/2008.13043. (Nota: el título que daba el encargo, "A sharp L^p estimate … Bochner–Riesz in ℝ³", no lo encontré; el título real es el de arriba.)
- Guo–Oh–Wang–Wu–Zhang, *The Bochner–Riesz problem: an old approach revisited*, Peking Math. J. 2025 (arXiv:2104.11188), doi:10.1007/s42543-023-00082-4: método pseudoconforme / inducción en dos escalas que transfiere restricción a Bochner–Riesz. https://arxiv.org/abs/2104.11188
- Gan–Wu, *A weighted decoupling inequality and its application to the maximal Bochner–Riesz problem*, arXiv:2403.05017 (2024): resultado maximal en ℝ³ más allá de la interpolación real. https://arxiv.org/abs/2403.05017
- **Gao–Wu–Xi**, *Sharp microlocal Kakeya–Nikodym estimates for eigenfunctions with applications*, arXiv:2509.01116 (v1 01-09-2025, v4 25-03-2026): Corolario 1.3 "δ>3|1/2−1/p|−1/2 whenever max{p,p′}≥22/7"; Corolario 1.2 extensión L^p→L^p con p ≥ 2(3n+2)/(3n−2) = 22/7 en n=3. https://arxiv.org/abs/2509.01116 y https://arxiv.org/html/2509.01116v4. **Este es el mejor rango humano conocido para Bochner–Riesz en ℝ³ antes del 6-10-2026: max{p,p'} ≥ 22/7 ≈ 3.143.**
- Wang–Wu, *Restriction estimates using decoupling theorems and two-ends Furstenberg inequalities*, arXiv:2411.08871 (v1 13-11-2024, v3 19-12-2024): "a restriction estimate for p>22/7 in three dimensions", usando Furstenberg planar; implica la cota 5/2 hairbrush de Wolff. https://arxiv.org/abs/2411.08871
- Tao 1999: Bochner–Riesz ⇒ restricción (Duke, doi:10.1215/S0012-7094-99-09610-2). Dirección inversa parcial: Bourgain 1991 (GAFA Seminar, doi:10.1007/BFb0089225).

**Parte abierta antes del 6-10-2026.** [C] En n=3, el rango 3 ≤ max{p,p'} < 22/7, en particular p=3 con δ>0 arbitrario (y, dual, p=3/2). El manuscrito 078 reclama exactamente eso [M]. Por Tao 1999, su teorema implica la conjetura de restricción esférica L^∞→L^p(ℝ³), p>3 (078, líneas 207–214), que también es abierta para humanos (mejor rango humano: p>22/7, Wang–Wu).

**Insumos Kakeya/Furstenberg** (mismos que A1): Ren–Wang 2308.08819v3 (Teorema 4.1 en forma discreta: 078 enuncia "Theorem [Ren–Wang, discrete form]" en línea 1215 y "This is Theorem 4.1 of Ren–Wang, expressed using its…" en línea 1237); teoría de proyecciones Marstrand 1954, Kaufman 1968, Bourgain 2010 (*The discretized sum-product and projection theorems*), Oberlin 2012, Orponen–Shmerkin 2023 (Hausdorff dim de Furstenberg y proyecciones), Orponen–Shmerkin 2026 (*Projections, Furstenberg sets, and the ABC sum-product problem*), Shmerkin–Wang 2025 (distance sets), Orponen–Shmerkin–Wang 2024 (radial projections). Wang–Zahl **no** está en el .bib de 078.

### B2. ¿Preprint humano 2025–2026 que pruebe lo mismo o algo cercano?

- **Lo mismo (p=3, ℝ³, todo δ>0): no encontrado.**
- **Zipeng Wang**, *L^p-boundedness of the Bochner–Riesz operator*, arXiv:2501.12742 (v1 22-01-2025 … v6 09-06-2026): 078 dice (línea 199–200) "Zipeng Wang has also proposed a proof of the Bochner–Riesz conjecture in all dimensions [version 6, Theorem One]". **Según la página de arXiv (abstract vigente, fetch 15-10-2026), el resultado enunciado es parcial**: acotación en L^p(ℝⁿ) para 0<Re δ<1/2 y (n−1)/(2n) ≤ 1/p ≤ (n+1)/(2n), es decir, sólo una banda de exponentes alrededor de p=2, no la conjetura completa. https://arxiv.org/abs/2501.12742 y https://arxiv.org/html/2501.12742v5. Discrepancia a cotejar entre la frase de 078 y el abstract; no encontré aceptación de ese preprint por la comunidad.
- **Lo más cercano verificado:** Gao–Wu–Xi arXiv:2509.01116v4 (25-03-2026), max{p,p'} ≥ 22/7 (cita exacta en B1), citado por 078 como `GaoWuXi2026`.

### B3. Estado en la colección y comentarios públicos

Idéntico a A3: sin entrada en `lean/formalization.yaml`, sin mención en `history.md` (7-10-2026), directorio en GitHub sin aviso, sin página en OSVerify, sin entrada visible en VibeMathed, AIProofWatch no encontrado, ningún comentario de experto específico (Bochner–Riesz no aparece siquiera en las "100+ reactions").

### B4. Resultados externos que la prueba de 078 debería invocar

Según `src/078/references.bib` (42 entradas) y el texto (línea 228: "The geometric input here is the sharp planar Furstenberg estimate of Ren and Wang"):
1. Ren–Wang 2308.08819v3, Teorema 4.1, en la "discrete form" que 078 enuncia como Teorema [Ren–Wang, discrete form] (línea 1215: (ρ,d,ρ^{−η₀})-set de cuadrados, familias de tubos (ρ,s,ρ^{−η₀})-set de cardinal ~M, cota para #⋃T(p)). Cotejar que la traducción respete las hipótesis de no-concentración de Ren–Wang.
2. Teorema de proyección pesado "with parameter tags" (línea 1252) — derivado interno; cotejar contra Bourgain 2010, Orponen–Shmerkin 2023/2026, Oberlin 2012.
3. Herramientas de entropía: Shannon 1948, Kullback–Leibler 1951, Tao 2010 (*Entropy*, nota expositiva), Hochman 2014 (Annals, inverse theorem for entropy), Hochman–Shmerkin 2012; Loomis–Whitney 1949.
4. Guth 2016 (restricción, polynomial partitioning), Wang–"Brooms" 2020 (clave `WangBrooms2020`: probablemente Wang, *A restriction estimate in ℝ³ using brooms*, Duke 2022 — cotejar clave/cita), Wolff 2001, Tao 2003, Lee 2004, Bourgain 1991, Córdoba 1975/1977.
5. Para la interpolación/dualidad final: Stein 1956 (interpolación analítica), Bochner 1935/1936, Riesz 1923, Herz 1954, Welland 1975 (caso radial).
6. **No** invoca decoupling de Bourgain–Demeter, ni GWZ wave envelope, ni Wang–Zahl, ni GHI 2019 (no están en el .bib). El manuscrito dice explícitamente (línea 213–226) que las extensiones esféricas de 077 y el local smoothing de 079 "are not inputs to the argument here".

### B5. Dependencias internas de 078

- Cita **077** dos veces (claves `OpenAISphere2026` = *Elliptic capacity propagation and Fourier restriction to the sphere*; `OpenAIDiagonal2026` = *Diagonal Fourier extension for positively curved surfaces in three dimensions*), líneas 214–218: la extensión esférica L^∞→L^p, p>3, "also proved in [OpenAISphere2026, Theorem 1.1]" (078 la obtiene de Tao 1999); el teorema diagonal de superficies generales "is not deduced here".
- Cita **079** (`OpenAILocalSmoothing2026`) líneas 221–226: ruta independiente al mismo rango fijo (Cor. 11.2) y cotas maximales (Thm 11.1); "These results are not inputs to the argument here".
- **No cita 074 ni 080.**
- Resumen del grafo (sólo citas de comparación, ninguna lógica según los propios textos): 079 → 078; 078 → 077 (×2), 078 → 079. 074 y 080 no aparecen en ninguno de los dos .bib. Para el integrador: 078 y 079 reclaman de forma independiente el mismo corolario (Bochner–Riesz estricto en ℝ³ y, vía Tao 1999, restricción esférica p>3), y 079 además reclama (sin citar 074) la estimación maximal de Kakeya en ℝ³ que es el enunciado principal de 074 — tres manuscritos con conclusiones solapadas por rutas que declaran ser distintas.

---

## Resumen para el integrador

| | 079 local smoothing | 078 Bochner–Riesz |
|---|---|---|
| Mejor resultado humano previo en ℝ³ | Gan–He–Li–Wu 2502.05973v2 (01-2026): p ≥ 10/3; en p=3, α>1/12 por interpolación | Gao–Wu–Xi 2509.01116v4 (03-2026): max{p,p'} ≥ 22/7 |
| Reclamo del manuscrito [M] | p=3, todo ε>0; rango completo 2<p<∞ | p=3, todo δ>0; rango estricto completo |
| Preprint humano igual | no encontrado | no encontrado (Zipeng Wang 2501.12742 reclama menos de lo que 078 le atribuye) |
| Lean / history.md / avisos | no / no / ninguno | no / no / ninguno |
| OSVerify / VibeMathed / AIProofWatch / expertos | no / no / no encontrado / ninguno específico | idem |
| Inputs externos clave | GWZ Thm 1.3 y 1.5 (wave envelope); Ren–Wang Thm 4.1 (discreto); Tao 1999 y Wolff 1999 §4 para corolarios | Ren–Wang Thm 4.1 (discreto); teoría de proyecciones (Bourgain 2010, Orponen–Shmerkin); entropía (Hochman 2014) |
| Citas internas | → 078 (comparación) | → 077 ×2, → 079 (comparación) |

Búsquedas realizadas: 11 (WebSearch) más fetches de arXiv, GitHub raw, OSVerify, VibeMathed, Proofs and Prompts.
