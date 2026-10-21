# Verificación del manuscrito de OpenAI y del trabajo CIV (22-09-2026)

## Fuentes (texto extraído en `fuentes/`)
- OpenAI, *Finite Time Blowup for Navier–Stokes*, 166 pp., 8-09-2026. PDF: https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf
- Constantin, Ignatova, Vicol, *Regularity of asymptotically axisymmetric solutions to the 3D NS equations with analytic forcing*, arXiv:2609.20803, 17-09-2026.
- Clay Mathematics Institute, anuncio 11-09-2026: "apparently been settled", evaluación "deliberately unhurried".

## Citas de la conversación previa verificadas contra el PDF
| Afirmación | Ubicación en el PDF | Estado |
|---|---|---|
| La serie formal no se afirma convergente | §5.4 (p. 57): "convergence of the unmodified infinite series is not asserted"; "constants C_{n,m} may grow too quickly for the full formal series (5.1) to converge" | Correcta |
| Suma con cutoffs χ(a_j q), a_{j+1} ≥ 2a_j | Lemma 5.4, ec. (5.34) | Correcta |
| Orden de elecciones (m,N) → J → entorno | Fin de la prueba del Lemma 5.4 (p. 59) | Correcta (textual) |
| Flatness ∀m,N ∃C: \|F(U)\|_m ≤ C q^N | (5.36), (3.4), (9.20) | Correcta |
| Prop. 9.9: u_loc = curl A + B e_θ con cutoffs | (9.21) | Correcta |
| Blow-up en x_τ = (√(2X_in τ),0,0) | (3.6), (10.20), (10.21) | Correcta |
| Promedios de Haar en toro auxiliar antes de evaluar Y(r,t) | (3.7)-(3.9), §6 | Correcta |
| "Los entornos analíticos pueden depender del orden" | p. 61, Prop. 5.5 paso 3 | Textual |
| La fuerza es plana en (0,1): ∂^α F_j(0)=0 | Lemma 10.2, (10.6), (10.9) | Verificado |

## Correcciones a la conversación previa
1. El blow-up (3.6) NO depende del límite diagonal q→0, J(q)→∞. Se controla con J fijo por (5.35): la cola completa de correcciones es O(q^{g_{J+1}/2}) relativo a q^{-A}. Atacar la "pérdida diagonal" no toca el blow-up.
2. El único lugar donde la construcción toma un límite genuino es t→1 en Lemma 10.2/10.3 (extensión suave de la fuerza). Allí el origen (0,1) está explícitamente "marcado": cubrimiento finito con bola pequeña (flatness (10.9)) + compacto exterior (límites unilaterales).
3. Los exponentes: A = 1/2 + h, D = 1/2 − h, 0 < h < 1/100. Escalas: r ~ τ^{1/2}, z ~ τ^{1/2−h}.

## Instancia rigurosa del principio "estructura de densidad cero que desaparece del promedio"
CIV, §2.3: "The analyticity of the force enters the proof of Theorem 1.1 at exactly one point, the passage from symmetry on the shrinking core (1.8), to the symmetry (2.5) on the fixed ball; for a merely smooth force we do not know how to make that passage."
- Propiedad: axisimetría exacta. Vive en B(c√τ), medida → 0.
- Con fuerza analítica, u(·,t) es analítica (Kahane) y el teorema de identidad propaga u = R_φ u del núcleo a toda la bola. Regularidad (Thm 1.3).
- Con fuerza C^∞ (OpenAI), la propiedad queda confinada al núcleo colapsante; las ondas no axisimétricas viven en el anillo X_a<X<X_b (radio ~√τ) y su norma C^3 en bola fija no es uniforme (CIV §A.6, Remark 2.4).
- Segunda instancia (CIV Remark 2.6, nota 9): u_z(0,t) = j_0 τ^{-1/2-h} ≠ 0 en el eje, pero u_z ≡ 0 en el exterior puro-swirl. Ninguna función analítica tolera esa "memoria del origen"; una C^∞ sí.
- Tercera instancia (OpenAI (10.6)): la fuerza es plana en (0,1). Todo dato de Taylor finito en el punto singular dice "fuerza cero", pero f ≠ 0 en todo cilindro alrededor (CIV Cor. 2.3). Análogo exacto de "grado medio → 2, grado del origen = 1".

## Estado del problema
- Clay (11-09): "apparently settled", evaluación lenta, sin certificación.
- CIV no verifican la prueba; extraen propiedades (Apéndice A, cotejado con el código Lean por Armstrong y Kuusi).
- Consenso público: resuelve C/D (fuerza suave) pero no el problema A/B sin fuerza; CIV muestran que el mecanismo no puede extenderse a fuerza analítica ni nula.

## Preguntas abiertas donde el principio puede aportar (ordenadas por viabilidad)
1. Clases de Gevrey G^s, s>1: ¿la fuerza de OpenAI puede ser Gevrey para algún s? CIV solo excluyen s=1. Si la construcción con cutoffs de orden creciente obliga a "no Gevrey para ningún s", eso cuantifica exactamente cuánta uniformidad entre órdenes se pierde. Requiere estudiar el crecimiento de C_{m,N} y a_j en Lemma 5.4 y de las constantes en Lemma 10.3.
2. Reemplazar analiticidad por invariancia rotacional de curl f (CIV Remark 2.5, pregunta abierta explícita).
3. Reemplazar anulación exacta en el núcleo por tasa algebraica de pequeñez (CIV Remark 2.4: "we do not know how to").
