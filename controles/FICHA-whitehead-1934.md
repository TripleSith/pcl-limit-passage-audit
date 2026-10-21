# FICHA DE CONTROL · WHITEHEAD-1934

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | WHITEHEAD-1934 |
| Tipo de control | positivo histórico (topología de 3-variedades, invariante discreto) |
| Prueba auditada | J. H. C. Whitehead, *Certain theorems about three-dimensional manifolds (I)*, Quart. J. Math. Oxford 5 (1934) |
| Enunciado auditado | Toda 3-variedad abierta contráctil es homeomorfa a R³ (con la conjetura de Poincaré como consecuencia) |
| Longitud del texto | Artículo corto; el paso auditado es un lema |
| ¿Error conocido de antemano? | Sí. Whitehead 1935: la variedad de Whitehead (toros sólidos anidados por el enlace de Whitehead) es contráctil y no es R³ |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector, 1 tramo |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | "Si cada compacto del agotamiento es contráctil en el siguiente, la unión es R³" |
| Conclusiones finales | M ≅ R³; Poincaré |
| Objetos finitos X_n | Subvariedades compactas M_n del agotamiento |
| Objeto límite | M = ∪ M_n, límite directo |
| Modo de convergencia τ | Límite directo por inclusiones |
| Estructura distinguida S_n | El infinito de M (complementos M ∖ M_n y sus lazos); pesa cero en el límite directo |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 4 |
| Operaciones encontradas | 1 (límite directo), 11 (agotamiento), 13 (uniformidad ∃K ∀L implícita) |
| Propiedades perdidas | Simple conexión en el infinito (post); trivialidad geométrica de las inclusiones (pre, usada como si fuera post) |
| Eslabones críticos | 1: "∃ compacto K tal que ∀ compacto L ⊃ K los lazos fuera de L son triviales fuera de K" |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | Registro 3: paso de "M_n nula-homotópico en M_{n+1}" a "M_n contenido en una bola de M_{n+1}" |
| Propiedad P | Trivialidad geométrica de la inclusión (contención en una 3-bola) |
| Forma disponible | Homotópica: ∀n, la inclusión es nula-homotópica |
| Forma necesaria | Geométrica: ∀n ∃ bola B con M_n ⊂ B ⊂ M_{n+1}; en el límite, ∃K ∀L (simple conexión en el infinito) |
| Etiqueta ε | post (la propiedad geométrica se invoca sobre la unión) |
| Paso posterior que invoca P | Registro 4: ∪ M_n ≅ R³ (Brown 1961 exige bolas anidadas) |
| Certificado K | ∅ |
| Certificado que faltaría | Agotamiento por 3-bolas; con él el teorema es verdadero (Brown) |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | Objeción (pérdida puntuada con invariante booleano: simplemente conexo en el infinito o no) |
| ¿Coincide con el veredicto conocido? | Sí. La variedad de Whitehead es exactamente la unión con inclusiones homotópicamente triviales y geométricamente no triviales; contráctil, no simplemente conexa en el infinito |
| ¿Se obtuvo sin usar la refutación conocida? | Sí: sale de distinguir dos versiones de "inclusión trivial" y de la forma ∃K ∀L del invariante en el infinito |
| Subproducto | Ninguno nuevo. Ejemplo canónico de invariante discreto bajo límite directo |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí, estructural (sin cálculo numérico) |
| Entrada con certificado | Toros sólidos anidados con núcleo en una bola del siguiente: unión R³ |
| Entrada sin certificado | Toros anidados por el enlace de Whitehead: contráctil, no R³ |
| Magnitud medida | Invariante booleano "simplemente conexo en el infinito" |
| Resultado | Iguales en todo lo verificable etapa a etapa; distintos en el invariante del límite |
| Script y salida | — (ver §7 de `control-positivo-whitehead.md`) |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | Dos horas |
| Herramientas | Ninguna |

## H. Lecciones para el procedimiento
- Un invariante discreto es el detector más limpio: sin gradación, cada etapa lo tiene y el límite no.
- Señal textual nueva para el catálogo: una propiedad de mapas (homotópica) usada como propiedad de
  posición (geométrica). En dimensión 3 son distintas; el catálogo debe listar "homotopía ≠ isotopía"
  como par ∀∃/∃∀ disfrazado.
- El "infinito" de un espacio no compacto es una estructura distinguida de peso cero en el límite
  directo: solo un certificado geométrico la transporta.

## I. Archivos
- auditoría completa: `controles/control-positivo-whitehead.md`
- fuentes: Whitehead 1934, 1935; Brown 1961; Kirby 1989; Rolfsen 1976
