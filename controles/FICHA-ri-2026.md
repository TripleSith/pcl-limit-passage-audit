# FICHA DE CONTROL · RI-2026

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | RI-2026 |
| Tipo de control | ciego (sin veredicto previo) |
| Prueba auditada | Myong-Hwan Ri, *Global regularity for the Navier–Stokes equations with application to global solvability for the Euler equations*, arXiv:2601.15685v1, 22-01-2026 |
| Enunciado auditado | Teorema 1.1: toda solución de Leray–Hopf en R^d, d ≥ 3, con u₀ ∈ H^s, s ≥ −1 + d/2, es globalmente regular con constante independiente de ν; Teorema 4.2: Euler global por ν → 0 |
| Longitud del texto | 22 páginas (1395 líneas extraídas) |
| ¿Error conocido de antemano? | No. Sin refutación pública ni comentarios de retirada a 26-09-2026 |
| Fecha de la auditoría | 26-09-2026 |
| Lectores / tramos | 2 lectores (agentes): líneas 1–720 y 700–1395; 1 integrador con verificación computacional propia |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | (3.30): cota uniforme de ‖u(t)‖_{Ḣ^σ} con constante C(s) universal |
| Conclusiones finales | Acotación crítica uniforme; T = ∞ por continuación; unicidad débil–fuerte; Euler global |
| Objetos finitos X_n | Cortes de frecuencia u^k, u_k, bloques u_{n,n+1}; solución suave en (0,T) |
| Objeto límite | Suma sobre todas las frecuencias; solución en todo (0,T); límite ν → 0 |
| Modo de convergencia τ | Sumas en k y en bloques; t → T; reescalado λ → ∞; débil-* en ν → 0 |
| Estructura distinguida S_n | Las ventanas de índices diádicos [2^{2^m} − m, 2^{2^m} + 2m], donde el peso a^{−1}(j) → 0 |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 56 (29 + 27) |
| Operaciones encontradas | 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13 |
| Propiedades perdidas | "el peso logarítmico está promediado uniformemente en n" (post) |
| Eslabones críticos | 1: (3.12)–(3.13), ∃n₀ ∀n ≥ n₀: Σ_{k≤n} b(j₀(2k)) ≤ 3n |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | p. 13, (3.12)–(3.13); líneas 797–835 |
| Propiedad P | (1/n) Σ_{k≤n} b(j₀(2k)) ≤ 3 |
| Forma disponible | Para cada ventana existe una cota (b ≤ log₂ j dentro, ≤ 2 fuera; |S| ≲ (log log n)²) |
| Forma necesaria | ∃ C ∀ n |
| Etiqueta ε | post |
| Paso posterior que invoca P | (3.14) → (3.15) → absorción (3.29) con ε fijo → (3.30) → Teoremas 1.1 y 4.2 |
| Certificado K | ∅ |
| Certificado que faltaría | Cota Σ_{k≤n} k^s b(j₀(2k)) ≤ C n^{s+1} con C universal; el texto cuenta índices diádicos donde debe contar los 2^{l−2} enteros k por índice |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Objeción**, verificada: con las definiciones (2.2), (3.1), (3.5) y j₀ = [log₂ k] + 1, A(n) = (1/n)Σ b(j₀(2k)) con j₀ = ⌈log₂ k⌉ + 1 (techo, (3.8)) vale 3,006 en n = 2^14, 3,710 en 2^16, 7,761 en 2^257, y crece como log₂ log₂ n sobre los n cuyo ⌈log₂ n⌉ + 2 cae en una ventana. Misma conclusión con parte entera. **Prueba analítica**: para n_m = 2^{2^{2^m} − 2}, A(n_m) ≥ ½ b(2^{2^m}) ≥ 2^{m−2} → ∞ (14,359 en m = 4): ningún n₀ sirve. Dos implementaciones propias, cotejo sobre el PDF renderizado y reproducción externa independiente (OpenAI, 27-09) coinciden |
| ¿Coincide con el veredicto conocido? | No había veredicto previo. Los dos tramos, leídos por separado, señalaron el mismo mecanismo desde lados distintos (conteo en (3.12); cancelación ganancia/pérdida en las ventanas) |
| ¿Se obtuvo sin usar refutación conocida? | Sí (no existe) |
| Subproducto | Una familia infinita de contraejemplos a (3.12) con cota inferior explícita. NO implica que el Teorema 1.1 sea falso ni que el método no admita otro peso. Lección: una transformación muchos-a-uno (enteros k → índices diádicos l) pierde la suma si no conserva las multiplicidades |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí: `ri_averaging_check.py` (agrupado), `ri_check_v2.py` (enumeración directa, techo, familia n_m) y `ri_check_v3_openai.py` (externo, recurrencia O(p) con aserciones; coincide) |
| Entrada con certificado | n fuera de las ventanas: A(n) → 1 |
| Entrada sin certificado | n con log₂ n + 2 en ventana: A(n) ≈ log₂ log₂ n |
| Magnitud medida | A(n) para n = 2^p, p ≤ 400; sanidad: b reproduce (3.2) y las cotas del Lema 3.1 |
| Resultado | Máximo 7,761 en p = 258; la afirmación "≤ 3 para n ≥ n₀" falla para infinitos n |
| Script y salida | `controles/ri_averaging_check.py`, `controles/salida-ri-averaging.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | Medio día (dos agentes en paralelo ~10 min cada uno; verificación propia ~1 h) |
| Herramientas | pdftotext en dos modos; agentes lectores; Python |

## H. Lecciones para el procedimiento
- La señal textual fue una cota del tipo "número de términos ≤ cardinal de un conjunto de índices"
  cuando la suma corre sobre otro índice: añadir al catálogo como variante de la operación 13
  ("uniformidad por conteo de índices no inyectivo").
- Dos lectores independientes que llegan al mismo lugar por caminos distintos (conteo y
  cancelación de escala) es la mejor señal de que un eslabón es real; conviene diseñar los tramos
  con solapamiento en el eslabón sospechoso.
- La verificación del integrador debe reimplementar desde las definiciones, no reutilizar el
  cálculo del lector: aquí se hizo y coincidió.
- Regla de comunicación: nota neutral al autor con el cálculo, formulada como pregunta; nada público
  antes de una segunda verificación humana con el PDF a la vista.

## I. Archivos
- auditoría completa: `controles/control-ciego-ri-2026.md`
- verificación: `controles/ri_averaging_check.py`, `controles/salida-ri-averaging.txt`
- fuentes: `controles/fuentes/ri-2026-arxiv-2601.15685.pdf`, `ri-2026.txt`, `ri-2026-raw.txt`
