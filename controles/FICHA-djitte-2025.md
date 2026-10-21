# FICHA DE CONTROL · DJITTE-2025

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | DJITTE-2025 |
| Tipo de control | refutación conocida CON paso identificado, auditada en ciego (el lector no sabía que estaba retirado ni dónde) |
| Prueba auditada | S. M. Djitte, *Pohozaev-like identity for the regional fractional Laplacian*, arXiv:2507.21962v1 (29-07-2025); v3 (19-07-2026): retirado |
| Enunciado auditado | Teorema 1.1: identidad de Pohozaev para el laplaciano fraccionario regional en abiertos acotados, s ∈ (1/2,1), u ∈ H₀^s ∩ L^∞, con término resto R[u]; aplicaciones a Dirichlet no lineal, autovalores, continuación única |
| Longitud del texto | 32 páginas (2396 líneas extraídas) |
| ¿Error conocido de antemano? | Sí. Nota de retirada del autor: "the argument used to show that the remainder term in the identity is well defined is not valid"; se apoya en una afirmación de regularidad H^{2s−1/2} de las soluciones débiles "que es falsa"; señalado por X. Ros-Oton. **El lector no recibió esta información** |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector (agente) en ciego; integrador con lectura del texto |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Lema 3.3: el término resto R[u] (integral doble con peso δ^{1−2s} en la distancia al borde) está bien definido |
| Conclusiones finales | Teorema 1.1 y sus aplicaciones (Teorema 1.3, autovalores, continuación única, no existencia) |
| Objetos finitos X_n | Funciones cutoff u·η_k (soporte lejos del borde), aproximaciones en Ω_μ |
| Objeto límite | La solución débil u ∈ H₀^s ∩ L^∞; la identidad para u general; R[u] |
| Modo de convergencia τ | k → ∞ (cutoff hacia el borde); μ → 0; ε → 0 (valor principal) |
| Estructura distinguida S_n | El borde ∂Ω, con el peso δ^{1−2s} que explota al acercarse; la diagonal del núcleo |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 48 |
| Operaciones encontradas | 1, 2, 4, 5, 6, 7, 9, 11, 12, 13 |
| Propiedades perdidas | Regularidad H^{2s−1/2} de la solución débil (post, sin certificado); regularidad de frontera u/δ^{2s−1} ∈ C^{1+α}(Ω̄) (post, sin teorema citado) |
| Eslabones críticos | 1: "u ∈ H₀^{2s−1/2}(Ω) para soluciones débiles del operador regional" (Teorema 3.2, extrapolado de [1]) |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | Introducción (líneas 208–232: "We require the function to be at least H^{2s−1/2}-Sobolev regular… established in [14] for the global fractional laplacian… as noted by the authors in the last paragraph of page 473… the method applies also to the regional") y Teorema 3.2 ("not explicitly formulated in [1]… it follows directly from the methods") |
| Propiedad P | u ∈ H₀^{2s−1/2}(Ω) para soluciones débiles del problema regional; con ella, Hardy da ∫u²/δ^{4s−1} < ∞ y R[u] está bien definido |
| Forma disponible | Regularidad H^s (débil) y resultados publicados para el operador global |
| Forma necesaria | El mismo resultado para el operador regional, con constante controlada en s |
| Etiqueta ε | post: se invoca sobre la solución débil general para definir R[u] y pasar al límite en P_k |
| Paso posterior que invoca P | Lema 3.3 → (3.40)–(3.42) → límite (5.6) → Teorema 1.1 → todas las aplicaciones |
| Certificado K | ∅: una afirmación de "el método se aplica" atribuida a una referencia que no formula el resultado; además la cita es inconsistente ([14] no tiene página 473; la página 473 es de [1]) |
| Certificado que faltaría | Un teorema de regularidad H^{2s−1/2} (o de frontera) para el operador regional; según la nota de retirada, es falso tal como se necesita |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Objeción**: propiedad post (regularidad de la solución débil) sin certificado, que sostiene la buena definición del término resto y toda la identidad. Registros secundarios: regularidad de frontera u/δ^{2s−1} ∈ C^{1+α}(Ω̄) sin teorema (usada en (5.73)–(5.74)); signo y término cruzado en (3.33)–(3.36) (posible corrupción); contabilidad de constantes en (6.1) |
| ¿Coincide con el veredicto conocido? | **Sí, exactamente**: la nota de retirada señala el mismo paso (regularidad H^{2s−1/2} de soluciones débiles para justificar el resto) y lo declara falso. El lector lo puso como registro #1 sin saberlo |
| ¿Se obtuvo sin usar la refutación conocida? | Sí |
| Subproducto | Ninguno matemático. Metodológico: es la primera coincidencia exacta entre auditoría ciega y refutación publicada con paso identificado, en un texto moderno |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | No procede (el registro es una propiedad de regularidad citada, no calculable con un modelo de una variable) |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | ~10 min de agente; 20 min de lectura |
| Herramientas | pdftotext en dos modos |

## H. Lecciones para el procedimiento
- Señal textual nueva para la operación 5/13: "no está formulado explícitamente en [ref], pero se sigue de sus métodos" es un certificado ausente disfrazado de cita. Añadir al catálogo.
- Una cita con inconsistencia bibliográfica (página que no pertenece a la referencia) es indicio de que el certificado no se ha comprobado.
- Los términos de resto de identidades de tipo Pohozaev viven en el borde (peso δ^{1−2s}): el registro crítico es siempre "qué regularidad hasta el borde tiene el objeto límite".

## I. Archivos
- informe de tramo: registros de la sesión del 27-09-2026 (48 filas)
- fuentes: `controles/fuentes/djitte-2025-arxiv-2507.21962v1.pdf`, `djitte-2025.txt`, `-raw.txt`
