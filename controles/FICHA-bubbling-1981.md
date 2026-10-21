# FICHA DE CONTROL · BUBBLING-1981 (control negativo con certificado no trivial)

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | BUBBLING-1981 |
| Tipo de control | negativo con certificado no trivial: teorema verdadero donde un invariante entero SÍ pasa al límite, y el certificado tardó 15 años en probarse |
| Prueba auditada | J. Sacks y K. Uhlenbeck, *The existence of minimal immersions of 2-spheres*, Ann. Math. 113 (1981); T. Parker, *Bubble tree convergence for harmonic maps*, J. Diff. Geom. 44 (1996). Análogo para instantones: K. Uhlenbeck, Comm. Math. Phys. 83 (1982) |
| Enunciado auditado | Una sucesión de aplicaciones armónicas u_n: Σ → N (superficie Σ) con energía acotada tiene una subsucesión que converge en C^∞ fuera de finitos puntos a una aplicación armónica u_∞, y en cada punto de concentración se forman finitas "burbujas" (aplicaciones armónicas S² → N) tales que **E(u_n) → E(u_∞) + Σ E(burbujas)** (identidad de energía) y la clase de homotopía / el grado se reparten entre el límite y las burbujas sin pérdida |
| Longitud del texto | Sacks–Uhlenbeck ~25 pp.; Parker ~40 pp. |
| ¿Error conocido? | No: teorema correcto. Historia: Sacks–Uhlenbeck 1981 dieron la compacidad y las burbujas; la ausencia de pérdida de energía en los cuellos (la identidad de energía) quedó abierta hasta Parker 1996 (y Ding–Tian 1995 para el caso de energía). Durante esos años el entero (grado, clase de homotopía) podía "perderse en el cuello" |
| Fecha de la auditoría | 27-09-2026 (estructural, desde los enunciados; no se auditó línea a línea) |
| Lectores / tramos | 1 lector |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Identidad de energía: lim E(u_n) = E(u_∞) + Σ_i E(b_i) |
| Conclusiones finales | Conservación del grado / clase de homotopía en el árbol de burbujas; existencia de esferas mínimas generadoras de π₂(N) |
| Objetos finitos X_n | Las aplicaciones armónicas u_n |
| Objeto límite | u_∞ (límite débil en W^{1,2}, fuerte fuera de los puntos de concentración) |
| Modo de convergencia τ | Débil en W^{1,2}; fuerte en C^∞_loc fuera de finitos puntos |
| Estructura distinguida S_n | Los puntos de concentración x_i y los "cuellos": coronas anulares de radio entre la escala de la burbuja λ_n → 0 y una escala fija. Pesan cero en τ: el límite débil no ve lo que pasa en una corona que colapsa |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 4 principales |
| Operaciones encontradas | 9 (convergencia débil: la energía es solo semicontinua inferiormente: E(u_∞) ≤ lim inf E(u_n)); 8 (reescalado en x_i: u_n(x_i + λ_n y) → burbuja; el límite puntuado recupera lo que el débil pierde); 3 (límite doble: escala λ_n → 0 y radio de la corona → 0); 13 (uniformidad: la energía en el cuello tiende a cero uniformemente) |
| Propiedades perdidas | Ninguna al final; en cada paso intermedio: energía (semicontinuidad) y grado (bajo débil no se conserva) |
| Eslabones críticos | 1: "la energía en las coronas de cuello tiende a cero" (∀ε ∃ escalas ∀n) |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | El paso de "convergencia fuera de finitos puntos + burbujas por reescalado" a "identidad de energía y conservación del grado" |
| Propiedad P | Carga entera (grado / clase de homotopía) y energía total |
| Forma disponible | Semicontinuidad: E(u_∞) + Σ E(b_i) ≤ lim E(u_n); el grado del límite débil no está controlado |
| Forma necesaria | Igualdad; ausencia de energía en los cuellos, uniforme en n |
| Etiqueta ε | post (la conservación del entero se invoca sobre u_∞ y las burbujas) |
| Paso posterior que invoca P | La existencia de esferas mínimas que generan π₂(N) y toda aplicación posterior (por ejemplo a Yang–Mills, curvas J-holomorfas en Gromov 1985 y sus compacidades) |
| Certificado K | **Existe y no es trivial**: la "no pérdida en los cuellos" (Parker 1996; Ding–Tian 1995): en una corona conforme a un cilindro largo, una aplicación armónica con energía pequeña tiene energía y oscilación controladas por los extremos (estimación ε-regularidad de Sacks–Uhlenbeck + la ecuación en el cilindro), luego el cuello no puede retener ni energía ni grado |
| Certificado que faltaría si no existiera | Sin él, el grado podría perderse en el cuello: el teorema de compacidad de 1981 solo daba la desigualdad |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción; propiedad post con certificado localizado.** El procedimiento identifica exactamente el paso donde el entero podría perderse (el cuello) y el lema que lo impide |
| ¿Coincide con el veredicto conocido? | Sí: la historia del tema es precisamente "compacidad 1981 → identidad de energía 1995–96"; el registro crítico del PCL es el hueco que la literatura tardó 15 años en cerrar |
| ¿Se obtuvo sin usar la refutación conocida? | No aplica (no hay refutación) |
| Subproducto | Es el ejemplo canónico del principio con final feliz: el límite débil (no puntuado) pierde la burbuja; el reescalado (puntuado) la recupera; el certificado (no pérdida en el cuello) garantiza que entre los dos no se pierde nada. La carga entera es la "semirrecta" que el promedio no ve y el punto marcado sí |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Estructural (no numérico) |
| Entrada con certificado | Aplicaciones armónicas (ecuación conforme en 2D: el cuello no retiene energía) |
| Entrada sin certificado | Sucesiones de Palais–Smale generales (no armónicas): sí puede haber pérdida en los cuellos (ejemplos de Parker); el grado NO se conserva |
| Magnitud medida | Energía total y grado del límite más burbujas |
| Resultado | Con certificado: igualdad y conservación. Sin él: desigualdad estricta posible y pérdida del entero |
| Script y salida | — |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | Dos horas, desde los enunciados |
| Herramientas | Ninguna |

## H. Lecciones para el procedimiento
- Un control negativo no trivial vale tanto como un positivo: muestra que el método distingue
  "certificado presente" de "certificado ausente" y que el certificado puede ser un teorema difícil.
- Es la instancia más limpia de la pareja puntuado / no puntuado: débil pierde, reescalado recupera,
  identidad de energía concilia.
- Lectura para el documento de física: es literalmente la carga topológica (número de instantones,
  clase de Chern) bajo un límite; "pérdida en el cuello" es la versión geométrica de "el cutoff se
  lleva un entero". Con cutoff físico, la pregunta "¿cuántas burbujas hay por debajo de la escala de
  Planck?" es exactamente una pregunta de certificado.

## I. Archivos
- fuentes: Sacks–Uhlenbeck 1981; Uhlenbeck 1982; Ding–Tian, Comm. Anal. Geom. 3 (1995); Parker 1996
