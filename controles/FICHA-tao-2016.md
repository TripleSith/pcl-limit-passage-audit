# FICHA DE CONTROL · TAO-2016

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | TAO-2016 |
| Tipo de control | **negativo moderno en ciego** (prueba arbitrada, aceptada como correcta; los lectores no recibieron esa información) |
| Prueba auditada | T. Tao, *Finite time blowup for an averaged three-dimensional Navier–Stokes equation*, arXiv:1402.0290v3 (1-04-2015); J. Amer. Math. Soc. 29 (2016). Auditada la v3 de arXiv |
| Enunciado auditado | Teorema 1.5 (explosión en tiempo finito para una ecuación promediada con conservación de energía) |
| Longitud del texto | 72 páginas (4642 líneas extraídas) |
| ¿Error conocido de antemano? | No hay error conocido |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 2 lectores (líneas 1–2400 y 2300–4642), 50 + 58 registros; integrador con cotejo en PDF |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Teorema 4.2 (no existencia de soluciones globales del sistema de EDO) y Proposición 6.3 (paso inductivo) |
| Conclusiones finales | Teorema 1.5 vía Teoremas 3.2, 3.3, 4.2, 6.2 |
| Objetos finitos X_n | Escalas (1+ε₀)^n, modos X_{i,n}, circuitos finitos, inducción hasta N |
| Objeto límite | Solución global hipotética; cadena infinita de circuitos; N → ∞; T* = Σ de tiempos |
| Modo de convergencia τ | Series geométricas en n; N → ∞ contra la finitud cualitativa (6.1); límite distribucional η → 0; jerarquía 1 ≪ ε₀⁻¹ ≪ K ≪ ε⁻¹ ≪ n₀ |
| Estructura distinguida S_n | Escala inicial n₀; tiempos de conmutación t_n; el hiperplano de resonancia ξ₁+ξ₂+ξ₃ = 0 |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 108 |
| Operaciones encontradas | 1, 2, 3, 7, 8, 9, 11, 12, 13; Grönwall, bootstrap, jerarquías |
| Propiedades perdidas | Ninguna sin certificado |
| Eslabones críticos | Uniformidad en N de las constantes (Prop. 6.3 sin notación O, por construcción); (6.108) desde (6.117) |

## D. Registro crítico (observación de redacción con errata verificada, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | (6.108), p. 63; (6.117), p. 64; (6.123), p. 65; cierre en línea 3992 (p. 67) |
| Propiedad P | La hipótesis inductiva |c₁(τ₁)| ≤ 10⁻⁵ exp(−K¹⁰) ε² μ₁ se entrega en el paso N → N+1 |
| Forma disponible | (6.117): |c₁| ≲ K^{−1/4} exp(−K¹⁰/2) ε²; (6.123): ε² exp(−3K¹⁰/4)/(1+t²) |
| Forma necesaria | exp(−K¹⁰) con constante 10⁻⁵ |
| Etiqueta ε | post (hipótesis del objeto de la escala siguiente) |
| Paso posterior que invoca P | Prop. 6.12 → 6.5 → 6.4 → 6.3 → Teorema 6.2 → 4.2 → 3.3 → 1.5 |
| Certificado K | Presente: el único uso de la hipótesis, (6.148), está escrito con exponente −1/4, más débil; basta relajar la constante en (6.17), (6.37), (6.56), (6.71), (6.108) |
| Certificado que faltaría | Ninguno nuevo; corrección de constantes |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** Tres observaciones de redacción en §6 (#35 verificada en PDF; #51 y #39 señaladas por el lector, no verificadas por el integrador); dos notas en el tramo 1; erratas (|S| = 7m³; K^{−10} por K¹⁰ en (6.123); "small" por "large") |
| ¿Coincide con el veredicto conocido? | Sí: el artículo es correcto y está publicado |
| ¿Se obtuvo sin usar información externa? | Sí, con la salvedad de que el autor es reconocible |
| Subproducto | Con GKP-2013: 0 objeciones en 164 registros de pruebas correctas. Hallazgo menor: inconsistencia de constantes (6.108)/(6.117) en arXiv v3; no se cotejó si la versión de JAMS la corrige |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | No procede; la comparación es elemental: 10⁵ K^{−1/4} exp(K¹⁰/2) > 1 para todo K ≥ 1 |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | ~28 min de agentes en paralelo; 30 min de verificación con imágenes del PDF |
| Herramientas | pdftotext en dos modos; PyMuPDF para renderizar páginas |

## H. Lecciones para el procedimiento
- Las inconsistencias de constantes entre la hipótesis inductiva y lo que entrega el paso son
  detectables por el mismo test que el factor 5/6 de Chae: reintegrar y comparar exponentes. La
  diferencia entre "errata" y "objeción" la decide el uso posterior: si la cadena solo necesita la
  constante débil, es errata.
- En pruebas con jerarquía de parámetros (K, ε, n₀), registrar cada "for K large enough" con la
  desigualdad concreta que necesita; los tres registros de §6 aparecieron así.
- Cuando el integrador no reproduce un cálculo del lector, debe decirlo en la ficha ("señalado, no
  verificado") en lugar de heredar el veredicto.
- Con dos negativos modernos hechos, la tasa de falsos positivos al nivel de objeción es 0 en 164
  registros; con un solo par de artículos no es una estimación, es una primera medida.

## I. Archivos
- auditoría: `controles/control-negativo-tao-2016.md`
- informes íntegros: `controles/informes/tao-2014-tramo1.md`, `controles/informes/tao-2014-tramo2.md`
- fuentes: `controles/fuentes/tao-2014-arxiv-1402.0290.pdf`, `.txt`, `-raw.txt`
