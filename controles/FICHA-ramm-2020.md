# FICHA DE CONTROL · RAMM-2020

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | RAMM-2020 (versión incondicional del método de RAMM-2017) |
| Tipo de control | ciego; refutación pública parcial (reseña zbMATH del artículo de AML 2019) conocida por el integrador, no por el lector |
| Prueba auditada | A. G. Ramm, *Theory of hyper-singular integrals and its application to the Navier–Stokes problem*, arXiv:1904.11569v2 = Contrib. Math. 2 (2020) 47–54; misma tesis que Rep. Math. Phys. 88 (2021) 41–45 |
| Enunciado auditado | Teorema 5.2: el problema de Navier–Stokes es contradictorio (toda solución tiene dato inicial nulo); Teorema 5.1: cotas uniformes |
| Longitud del texto | 14 páginas (837 líneas extraídas) |
| ¿Error conocido de antemano? | La reseña zbMATH Zbl 07026037 (de AML 2019) dice que la integral diverge y el marco distribucional se aplica mal; el autor lo rechaza. **El lector no recibió esta información** |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector (agente) en ciego, 36 registros; integrador con lectura y modelo |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | El paso de la desigualdad clásica (60) a la regularizada (63) con q = b (líneas 701–735) |
| Conclusiones finales | b(0) = 0 ⇒ "el NSP no tiene solución en general" (Teorema 5.2) |
| Objetos finitos X_n | Integrales truncadas ∫₀^{t−ε}; funciones de prueba con soporte en [a, b], a > 0 |
| Objeto límite | El valor regularizado t_+^{−5/4} ⋆ b (continuación analítica / distribución D^{1/4} b); el valor en t = 0 |
| Modo de convergencia τ | Continuación analítica en λ; transformada de Laplace; t → 0 |
| Estructura distinguida S_n | El punto t = 0 y el núcleo singular s = t; el signo del término singular |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 36 |
| Operaciones encontradas | 1, 4 (cambio de marco), 5, 7, 13; Laplace; series de Neumann |
| Propiedades perdidas | Signo y valor de la integral al pasar de clásica a regularizada (post, sin certificado); positividad de la inversa con el signo correcto (post, certificado equivocado) |
| Eslabones críticos | 1: (60) ⇒ (63) con q = b, "b ≤ ψ probado en la Sección 4" |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | Líneas 701–735 ((60), (62)–(63) y "In Section 4 … b(t) ≤ ψ(t) was proved"); Sección 4, líneas 497–533 |
| Propiedad P | b satisface la desigualdad regularizada (38) |
| Forma disponible | (60) clásica, con lado derecho +∞ (vacua) |
| Forma necesaria | (38) con lado derecho b₀ − c c₁ D^{1/4} b |
| Etiqueta ε | post |
| Paso posterior que invoca P | Teorema 4.1 → b ≤ ψ → ψ(0) = 0 → b(0) = 0 → Teorema 5.2; también la tercera cota de (56) → Teorema 5.1 |
| Certificado K | ∅; la propiedad es falsa cerca de t = 0: D^{1/4} b ~ b(0) t^{−1/4}/Γ(3/4) → ∞ si b(0) > 0 |
| Certificado que faltaría | Ninguno posible para b con b(0) > 0 |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Objeción verificada**: cambio de marco sin certificado; la "paradoja" ψ(0) = 0 es una propiedad de la ecuación fraccionaria (ψ ~ a t^{1/4}), no de Navier–Stokes. Secundarios: certificado de positividad con el signo equivocado (I − B frente a I + B) en Remark 3.1 / Teorema 4.1; (41) con q en lugar de b; alcance solo local de la Sección 4 con c fija; (59) puntual falsa |
| ¿Coincide con el veredicto conocido? | Sí, en el mecanismo: precisa la objeción de zbMATH ("la integral diverge; el marco distribucional se aplica mal") y responde a la réplica del autor ("en distribuciones existe"): existe, pero no es la que Minkowski produce ni la satisface b |
| ¿Se obtuvo sin usar la refutación conocida? | Sí |
| Subproducto | Confirma la predicción de la ficha RAMM-2017 (buscar el cambio distribucional → uniforme); modelo numérico reutilizable para desigualdades con núcleos no integrables |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí: `ramm_hypersingular_check.py` |
| Entrada con certificado | Ecuación regularizada por sí sola: ψ existe, ψ ~ a t^{1/4}, ψ(0) = 0 (correcto dentro de su marco) |
| Entrada sin certificado | Transferencia a b: integral clásica = +∞ (4(ε^{−1/4} − 1)); D^{1/4} b → +∞ en 0; la desigualdad regularizada falla para b(0) > 0 |
| Magnitud medida | Integral truncada; D^{1/4} de b = 1 y e^{−t}; ψ/t^{1/4}; signo de (I ± B)^{−1} |
| Resultado | 3,1 / 8,7 / 18,5 / 36,0 (ε = 10⁻¹…10⁻⁴); D^{1/4} = 1,45 / 2,58 / 4,59 (t = 0,1 / 0,01 / 0,001); ψ/t^{1/4} ≈ 0,55; (I + B)⁻¹(1,0,0) = (1, −0,9, −0,09) |
| Script y salida | `controles/ramm_hypersingular_check.py`, `controles/salida-ramm-hypersingular.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | ~8 min de agente; 30 min de verificación y modelo |
| Herramientas | pdftotext en dos modos; Python (NumPy) |

## H. Lecciones para el procedimiento
- Señal textual para la operación 4: una desigualdad obtenida por Minkowski o Cauchy–Schwarz con
  núcleo no integrable "vale" solo con lado derecho infinito; si el texto la reescribe con una
  convolución regularizada, el registro es post sin certificado salvo que se pruebe que la
  regularización conserva la desigualdad. Test rápido: evaluar el lado derecho regularizado en la
  función constante b(0) cerca de t = 0.
- Un certificado de positividad de series de Neumann debe llevar el signo de la ecuación: (I − B)⁻¹
  es positivo si B ≥ 0 y ‖B‖ < 1; (I + B)⁻¹ no.
- Cuando el propio autor replica a una reseña con "en distribuciones existe", el procedimiento
  pregunta lo siguiente: ¿el objeto distribucional satisface la desigualdad que se le atribuye?

## I. Archivos
- auditoría: `controles/control-ciego-ramm-2020.md`
- verificación: `controles/ramm_hypersingular_check.py`, `controles/salida-ramm-hypersingular.txt`
- informe íntegro del lector: `controles/informes/ramm-2019-1904.11569-lector.md`
- fuentes: `controles/fuentes/ramm-2019-arxiv-1904.11569.pdf`, `.txt`, `-raw.txt`; `ramm-2020-hyper-singular-oma.pdf`, `.txt`
