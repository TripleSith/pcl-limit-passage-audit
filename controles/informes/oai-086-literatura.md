# Informe de literatura — openai/math familia 086: "An L³ bound for the trilinear Hilbert transform"

Fecha del informe: 2026-10-15. Agente de literatura (no lector de auditoría). No se leyó el manuscrito en detalle: sólo introducción, bibliografía y títulos de secciones (src/086 local). Toda afirmación lleva URL; "no encontrado" indica búsqueda sin resultado, no inexistencia.

Manuscrito: openai/math, familia 086, campo "Real and complex analysis", preprint fechado 5-10-2026, autor "OpenAI".
URL: https://github.com/openai/math/blob/main/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf
Enunciado (CONTENTS.md, familia 086): la transformada de Hilbert trilineal en valor principal con desplazamientos x−t, x−2t, x−3t (pendientes 1,2,3) es acotada de L³(ℝ)×L³(ℝ)×L³(ℝ) a L¹(ℝ). "This resolves the L³ exponent case of the standard conjecture for slopes 1, 2, 3." (https://github.com/openai/math/blob/main/CONTENTS.md)
Cómo se clasifica: `lean_family: false` (families.json local); 11 referencias bibliográficas; subject class 42B20, 42B25, 11B30; keywords "Trilinear Hilbert transform, quadratic phases, Gowers norms, multilinear singular integrals".

---

## 1. Estado del problema antes del 6-10-2026

### 1a. El problema y lo que era conocido (probado por humanos)

- **Caso bilineal (probado).** Lacey–Thiele, "L^p estimates on the bilinear Hilbert transform for 2<p<∞", Ann. of Math. 146 (1997) 693–724 (https://annals.math.princeton.edu/articles/13184) y "On Calderón's conjecture", Ann. of Math. 149 (1999) 475–496 (https://arxiv.org/abs/math/9903203). Resuelven la conjetura de Calderón para la transformada bilineal; el exponente extremo r = 2/3 quedó abierto (Tao 2007, abajo).
- **Formulación del problema trilineal (conjeturado, abierto).** Tao, "Open question: boundedness of the trilinear Hilbert transform", blog, 10-05-2007: https://terrytao.wordpress.com/2007/05/10/open-question-boundedness-of-the-trilinear-hilbert-transform/ . Operador T(f,g,h)(x)=p.v.∫ f(x+t)g(x+2t)h(x+3t) dt/t; conjetura L^p×L^q×L^r→L^s con 1/s=1/p+1/q+1/r, 1<p,q,r<∞. Tao escribe que la conjetura es desconocida "for any exponents p,q,r" (incluso p=q=r=4). Explica la obstrucción: invariancia por modulación cuadrática T(q_{-3ξ}f,q_{3ξ}g,q_{-ξ}h)=q_{-ξ}T(f,g,h) (las cuadráticas tienen tercera derivada nula), por lo que los paquetes de onda del caso bilineal producen una divergencia logarítmica al sumar bosques; sugiere que habrá que invocar la teoría moderna de Szemerédi para progresiones de longitud 4 (nilsecuencias de 2 pasos). El hilo no tiene comentarios 2025–2026 (último: 27-12-2017). Los comentarios mencionan normas U³ (Gil Kalai, 2007) y el modelo de Walsh del bilineal (Di Plinio, 2014) sólo de paso.
- **Cancelación sublogarítmica (probado).** Tao, "Cancellation for the multilinear Hilbert transform", arXiv:1505.06479 (mayo 2015), Collect. Math.: https://arxiv.org/abs/1505.06479 ; nota del blog: https://terrytao.wordpress.com/tag/multilinear-hilbert-transform/ . Mejora la cota trivial log(R/r) de la transformada trilineal truncada a o(log(R/r)) usando los lemas de regularidad aritmética y conteo de Green–Tao; la ganancia viene de que la integral principal sobre la nilvariedad se anula porque dt/t es impar. Tao señala que esos métodos "probably can't remove the logarithmic growth entirely". Es la primera conexión explícita entre el problema y la uniformidad de orden superior (normas de Gowers/nilsecuencias).
- **Cancelación de tipo potencia (probado).** Durcik–Kovač–Thiele, "Power-type cancellation for the simplex Hilbert transform", arXiv:1608.00156, J. Anal. Math. 139 (2019) 67–82: https://arxiv.org/abs/1608.00156 . Cotas L^p para la transformada "simplex" truncada que crecen como una potencia <1 del logaritmo del rango de truncación; los autores afirman que la acotación para n≥2 "is a major open problem". (Nota: el simplex Hilbert transform de Durcik–Kovač–Thiele es una forma multilineal distinta del trilineal unidimensional de Tao; n=2 es el "triangular Hilbert transform".) Zorin-Kranich, "Cancellation for the simplex Hilbert transform", arXiv:1507.02436 (no verificado en esta búsqueda; citado desde memoria, cotejar).
- **Modelos de Walsh/diádicos (parcial, probado).** Kovač–Thiele–Zorin-Kranich, "Dyadic triangular Hilbert transform of two general functions and one not too general function", Forum Math. Sigma (2015), arXiv:1506.00861: https://arxiv.org/abs/1506.00861 — cotas para el modelo diádico sólo cuando una de las funciones es esencialmente unidimensional. Kovač, "On a trilinear form related to the Carleson theorem", arXiv:1212.6334: https://arxiv.org/abs/1212.6334 . Christ–Durcik–Roos, "Trilinear smoothing inequalities and a variant of the triangular Hilbert transform", arXiv:2008.10140 (2020): https://arxiv.org/abs/2008.10140 — dicen que determinar si el triangular Hilbert transform satisface alguna cota en espacios de Lebesgue "is a significant open problem". Demeter–Thiele, "On the two-dimensional bilinear Hilbert transform" (Amer. J. Math. 2010) y Demeter–Tao–Thiele, "Maximal multilinear operators" (Trans. AMS 2008): no verificados por URL en esta búsqueda; cotejar antes de citar.
- **Variantes curvas (probado, distinto operador).** Hu–Lie, "On the curved trilinear Hilbert transform", arXiv:2308.10706 (21-08-2023): https://arxiv.org/abs/2308.10706 — acotación L^{p1}×L^{p2}×L^{p3}→L^r en el rango de Hölder–Banach para f(x−t)g(x−t²)h(x−t³) ("Rank II LGC"). Hu–Lie, "On the boundedness of the curved trilinear Hilbert transform and the curved n-linear maximal operator in the quasi-Banach regime", arXiv:2511.07373 (10-11-2025): https://arxiv.org/abs/2511.07373 — extiende al rango cuasi-Banach 1/2<r<∞ bajo condición no resonante (α_j distintos). VibeMathed y el propio manuscrito 086 citan la "Conjecture 1.7" de arXiv:2308.10706 como formulación del problema rectilíneo y la Sección 1.2 de arXiv:2511.07373 como constancia de que el problema rectilíneo seguía abierto en noviembre de 2025 (los resúmenes de arXiv no muestran esas secciones; cotejar en el PDF).

### 1b. ¿Alguien afirmó una cota L^p antes?
No encontrado. Ninguna fuente localizada (Tao 2007/2015, Durcik–Kovač–Thiele 2019, Christ–Durcik–Roos 2020, Hu–Lie 2023/2025, VibeMathed 2026) registra una cota L^p humana para el trilineal rectilíneo con pendientes distintas; todas lo describen como abierto. VibeMathed (2026-10-07) resume: "the trilinear case remains open because quadratic modulations survive in the associated four-linear form" (https://vibemathed.com/problem/trilinear-hilbert-transform-l3).

### 1c. El teorema inverso cuantitativo de Leng–Sah–Sawhney (LSS)
- Leng–Sah–Sawhney, "Quasipolynomial bounds on the inverse theorem for the Gowers U^{s+1}[N]-norm", arXiv:2402.17994 (v1 feb. 2024, v3 ago. 2024): https://arxiv.org/abs/2402.17994 . Para f:[N]→ℂ 1-acotada con ‖f‖_{U^{s+1}[N]}≥δ, existe una nilsecuencia de paso s con complejidad/dimensión ≤ exp(log(1/δ)^{C_s}) y correlación ≥ exp(−log(1/δ)^{C_s}). Mejora Green–Tao–Ziegler (arXiv:1009.3998, sin cotas) y Manners (arXiv:1811.00718, cotas dobles exponenciales); usa la equidistribución de nilsecuencias de Leng. Aplicación conocida: cotas para r_5(N) y Szemerédi en general (Leng–Sah–Sawhney, companion paper).
- **Cómo entra en el problema:** según la introducción del manuscrito 086 (leída sólo para esto): usa "[Theorem 1.2]{LSS2024}" en el caso de grado dos (U³) como "quantitative structural input", y afirma que "The inverse theorem alone does not sum the scales" — la suma de escalas (compresión de proyecciones, localización por curvatura cuadrática, conteo con frecuencias separadas) es lo que el manuscrito presenta como nuevo. Antes del manuscrito, la única conexión publicada entre uniformidad de orden superior y el trilineal es la cancelación sublogarítmica de Tao 2015 (vía regularidad aritmética, no vía inversa cuantitativa). **No encontrado** ningún trabajo humano que use LSS para el trilinear Hilbert transform (búsqueda "Leng Sah Sawhney … trilinear Hilbert" y "trilinear/simplex Hilbert transform Gowers inverse theorem 2024/2025": sin resultados pertinentes).

Clasificación: caso bilineal = probado por humanos; trilineal rectilíneo = conjeturado (Tao 2007; Hu–Lie Conj. 1.7); cota L³×L³×L³→L¹ con pendientes 1,2,3 = **nuevo según el manuscrito**.

---

## 2. ¿Preprint humano 2025–2026 que pruebe lo mismo o algo cercano?

**No encontrado.** Búsquedas (arXiv/Google, 4 consultas) no arrojaron ningún preprint humano 2025–2026 con una cota L^p para el trilineal rectilíneo. Lo más cercano, todos sobre operadores distintos:
- Hu–Lie, arXiv:2511.07373 (nov. 2025): trilineal **curvo**, régimen cuasi-Banach. https://arxiv.org/abs/2511.07373
- Becker–Durcik, "The shifted bilinear Hilbert transform", arXiv:2603.20173 (2026; bilineal; sólo visto en una lista de referencias, no verificado). 
- Lin–Slavíková, "Rough averages of triangular Hilbert transforms", arXiv:2607.20206 (jul. 2026): operador bilineal (paraproducto torcido con núcleo rugoso); su resumen no menciona el trilineal rectilíneo. https://arxiv.org/abs/2607.20206
- Bényi–Hu–Lie, arXiv:2507.04467 (2025): Hilbert–Carleson bilineal a lo largo de curvas (bilineal).
- Pith Review (set. 2026) describe un trabajo sobre "Boundedness of Multilinear Hilbert Transforms Along Moment Curves" (arXiv 2609.07513), curvas de momento, n≥3: https://pith.science/paper/2609.07513 (reseña automática; no verificado el arXiv).
Un resultado de búsqueda afirma que "a 2026 arXiv paper says no L^p bounds are currently known for the trilinear Hilbert transform" sin identificar el paper; no pude confirmar cuál es.

---

## 3. Estado en la colección y comentarios públicos

- **lean/formalization.yaml** (https://raw.githubusercontent.com/openai/math/main/lean/formalization.yaml): 173 entradas; **086 no figura**. Las únicas entradas "Hilbert" son "The maximal triangular Hilbert transform at the symmetric point" (24-09-2026; OAI.TriangularHilbert.main_estimate) y "A doubling Hilbert subset with no finite-dimensional bi-Lipschitz embedding" (25-09-2026). families.json local: `lean_family: false`, `lean: false`.
- **history.md** (https://raw.githubusercontent.com/openai/math/main/history.md): única sección, 7-10-2026; 3 retiros (Weil classes/K3, Kuga–Satake, Hodge racional para productos de K3, por error de signo), correcciones (Lipschitz heights, Kähler MMP, hypersymplectic, Box Transport, BSD) y adiciones. **086 no aparece ni como corregido ni como retirado.**
- **GitHub issues** (https://github.com/openai/math/issues?q=trilinear): 0 resultados.
- **VibeMathed** (https://vibemathed.com/problem/trilinear-hilbert-transform-l3): entrada "The trilinear Hilbert transform conjecture at the L3 x L3 x L3 to L1 point (slopes 1, 2, 3)", añadida 07-10-2026 por Rasmus Lindahl; fecha de resolución 2026-10-05; etiquetas: Result "Proved (see note)", Status "Partial result" (sólo pendientes 1,2,3 y el punto (3,3,3;1)), Verification "Unreviewed" ("no independent mathematician has checked it… no Lean formalization at the pinned commit"), AI contribution "AI-discovered", modelo "Unreleased internal OpenAI model" (~3 h de cómputo por resultado), significancia 50/100, colección "OpenAI math release (October 2026), version adc7f12". Problema atribuido a Hu–Lie arXiv:2308.10706 Conj. 1.7. Sin comentarios de expertos.
- **AIProofWatch** (https://aiproofwatch.com/sources/openai): familia 086 listada con estado "Not in curated record"; sin veredicto ni revisor.
- **OSVerify** (Stanford: Nie, Ye, Liu, Wang, Ermon, Zou; https://osverify.github.io/ y https://osverify.github.io/cases/trilinear-hilbert.html): informe de árbitro automático sobre la versión del 5-10-2026, "1 major, 2 minor":
  1. **Mayor** — §8.5, Lemma 8.6 (bad-density chains), p. 70: la hipótesis de anidamiento "P_{i,h} ⊆ C_{i,h} ⊆ P_{i+1,h} (i<N)" nunca enuncia la inclusión de borde P_{N,h} ⊆ C_{N,h}, usada en la primera estimación de indicadores de fallo. OSVerify lo llama una laguna bajo las hipótesis escritas, no un contraejemplo; propone separar la hipótesis en dos.
  2. Menor — §5.2, Lemma 5.3, p. 32: la identidad de momentos del predictor "μ_h = ε a_{h,p}" omite un término de esperanza condicional para entradas aumentadas generales (vale para embeddings escalares).
  3. Menor — §9.1, p. 78: condición de éxito invertida en la convención "first failing role".
  Dice que las cuestiones de sus 11 informes OpenAI fueron "each verified by human experts" sin nombrarlos; no da veredicto de aceptación/rechazo. Tratar como fuente secundaria automática.
- **Tao / Thiele / otros expertos sobre 086 en concreto: no encontrado.** Tao republicó la "AHM Statement on OpenAI's October 6 Release of Mathematical Documents" (07-10-2026, https://terrytao.wordpress.com/2026/10/07/ahm-statement-on-openais-october-6-release-of-mathematical-documents/); ni el texto ni los comentarios leídos (hasta el carácter 100000) mencionan el trilineal ni análisis armónico. Tao en Quanta/Scientific American/officechai critica la publicación masiva en general (https://www.scientificamerican.com/article/openai-unleashes-hundreds-more-math-results-upon-a-field-already-in-shock/ ; https://officechai.com/ai/terence-tao-hints-openai-wasnt-behaving-responsibly-by-simultaneously-releasing-300-math-proofs-says-its-making-math-less-fertile/). Nature, "OpenAI posts 700 maths preprints online: mathematicians are up in arms" (https://www.nature.com/articles/d41586-026-03196-8; no accesible por paywall). Sienicki–Sienicki, "A Human Audit of OpenAI's AI-Generated Mathematical Proofs", arXiv:2608.14673 (ago.–set. 2026): audita la tanda de agosto, no menciona el trilineal. Mathstodon, MathOverflow, Hacker News, Reddit: no encontrado nada específico sobre 086.

---

## 4. Resultados externos que la prueba invoca (según la bibliografía de 086: 11 entradas, `src/086/references.bib`)

Citas efectivas en el texto (`\cite`): LT1997+LT1999 (1), Tao2015 (1), HuLie2023+HuLie2025 (1), LSS2024 (varias; "Leng" aparece ~100 veces en el .tex), Petridis2012 (1), GW2010, MM2011, además Henk2002, CUMP2011 y GT2012 en el .bib.

| Qué cotejar | Referencia en 086 | Dónde se usa (según secciones/greps) |
|---|---|---|
| Teorema inverso cuantitativo U^{s+1}, caso s=2 (U³) | Leng–Sah–Sawhney arXiv:2402.17994v3, Thm 1.2 — https://arxiv.org/abs/2402.17994 | §4.5 "A bounded continuous inverse theorem", §4.6; input estructural central. Verificar que el enunciado de LSS (funciones en [N], nilsecuencias de paso 2, cotas cuasipolinomiales) se traslada correctamente al "continuous chart" local del manuscrito. |
| Descomposición "inverse-to-three-part" | Gowers–Wolf, "Linear forms and quadratic uniformity for functions on Z_N", arXiv:1002.2210, Prop. 3.3 y Thm 3.4 — https://arxiv.org/abs/1002.2210 | §4.6 "A bounded-input decomposition" (adaptada "to the local interval and the L²-closure step"). |
| Desigualdad de Plünnecke–Ruzsa / iteración de Petridis | Petridis, Combinatorica 32 (2012) 721–733, arXiv:1101.3507 — https://arxiv.org/abs/1101.3507 | §9 (conteo), "We include the iteration argument, in the form used in [Petridis2012]" para familias de trasladados. |
| Rademacher–Menshov (series ortogonales, versión vectorial) | Mikhailets–Murach arXiv:1110.4253v2, §3 Lemma 1 — https://arxiv.org/abs/1110.4253 | §3.3 "A binary-prefix estimate" (mecanismo de descomposición binaria; coste logarítmico). |
| Weyl (alternativa cuantitativa de equidistribución) | sin cita externa; "Scale-wise Weyl alternative", Lemma lem:weyl, §4.2 | Verificar que es autocontenido o si depende tácitamente de Green–Tao (GT2012 está en el .bib pero no se cita en el texto). |
| Equidistribución de órbitas polinomiales en nilvariedades | Green–Tao, Ann. of Math. 175 (2012), arXiv:0709.3562 — https://arxiv.org/abs/0709.3562 | En .bib; **no citado en el texto** (posible resto o uso implícito). |
| Mínimos sucesivos / puntos reticulares | Henk, arXiv:math/0204158 — https://arxiv.org/abs/math/0204158 | En .bib; no citado en el texto. §3.5 "Rational heights and occupied scale ranges" es el lugar plausible. |
| Pesos, extrapolación de Rubio de Francia | Cruz-Uribe–Martell–Pérez, Birkhäuser 2011 — https://doi.org/10.1007/978-3-0348-0072-3 | En .bib; no citado en el texto. |
| Caso bilineal | Lacey–Thiele 1997, 1999 | Sólo en la introducción (contexto). |
| Cancelación sublogarítmica | Tao arXiv:1505.06479 | Sólo introducción. |
| Problema abierto / Conj. 1.7 | Hu–Lie 2023 (Conj. 1.7), Hu–Lie 2025 (§1.2) | Introducción. |

**No aparecen** en la bibliografía ni en el texto: decoupling (Bourgain–Demeter), maximales de norma mixta, Bourgain (ninguna mención), Demeter, Durcik, Kovač, Zorin-Kranich, modelos de Walsh, Manners, Green–Tao–Ziegler. Si el integrador esperaba decoupling o maximales de norma mixta, el manuscrito no los invoca explícitamente; sus herramientas declaradas son LSS + Gowers–Wolf + Petridis + Rademacher–Menshov + Weyl, más lemas propios (compresión, localización por curvatura cuadrática, conteo con frecuencias separadas; cf. OSVerify arriba).

---

## 5. Dependencias internas en la colección

CONTENTS.md local (719 manuscritos / 372 familias) y `src/`: el texto "trilinear Hilbert" aparece sólo en 086 y en la familia **154** ("Pointwise multiple ergodic averages for mixing transformations"; CONTENTS.md línea 3655: convergencia c.t.p. de promedios ergódicos múltiples consecutivos de cualquier longitud para transformaciones mixing invertibles; límite = producto de integrales).

Familia 154, cuatro manuscritos (todos 4-10-2026, es decir **anteriores** a la fecha del 086 del 5-10-2026):
- 154_1 "Pointwise Multiple Ergodic Averages for Mixing Transformations" (preprints/Pointwise-Multiple-Ergodic-Averages-for-Mixing-Transformations-October-4-2026/multiple-ergodic-averages.pdf): **no cita** 086 (0 menciones).
- 154_2 "Pointwise convergence of fourfold ergodic averages for mixing transformations" (…/fourfold-ergodic-averages.pdf): cita 086 como `HilbertCompanion` (3 veces) junto con `TripleCompanion`; "The analytic construction of [TripleCompanion], based on the local estimates of [HilbertCompanion], supplies an oscillation estimate for threefold averages"; en el apéndice "write H for [HilbertCompanion]".
- 154_3 "Triple ergodic averages with distinct integer slopes" (…/triple-ergodic-distinct-slopes.pdf): cita 086 como **[H]** (2 veces). §"Analytic input and the coefficient extension": "The manuscript [H] proves an L³ bound for the trilinear Hilbert transform through local four-linear forms. Its proof includes chart detection, localization by quadratic data, comparison on short depth blocks, and a separated-frequency counting estimate." Y: "These are extensions of the proofs in [H,V], not new proofs… In particular, the technical part is a proof by reference to those manuscripts, whereas the ergodic deduction is presented in full."
- 154_4 "Pointwise convergence of triple ergodic averages for mixing transformations" (…/pointwise-triple-ergodic-averages-mixing-transformations.pdf): cita 086 como [H] (1 vez); keywords incluyen "trilinear Hilbert transform"; "The analytic input to the proof is the companion paper An L³ bound for the trilinear Hilbert transform by OpenAI [H]… We use its local-form construction and several estimates within its proof… We also use H's uniform local bound for fixed compactly supported…".

Consecuencia para el integrador: la validez de 154_2, 154_3 y 154_4 (promedios ergódicos triples y cuádruples) depende de estimaciones internas de la prueba de 086 (no sólo del teorema principal), de modo que la laguna mayor señalada por OSVerify en Lemma 8.6 de 086, si fuera real, se propagaría a la familia 154. Ninguna otra familia de la colección (grep sobre los 30 `src/` locales y CONTENTS.md) menciona el manuscrito. history.md no registra correcciones a 154.

---

## Resumen para el integrador

- Conocido (humanos): bilineal (Lacey–Thiele 1997/99); trilineal truncado con cancelación o(log) (Tao 2015) y potencia <1 del log para el simplex (Durcik–Kovač–Thiele 2019); modelos diádicos parciales (KTZ 2015); trilineal curvo (Hu–Lie 2023/2025); teorema inverso cuasipolinomial U^{s+1} (LSS 2024).
- Conjeturado/abierto hasta el 5-10-2026: cualquier cota L^p del trilineal rectilíneo (Tao 2007; Hu–Lie Conj. 1.7; Christ–Durcik–Roos 2020).
- Nuevo según el manuscrito: L³×L³×L³→L¹ para pendientes 1,2,3, vía LSS (grado 2) + suma de escalas propia.
- En disputa: OSVerify (automático, Stanford) reporta 1 laguna mayor (Lemma 8.6, hipótesis de borde) y 2 menores; nadie la ha confirmado ni refutado públicamente; VibeMathed "Unreviewed"; no en formalization.yaml; no en history.md; sin comentarios de Tao/Thiele/analistas armónicos localizados.
- Preprint humano equivalente 2025–2026: no encontrado.
- Dependientes internos: 154_2, 154_3, 154_4 (prueba "by reference" a 086).

Consultas web realizadas: 8 búsquedas + ~14 fetches (formalization.yaml, history.md, CONTENTS.md, VibeMathed ×2, Tao tag/2007/AHM, arXiv 2608.14673, 2308.10706, 2607.20206, 2511.07373, GitHub issues, OSVerify ×2, AIProofWatch, Nature [paywall]).
