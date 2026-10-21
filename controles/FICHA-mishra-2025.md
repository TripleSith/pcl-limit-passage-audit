# FICHA DE CONTROL · MISHRA-2025

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | MISHRA-2025 |
| Tipo de control | ciego (preprint vivo, sin refutación pública) |
| Prueba auditada | R. Mishra, *Global Well-Posedness of the 3D Navier–Stokes Equations in the Limiting Case: Infinitely Nested Logarithmic Improvements*, arXiv:2504.10494, abril 2025 |
| Enunciado auditado | Teorema 4: buena posición global en el umbral crítico s = 1/2 para datos que cumplen (12); Teoremas 1–3, 5 |
| Longitud del texto | ~60 páginas (4021 líneas extraídas) |
| ¿Error conocido de antemano? | No |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 2 lectores (líneas 1–2050 y 2000–4021); integrador con verificación propia |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | El producto infinito Φ(r) = ∏(1 + L_j(r))^{−δ_j} y la condición (12) |
| Conclusiones finales | Existencia global suave; unicidad; dimensión de Hausdorff del conjunto singular |
| Objetos finitos X_n | Espacios con n niveles de mejora logarítmica; constantes C_n |
| Objeto límite | El espacio con infinitos niveles; el exponente crítico en el límite; la "EDO límite" |
| Modo de convergencia τ | Producto infinito en el nivel j; límites iterados n → ∞ y s → 1/2 |
| Estructura distinguida S_n | El nivel de anidamiento j → ∞, donde L_j converge al punto fijo x* ≈ 1,42 para todo argumento |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | ≈ 60 (34 + 26) |
| Operaciones encontradas | 1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13; Grönwall/EDO de comparación |
| Propiedades perdidas | Convergencia del producto a un valor positivo (post); conmutación de límites iterados (post) |
| Eslabones críticos | 1: "∏(1 + L_j)^{δ_j} finito con Σ δ_j/j! = ∞" (∃C ∀j) |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | Definición 17 (líneas 1132–1160), condición (12) del Teorema 4 (272–282) |
| Propiedad P | Φ(r) > 0, es decir, el espacio crítico no es trivial y (12) es satisfacible |
| Forma disponible | L_j ≥ 1 ∀j (log(e + y) ≥ 1); Σ δ_j/j! = ∞ ⇒ Σ δ_j = ∞ |
| Forma necesaria | Σ δ_j < ∞ (el propio texto, Prop. 12 y Rem. 13) |
| Etiqueta ε | post |
| Paso posterior que invoca P | Teorema 4 y todo lo que depende de él |
| Certificado K | ∅; el texto se contradice (Prop. 12 vs Def. 17; Thm 40 vs Thm 4) |
| Certificado que faltaría | Ninguno posible con la hipótesis escrita: el producto diverge para todo r |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Objeción verificada: hipótesis vacía**; Teorema 4 solo cubre u₀ = 0. Además ≥ 8 errores independientes (límites iterados no conmutables afirmados, F₁ → 0 y H → 0 falsos, EDO límite que explota en lugar de acotarse, interpolaciones sin escala, absorciones inválidas, Ladyzhenskaya 2D en 3D, norma Ḣ¹ etiquetada H^{1/2}, condición (12) nunca usada) |
| ¿Coincide con el veredicto conocido? | No había veredicto previo |
| ¿Se obtuvo sin usar refutación conocida? | Sí |
| Subproducto | Metodológico: la observación de que L_j → x* uniformemente en el argumento desactiva la idea entera de "infinitas mejoras" (infinitos niveles ≡ una constante). Dos lectores independientes coincidieron en el registro crítico |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí: `mishra_product_check.py` |
| Entrada con certificado | Σ δ_j < ∞ (δ_j = 1 truncado): el producto crece pero converge |
| Entrada sin certificado | δ_j = j! (cumple la hipótesis del paper): log₁₀ del producto = 58 (N = 5), 17 747 (N = 8), 2·10⁸ (N = 12) para todo r |
| Magnitud medida | L_j(r), log₁₀ ∏_{j≤N}(1 + L_j(r))^{δ_j} |
| Resultado | Producto infinito bajo la hipótesis del paper; Φ ≡ 0; espacio {0}; (12) ⇒ u₀ = 0 |
| Script y salida | `controles/mishra_product_check.py`, `controles/salida-mishra.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | ~15 min de agentes en paralelo; media hora de verificación |
| Herramientas | pdftotext en dos modos; Python |

## H. Lecciones para el procedimiento
- Toda construcción "con infinitos niveles" debe empezar por comprobar que el objeto límite no es
  trivial (Φ ≢ 0, espacio ≠ {0}). Añadir al paso 0: "verificar no trivialidad del objeto límite
  antes de auditar la prueba".
- Cuando un texto usa dos condiciones incompatibles sobre la misma sucesión (Σ δ_j < ∞ y Σ δ_j/j! = ∞),
  el inventario debe registrar cada aparición con su condición: la inconsistencia sale sola.
- Los límites iterados afirmados con valores distintos (Prop. 28 vs 30) son la Fórmula 1 literal;
  cuando aparecen "resueltos" por una frase sin cálculo, es registro post sin certificado.

## I. Archivos
- auditoría completa: `controles/control-ciego-mishra-2025.md`
- verificación: `controles/mishra_product_check.py`, `controles/salida-mishra.txt`
- fuentes: `controles/fuentes/mishra-2025-arxiv-2504.10494.pdf`, `mishra-2025.txt`, `-raw.txt`
