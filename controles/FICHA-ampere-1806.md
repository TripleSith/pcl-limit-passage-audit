# FICHA DE CONTROL · AMPERE-1806

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | AMPERE-1806 |
| Tipo de control | positivo histórico (análisis real) |
| Prueba auditada | A.-M. Ampère, *Recherches sur quelques points de la théorie des fonctions dérivées*, J. École Polytechnique 6 (1806); creencia general del siglo XVIII y XIX (Lagrange, Galois, Bertrand la enseñaron) |
| Enunciado auditado | Toda función continua es derivable salvo en puntos aislados (o "en general") |
| Longitud del texto | Argumento breve |
| ¿Error conocido de antemano? | Sí. Weierstrass 1872 (Bolzano ~1830, inédito; Riemann ~1861, oral): función continua no derivable en ningún punto. Hardy 1916: condición ab ≥ 1 óptima |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector, 1 tramo |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | "El cociente incremental (f(x+h) − f(x))/h tiende a un valor cuando h → 0, salvo en puntos excepcionales" |
| Conclusiones finales | Existencia de f' "en general"; base del cálculo de Lagrange por series de potencias |
| Objetos finitos X_n | Los cocientes incrementales a paso h > 0 (o las sumas parciales de una serie que define f) |
| Objeto límite | f'(x) = lim_{h→0} D_h |
| Modo de convergencia τ | Límite en h de un cociente; para f dada por serie, límite doble (h → 0, N → ∞) |
| Estructura distinguida S_n | Las escalas h ≈ b^{−m} de la serie; el argumento las trata como despreciables ("oscilaciones infinitamente pequeñas") |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 2 |
| Operaciones encontradas | 1 (h → 0), 3 (límite doble h → 0 con N → ∞ si f es una serie), 7 (derivar término a término), 13 (uniformidad implícita: "en general") |
| Propiedades perdidas | Existencia del límite del cociente incremental (post) |
| Eslabones críticos | 1: "existe el límite de D_h para todo x salvo un conjunto aislado" (∃ límite ∀x fuera de un conjunto pequeño) |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | El paso "las variaciones a escala h desaparecen cuando h → 0" |
| Propiedad P | Convergencia de D_h |
| Forma disponible | ∀h > 0, D_h existe y f es continua (D_h · h → 0) |
| Forma necesaria | ∃L ∀ε ∃δ ∀h<δ: |D_h − L| < ε; para f = Σ, además: la serie de derivadas converge uniformemente (∃M ∀N) |
| Etiqueta ε | post |
| Paso posterior que invoca P | Todo el cálculo diferencial "en general"; en Lagrange, la expansión en serie de potencias |
| Certificado K | ∅ |
| Certificado que faltaría | Para f dada por serie: criterio M sobre la serie derivada (Σ (ab)^n < ∞); en general: una condición de regularidad (Lipschitz ⇒ derivable c.t.p., Rademacher; variación acotada ⇒ c.t.p., Lebesgue) |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | Objeción: el límite se afirma sin certificado, y la excepción "puntos aislados" es una afirmación de uniformidad sin base |
| ¿Coincide con el veredicto conocido? | Sí: Weierstrass construyó exactamente una serie donde la serie de derivadas diverge (ab > 1) y el cociente incremental oscila sin límite en todo punto |
| ¿Se obtuvo sin usar la refutación conocida? | Sí: sale de preguntar qué certificado justifica derivar bajo la serie o tomar el límite |
| Subproducto | Ninguno nuevo; el certificado correcto para "c.t.p." es la regularidad (Rademacher/Lebesgue), que es la versión verdadera del enunciado |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí |
| Entrada con certificado | f = Σ aⁿ cos(bⁿπx) con ab = 0,75 < 1: serie de derivadas uniformemente convergente |
| Entrada sin certificado | Weierstrass con a = 1/2, b = 13, ab = 6,5 |
| Magnitud medida | Cociente incremental D_h en x₀ = 0,3141 para h = b^{−m}, y su diferencia entre escalas consecutivas |
| Resultado | A: D_h → −5,02875 (la derivada exacta) con error 10⁻⁴ en h = 10⁻⁷. B: D_h = 67, 6·10³, 2·10⁵, 5·10⁶, 3·10⁷, 1·10¹⁰, 2·10¹¹ para m = 2…14: crece como (ab)^m, sin límite; ocurre en todo x |
| Script y salida | `controles/ampere_weierstrass.py`, `controles/salida-ampere.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | Una hora |
| Herramientas | mpmath (40 dígitos) |

## H. Lecciones para el procedimiento
- "Salvo puntos aislados" / "en general" es una afirmación de uniformidad disfrazada de excepción:
  añadir a las señales textuales de la operación 13.
- Cuando la función viene dada por una serie, el certificado para el límite h → 0 es un certificado
  sobre la serie de derivadas (operación 7): dos registros, no uno.
- Lectura para el documento de física: la escala h ≈ b^{−m} es un "cutoff"; con cutoff fijo la
  derivada existe y es enorme; sin cutoff no existe. La conclusión "la pendiente es X" depende del
  cutoff en toda escala, no converge: es el caso extremo de dependencia del regulador.

## I. Archivos
- modelo: `controles/ampere_weierstrass.py`, `controles/salida-ampere.txt`
- fuentes: Ampère 1806; Weierstrass 1872 (Werke II, 71–74); Hardy, Trans. AMS 17 (1916) 301–325
