# FICHA DE CONTROL · CHAE-2007

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | CHAE-2007 |
| Tipo de control | refutación conocida sin paso identificado, auditada en ciego |
| Prueba auditada | D. Chae, *Global regularity for the 3D Navier–Stokes and the 3D Euler equations*, arXiv:0711.2453v1, 15-11-2007; v2 (16-11-2007): "withdrawn due to a serious error in the proof" |
| Enunciado auditado | Teorema 1.1: para v₀ ∈ H³(R³) existe solución clásica global única, todo ν ≥ 0 |
| Longitud del texto | 9 páginas (503 líneas extraídas) |
| ¿Error conocido de antemano? | Sí, que existe; no, dónde. El autor no lo publicó |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector (agente) en ciego; integrador con verificación propia |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | (1.19): ∫₀ᵗ‖D³v‖^{5/6} ≤ ‖D³v₀‖^{5/6} t para todo t < T* |
| Conclusiones finales | BKM ⇒ T* = ∞ |
| Objetos finitos X_n | La solución en [0,t], t < T*; el reescalado (V,P); la EDO de comparación |
| Objeto límite | La solución en todo [0,T*) y su continuación |
| Modo de convergencia τ | t → T*; integración de desigualdades diferenciales |
| Estructura distinguida S_n | El tiempo maximal T* y el parámetro α que entra en cada paso y desaparece de la cota final |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 21 |
| Operaciones encontradas | 1, 7, 8, 12, 13; Grönwall/bootstrap (paso 4 del procedimiento) |
| Propiedades perdidas | La cota (1.11) tal como está escrita (más fuerte que la demostrable) |
| Eslabones críticos | 1: (1.19) ∃C ∀t < T*, sostenida por K < 1 en (1.17) |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | (1.11), p. 4 |
| Propiedad P | X(s) ≤ X₀/(1 + κX₀^{5/6}s)^{6/5} a partir de X' ≤ −κX^{11/6} |
| Forma disponible | X(s) ≤ X₀/(1 + (5/6)κX₀^{5/6}s)^{6/5} (integración exacta) |
| Forma necesaria | La del texto, sin el 5/6: es la que hace K = α/κ < 1 posible |
| Etiqueta ε | post (la cota uniforme hasta T* se invoca sobre la solución en todo su intervalo) |
| Paso posterior que invoca P | (1.14) → K := α/κ (1.16) → (1.17) K < 1 → Grönwall (1.18) → (1.19) → BKM |
| Certificado K | ∅ |
| Certificado que faltaría | Con κ' = (5/6)κ, K' = α/(α − (5/6)C₀‖v₀‖^{1/6}) > 1 para todo α; no existe elección de α que dé K < 1. Además el reescalado es exactamente equivalente a la desigualdad estándar dY/dt ≤ C₀‖v₀‖^{1/6}Y^{11/6} y no puede aportar información |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Objeción verificada**: constante de (1.11) errónea en un factor 5/6; con la correcta, K > 1 para todo α y el argumento se reduce a la existencia local conocida |
| ¿Coincide con el veredicto conocido? | Consistente con la retirada inmediata por "serious error"; el autor no publicó el paso, así que no hay coincidencia comprobable, solo compatibilidad |
| ¿Se obtuvo sin usar la refutación conocida? | Sí: el lector no sabía que estaba retirado |
| Subproducto | Ninguno matemático (resultado conocido). Metodológico: hallazgo por el paso 4 (auditoría de constantes de Grönwall/bootstrap) guiado por la observación de Fórmula 1 (un cambio de variables no crea información) |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí: `chae_ode_check.py` |
| Entrada con certificado | La fórmula con 5/6: coincide con la EDO exacta a 8 cifras |
| Entrada sin certificado | La fórmula del texto: queda por debajo de la solución exacta (0,4745 frente a 0,5505 en s = 1) |
| Magnitud medida | X(s) para κ = 1,3, X₀ = 2; K y K' para α = 6…10⁸ |
| Resultado | K texto: 0,97, 0,91, 0,84, 0,83 (< 1); K correcto: 1,16, 1,09, 1,008, 1,00008 (> 1 siempre) |
| Script y salida | `controles/chae_ode_check.py`, `controles/salida-chae-ode.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | Una hora de agente, media hora de verificación |
| Herramientas | pdftotext en dos modos; mpmath |

## H. Lecciones para el procedimiento
- El paso 4 debe decir explícitamente: "reintegrar toda EDO de comparación y recomputar toda constante
  de la que dependa una condición del tipo K < 1 o ε < ε₀". Aquí el error es un factor 5/6 y decide
  todo.
- La observación "un cambio de variables dependiente de la solución no puede crear información"
  (verificar que la desigualdad transformada sea equivalente a la original) es un test rápido para
  toda prueba basada en reescalados dependientes de la solución: si es equivalente, la ganancia está
  en una constante y hay que buscarla.
- Un texto retirado sin explicación es un control excelente: el lector no puede sesgarse.

## I. Archivos
- auditoría completa: `controles/control-ciego-chae-2007.md`
- verificación: `controles/chae_ode_check.py`, `controles/salida-chae-ode.txt`
- fuentes: `controles/fuentes/chae-2007-arxiv-0711.2453v1.pdf`, `.txt`, `-raw.txt`
