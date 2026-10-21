# FICHA DE CONTROL · DIRICHLET-1857

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | DIRICHLET-1857 |
| Tipo de control | positivo histórico (cálculo de variaciones) |
| Prueba auditada | B. Riemann, *Grundlagen für eine allgemeine Theorie der Functionen* (1851) y *Theorie der Abel'schen Functionen* (1857), uso del "principio de Dirichlet" |
| Enunciado auditado | El ínfimo de la integral de Dirichlet ∫\|∇u\|² sobre las funciones admisibles con valores de borde dados se alcanza (y el minimizador es armónico) |
| Longitud del texto | Un párrafo, repetido en varias memorias |
| ¿Error conocido de antemano? | Sí. Weierstrass 1870: funcional del mismo tipo con ínfimo no alcanzado. Hilbert 1900–04: reparación (método directo). Historia en Monna 1975 |
| Fecha de la auditoría | 26-09-2026 |
| Lectores / tramos | 1 lector, 1 tramo |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | "El ínfimo de un funcional no negativo sobre una clase es un mínimo" |
| Conclusiones finales | Existencia de la función armónica con valores de borde dados; teorema de la aplicación conforme; teoría de superficies de Riemann |
| Objetos finitos X_n | Una sucesión minimizante u_n en la clase admisible |
| Objeto límite | lim u_n |
| Modo de convergencia τ | Puntual o L² (la única que se tiene sin hipótesis adicionales) |
| Estructura distinguida S_n | El punto donde el peso del funcional se anula (en Weierstrass, x = 0) y la regularidad del límite allí; pesa cero en τ |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 3 |
| Operaciones encontradas | 1 (límite de la sucesión minimizante), 9 (convergencia sin control de derivadas), 13 (existencia del mínimo afirmada como uniformidad sobre la clase) |
| Propiedades perdidas | "el límite está en la clase admisible" y "J(lim u_n) = lim J(u_n)" (post) |
| Eslabones críticos | 1: "toda sucesión minimizante tiene un límite admisible con la energía límite" |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | El paso "el ínfimo se alcanza" |
| Propiedad P | Admisibilidad del límite y semicontinuidad del funcional |
| Forma disponible | ∀n: u_n admisible y J(u_n) → inf J |
| Forma necesaria | ∃u admisible con J(u) = inf J (existencia de un objeto en el límite) |
| Etiqueta ε | post |
| Paso posterior que invoca P | Toda la teoría construida sobre la función armónica minimizante |
| Certificado K | ∅ |
| Certificado que faltaría | Compacidad de las sucesiones minimizantes en una topología donde J es semicontinuo inferiormente (H¹ débil, coercividad); es el método directo de Hilbert–Tonelli |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | Objeción (pérdida puntuada): el límite de la sucesión minimizante puede salir de la clase, y ocurre exactamente donde el funcional no controla la derivada |
| ¿Coincide con el veredicto conocido? | Sí. Weierstrass construyó el contraejemplo con esa estructura (peso x² nulo en 0); Hilbert añadió exactamente el certificado (compacidad + semicontinuidad) |
| ¿Se obtuvo sin usar la refutación conocida? | Sí: sale de preguntar qué topología tiene la sucesión minimizante y si la clase es cerrada en ella |
| Subproducto | Ninguno nuevo; ejemplo canónico de certificado por semicontinuidad (catálogo, fila 4) |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí |
| Entrada con certificado | I(u) = ∫u'², u(±1) = ±1: coercivo, mínimo 2 en u = x |
| Entrada sin certificado | J(u) = ∫(x u')², mismas condiciones (Weierstrass) |
| Magnitud medida | Energía, pendiente en 0, distancia L² al límite puntual, sobre u_n = arctan(nx)/arctan(n) |
| Resultado | A: I(u_n) crece (6367 en n = 10⁴): u_n no es minimizante; el minimizador existe y es admisible. B: J(u_n) → 0 = inf J (6·10⁻⁵ en n = 10⁴), \|u_n'(0)\| → ∞ (6367), u_n → sign(x) en L² (0,013): el ínfimo no se alcanza |
| Script y salida | `controles/dirichlet_weierstrass.py`, `controles/salida-dirichlet.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | Una hora |
| Herramientas | mpmath |

## H. Lecciones para el procedimiento
- "El ínfimo se alcanza" es una afirmación post sobre un objeto límite disfrazada de obviedad. Añadir
  al catálogo de señales textuales: "existe un mínimo porque el funcional es no negativo".
- El certificado de semicontinuidad (fila 4 del catálogo) tiene aquí su ejemplo fundacional: es el
  origen histórico del método directo.
- Otra vez la estructura distinguida es el punto donde el peso se anula: el funcional "no ve" la
  pendiente en x = 0, igual que el promedio no ve el grado del origen.

## I. Archivos
- modelo: `controles/dirichlet_weierstrass.py`, `controles/salida-dirichlet.txt`
- fuentes: Riemann 1851/1857; Weierstrass 1870 (Werke II, 49–54); Hilbert 1900 (Jahresber. DMV 8) y 1904 (Math. Ann. 59); A. F. Monna, *Dirichlet's principle: a mathematical comedy of errors and its influence on the development of analysis*, 1975
