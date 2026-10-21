# Etapa 3 — Contexto de literatura para las familias 225 y 226 de openai/math

Fecha del informe: 2026-10-09. Agente de literatura (no lector de auditoría). Solo se consultaron títulos, resúmenes e índices; no se leyeron los manuscritos en detalle. Cada afirmación lleva URL; donde no hubo hallazgo se dice "no encontrado". Etiquetas: **[PROBADO-HUMANOS]**, **[CONJETURA]**, **[NUEVO-SEGÚN-MANUSCRITO]**, **[EN DISPUTA / A COTEJAR]**.

---

## 0. Identificación en la colección openai/math

Fuente: `CONTENTS.md` del repo (https://raw.githubusercontent.com/openai/math/main/CONTENTS.md), consultado 2026-10-09. El repo (https://github.com/openai/math) declara 719 manuscritos en 372 familias, ~42 % de resultados principales formalizados en Lean, y advierte: "Some of the unformalized results could have issues."

| Familia | Entrada en CONTENTS.md (textual) | Manuscrito | Ruta | Fecha del PDF | Lean |
|---|---|---|---|---|---|
| 225 | "225. Gaussian free field limits throughout the balanced six-vertex regime." | "The Gaussian free field limit of the balanced six-vertex model with variance multiplier 1/arcsin(c/2)" | `preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/...pdf` | 23-09-2026 | sin enlace Lean |
| 226 | "226. The double-dimer loop ensemble converges to CLE₄." | "The curve scaling limit of half-plane double dimers" | `preprints/The-curve-scaling-limit-of-half-plane-double-dimers-September-23-2026/paper.pdf` | 23-09-2026 | sin enlace Lean |

Resumen de la entrada 225 en CONTENTS.md: el campo de alturas del seis-vértices balanceado converge a un GFF para 0 < c ≤ 2, incluido el extremo c = 2; el multiplicador cuadrado es 1/arcsin(c/2) con saltos de altura unitarios.
Resumen de la entrada 226: el ensamble completo de bucles de dímeros dobles en el retículo cuadrado de Temperley del semiplano converge a CLE₄ anidado, "matching each macroscopic loop as an unparametrized curve".

---

## Manuscrito A (familia 225): GFF para el seis-vértices balanceado, 0 < c ≤ 2

### A.1 Antecedentes humanos

**Delocalización (variancia logarítmica), no convergencia:**
- Duminil-Copin, Karrila, Manolescu, Oulamara, "Delocalization of the height function of the six-vertex model", arXiv:2012.13750 (dic. 2020), JEMS 2024. **[PROBADO-HUMANOS]** Para a = b = 1 y 1 ≤ c ≤ 2 la función de altura está delocalizada con variancia logarítmica; argumentos tipo RSW y análisis de la energía libre en el cilindro (Bethe ansatz). https://arxiv.org/abs/2012.13750 ; https://ems.press/doi/10.4171/jems/1436
- Lis, "On delocalization in the six-vertex model", arXiv:2004.05337 (2020). **[PROBADO-HUMANOS]** Variancia no acotada para c ∈ [√(2+√2), 2] vía extensión de la representación Baxter–Kelland–Wu. https://arxiv.org/abs/2004.05337
- Glazman–Peled, "On the transition between the disordered and antiferroelectric phases of the 6-vertex model", arXiv:1909.03436, EJP 28 (2023). **[PROBADO-HUMANOS]** Localización para a+b<c; delocalización logarítmica en a+b=c (es decir c = 2 cuando a=b=1); acoplamiento BKW con random-cluster. https://arxiv.org/abs/1909.03436
- Giuliani–Mastropietro–Toninelli, "Height fluctuations in interacting dimers", arXiv:1406.7710, AIHP 53 (2017). **[PROBADO-HUMANOS]** GFF para dímeros interactuantes no integrables (perturbación del punto de fermiones libres, que para seis-vértices a=b=1 es c = √2); métodos de RG constructivo. https://arxiv.org/abs/1406.7710
- Punto de fermiones libres c = √2 (Δ = 0): convergencia al GFF conocida vía Kenyon (dímeros); así lo recuerda DKLM 2026 (ver abajo).

**Convergencia al GFF (lo decisivo):**
- **DKLM 2026** = Duminil-Copin, Kozlowski, Lammers, Manolescu, "Gaussian free field convergence of the six-vertex model with −1 ≤ Δ ≤ −1/2", arXiv:2603.06268, enviado 6-03-2026 (v1, 132 pp.). https://arxiv.org/abs/2603.06268 ; HTML https://arxiv.org/html/2603.06268 ; PDF en Unige https://www.unige.ch/~duminil/publi/2026GFFconvergencefullplane.pdf
  **[PROBADO-HUMANOS]** Modelo isotrópico a=b=1, **c ∈ [√3, 2]** (Δ ∈ [−1, −1/2]): la función de altura en el plano completo converge a σ·GFF con **σ² = 2/arccos Δ = 1/arcsin(c/2)** (Teorema 2.8 según el HTML; Teorema 3.3 extiende a a≠b con embedding L_θ(ℤ²), Corolario 3.2 da la variante random-cluster σ² = 2/arccos(−√q/2), q ∈ [1,4]). Teorema 4.4: f''(0) = −(1/2) arccos Δ = −arcsin(c/2); Teorema 4.3: correspondencia GFF–LDP, σ² = −1/f''(0). Teorema 2.2 (existencia de la medida de pendiente cero en volumen infinito) está enunciado para c ∈ [1, 2].
  Observación clave: la constante **1/arcsin(c/2) del título del manuscrito A coincide exactamente con la constante de DKLM** (Δ = 1 − c²/2 = cos(2·arcsin(c/2)) ⇒ 2/arccos Δ = 1/arcsin(c/2)).
  Lo que DKLM declara abierto/limitado (HTML, segmentos 0–200k):
  - "our result is currently restricted to the full-plane setting" (sin condiciones de borde Dirichlet).
  - La restricción c ≥ √3 viene del rango FKG de la representación random-cluster (q ∈ [1,4]) y de la invariancia rotacional asintótica (Teorema 4.1, enunciado para √3 ≤ c ≤ 2). Para c ∈ [1, 2] "los argumentos se extenderían si el Teorema 4.1 estuviera disponible en ese rango"; FKG de las representaciones seis-vértices requiere c ≥ 1.
  - **0 < c < 1: "beyond the reach of current methods"** — se espera el GFF para todo c ∈ (0, 2] pero el modelo "lacks positive association" y varios pasos de la prueba fallan.
- **ADHLM 2026** = Averous, Duminil-Copin, He, Lammers, Manolescu, "Conformal invariance of the six-vertex model's height function", arXiv:2610.07454, **enviado 5-10-2026** (un día antes de la publicación de openai/math; v1, 53 pp.). https://arxiv.org/abs/2610.07454 ; HTML https://arxiv.org/html/2610.07454 ; https://www.unige.ch/~duminil/publi/2026_conformal_invariance_6V.pdf
  **[PROBADO-HUMANOS]** En dominios simplemente conexos con condiciones de borde constantes a trozos, convergencia al GFF Dirichlet con σ² = 2/arccos Δ, a = b = 1, c ≥ 1 (Δ ≤ 1/2), para Δ en un conjunto I_CI que contiene (−1, −1/2] ∪ [−Δ₀, Δ₀] (Δ₀ pequeño). Combina la convergencia en plano completo [23] (=DKLM, inferido: no se vio el número arXiv en el segmento leído) con positividad por reflexión y estimaciones cualitativas. Abierto según ellos: caso anisotrópico (sin RSW), rango completo de c (falta invariancia rotacional análoga a [1]), condiciones de borde generales, cilindro/toro. Nota: el enunciado visto escribe (−1, −1/2], es decir **no afirma explícitamente Δ = −1 (c = 2)** en el resultado con borde; cotejar en el PDF.

### A.2 Parte abierta que el manuscrito A dice resolver
**[NUEVO-SEGÚN-MANUSCRITO]** Convergencia al GFF con σ² = 1/arcsin(c/2) para **todo 0 < c ≤ 2**, "incluida la frontera c = 2". Frente al estado humano:
- c ∈ [√3, 2] (incl. c = 2) en plano completo: ya probado por DKLM (marzo 2026), con la misma constante. **[EN DISPUTA / A COTEJAR]**: si el manuscrito presenta este rango como nuevo, o no cita DKLM (fecha del PDF 23-09-2026, posterior a DKLM), es una omisión.
- c ∈ [1, √3): DKLM lo da como "concebible" con las mismas herramientas; ADHLM lo cubre parcialmente (Δ cerca de 0, es decir c cerca de √2). Nuevo si el manuscrito lo prueba.
- **0 < c < 1: DKLM lo califica "beyond the reach of current methods"** (sin asociación positiva / FKG). Si el manuscrito A lo cubre, es la parte genuinamente nueva y la más sospechosa: hay que ver qué sustituye a FKG/RSW/invariancia rotacional en ese rango.
- No queda claro desde el título/resumen si el manuscrito trata plano completo o dominios con borde; cotejar contra DKLM (plano completo) y ADHLM (dominios).

### A.3 Preprint humano reciente que pruebe lo mismo o algo cercano
- Sí, parcialmente: DKLM arXiv:2603.06268 (6-03-2026) — mismo enunciado y misma constante en c ∈ [√3, 2], plano completo. https://arxiv.org/abs/2603.06268
- ADHLM arXiv:2610.07454 (5-10-2026) — dominios, conformal invariance, c ≥ 1 en rangos parciales. https://arxiv.org/abs/2610.07454
- Preprint humano con 0 < c < 1: **no encontrado**.

### A.4 Resultados externos que se esperaría que la prueba invoque (citas a cotejar)
- DKLM arXiv:2603.06268: Teorema 2.8 (convergencia), Teorema 2.2 (medida de pendiente cero, c ∈ [1,2]), Teorema 4.1 (invariancia rotacional, √3 ≤ c ≤ 2), Teorema 4.3 (GFF–LDP), Teorema 4.4 (f''(0) = −arcsin(c/2)), **Teorema 4.5 (estimación de regularidad: |Φ_k(u)| acotado por suma sobre apareamientos con decaimiento exponencial en la separación de escalas)**, Corolario 4.6 (precompacidad, c ∈ [1,2]), Teorema 4.8 (mixing), 4.9 (exponentes de brazos), 4.10 (flip domination), 4.12/4.15 (representación espectral), Teorema 6.1 (dicotomía de la función de dos puntos). Si el manuscrito cita "DKLM Theorem 4.5" para algo distinto de una estimación de regularidad, es señal de alarma. Verificar además en qué rango de c está enunciado cada teorema que se invoque (varios solo valen para c ≥ √3 o c ≥ 1).
- DKMO arXiv:2012.13750: RSW y delocalización para 1 ≤ c ≤ 2; estimaciones de circuitos. No cubre c < 1.
- Glazman–Peled arXiv:1909.03436: comportamiento en c = a+b = 2 (frontera antiferroeléctrica), acoplamiento BKW.
- Lis arXiv:2004.05337; GMT arXiv:1406.7710 (solo perturbativo alrededor de c = √2).
- Bethe ansatz / energía libre del cilindro (Kozlowski, Baxter) para f''(0); Baxter–Kelland–Wu y universalidad random-cluster (Duminil-Copin–Kozlowski–Krachun–Manolescu–Oulamara, invariancia rotacional, citado en DKLM como [1]/[52] en el HTML — número de referencia a verificar).
- Para condiciones de borde: ADHLM arXiv:2610.07454 (positividad por reflexión, Proposición 9.1 "boundary mixing").

---

## Manuscrito B (familia 226): límite de curvas de dímeros dobles en el semiplano → CLE₄ anidado

### B.1 Antecedentes humanos
- Kenyon, "Conformal invariance of loops in the double-dimer model", arXiv:1105.4158 (2011), CMP 2014. **[PROBADO-HUMANOS]** Invariancia conforme en el límite de malla pequeña de observables topológicos parametrizados por representaciones SL₂(ℂ) del grupo fundamental del dominio punteado; probabilidad de paso a la izquierda de un camino cordal en el semiplano es armónica. **[CONJETURA]** (de Kenyon): interfaces → SLE₄, ensamble de bucles → CLE₄. https://arxiv.org/abs/1105.4158
- Dubédat, "Double dimers, conformal loop ensembles and isomonodromic deformations", arXiv:1403.6076 (24-03-2014), JAMS 2019. **[PROBADO-HUMANOS]** Una "large subclass" de correladores topológicos converge a sus contrapartes CLE₄; ambos lados expresados por τ-funciones de Jimbo–Miwa–Ueno. No prueba convergencia del ensamble como objeto aleatorio. https://arxiv.org/abs/1403.6076
- Basok–Chelkak, "Tau-functions à la Dubédat and probabilities of cylindrical events for double-dimers and CLE(4)", arXiv:1809.00690 (v1 3-09-2018, v2 10-09-2020), JEMS 23 (2021). **[PROBADO-HUMANOS]** En aproximaciones de Temperley Ω^δ de un dominio simplemente conexo, las probabilidades de eventos cilíndricos (laminaciones macroscópicas tras quitar bucles que rodean ≤ 1 pinchazo) convergen a límites conformemente invariantes (coeficientes de la τ-función en la base de Fock–Goncharov); la identificación con CLE₄ anidado requería una "mild crossing estimate" para CLE adicional. Sin argumentos RSW para dímeros dobles. https://arxiv.org/abs/1809.00690 ; https://ems.press/doi/10.4171/jems/1072
- Bai–Wan, "On the crossing estimates for simple conformal loop ensembles", arXiv:2106.11088 (v1 21-06-2021, v3 24-03-2022). **[PROBADO-HUMANOS]** Decaimiento superexponencial del número de cruces de un cuadrilátero en CLE_κ, 8/3 < κ ≤ 4; "provides the missing ingredient in arXiv:1809.00690" para la convergencia de eventos cilíndricos de dímeros dobles a los de CLE₄ anidado. https://arxiv.org/abs/2106.11088
- Basok–Izyurov, "Nesting of double-dimer loops: local fluctuations and convergence to the nesting field of CLE(4)", arXiv:2501.01574 (2-01-2025). **[PROBADO-HUMANOS]** Dímeros dobles en el semiplano superior, retículo cuadrado de malla δ: fluctuaciones gaussianas del número de bucles N_δ(x) alrededor de un punto, y convergencia del campo de anidamiento centrado al nesting field de CLE₄ de Miller–Watson–Wilson. Su introducción (HTML) resume el estado: progreso "culminating in a proof of convergence of probabilities of cylindrical events for the double-dimer loop laminations" en el semiplano, y **"the conjecture remains open, mainly because" el modelo "lacks an appropriate Russo–Seymour–Welsh theory"**. https://arxiv.org/abs/2501.01574 ; https://arxiv.org/html/2501.01574v1
- Trabajos de contexto: Kenyon–Wilson "Boundary partitions in trees and dimers" arXiv:math/0608422; conexiones en el semiplano arXiv:1908.07595; Basok, charla "Convergence of double-dimers to CLE(4) via isomonodromic tau-functions" (19-01-2023) https://indico.math.cnrs.fr/event/9255/?print=1 ; "Renormalised two-point functions of CLE4 gaskets" arXiv:2604.15146 (2026) trata CLE₄ como límite conjeturado de dímeros dobles.

### B.2 Parte abierta que el manuscrito B dice resolver
**[NUEVO-SEGÚN-MANUSCRITO]** Convergencia del ensamble **completo** de bucles (como curvas no parametrizadas, topología de curvas) a CLE₄ anidado en el semiplano Temperley del retículo cuadrado. Esto es exactamente lo que Basok–Izyurov (enero 2025) declaran abierto "en toda su fuerza" por falta de teoría RSW para dímeros dobles. Lo probado por humanos se limita a: observables topológicos/τ-funciones (Kenyon, Dubédat), eventos cilíndricos (Basok–Chelkak + Bai–Wan) y nesting field (Basok–Izyurov). El paso de "eventos cilíndricos" a "convergencia de curvas" requiere tightness/regularidad de los bucles (algún sustituto de RSW o de estimaciones de cruce discretas) — es el punto a auditar.

### B.3 Preprint humano reciente que pruebe lo mismo o algo cercano
- Más cercano: Basok–Izyurov arXiv:2501.01574 (2025, nesting field, no curvas). https://arxiv.org/abs/2501.01574
- Preprint humano 2025–2026 que pruebe la convergencia de curvas a CLE₄: **no encontrado** (búsquedas arXiv/web del 2026-10-09).

### B.4 Resultados externos que se esperaría que la prueba invoque (citas a cotejar)
- Dubédat arXiv:1403.6076: τ-funciones isomonodrómicas, convergencia de correladores SL₂(ℂ) (verificar qué subclase exacta y en qué dominios).
- Basok–Chelkak arXiv:1809.00690: convergencia de eventos cilíndricos en dominios Temperley (teorema principal) + Bai–Wan arXiv:2106.11088 (estimación de cruces en CLE₄ que identifica los límites con CLE₄ anidado). Si el manuscrito cita a Basok–Chelkak como si ya diera CLE₄ sin Bai–Wan, es inexacto.
- Kenyon arXiv:1105.4158: observables de monodromía / convergencia de los observables discretos holomorfos; Kenyon (dímeros → GFF) para el campo de alturas del dímero simple.
- Basok–Izyurov arXiv:2501.01574: nesting field y fluctuaciones locales en el semiplano (mismo retículo y geometría que el manuscrito).
- Caracterización de CLE₄: Sheffield–Werner (loop-soup / Markovian characterization), Miller–Watson–Wilson (nesting field), Miller–Sheffield (CLE₄ como líneas de nivel del GFF). Teoremas de tightness para curvas (Aizenman–Burchard, Kemppainen–Smirnov) — su uso sería la señal de cómo se reemplaza la ausencia de RSW.
- Chelkak/Russkikh y Chelkak–Laslier–Russkikh (aproximaciones Temperley, piecewise Temperleyan, arXiv:1611.07884) para la geometría del semiplano discreto.

---

## 3. Estado en la colección y comentarios públicos (ambos manuscritos)

- `lean/formalization.yaml` (https://raw.githubusercontent.com/openai/math/main/lean/formalization.yaml): **ninguna entrada** menciona six-vertex, Gaussian free field, double dimer, CLE, arcsin, familias 225/226. 173 fuentes, 28 formalizaciones relacionadas, estado global "Partial progress" / review "unchecked". → Ninguno de los dos está formalizado.
- `history.md` (https://raw.githubusercontent.com/openai/math/main/history.md, única fecha 7-10-2026: 3 retiros por error de signo, 14 correcciones, 13 actualizaciones de referencias, 6 formalizaciones adicionales; 300/719 ≈ 42 % formalizados): **ninguna mención** a estas familias. Lo más próximo en tema: "Lipschitz heights and Ashkin–Teller currents" (4 manuscritos, revisados). → No están corregidos ni retirados al 7-10-2026.
- Páginas de alcance (`lean/docs/`): según el inventario de kingy.ai (https://kingy.ai/blog/openai-math-722-manuscripts-results-proofs-compute-costs/, instantánea del 6-10-2026) ambas familias figuran con "1 manuscript · No family scope page in this snapshot", sin enlace Lean. Ese artículo no cita expertos.
- Comentarios de expertos sobre estos dos manuscritos en concreto: **no encontrados**. Lo hallado es general: AHM Statement en el blog de Tao (7-10-2026, https://terrytao.wordpress.com/2026/10/07/ahm-statement-on-openais-october-6-release-of-mathematical-documents/; sin mención a six-vertex/dimer en post ni comentarios), Daily Nous (https://dailynous.com/2026/10/07/those-openai-math-results/), Fortune (https://fortune.com/2026/10/07/openai-math-controversy-solutions-370-outstanding-challenges-published-criticisms-celebration/), Axios (https://www.axios.com/2026/10/08/openai-math-proofs-ai-model). VibeMathed (https://vibemathed.com/, PR #107 https://github.com/mrconter1/vibemathed/pull/107): no lista entradas de six-vertex ni double-dimer; lo más cercano es la entrada Ashkin–Teller (slug /problem/ashkin-teller-critical-current-scaling-limit, "No independent mathematician has checked this yet"). MathOverflow / Mathstodon específicos: no encontrados.
- "formal-conjectures": no encontrado nada relativo a estas familias.

---

## 4. Síntesis para el integrador

**A (225):** La constante 1/arcsin(c/2) y el enunciado para c ∈ [√3, 2] (incl. c = 2) en plano completo **ya son humanos** (DKLM, arXiv:2603.06268, marzo 2026); con borde, ADHLM (arXiv:2610.07454, 5-10-2026) cubre rangos parciales. Lo nuevo según el manuscrito es el rango completo 0 < c ≤ 2, y en particular **0 < c < 1, que DKLM describe como fuera del alcance de los métodos actuales por falta de FKG**. Cotejar: (i) que cite DKLM; (ii) con qué reemplaza FKG/RSW/invariancia rotacional por debajo de c = √3 y de c = 1; (iii) rango de validez de cada teorema de DKLM que invoque (Teorema 4.5 = estimación de regularidad; Teorema 4.1 solo √3 ≤ c ≤ 2; Corolario 4.6 c ∈ [1,2]).

**B (226):** Todo lo probado por humanos (Kenyon 2014, Dubédat 2019, Basok–Chelkak 2021 + Bai–Wan 2022, Basok–Izyurov 2025) se detiene en observables topológicos, eventos cilíndricos y nesting field. La convergencia de curvas a CLE₄ anidado **sigue abierta según Basok–Izyurov (2025) por falta de RSW** para dímeros dobles. No hay preprint humano 2025–2026 que la pruebe. Cotejar: cómo obtiene tightness/regularidad de bucles sin RSW, y que la cadena Basok–Chelkak → Bai–Wan esté citada correctamente.

Ninguno de los dos está formalizado, corregido ni retirado en la colección al 7-10-2026; no hay comentarios de expertos específicos.

Consultas realizadas: 8 búsquedas web + 17 fetches (arXiv abs/HTML, GitHub raw, kingy.ai, vibemathed, blog de Tao).
