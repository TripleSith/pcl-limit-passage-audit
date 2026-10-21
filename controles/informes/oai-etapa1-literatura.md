# Etapa 1 — Investigación bibliográfica (paso 8 bis del Procedimiento de Control de Límites)

**Objeto:** tres manuscritos de la colección `openai/math` (publicada el 6-10-2026) que afirman resolver problemas abiertos de EDP/cálculo de variaciones.
**Fecha del informe:** 8-10-2026.
**Método:** búsqueda web (arXiv, páginas de autores, GitHub, blogs, prensa), lectura de los abstracts/introducciones vía WebFetch, y lectura directa de las fuentes TeX de los tres manuscritos en el clon local `C:\xampp\htdocs\NSatack\fuentes\openai-math` (familias 366, 375 y 377 en `CONTENTS.md`, `src/366`, `src/375`, `src/377`).
**Advertencias generales:**
- Mi corte de conocimiento es junio de 2026; todo lo posterior proviene exclusivamente de las fuentes citadas.
- Varias páginas de arXiv devolvieron solo el PDF binario; en esos casos leí la versión HTML (`arxiv.org/html/...`) o extraje el texto con `pdftotext`. Lo indico donde corresponde.
- Las referencias marcadas **[memoria, no verificada]** son datos bibliográficos que recuerdo pero que no pude confirmar en línea en esta sesión.
- No encontré ningún comentario público de un especialista sobre ninguno de los tres manuscritos concretos. Lo que existe son reacciones genéricas a la colección entera y dos registros automáticos/semiautomáticos (VibeMathed y un *issue* de `formal-conjectures`). Lo detallo en cada ficha.

---

## 0. Contexto común: la colección `openai/math`

- **Qué es.** Repositorio público `github.com/openai/math` (Apache-2.0), publicado el 6-10-2026, con 719 manuscritos (la prensa dice 722) agrupados en 372 "familias de resultados", más una biblioteca Lean (`lean/`) y un catálogo `formalization.yaml`. Según el README, "la mayoría de los resultados provienen de un único procedimiento fijo, con unas tres horas de pensamiento de ChatGPT Pro por resultado, sobre unos 4.000 problemas planteados"; las excepciones (región libre de ceros de zeta, Hodge para variedades abelianas CM) tuvieron edición humana. El README advierte: "Some of the unformalized results could have issues". Fuente: lectura del README vía WebFetch (`https://github.com/openai/math`) y del README local.
- **Estado de formalización de los tres manuscritos.** Ninguno de los tres (366, 375, 377) figura en `formalization.yaml` del clon local (1.783 líneas; grep por "Mumford", "infinity-harm", "Giorgi" no devuelve nada). La página de VibeMathed (ver B5) y el *issue* #6915 de `google-deepmind/formal-conjectures` (ver C5) confirman que no hay prueba Lean para 377 ni para 375. Es decir: **los tres son resultados "no formalizados"**, el tipo que el propio README señala como potencialmente defectuoso.
- **Metadatos de los manuscritos** (del `CONTENTS.md` y `pdf/paginas.txt` locales):
  - 366 — *Interior regularity of planar Mumford–Shah minimizers*, 24-09-2026, 20 pp., autor "OpenAI".
  - 375 — *A positive resolution of De Giorgi's conjecture in dimension eight*, 26-09-2026, 97 pp., autor "OpenAI".
  - 377 — *Uniform Interior C^{1,α} Estimates for Infinity-Harmonic Functions*, 4-10-2026, 46 pp., autor "OpenAI".
- **Contexto institucional.** El 11-9-2026 se publicó en el blog de T. Tao la carta "A Severe Misalignment of AI in Mathematics", firmada por 27 medallistas Fields. El 21-9-2026 OpenAI anunció que un modelo interno había "resuelto" Navier–Stokes y más de 100 problemas abiertos, y se creó el *Advisory Group on Mathematics and AI* (AGMAI), alojado en el IAS, con F. Charles, C. De Lellis, T. Gowers, M. Hairer, N. Srivastava, U. Tillmann, R. Vakil, E. Witten y M. Matchett Wood. El grupo aclaró que asesora sobre la *coordinación de la publicación* y que "no es un endoso de los resultados ni del proceso". Fuentes: `https://openai.com/index/advisory-group-on-mathematics-and-ai/`; cobertura en `https://thenextweb.com/news/openai-maths-advisory-group-100-open-problems` y `https://tech-insider.org/openai-722-math-claims-mathematician-scrutiny-2026/` (7-10-2026, cita a Tao: "We are currently facing the very specific challenge of advising OpenAI on how to coordinate the release…").
- **Reacciones generales a la colección (no específicas de los tres problemas):**
  - F. Maggi (UT Austin), citado en Startup Fortune (7-10-2026, `https://startupfortune.com/openai-says-its-model-solved-90-of-maths-500-hardest-open-problems/`): los resultados deben ser "entendidos, conectados, explicados, desafiados y reutilizados" o quedan como *lettera morta*.
  - A. Sutherland (MIT), citado en Scientific American (`https://www.scientificamerican.com/article/openai-unleashes-hundreds-more-math-results-upon-a-field-already-in-shock/`): tratar las afirmaciones de "resolución en un solo intento" como no verificadas hasta que el modelo sea público; "We should ask for receipts".
  - Auditoría humana del lote anterior (los "diez avances" del 1-8-2026): Sienicki & Sienicki, arXiv:2608.14673 (v3, 9-9-2026). No cubre ninguno de los tres manuscritos de este informe.
- **Observación relevante para el control:** el clon local sitúa a los tres manuscritos en "Partial differential equations" y los tres se fechan entre el 24-9 y el 4-10-2026, es decir, *después* de preprints humanos de septiembre de 2026 muy cercanos (Deangelis 22-9 para Mumford–Shah; Liu–Luo–Wang–Wei–Wei–Wu 18-9 y Chan–Fernández-Real–Figalli–Florit-Simon–Serra 24-9 para De Giorgi; Brustad 6-6 y Xu 7-7 para ∞-armónicas planas). Los tres manuscritos citan esos preprints. La cronología importa para el punto (5) de cada ficha.

---

## A. Conjetura de regularidad interior de Mumford–Shah en el plano

### A1. Enunciado preciso y variantes

**Funcional.** Para Ω ⊂ ℝ² abierto acotado y g ∈ L^∞(Ω),
 F_g(u,K;V) = ∫_{V∖K} |∇u|² dx + H¹(K ∩ V) + ∫_V |u − g|² dx,
sobre pares admisibles (u,K) con K ⊂ Ω relativamente cerrado, H¹(K) < ∞, u ∈ W^{1,2}(Ω∖K). (El manuscrito 366 usa exactamente esta normalización, sin pesos; la literatura suele poner λ en el término de fidelidad.)

**Clases de minimizantes.**
- *Minimizante absoluto* (Bonnet; De Lellis–Focardi, Def. 1.2.x): (u,K) minimiza frente a todo competidor (w,L) con (L △ K) ∪ spt(w−u) ⋐ V, para todo V ⋐ Ω.
- *Minimizante restringido* (Bonnet 1996): competidores con L que no destruye la conectividad de K (comparación solo con conjuntos "topológicamente compatibles").
- *Reducido*: K = spt_Ω(H¹⌞K), i.e. no hay trozos de K de longitud nula.
- *Minimizantes globales (generalizados)*: pares (u,K) en todo ℝ² sin término de fidelidad, con la energía de Dirichlet localmente finita; los *generalizados* admiten constantes aditivas distintas en cada componente conexa de ℝ²∖K (la noción que usa la monografía De Lellis–Focardi para los límites de blow-up).

**Conjetura de Mumford–Shah (1989), versión fuerte (Conj. 1.3.1 en De Lellis–Focardi):** para un minimizante absoluto, K es, localmente en Ω, unión *finita* de arcos C¹ cerrados que no se cruzan y que solo pueden encontrarse en sus extremos, en cuyo caso forman uniones triples a 120°. Equivalentemente, cada punto de K tiene un entorno en el que K es: (i) un arco C¹ con el punto en su interior; (ii) un arco que termina en el punto (*crack tip*, "extremo suelto"); (iii) tres arcos que confluyen en el punto a 120° (*triple junction*).

**Variantes.**
- *Versión "interior"* (la que enuncia el manuscrito 366 y el preprint de Deangelis): la clasificación local anterior en todo punto *interior* de K, con arcos C^{1,α}, más finitud local de componentes conexas de K que tocan cualquier U ⋐ Ω. No dice nada de la finitud hasta ∂Ω ni del comportamiento en el borde.
- *Versión "finitas componentes"*: el Cor. 1.3.4 de De Lellis–Focardi prueba la conjetura para minimizantes restringidos cuyo K tiene finitas componentes conexas (es la forma en que Bonnet 1996 la estableció).
- *Conjetura de clasificación de minimizantes globales* (Conj. 1.5.3 / "Conjetura 2.21" de la monografía): todo minimizante global generalizado es *elemental* (constante; salto puro a lo largo de una recta; tríode a 120°) o el *crack tip* (K = semirrecta, u = √(2r/π)·sen(θ/2) + c). Thm. 1.4.5 de la monografía: **la conjetura de Mumford–Shah para minimizantes absolutos es equivalente a esta clasificación**.
- *Versión "integrabilidad"* (Thm. 1.5.4 de la monografía, antes Thm. 3.11 en Focardi 2016 arXiv:1610.03784): la conjetura equivale a ∇u ∈ L^{4,∞}_loc(Ω) ("weak-L⁴"), porque el exponente 4 es exactamente el del gradiente r^{−1/2} del crack tip. El manuscrito 366 enuncia esta consecuencia como su Cor. "weak-L⁴".

### A2. Estado del arte antes del 6-10-2026

| Resultado | Autores / referencia | Qué prueba |
|---|---|---|
| Marco SBV, existencia | De Giorgi–Ambrosio 1988; Ambrosio 1989/1990; De Giorgi–Carriero–Leaci, *Arch. Ration. Mech. Anal.* 108 (1989) | existencia de minimizantes débiles y cierre esencial del conjunto de salto |
| Regularidad parcial C^{1,α} | Ambrosio–Fusco–Pallara, *Partial regularity of free discontinuity sets II*, Ann. SNS Pisa (4) 24 (1997) 39–62 (verificado en Numdam) | K es una curva C^{1,α} fuera de un cerrado H¹-nulo (teorema ε-regularidad "salto puro") |
| Regularidad parcial C¹ (independiente) | G. David, *C¹-arcs for minimizers of the Mumford–Shah functional*, SIAM J. Appl. Math. 56 (1996) 783–888 **[memoria; en línea solo encontré la cita "to appear" en la bibliografía de Bonnet 1996]** | mismo enunciado; además ε-regularidad en la unión triple ("caso (c)") |
| K conexo ⇒ finitos arcos | A. Bonnet, *On the regularity of edges in image segmentation*, Ann. IHP Anal. Non Linéaire 13 (1996) 485–528 (verificado) | para minimizantes *restringidos*, cada componente conexa aislada de K es unión finita de arcos C¹; paso clave: clasificación de los **cuatro** minimizantes globales con K conexo (constante, salto puro, tríode, crack tip); introduce el blow-up y la fórmula de monotonía |
| Crack tip es minimizante global | Bonnet–David, *Cracktip is a global Mumford–Shah minimizer*, Astérisque 274 (2001), 265 pp. (verificado) | completa la clasificación de Bonnet (el caso crack tip quedaba abierto); además clasificación cuando el complemento de una componente conexa es acotado |
| Separación | David–Léger, *Monotonicity and separation for the Mumford–Shah problem*, Ann. IHP Anal. Non Linéaire 19 (2002) (Cor. 9.16) | un minimizante global cuyo K **desconecta** el plano es una recta o un tríode; en particular K tiene a lo sumo una componente no acotada |
| Finitud / planitud | J.-C. Léger, *Flatness and finiteness in the Mumford–Shah problem*, J. Math. Pures Appl. 78 (1999) **[memoria]** | la "fórmula mágica de Léger" (identidad de energía para minimizantes globales) |
| Monografía de David | G. David, *Singular sets of minimizers for the Mumford–Shah functional*, Progress in Math. 233, Birkhäuser 2005 (verificado en Springer) | tratamiento sistemático; marco geométrico cuantitativo |
| Mayor integrabilidad en 2D | De Lellis–Focardi, *Higher integrability of the gradient for minimizers of the 2d Mumford–Shah energy*, J. Math. Pures Appl. 100 (2013) (arXiv:1303.1196) | ∇u ∈ L^p_loc para algún p > 2 (conjetura de De Giorgi en 2D) |
| Mayor integrabilidad en toda dimensión | De Philippis–Figalli, *Higher integrability for minimizers of the Mumford–Shah functional*, Arch. Ration. Mech. Anal. 213 (2014) | idem en ℝⁿ |
| Porosidad, equivalencias | M. Focardi, *Fine regularity results for Mumford–Shah minimizers: porosity, higher integrability and the Mumford–Shah conjecture*, arXiv:1610.03784 (2016) | conjetura ⇔ ∇u ∈ L^{4,∞}_loc; estimación de dim. Hausdorff del conjunto singular |
| Extremo (crack tip) | Andersson–Mikayelyan, *Endpoint regularity of 2d Mumford–Shah minimizers*, arXiv:1502.02299; De Lellis–Focardi–Ghinassi, *Endpoint regularity for 2d Mumford–Shah minimizers: On a theorem of Andersson and Mikayelyan*, arXiv:2010.04888 (v4, 2021), J. Math. Pures Appl. 155 (2021) + erratum | ε-regularidad en el crack tip: si K está Hausdorff-cerca de un radio en una bola, es un arco C^{1,α} **hasta el extremo** (David 1996 solo daba un arco que podía espiralar). Una versión anterior tenía un error de signo en la linealización, luego corregido. |
| Monotonía con entropía | J. Fischer, arXiv:2203.13177 (2022) | fórmula de monotonía (entropía de David–Léger) con umbral agudo que separa puntos de interfaz C¹ de otras singularidades; cota inferior óptima de densidad de energía |
| Dimensión 3 (fuera de alcance) | A. Lemenant, Ann. SNS Pisa (5) 10 (2011) | ε-regularidad en ℝ³ cerca de conos minimales (plano, Y, T) |
| Minimalidad local de la unión triple | M. G. Mora (calibraciones, ~2004); Bonacini–Morini (arXiv:1604.04143) | el tríode a 120° es minimizante local |
| **Monografía de referencia** | C. De Lellis, M. Focardi, *The Regularity Theory for the Mumford–Shah Functional on the Plane*, EMS Monographs in Math. 2025 (arXiv:2308.14660, v2 5-1-2025) | "cuenta autocontenida del estado del arte"; demuestra las equivalencias Thm. 1.4.5 (conjetura ⇔ clasificación de globales generalizados), Thm. 1.5.4 (⇔ weak-L⁴), Cor. 1.3.4 (vale si K tiene finitas componentes); y **afirma que la conjetura sigue abierta** |

**Resumen del estado al 1-9-2026:** la conjetura estaba abierta. Estaban probados: regularidad parcial C^{1,α} fuera de un cerrado H¹-nulo; ε-regularidad en los tres modelos (arco, tríode, crack tip); clasificación completa de minimizantes globales **con K conexo** (Bonnet + Bonnet–David) y de los que **desconectan el plano** (David–Léger); equivalencia de la conjetura con la clasificación de minimizantes globales generalizados y con weak-L⁴. Fuente principal: lectura de la introducción y cap. 1–2 de arXiv:2308.14660v2 (HTML) y abstracts citados.

### A3. El paso conocido como difícil

Por Thm. 1.4.5 de la monografía, todo se reduce a clasificar los minimizantes globales generalizados. Por Bonnet–David y David–Léger, quedan por excluir exactamente los minimizantes globales cuyo K:
- tiene **complemento conexo** (no desconecta el plano) y
- **no es conexo**, es decir, tiene al menos una componente conexa **acotada** (posiblemente infinitas, acumulándose), o infinitas componentes no acotadas (esto último lo excluye David–Léger: a lo sumo una no acotada).

Es decir: **la obstrucción es la posible existencia de un minimizante global "exótico" con un trozo compacto de K separado del resto**, y, en el nivel local, la posible acumulación de infinitas componentes de K hacia un punto (por ejemplo, hacia un crack tip: Conj. 1.5.3 de la monografía, "if a global generalized minimizer has one unbounded connected component of K, it is elementary or a cracktip"). La monografía lista además como abiertos: excluir componentes puntuales (*singletons*) de K y extender la teoría ε a casi-minimizantes. Los intentos anteriores no "fallaron" en una técnica concreta publicada; simplemente ninguna de las herramientas disponibles (monotonía de Bonnet, fórmula de Léger, calibraciones, mayor integrabilidad) permitía mover un trozo compacto de K sin perder control de la energía de Dirichlet fuera de él.

Lo que afirman los dos textos nuevos (Deangelis y 366) es precisamente un argumento de **segunda variación por traslaciones** de un trozo compacto A ⊂ K: trasladar A no cambia H¹(A); se descompone ∇u en una parte "de salto a través de A" y el gradiente de un potencial armónico que se extiende a través de A; la interacción entre ambas es armónica en el parámetro de traslación y la minimalidad la obliga a ser constante; variaciones independientes de los valores de salto a lo largo de un subarco regular de A fuerzan al potencial a ser afín; la cota de crecimiento lineal de energía lo anula; entonces quitar A ahorra longitud, contradicción. (Resumen de la "Proof strategy" de `src/366/introduction.tex`; Deangelis describe lo mismo con "dos traslaciones perpendiculares", descomposición de Hodge y "rigidez holomorfa".) **Este es el punto que un árbitro humano debería revisar primero**: la validez de la descomposición del gradiente a través de un trozo de K que puede ser muy irregular (K solo se supone de longitud finita, no rectificable a priori), la justificación de las "variaciones de valor" con trazas unilaterales prescritas independientemente, y la cota de energía en el infinito del límite de blow-up.

### A4. Resultados parciales recientes (2023–2026)

- **De Lellis–Focardi, monografía EMS 2025** (arXiv:2308.14660, v2 enero 2025): consolidación; nuevas caracterizaciones; afirmación explícita de que la conjetura está abierta.
- **Labourie–Lemenant, *Finite number of traces for Mumford–Shah minimizers in dimension 2*, C. R. Math. 364 (2026) 301–310, DOI 10.5802/crmath.826, en línea 24-4-2026 (arXiv:2509.24426, sept. 2025):** responde una pregunta de De Giorgi (1991): un minimizante en 2D admite a lo sumo **tres** valores límite al aproximarse al conjunto singular; cota puntual de |∇u| cerca de K dependiente solo de ‖g‖_∞. Usa herramientas de David, Bonnet y Léger. El manuscrito 366 lo cita ("establishes at most three limiting values and controls local components of the complement").
- **Stinson, arXiv:2310.07670 (2023):** para la energía de Griffith en el plano, la fisura es localmente una curva C^{1,1/2} fuera de un conjunto H¹-nulo; análogo de la conjetura de De Giorgi para Mumford–Shah. Problema vecino, no el mismo.
- **Francesco Deangelis (Applied Mathematics Münster, Univ. Münster), *Solution of the Mumford–Shah conjecture*, arXiv:2609.26732, v1 22-9-2026 (12 KB), v2 5-10-2026 (17 KB).** Afirma la conjetura completa (Thm. 1.1: estructura local arco/tríode/extremo con m ∈ {1,2,3} arcos C¹ en cada punto; puntos con m=1 o 3 localmente finitos). En la nota de autor de v1 declara que la prueba fue producida por "ChatGPT Astra" el 9-9-2026 tras un *prompt* de investigación del 5-9 ("after two hours and thirty minutes it produced a complete proof"), que la publicó antes de lo previsto por el anuncio de OpenAI del 21-9, que "no sabe si Mumford–Shah está entre los problemas" de ese anuncio, y que seguía revisando los detalles. En v2 el agradecimiento dice que la estrategia inicial y el borrador se generaron con ChatGPT Astra (OpenAI) y que el autor "asume plena responsabilidad". Depende de Bonnet, Bonnet–David, David–Léger y de la monografía (Thm. 1.4.6). **No cita el manuscrito 366.** Fuente: `https://arxiv.org/abs/2609.26732` y `https://arxiv.org/html/2609.26732v2`.
- **Relación 366 ↔ Deangelis.** El manuscrito 366 (24-9-2026) cita a Deangelis v1 ("gives a proof of the global classification… Both arguments use whole-plane projections and value variations with independently prescribed one-sided traces on a regular arc") y presenta su propio argumento como variante ("scalar harmonic interaction from finite translations and an explicit cutoff at infinity"). Es decir, **366 no es independiente de la idea de Deangelis/Astra**: ambos textos salen del mismo modelo (Astra / "modelo interno") con dos semanas de diferencia y comparten la estrategia central. Esto reduce el valor de "confirmación independiente" que pudiera atribuirse a la coincidencia.

### A5. Comentarios públicos sobre el manuscrito 366

- **Ninguno específico encontrado.** Búsquedas en MathOverflow, blogs, X/Bluesky/Reddit, Hacker News y en los agregadores que listan la colección (kingy.ai, cellcog.ai, tech-insider, explainx) no mencionan Mumford–Shah ni el manuscrito 366. El repositorio `openai/math` no tiene pestaña de *Issues* ni *Discussions* habilitada (solo *Pull requests* restringidos a colaboradores), así que no hay hilo posible allí.
- **Sobre el preprint de Deangelis (el pariente directo):** el sitio VibeMathed (registro comunitario de "problemas resueltos con IA") lo dejó **en espera** el 27-9-2026 (PR #79 de `mrconter1/vibemathed`): "fresh PDF, no Lean, no referee, and the human did not find the argument… The Mumford–Shah proof was produced by Astra in a 2.5-hour run and has been read by nobody". URL: `https://github.com/mrconter1/vibemathed/pull/79`. No es revisión por pares; es una decisión editorial de un sitio aficionado.
- **No hay declaración de De Lellis ni de Focardi** (los autores de la monografía de referencia; De Lellis es además miembro de AGMAI). Tampoco de David, Lemenant o Labourie. Lo busqué explícitamente sin resultado.
- **Sin Lean.** 366 no está en `formalization.yaml`.

---

## B. Regularidad C^{1,α} interior de funciones ∞-armónicas en dimensión d ≥ 3

### B1. Enunciado preciso y variantes

**Ecuación.** Δ_∞ u := ⟨D²u ∇u, ∇u⟩ = Σ u_i u_j u_{ij} = 0 en Ω ⊂ ℝ^d, en sentido de viscosidad (Jensen 1993); equivalente a *minimizante absoluto* del funcional ‖Du‖_{L^∞} (Aronsson 1967) y a la *comparación con conos* (Crandall–Evans–Gariepy 2001).

**Problema.** ¿Toda función ∞-armónica es C¹ en d ≥ 3? ¿Es C^{1,α} para algún α > 0 con estimación uniforme interior? ¿Cuál es el exponente óptimo?

**Variantes.**
- *C¹ cualitativo* (continuidad del gradiente) vs. *estimación uniforme C^{1,α}* (‖∇u‖_{L^∞(B_{1/2})} + [∇u]_{C^{0,α}(B_{1/2})} ≤ C·osc_{B_1} u).
- *Exponente óptimo:* el ejemplo de Aronsson (1984) u = |x₁|^{4/3} − |x₂|^{4/3} es ∞-armónico en toda dimensión y su gradiente es exactamente C^{0,1/3}; la **conjetura C^{1,1/3}** (y W^{2,q} con q < 3/2) es el enunciado agudo.
- *Regularidad hasta el borde* (Wang–Yu) y *ecuación inhomogénea* Δ_∞ u = f (Lindgren) son problemas aparte.

### B2. Estado del arte antes del 6-10-2026

| Resultado | Referencia | Contenido |
|---|---|---|
| Teoría básica | Aronsson, Ark. Mat. 6 (1967); Jensen, Arch. Ration. Mech. Anal. 123 (1993); Crandall–Evans–Gariepy, Calc. Var. PDE 13 (2001) 123–139 (verificado) | existencia/unicidad de viscosidad; comparación con conos; Lipschitz local |
| Blow-ups lineales | Crandall–Evans, *A remark on infinity harmonic functions*, EJDE Conf. 06 (2001) **[memoria]** | en cada punto los reescalados se aproximan por funciones lineales, pero sin unicidad del límite |
| C¹ en el plano | O. Savin, *C¹ regularity for infinity harmonic functions in two dimensions*, Arch. Ration. Mech. Anal. 176 (2005) 351–361 (verificado) | continuidad del gradiente en d=2, sin módulo |
| C^{1,α} en el plano | L. C. Evans, O. Savin, *C^{1,α} regularity for infinity harmonic functions in two dimensions*, Calc. Var. PDE 32 (2008) 325–347 (verificado; PDF en la página de Savin) | α > 0 pequeño universal; **propone el esquema para d ≥ 3 pero declara que "depends upon some conjectured local gradient estimates for solutions of certain transformed PDE"**; la sección final (de Savin) prueba esas estimaciones solo en d=2 |
| Diferenciabilidad en toda dimensión | Evans–Smart, *Everywhere differentiability of infinity harmonic functions*, Calc. Var. PDE 42 (2011) 289–299 (verificado); Evans–Smart, *Adjoint methods for the infinity Laplacian PDE*, Arch. Ration. Mech. Anal. 201 (2011) **[memoria]** | u es diferenciable en todo punto en ℝ^d, vía aproximación por "exponentially harmonic functions" y una estimación de planitud débil; **no da ningún módulo de continuidad de ∇u** |
| Borde en el plano | Wang–Yu, *C¹-boundary regularity of planar infinity-harmonic functions*, Math. Res. Lett. 19 (2012) 823–835 (verificado) | C¹ hasta el borde en d=2; en d ≥ 3 solo diferenciabilidad en ∂Ω |
| Inhomogénea | E. Lindgren, *On the regularity of solutions of the inhomogeneous infinity Laplace equation*, Proc. AMS 142 (2014) (verificado) | blow-ups lineales si f ∈ C ∩ L^∞; diferenciabilidad si f ∈ C¹; C¹ abierta incluso en d=2 |
| Estimaciones C^{1,1/3} condicionales | Araújo–Ricarte–Teixeira, *Geometric gradient estimates for solutions to degenerate elliptic equations*, Calc. Var. PDE 53 (2015) 605–625 (Prop. 4.2, Thm. 4.3) | C^{1,1/3} bajo perfiles estructurales (variables separables; comportamiento radial cerca de singularidades) |
| Sobolev en el plano | Koch–Zhang–Zhou, *An asymptotic sharp Sobolev regularity for planar infinity harmonic functions*, J. Math. Pures Appl. 132 (2019) 457–482 (verificado; arXiv:1806.01982) | |Du|^α ∈ W^{1,2}_loc; el determinante distribucional es medida de Radon |
| Nueva prueba del C¹ plano | Zhang–Zhou, Proc. AMS 148 (2020) 1187–1193 | |
| Clase especial en d ≥ 3 | Peng–Zhang–Zhou, *Regularity from p-harmonic potentials to ∞-harmonic potentials in convex rings*, Proc. LMS 130 (2025) e70062 (citado por 377) | C¹ interior y gradiente no nulo para potenciales ∞-armónicos en anillos convexos |
| **Plano, exponente óptimo condicional** | K. K. Brustad, *Infinity-harmonic functions in the plane: regularity by injectivity*, arXiv:2606.08257 (6-6-2026) | C^{1,1/3} en d=2 si ∇u no se anula y tiene inversa Lipschitz (vía estructura calórica 1D) |
| **Plano, exponente óptimo** | Kai Xu, *Infinity-harmonic functions and inverse mean curvature flow clusters*, arXiv:2607.06698 (7-7-2026) | Thm. 1.1: u ∈ C^{1,1/3}_loc(Ω) en d=2 sin condiciones; puntos críticos discretos con blow-up cuasirradial único; **deja abierta la estimación uniforme** (Rem. 1.5(i)) y usa herramientas estrictamente planas (IMCF en ℝ², funciones soporte, principio de Sturm) |
| Afirmaciones de "abierto" en 2026 | Wang–Jiang, arXiv:2606.11607 (10-6-2026, v2 6-9-2026) habla de "two long-standing open problems"; abstract del congreso NPDE 2026 (Jyväskylä) llama al problema 1/3 "long standing conjecture"; un preprint de 2025 citado por el buscador dice textualmente "The C^{1,α} regularity of ∞-harmonic functions in dimension n ≥ 3 is a well-known open problem" | |

**Resumen del estado al 1-9-2026:** en d=2, C^{1,1/3}_loc (Xu, julio 2026, sin estimación uniforme) tras C^{1,α} (Evans–Savin 2008). En d ≥ 3: **diferenciabilidad en todo punto (Evans–Smart 2011) y nada más**: ni C¹, ni módulo de continuidad, salvo clases especiales. La afirmación "C¹ y C^{1,α} en d ≥ 3 son problemas abiertos" aparece de forma consistente en la literatura hasta mediados de 2026.

### B3. El paso conocido como difícil

Evans–Savin (2008) lo dejaron por escrito: su método de *mejora de planitud en cilindros anisótropos* (reescalado muy anisótropo (2.5), cilindros delgados orientados según el gradiente aproximado, porque el reescalado isótropo "is known to fail", cf. el contraejemplo de Evans–Yu) funciona en toda dimensión **si** se dispone de estimaciones Lipschitz para una sucesión de funciones reescaladas que resuelven una EDP transformada; "these estimates unfortunately so far remain unproved for dimensions n ≥ 3", y solo la última sección (de Savin, argumento topológico plano) las prueba en d=2. Evans–Smart (2011) evitaron el obstáculo a costa de perder todo módulo (su argumento identifica el límite de los blow-ups pero no compara pendientes a escalas distintas). Por tanto, el paso difícil es **un teorema de Liouville / estimación de compacidad para la ecuación límite anisótropa F[v] = D²v[(∇_x v, 1)] = 0 en ℝ^d × ℝ con d ≥ 3**, que en el plano se sustituía por topología (curvas de nivel, argumentos de tipo Sturm) que no existe en dimensión superior.

El manuscrito 377 ataca exactamente ese punto: dice retomar "the anisotropic scaling and the limiting equation… due to Evans and Savin [Sections 2.3–2.4]" y aportar "a Liouville theorem for an entire class with affine fits at every center and scale", probado por un argumento de envolventes cuadráticas (tipo Hopf–Lax), un "defecto de Jensen horizontal" extremal, propagación discreta de contactos y rigidez. El exponente sale de compacidad y no es explícito. **Punto a auditar primero:** la demostración del teorema de Liouville (secciones 4–8 del manuscrito), en particular la afirmación de que la envolvente penalizada por varianza preserva la desigualdad de subsolución y la localización de contactos "at arbitrarily small times around a common terminal point".

### B4. Resultados parciales recientes (2023–2026)

- Brustad (junio 2026) y Xu (julio 2026), ya descritos: resuelven (Xu, incondicionalmente) el exponente 1/3 **en el plano**; Xu deja abierta la estimación uniforme y la pregunta análoga para p-armónicas 2 ≤ p ≤ ∞.
- Peng–Zhang–Zhou (2025): C¹ en d ≥ 3 para potenciales ∞-armónicos en anillos convexos.
- Wang–Jiang arXiv:2606.11607 (2026): C^{1,1/3} global para la ecuación ∞-Poisson bajo una condición de curvatura de viscosidad en los conjuntos de nivel (condicional).
- Giovagnoli–Jesus–Silvestre arXiv:2509.26565 (2025): C^{1,α} para p-armónicas fraccionarias; vecino, no el mismo problema.
- **No encontré ningún preprint humano de 2023–2026 que afirme C¹ o C^{1,α} incondicional en d ≥ 3.** Si el manuscrito 377 es correcto, sería el primero.

### B5. Comentarios públicos sobre el manuscrito 377

- **VibeMathed**, entrada "C¹ regularity of infinity-harmonic functions in dimension three and higher" (`https://vibemathed.com/problem/infinity-harmonic-c1-regularity`): registra el resultado como "Candidate (review pending)", "Verification: Unreviewed", "Solved: 2026-10-04", "Model: unreleased internal OpenAI model", "Collection: OpenAI math release (October 2026), version adc7f12", significancia 42/100. El autor de la entrada (Rasmus Lindahl, único cambio en el registro, ~7-10-2026) declara haber comprobado solo abstract, introducción y Thm. 1.1 del TeX, y que no hay Lean en el *commit* fijado. Es un registro, no una revisión matemática.
- **Ninguna otra mención.** Ni Savin, ni Evans, ni Smart, ni Zhou, ni Xu ni Brustad han comentado públicamente, según lo que pude encontrar. Ningún agregador de la colección menciona el manuscrito.
- **Sin Lean.**

---

## C. Conjetura de De Giorgi en dimensión 8 sin hipótesis de límite; soluciones estables de Allen–Cahn en ℝ⁷

### C1. Enunciado preciso y variantes

**Ecuación.** Δu = u³ − u (equivalentemente −Δu = u − u³) en ℝⁿ, con W(s) = (1−s²)²/4; perfil heteroclínico g(s) = tanh(s/√2).

**Conjetura de De Giorgi (1978).** Si u ∈ C²(ℝⁿ), |u| ≤ 1, Δu = u³ − u y ∂_n u > 0 en ℝⁿ, entonces los conjuntos de nivel de u son hiperplanos (u(x) = g(e·x − c)), **al menos si n ≤ 8**.

**Variantes.**
- *Con condición de límite (Savin):* además lim_{x_n→±∞} u(x′,x_n) = ±1 puntualmente en x′. Con límites **uniformes** es la conjetura de Gibbons (Barlow–Bass–Gui; Berestycki–Hamel–Monneau; Farina), válida en toda dimensión.
- *Conjetura de De Giorgi estable* (Dancer ICM 2010; Pacard–Wei 2013 para n ≤ 7): toda solución acotada **estable** (Q_v(φ) = ∫|∇φ|² + (3v² − 1)φ² ≥ 0 ∀φ ∈ C_c¹) en ℝⁿ, n ≤ 7, es constante ±1 o un heteroclínico plano. Monótona ⇒ estable (∂_n u > 0 es un núcleo positivo del linealizado). Los límites direccionales de una monótona en ℝⁿ son estables en ℝ^{n−1}; por eso "estables en ℝ⁷ ⇒ De Giorgi en ℝ⁸".
- *Estable con densidad de energía acotada* (sup_R R^{1−n} E(v;B_R) < ∞): versión más débil, la que aparece en Florit-Simon–Serra 2025 (n=4).
- *Minimizantes globales:* clasificados en n ≤ 7 (Savin 2009, Thm. 2.3); agudo por Liu–Wang–Wei (n ≥ 8).

### C2. Estado del arte antes del 6-10-2026

| Dimensión / clase | Resultado | Referencia |
|---|---|---|
| n=2, monótona y estable | 1D | Ghoussoub–Gui, *On a conjecture of De Giorgi and some related problems*, Math. Ann. 311 (1998) 481–491 **[revista/volumen de memoria; año 1997/98 según fuentes]**; Berestycki–Caffarelli–Nirenberg (argumento anterior) |
| n=3, monótona | 1D | Ambrosio–Cabré, *Entire solutions of semilinear elliptic equations in ℝ³ and a conjecture of De Giorgi*, J. Amer. Math. Soc. 13 (2000) 725–739 (verificado); Alberti–Ambrosio–Cabré, Acta Appl. Math. 65 (2001) (nolinealidades generales; Thm. 4.4 sobre minimalidad de monótonas) |
| n=3, estable con crecimiento cuadrático de energía | 1D | consecuencia de Ambrosio–Cabré / Alberti–Ambrosio–Cabré (enunciado como Thm. 2.10 en Florit-Simon–Serra 2025) |
| 4 ≤ n ≤ 8, monótona **con límites ±1** | 1D | O. Savin, *Regularity of flat level sets in phase transitions*, Ann. of Math. 169 (2009) 41–78, Thm. 2.4 (verificado); nueva prueba: K. Wang, *A new proof of Savin's theorem on Allen–Cahn equations*, J. Eur. Math. Soc. 19 (2017) |
| n ≤ 7, minimizantes globales | 1D | Savin 2009, Thm. 2.3 |
| n ≥ 9, monótona | **contraejemplo** | del Pino–Kowalczyk–Wei, *On De Giorgi's conjecture in dimension N ≥ 9*, Ann. of Math. 174 (2011) 1485–1569 (verificado), a partir del grafo minimal de Bombieri–De Giorgi–Giusti |
| n ≥ 8, estable | **contraejemplo** (la versión estable es aguda en 7) | Pacard–Wei, *Stable solutions of the Allen–Cahn equation in dimension 8 and minimal cones*, J. Funct. Anal. 264 (2013) 1131–1167 (verificado); Liu–Wang–Wei, *Global minimizers of the Allen–Cahn equation in dimension n ≥ 8*, J. Math. Pures Appl. (2017) (arXiv:1606.05315) — minimizantes no 1D |
| Soluciones silla estables | ejemplos | Cabré (n ≥ 14 par); Liu–Wang–Wei (n = 8, 10, 12) |
| Reducción "perfiles extremos minimizantes" | | Jerison–Monneau, *Towards a counter-example to a conjecture of De Giorgi in high dimensions*, Ann. Mat. Pura Appl. 183 (2004), Thm. 1.3 |
| n = 4+1, reacción de borde (½-laplaciano) | 1D para estables en ℝ³ ⇒ De Giorgi en ℝ⁴ para (−Δ)^{1/2} | Figalli–Serra, *On stable solutions for boundary reactions: a De Giorgi-type result in dimension 4+1*, Invent. Math. 219 (2020) 153–177 (verificado); **el abstract afirma que el análogo para el laplaciano clásico en n=4 "is not known"** |
| Estimaciones locales de capas | C^{2,θ} uniforme de conjuntos de nivel de estables de la ecuación singularmente perturbada, n ≤ 10 (óptimo); Toda | Wang–Wei, *Second order estimates on transition layers*, arXiv:1810.09599 (publicado en Adv. Math. 2019 **[memoria]**); Wang–Wei, *Finite Morse index implies finite ends*, Comm. Pure Appl. Math. 72 (2019) (arXiv:1705.06831; el registro arXiv dice 2018) |
| 3-variedades | estimaciones de curvatura y separación de hojas para estables; multiplicidad uno e índice de Marques–Neves | Chodosh–Mantoulidis, *Minimal surfaces and the Allen–Cahn equation on 3-manifolds: index, multiplicity, and curvature estimates*, Ann. of Math. 191 (2020) 213–328 (verificado) |
| Afirmación de estado | "both conjectures remain open for 3 ≤ n ≤ 7" (versión estable) | Chan–Fernández-Real–Figalli–Serra, J. Amer. Math. Soc. 39 (2026) 1027–1151, abstract (arXiv:2503.21245, marzo 2025, v2 25-9-2026) |

**Resumen del estado al 1-9-2026 (antes de los preprints de septiembre):** De Giorgi probada para n ≤ 3; para 4 ≤ n ≤ 8 solo con la condición de límite de Savin; falsa para n ≥ 9. Versión estable: probada solo para n=2 (y n=3 bajo crecimiento cuadrático de energía; n=4 bajo crecimiento cúbico, Florit-Simon–Serra 2025); aguda en 7 por Pacard–Wei. Variante de frontera libre (Bernoulli/Allen–Cahn con potencial escalón): estable en 3D ⇒ monótona en 4D (CFFS, JAMS 2026); Bernoulli estable en 4D (Fernández-Real–Serra, arXiv:2609.05669, 4-9-2026).

### C3. El paso conocido como difícil

Dos obstáculos encadenados:

1. **De estabilidad a crecimiento de energía.** La cota trivial E(v;B_R) ≤ C Rⁿ (por |v| ≤ 1 y estimaciones elípticas) es un orden peor que la de un heteroclínico (R^{n−1}). Todos los argumentos "geométricos" (Farina–Sciunzi–Valdinoci, Tonegawa, Tonegawa–Wickramasekera, Hutchinson–Tonegawa) necesitan **densidad de energía acotada** para que la interfaz límite tenga área finita y se pueda aplicar la teoría de hipersuperficies minimales estables (Schoen–Simon, Wickramasekera). Para una solución estable arbitraria "such a growth estimate must first be established" (Liu–Luo–Wang–Wei–Wei–Wu 2026, intro). Es el análogo del paso "sin hipótesis de crecimiento de volumen" del problema de Bernstein estable (do Carmo–Peng / Fischer-Colbrie–Schoen en ℝ³; Chodosh–Li ℝ⁴; Chodosh–Li–Minter–Stryker ℝ⁵; Mazet ℝ⁶; Hong–Li–Wang arXiv:2609.15720 ℝ⁷ — preprint de septiembre 2026, que el manuscrito 375 cita como "paralelo", "not an input").
2. **De crecimiento de energía a rigidez en 4 ≤ n ≤ 7.** Aun con densidad acotada, en n ≥ 5 no basta la teoría de Savin (que es para minimizantes); hace falta transferir la estabilidad de v a una desigualdad de estabilidad sobre el conjunto cero (con las estimaciones de capa de Wang–Wei para controlar la interacción entre hojas) y luego un argumento de rigidez para "hipersuperficies débilmente estables" en dimensión hasta 6 en ℝ⁷. En 3D esto se hizo con Gauss–Bonnet (CFFS 2026 para la versión de frontera libre; LLWWWW y CFFFS en sept. 2026 para Allen–Cahn clásica). **Gauss–Bonnet no existe en dimensión ≥ 3 de la interfaz**, y las técnicas de Bernstein estable en ℝ⁵–ℝ⁷ (μ-burbujas, funciones de Green con curvatura espectral) no se han adaptado al contexto difuso. Florit-Simon (2026) y Florit-Simon–Serra (2025) dicen explícitamente que los casos 5 ≤ n ≤ 7 están abiertos incluso con densidad acotada ("conditionally on the classification of stable solutions").

El manuscrito 375 declara atacar ambos: Thm. 1.3 ("Finite-density stable rigidity", 4 ≤ n ≤ 7, bajo M_∞ < ∞) y luego Partes III–IV ("reach" penalizado, cuarto momento de curvatura, test radial ambiente) para probar que M_∞ es finito en ℝ⁷. La deducción monótona-desde-estable (Parte I) sigue la ruta clásica Alberti–Ambrosio–Cabré + Jerison–Monneau + Savin/Federer + Wang (Thm. 11.1 de JEMS 2017). **Puntos a auditar primero:** (a) el Thm. 1.3 en n = 5, 6, 7 con densidad acotada —ya eso sería nuevo—; (b) la cota de M_∞ sin hipótesis; (c) si la "reach" penalizada y las estimaciones de interfaz reproducen correctamente las de Wang–Wei en dimensión de interfaz m = 6 (Wang–Wei cubren n ≤ 10 para la ecuación perturbada, pero bajo hipótesis geométricas locales).

### C4. Resultados parciales recientes (2023–2026)

- **Chan–Fernández-Real–Figalli–Serra, *Global stable solutions to the free boundary Allen–Cahn and Bernoulli problems in 3D are one-dimensional*, J. Amer. Math. Soc. 39 (2026) 1027–1151 (arXiv:2503.21245, 27-3-2025; v2 25-9-2026):** versión estable en 3D para la ecuación de frontera libre ⇒ De Giorgi monótona en 4D para esa variante; clasificación de soluciones estables globales del problema de Bernoulli de una fase en ℝ³.
- **Florit-Simon–Serra, arXiv:2509.02739 (2-9-2025):** estables en ℝ⁴ con densidad de energía acotada son 1D; consecuencias para Marques–Neves en 4-variedades.
- **Florit-Simon, *Phase transitions with bounded index: parallels to De Giorgi's conjecture*, arXiv:2602.03136 (3-2-2026):** índice finito + densidad acotada ⇒ 1D en ℝ⁴; 4 ≤ n ≤ 7 solo "conditionally on the classification of stable solutions".
- **Fernández-Real–Serra, *The stability conjecture for the Bernoulli problem in dimension four*, arXiv:2609.05669 (4-9-2026):** estables clásicas globales de Bernoulli en ℝ⁴ son 1D.
- **Hong–Li–Wang, *The stable Bernstein theorem in ℝ⁷*, arXiv:2609.15720 (sept. 2026):** último caso del Bernstein estable (sin hipótesis de volumen). Citado por 375 como paralelo.
- **Liu–Luo–Wang–Wei–Wei–Wu (Yong Liu, Tianci Luo, Kelei Wang, Juncheng Wei, Yong Wei, Ke Wu), *Stable De Giorgi conjecture of the Allen–Cahn equation in ℝ³*, arXiv:2609.21680 (18-9-2026):** toda solución estable acotada en ℝ³ es 1D ⇒ **De Giorgi completa en ℝ⁴** (Thm. 1.2); estimaciones locales de curvatura (Cor. 1.3). Estrategia inspirada en CFFS (JAMS 2026): estabilidad ⇒ cota sublineal de una integral ponderada ⇒ estabilidad débil sobre el conjunto cero ⇒ Gauss–Bonnet + cortes logarítmicos. Usa de forma esencial las estimaciones locales de Wang–Wei. (Texto extraído del PDF con `pdftotext`.)
- **Chan–Fernández-Real–Figalli–Florit-Simon–Serra, *Stable solutions of the Allen–Cahn equation in dimension three are one-dimensional*, arXiv:2609.30194 (24-9-2026):** mismo teorema, prueba independiente ("an independent proof… [26]" refiriéndose a LLWWWW). Ingredientes: teoría de capas estables de Wang–Wei, enfoque geométrico de CFFS, desigualdad de estabilidad geométrica sobre el conjunto cero (Prop. 4.7) con control de colas exponenciales. **Declaran (§1.5) que el 5-9-2026 ChatGPT propuso una versión preliminar de la Prop. 4.7, "the only mathematical AI input"**, y que usaron IA para redactar. No mencionan a OpenAI ni el manuscrito 375 (que es posterior, 26-9).
- **Gazoulis, arXiv:2503.02604 (marzo 2025): retirado** (v3, 1-10-2025, "The preprint contained a serious flaw in the proof"). Afirmaba la conjetura original sin la hipótesis de Savin vía minimalidad de conjuntos de nivel. Lo registro como intento fallido reciente.
- **Estado al 5-10-2026 (víspera de la colección):** De Giorgi probada en n ≤ 4 (dos pruebas humanas independientes en septiembre de 2026); 5 ≤ n ≤ 8 abierta sin la condición de límite; versión estable probada en n ≤ 3, abierta en 4 ≤ n ≤ 7 (n=4 solo con densidad acotada). **El manuscrito 375 afirma cerrar de golpe todo lo que queda: estable en ℝ⁴–ℝ⁷ sin densidad acotada y De Giorgi en ℝ⁵–ℝ⁸.** Es el salto más grande de los tres.

### C5. Comentarios públicos sobre el manuscrito 375

- **Issue #6915 de `google-deepmind/formal-conjectures`** ("Paper/DeGiorgi: De Giorgi's conjecture holds in dimension at most 8", abierto por `mo271` el 7-10-2026, etiqueta "solution found", sin comentarios): propone marcar como "research solved" las declaraciones Lean `DeGiorgi_le_eight`, `DeGiorgi_eight`, `DeGiorgi_four`…`DeGiorgi_seven` citando el preprint de OpenAI, y argumenta que las dimensiones 4–7 se siguen extendiendo trivialmente a 8. El propio autor advierte que la comparación fue asistida por IA y "may contain mistakes", y pide que un revisor coteje el enunciado Lean con la fuente. Señala que la colección **no incluye prueba Lean** de este resultado. URL: `https://github.com/google-deepmind/formal-conjectures/issues/6915`. No es verificación matemática.
- **OfficeChai** (`https://officechai.com/ai/openai-releases-over-300-mathematical-results-produced-by-an-internal-model/`) lista "De Giorgi's conjecture in dimension eight" entre los resultados de EDP de la colección, sin análisis.
- **Ningún comentario de Figalli, Serra, Savin, Juncheng Wei, Kelei Wang, Chodosh, Mantoulidis, Florit-Simon ni Fernández-Real** sobre el manuscrito 375, según mis búsquedas (X, Bluesky, Reddit, MathOverflow, blogs, prensa). Tampoco hay entrada en VibeMathed para De Giorgi al 8-10-2026 (la búsqueda no devolvió ninguna).
- **Sin Lean.**

---

## D. Síntesis para el control de límites

| | A (Mumford–Shah) | B (∞-armónicas d ≥ 3) | C (De Giorgi 8 / estables ℝ⁷) |
|---|---|---|---|
| Distancia entre lo probado y lo afirmado | corta: faltaba un único paso (excluir componentes acotadas de K en globales con complemento conexo); todo lo demás es de la monografía 2025 | media: faltaba el teorema de Liouville anisótropo que Evans–Savin pidieron en 2008; nadie había dado ni C¹ en d ≥ 3 | **larga**: cuatro dimensiones de la versión estable (4–7) sin densidad acotada, cuando los humanos acababan de cerrar n=3 con Gauss–Bonnet y declaraban 5–7 abiertos incluso con densidad acotada |
| Preprint humano/IA inmediatamente anterior con la misma idea | sí: Deangelis (Astra, 9/22-9-2026), citado por 366 | no; sí para el plano (Brustad, Xu), citados por 377 | parcial: LLWWWW (18-9) y CFFFS (24-9) para n=3, citados por 375; ChatGPT intervino en CFFFS (Prop. 4.7) |
| Formalización Lean | no | no | no |
| Comentario experto público sobre el manuscrito | ninguno; VibeMathed dejó "en espera" el pariente (Deangelis) el 27-9 | ninguno; VibeMathed lo registra como "Unreviewed" | ninguno; issue de formal-conjectures (no verificado) |
| Punto a auditar primero | descomposición de ∇u a través de un trozo compacto de K no rectificable a priori; variaciones de valor con trazas unilaterales; crecimiento lineal de energía del blow-up | teorema de Liouville (secs. 4–8): envolventes penalizadas y localización de contactos | Thm. 1.3 en n = 5, 6, 7 con densidad acotada; luego la finitud de M_∞ en ℝ⁷ |
| Extensión | 20 pp. | 46 pp. | 97 pp. |

**Juicio calibrado de la etapa 1 (sin haber leído las demostraciones):** A es el más plausible *a priori* (un solo paso faltante, coincidencia con un preprint humano-con-IA, dependencia fuerte de teoría consolidada), aunque la coincidencia no es independiente (mismo modelo). B es plausible pero la ausencia total de resultados humanos en d ≥ 3 en 18 años, con el esquema ya diseñado por Evans–Savin, exige leer el Liouville con lupa. C es el que más desconfianza merece por la magnitud del salto y porque reclama simultáneamente lo que la comunidad (Figalli–Serra, Florit-Simon, Wang–Wei) describía como fuera de alcance con las herramientas actuales; es también el que tiene más superficie (97 pp.) para esconder un paso no justificado.

---

## E. Referencias que no pude verificar o no encontré

- David 1996 (SIAM J. Appl. Math. 56): solo lo vi citado como "to appear" en Bonnet 1996; el dato de revista es de memoria.
- Léger 1999 (J. Math. Pures Appl. 78): de memoria.
- Crandall–Evans 2001 (EJDE Conf.) y Evans–Smart, ARMA 201 (2011): de memoria.
- Ghoussoub–Gui: Math. Ann. 311 (1998) de memoria; las fuentes en línea dan 1997 o 1998.
- Wang–Wei, *Second order estimates on transition layers*: arXiv:1810.09599 verificado; la publicación en Adv. Math. 2019 es de memoria.
- No encontré: ningún hilo de MathOverflow, Hacker News, Reddit, X o Bluesky dedicado a 366, 375 o 377; ninguna declaración de los especialistas nombrados; ninguna entrada en el blog de Tao específica de la colección del 6-10 (solo las del 11-9 y 21-9); ningún *issue* en `openai/math` (el repositorio no tiene pestaña de issues).

### Fuentes principales (URLs)
- Repositorio: `https://github.com/openai/math` ; clon local `C:\xampp\htdocs\NSatack\fuentes\openai-math` (CONTENTS.md líneas 8870–9140; `src/366/introduction.tex`, `src/375/00-introduction.tex`, `src/377/01-introduction.tex`, `src/375/refs.bib`, `src/377/bibliography.tex`, `src/366/references.bib`).
- A: `https://arxiv.org/abs/2308.14660` (+ `/html/2308.14660v2`), `https://arxiv.org/abs/2609.26732` (+ `/html/2609.26732v2`), `https://arxiv.org/abs/2010.04888`, `https://arxiv.org/abs/2203.13177`, `https://arxiv.org/abs/1610.03784`, `https://arxiv.org/abs/2509.24426`, `https://comptes-rendus.academie-sciences.fr/mathematique/articles/10.5802/crmath.826/`, `https://www.numdam.org/item/AIHPC_1996__13_4_485_0`, `https://www.numdam.org/item/ASNSP_1997_4_24_1_39_0`, `https://www.numdam.org/item/AST_2001__274__R1_0`, `https://github.com/mrconter1/vibemathed/pull/79`.
- B: `https://www.math.columbia.edu/~savin/evans-savin.pdf`, `https://link.springer.com/article/10.1007/s00526-010-0388-1`, `https://arxiv.org/abs/2606.08257`, `https://arxiv.org/abs/2607.06698` (+ `/html/2607.06698v1`), `https://arxiv.org/abs/2606.11607`, `https://www.ams.org/proc/2014-142-01/S0002-9939-2013-12180-5/`, `https://vibemathed.com/problem/infinity-harmonic-c1-regularity`.
- C: `https://annals.math.princeton.edu/2009/169-1/p02`, `https://annals.math.princeton.edu/2011/174-3/p03`, `https://www.ams.org/jams/2000-13-04/S0894-0347-00-00345-3/`, `https://arxiv.org/abs/1705.02781`, `https://arxiv.org/abs/1102.3446`, `https://arxiv.org/abs/1606.05315`, `https://arxiv.org/abs/1810.09599`, `https://arxiv.org/abs/1705.06831`, `https://annals.math.princeton.edu/2020/191-1/p04`, `https://arxiv.org/abs/2503.21245`, `https://arxiv.org/abs/2509.02739`, `https://arxiv.org/abs/2602.03136`, `https://arxiv.org/abs/2609.05669`, `https://arxiv.org/abs/2609.21680`, `https://arxiv.org/abs/2609.30194` (+ `/html/2609.30194v1`), `https://arxiv.org/abs/2503.02604` (retirado), `https://github.com/google-deepmind/formal-conjectures/issues/6915`.
- Contexto: `https://openai.com/index/advisory-group-on-mathematics-and-ai/`, `https://tech-insider.org/openai-722-math-claims-mathematician-scrutiny-2026/`, `https://startupfortune.com/openai-says-its-model-solved-90-of-maths-500-hardest-open-problems/`, `https://www.scientificamerican.com/article/openai-unleashes-hundreds-more-math-results-upon-a-field-already-in-shock/`, `https://arxiv.org/abs/2608.14673`, `https://officechai.com/ai/openai-releases-over-300-mathematical-results-produced-by-an-internal-model/`.
