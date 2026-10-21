# Auditoría sistemática de límites en "Finite Time Blowup for Navier–Stokes" (OpenAI, 2026)

Método: cuatro lecturas independientes de las 166 páginas, por tramos, buscando cada paso al límite,
suma infinita, cutoff de orden creciente, promedio, extensión por cero, integral renormalizada y
afirmación de uniformidad. Cada pasaje juzgado con el criterio de cinco preguntas de
`principio-formal.md`. Total: ~185 pasajes.

## Conclusión
Ningún pasaje cumple la condición 5 (propiedad NECESARIA para el Teorema 1.1 que valga a orden
finito y se pierda en el límite). El manuscrito trata explícitamente todas las estructuras
distinguidas: eje r = 0 (representantes cartesianos, constantes de integración forzadas a cero),
bordes de soporte (extensión por cero con planitud), bordes del anillo (pesos ϖ, ℓ), t = 1
(límites unilaterales + cubrimiento finito con bola alrededor del origen), q = 0 (finitud local para
q > 0 y Lemma 5.4 para la suma).

## Lo que SÍ confirma el principio
Todas las uniformidades son "∀ orden ∃ constante". El manuscrito lo declara en Lema A.2, Cor. B.6,
Remark B.9, Prop. 5.5 (p. 61), Lemma 5.4 (p. 59), Lemma 10.2 y Lemma 10.3 (serie de Borel). Por
construcción, la fuerza es C^∞ y plana en (0,1), y ninguna propiedad que exija uniformidad entre
órdenes sobrevive. CIV (17-09-2026) prueban que esa pérdida es necesaria: con fuerza analítica la
axisimetría del núcleo colapsante se propagaría a una bola fija y el punto sería regular.

## Puntos que merecen aclaración (no errores)
| # | Ubicación | Qué falta escribir | Gravedad |
|---|---|---|---|
| 1 | Sec. 6, 4527–4529 vs Prop 5.5 | Uniformidad en banda de la extensión de la base a μ=±1 | Baja: dentro de cada banda q>0 |
| 2 | Prop 9.3(ii), 7296–7325 | Conteo "polinomialmente muchas etiquetas" y solapamiento acotado (viene de Lema 6.3, que sí lo da) | Baja |
| 3 | Lemma 10.5, 8453–8484, 8537–8540 | Topologías del paso al límite en la presión; "∇π ∈ L_t^∞ H_x^{-2}" imprecisa | Baja: argumento estándar |
| 4 | Lemma 4.4 aplicado a perfil temporal, 2338–2342 | Suavidad de integrales desde el eje asumida | Baja |
| 5 | (9.10) tras la suma con cutoffs | No se enuncia para u_loc; no es necesaria para Thm 1.1 | Nula |
| 6 | Lemma 9.8 → (5.30) | Conversión de pérdidas S^{b_{j,I}} a forma separable g_j − λ_m; afirmada, no auditada en profundidad | Media: es el eslabón entre Sec. 6 y Lemma 5.4 |

## Renormalización (el análogo de C y D)
El momento angular ∫_0^∞ (H − H_pow) dX = 0 con H_pow = 2cX^{1−A}. La constante c es única (con
otra, r^{1−2h} no es integrable). Sin constante libre ni dependencia del esquema. Lema A.8 y (A.45).
