# FICHA DE CONTROL · KEMPE-1879

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | KEMPE-1879 |
| Tipo de control | especificidad fuera del análisis (prueba falsa por causa no de tipo límite) |
| Prueba auditada | A. B. Kempe, *On the geographical problem of the four colours*, Amer. J. Math. 2 (1879) |
| Enunciado auditado | Todo mapa plano se colorea con cuatro colores |
| Longitud del texto | Argumento de 2–3 páginas |
| ¿Error conocido de antemano? | Sí. Heawood 1890: los dos intercambios simultáneos de cadenas de Kempe en el caso de grado 5 pueden interferir. El teorema es verdadero (Appel–Haken 1976) |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector, 1 tramo |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | "Un contraejemplo minimal no puede tener un vértice de grado ≤ 5" |
| Conclusiones finales | No hay contraejemplo |
| Objetos finitos X_n | Grafos finitos, coloraciones, cadenas de Kempe |
| Objeto límite | No hay: ningún límite se toma |
| Modo de convergencia τ | No aplica |
| Estructura distinguida S_n | No aplica |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | **0** |
| Operaciones encontradas | Ninguna de las 13; la minimalidad es un buen orden, no un límite; la fórmula de Euler es una suma finita |
| Propiedades perdidas | Ninguna en el sentido del procedimiento |
| Eslabones críticos | Ninguno |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | No hay |
| Propiedad P | — |
| Forma disponible / necesaria | — |
| Etiqueta ε | — |
| Certificado K | — |
| Certificado que faltaría | — |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin registros de tipo límite.** El procedimiento declara que no tiene nada que auditar y que el error, si existe, no es de este tipo |
| ¿Coincide con el veredicto conocido? | Sí: el error de Heawood es combinatorio finito (dos operaciones no conmutan y se tratan como si conmutaran), fuera del objeto del método |
| ¿Se obtuvo sin usar la refutación conocida? | Sí |
| Subproducto | Frontera del método dibujada con un caso real: la "no conmutación" de operaciones finitas no es la Fórmula 1 (que exige un límite y una estructura de peso nulo) |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | No procede: no hay límite que modelar |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | Una hora |
| Herramientas | Ninguna |

## H. Lecciones para el procedimiento
- Verdadero negativo fuera del análisis: prueba falsa, tabla vacía, veredicto honesto. Es el tipo de
  fila que un lector escéptico necesita ver.
- Tentación a rechazar: leer "operaciones que no conmutan" como caso de la Fórmula 1. No lo es sin
  límite ni topología. Ampliar el alcance ahí destruiría la especificidad.
- Añadir a la Parte II del procedimiento una salida explícita "0 registros: fuera de objeto", con
  este caso como ejemplo.

## I. Archivos
- auditoría completa: `controles/control-especificidad-kempe.md`
- fuentes: Kempe 1879; Heawood 1890; Wilson 2002
