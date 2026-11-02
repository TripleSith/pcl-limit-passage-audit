# FICHA DE CONTROL · XIONG-ZHANG-2025

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | XIONG-ZHANG-2025 |
| Tipo de control | refutación conocida SIN paso identificado, auditada en ciego (retirado por los autores; el lector no lo sabía) |
| Prueba auditada | S. Xiong, L. Zhang, *On the Regularity of Navier-Stokes Equations in Critical Space*, arXiv:2507.03881v1 (5-07-2025); retirado 3-03-2026 ("contains errors, pending major revision") |
| Enunciado auditado | Teorema 1.5: solución débil adecuada, suave en R³ × (−T, 0), v ∈ L^∞_t L^{p₁}_{x₃} L^{p₂}_{x_h}, 1/p₁ + 2/p₂ = 1, ∞ ≥ p₁ ≥ 2 ⇒ regular en t = 0. Caso destacado p₁ = ∞, p₂ = 2 |
| Longitud del texto | 17 páginas (1049 líneas extraídas) |
| ¿Error conocido de antemano? | Se sabía que estaba retirado por errores, no dónde. **El lector no recibió esta información** |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector (agente) en ciego; integrador con lectura del texto y modelo |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | (2.55) u(·, 0) = 0 para el límite de reescalados; Remark 2.3 (decaimiento lejos del eje) |
| Conclusiones finales | Teorema 1.5; en particular regularidad para L^∞_t L^∞_{x₃} L²_{x_h} |
| Objetos finitos X_n | Reescalados v^{(k)}(y, τ) = r_k v(x₀ + r_k y, r_k² τ), r_k → 0; bolas B(x₀ + r_k y₀, r_k) |
| Objeto límite | (u, q) límite débil; la traza u(·, 0); el comportamiento en el infinito espacial |
| Modo de convergencia τ | k → ∞ (r_k → 0); R → ∞ (peso ψ_R); débil-* en L^∞ L^{p₁} L^{p₂}, fuerte en C(L^{3/2}) local |
| Estructura distinguida S_n | El instante singular t = 0 y las bolas que se contraen sobre x₀; el eje x₃ (dirección sin decaimiento) |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 27 |
| Operaciones encontradas | 1, 5, 6, 7, 8, 9, 11, 12, 13; absorciones y Grönwall |
| Propiedades perdidas | Continuidad absoluta de la norma sobre conjuntos que se contraen (post, sin certificado si p₁ = ∞); decaimiento sobre conjuntos que se alejan (post, ídem); suavidad del límite (post, sin certificado) |
| Eslabones críticos | 1: "‖v(·, 0)‖_{L^{p₁}_{x₃} L^{p₂}_{x_h}(B(x₀ + r_k y₀, r_k))} → 0 cuando r_k → 0" (∀y₀ ∀ε ∃K) |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | (2.55), líneas 874–888 ("Let k → ∞, for ∀ y₀ ∈ R³, ∫_{B(y₀,1)} |u(y,0)|^{3/2} dy = 0"); gemelo en Remark 2.3, líneas 804–811 |
| Propiedad P | La norma anisótropa de la traza v(·, 0) sobre una bola de radio r_k tiende a 0 |
| Forma disponible | v(·, 0) ∈ L^{p₁}_{x₃} L^{p₂}_{x_h} con norma ≤ M (semicontinuidad) |
| Forma necesaria | Continuidad absoluta de esa norma sobre conjuntos que se contraen |
| Etiqueta ε | post: se usa sobre el objeto límite u(·, 0) |
| Paso posterior que invoca P | u(·, 0) = 0 → ω(·, 0) = 0 → unicidad hacia atrás (Lema 1.11) → continuación única (Lema 1.12) → Liouville → contradicción |
| Certificado K | Para p₁ < ∞: convergencia dominada (existe, no enunciado). Para p₁ = ∞: **∅, y la propiedad es falsa**: v = f(x_h/|x₃|)/|x₃| ∈ L² ∩ L^∞_{x₃} L²_{x_h} tiene norma ‖f‖_{L²(D₁)} sobre todo cilindro D_r × (−r, r) |
| Certificado que faltaría | Un ingrediente adicional (pequeñez, continuidad en tiempo, hipótesis extra) que excluya los perfiles invariantes de escala de tipo L^{3,∞} contenidos en L^∞_{x₃} L²_{x_h}; el texto no lo aporta |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Objeción verificada, limitada al caso p₁ = ∞** (el que el texto presenta como aportación): (2.55) y Remark 2.3 copian el paso de ESS a un espacio donde la norma no es absolutamente continua; además la suavidad del límite (línea 898) no tiene certificado. Registros secundarios: energía local del límite en τ = −T₀ (redacción); hipótesis L² del Lema 1.11. El anidamiento de Ω¹, Ω², Ω³ se cotejó en el PDF y está bien (pendientes k, k−1, k−2) |
| ¿Coincide con el veredicto conocido? | Compatible con la retirada; los autores no publicaron el paso, no comprobable |
| ¿Se obtuvo sin usar la refutación conocida? | Sí |
| Subproducto | El espacio L^∞_{x₃} L²_{x_h} contiene perfiles invariantes de escala de tipo L^{3,∞} (f acotada de soporte compacto): el caso p₁ = ∞ del Teorema 1.5 hereda la obstrucción conocida del caso L³ débil |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí: `xiong_zhang_trace_check.py` |
| Entrada con certificado | p₁ < ∞: el perfil invariante de escala no pertenece al espacio (‖v(·, x₃)‖_{p₂} = c|x₃|^{−1/p₁}); las funciones del espacio tienen norma → 0 sobre cilindros que se contraen |
| Entrada sin certificado | p₁ = ∞, p₂ = 2: el perfil f(x_h/|x₃|)/|x₃|, f = 1_{D₁}, pertenece al espacio (norma √π, L²(R³) finita) |
| Magnitud medida | N(r) = norma L^{p₁}_{x₃} L^{p₂}_{x_h} sobre D_r × (−r, r) |
| Resultado | N(r) = √π ≈ 1,7725 para r = 1, 10⁻¹, 10⁻², 10⁻³, 10⁻⁴: no tiende a 0 |
| Script y salida | `controles/xiong_zhang_trace_check.py`, `controles/salida-xiong-zhang.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | ~15 min de agente; 30 min de verificación y modelo |
| Herramientas | pdftotext en dos modos; Python |

## H. Lecciones para el procedimiento
- Señal nueva para el catálogo de operaciones: **exponente ∞ en una variable** (L^∞_{x₃}, L^{p,∞},
  sup). Toda norma con un supremo pierde la continuidad absoluta y el decaimiento por convergencia
  dominada; cualquier paso que use "la norma sobre conjuntos que se contraen (o se alejan) tiende a
  cero" pasa a ser post sin certificado. Comprobar si el espacio contiene perfiles invariantes de
  escala: si los contiene, la norma sobre cilindros que se contraen es constante.
- Cuando un texto generaliza un método conocido (ESS) a un espacio nuevo, el inventario debe
  marcar cada paso del método original que dependa de una propiedad del espacio original (aquí:
  continuidad absoluta de L³) y preguntar si el espacio nuevo la conserva.
- El modelo de una variable debe distinguir "invariancia de escala" (la magnitud es constante en
  r para cualquier exponente) de "pertenencia al espacio" (solo con p₁ = ∞): la primera versión del
  script confundió ambas cosas y se corrigió.

## I. Archivos
- auditoría completa: `controles/control-ciego-xiong-zhang-2025.md` (con la tabla de 27 registros)
- verificación: `controles/xiong_zhang_trace_check.py`, `controles/salida-xiong-zhang.txt`
- fuentes: `controles/fuentes/xiong-zhang-2025-arxiv-2507.03881v1.pdf`, `.txt`, `-raw.txt`
