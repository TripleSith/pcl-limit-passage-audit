# FICHA DE CONTROL · LI-2008

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | LI-2008 |
| Tipo de control | refutación conocida CON paso identificado, auditada en ciego; fuera de las EDP (teoría de números, análisis adélico) |
| Prueba auditada | Xian-Jin Li, *A proof of the Riemann hypothesis*, arXiv:0807.0090**v1** (1-07-2008); v4 retirada el 6-07-2008; **v5–v10 (10-2024 a 10-2025) son un texto nuevo, no auditado** |
| Enunciado auditado | Hipótesis de Riemann vía fórmula de traza de tipo Weil sobre los adeles y positividad |
| Longitud del texto | 32 páginas (2525 líneas extraídas) |
| ¿Error conocido de antemano? | Sí (Connes, 3-07-2008: extensión por cero de los ideles, de medida nula, a los adeles, p. 31; Tao, 7-2008: (6.9), p. 20, simetría de dilatación imposible). **El lector no recibió esta información** |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector (agente) en ciego, 43 registros; integrador con verificación del paso |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Fórmula de traza (7.14) y su cálculo por integrales locales (§7) |
| Conclusiones finales | Positividad de Weil ⇒ hipótesis de Riemann |
| Objetos finitos X_n | Productos finitos ∏_{v ∈ S} k_v × ∏_{p ∉ S} Z_p (S finito) y los ideles J_S en ellos |
| Objeto límite | Los adeles A (producto restringido, límite sobre S), con la función h extendida por cero |
| Modo de convergencia τ | Límite sobre conjuntos finitos S de lugares; integrales sobre A y sobre C = J/k^* |
| Estructura distinguida S_n | Los ideles J ⊂ A, con su medida multiplicativa d^×; peso ∏_{p ∉ S}(1 − 1/p) → 0 en la medida aditiva de A |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 43 |
| Operaciones encontradas | 4 (cambio de topología/medida), 5, 6, 11, 12, 13; sumación de Poisson; trazas |
| Propiedades perdidas | Que h transportada a A conserve información (post, sin certificado); factorización global = producto de locales (post, sin certificado); invariancia por k^* de h en (6.9) |
| Eslabones críticos | 1: "h extendida por cero de J a A e integrada sobre A" (línea 1847) |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | Línea 1847: "We extend h to a function on A by defining h(ξ) = 0 for ξ ∉ J. Since f ∈ S(A) and h₀ ∈ C₀(0, ∞), we can change orders of integrations…" y las igualdades (7.13)–(7.14) |
| Propiedad P | La extensión de h a A tiene integrales no nulas contra funciones de S(A); J tiene peso positivo en A |
| Forma disponible | h ∈ S(C) bien definida sobre J con la medida multiplicativa |
| Forma necesaria | h no nula en un conjunto de medida de Haar positiva de A |
| Etiqueta ε | post: se usa sobre el objeto límite A |
| Paso posterior que invoca P | (7.14) → traza → positividad → RH |
| Certificado K | ∅; la propiedad es falsa: medida(J) = 0 en A porque ∏_p (1 − 1/p) = 0 (Mertens) |
| Certificado que faltaría | Ninguno posible: la extensión por cero es nula c.p.d. Habría que definir la traza sobre J/C directamente, que es lo que el propio marco de Connes hace de otro modo |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Objeción** en el registro #1: la función de prueba se transporta a un espacio donde su soporte tiene medida cero, y las integrales que la usan valen cero. Secundarios: factorización local sin certificado, (6.9) sin invariancia, trazas con δ sin clase de traza, hipótesis de Poisson no verificadas |
| ¿Coincide con el veredicto conocido? | **Sí, exactamente**: el registro #1 (línea 1847, p. 31) es el paso de Connes y la fila 20 ((6.9), p. 20) el de Tao; ambos verificados en las fuentes el 27-09-2026 |
| ¿Se obtuvo sin usar la refutación conocida? | Sí |
| Subproducto | Metodológico: el criterio "peso de la estructura distinguida en la topología de convergencia" funciona con medidas (peso = medida de Haar) y no solo con sucesiones; segundo acierto exacto en ciego, primero fuera de las EDP |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí, mínimo: `li_ideles_measure.py` |
| Entrada con certificado | Producto finito (S finito): ∏_{p ≤ N}(1 − 1/p) > 0 |
| Entrada sin certificado | Límite N → ∞: el producto tiende a 0 como e^{−γ}/log N |
| Magnitud medida | ∏_{p ≤ N}(1 − 1/p) para N = 10 … 10⁶ |
| Resultado | 0,229; 0,120; 0,081; 0,061; 0,049; 0,041; coincide con e^{−γ}/log N |
| Script y salida | `controles/li_ideles_measure.py`, `controles/salida-li-ideles.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | ~25 min de agente (informe recuperado tras un corte por límite de uso); 20 min de verificación |
| Herramientas | pdftotext en dos modos; Python |

## H. Lecciones para el procedimiento
- Añadir al catálogo de operaciones, dentro de la 4 (cambio de topología), el caso **cambio de
  medida / de espacio ambiente**: extender una función por cero de un subconjunto a un espacio mayor
  es una operación de límite disfrazada si el subconjunto es un límite (producto restringido,
  unión numerable) cuyo peso en la medida del espacio grande tiende a cero. Señal textual: "we extend
  h to … by defining h = 0 outside …" seguido de integrales sobre el espacio grande.
- Para productos infinitos de probabilidades locales (∏(1 − 1/p), ∏(1 − ε_n)), el test es
  Σ ε_n = ∞ ⇒ producto 0; es la misma comprobación que en Mishra (Σ δ_j = ∞ ⇒ producto ∞).
- Los informes de agentes deben guardarse íntegros en cuanto llegan: aquí la tabla de 43 filas
  quedó fuera de la integración por un corte de sesión y hubo que recuperarla de la transcripción.
- Registro adicional del lector (fila 36): la cancelación de los log Λ en (7.15)–(7.16) usa
  implícitamente la inversión ∫_A Hh ψ = h(1), falsa para la h extendida (Hh ≡ 0); eso borra el término
  2ĥ(0) log Λ que sí aparece en la fórmula de traza de Connes. Es la huella visible del registro #1.

## I. Archivos
- auditoría: `controles/control-positivo-li-2008.md` (con el informe íntegro de 43 registros en apéndice)
- verificación: `controles/li_ideles_measure.py`, `controles/salida-li-ideles.txt`
- fuentes: `controles/fuentes/li-2008-arxiv-0807.0090v1.pdf`, `.txt`, `-raw.txt`
