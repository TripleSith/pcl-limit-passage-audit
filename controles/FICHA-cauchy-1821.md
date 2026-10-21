# FICHA DE CONTROL · CAUCHY-1821

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | CAUCHY-1821 |
| Tipo de control | positivo histórico |
| Prueba auditada | A.-L. Cauchy, *Cours d'analyse de l'École Royale Polytechnique*, 1821, cap. VI, §1, teorema I |
| Enunciado auditado | La suma de una serie convergente de funciones continuas es continua |
| Longitud del texto | media página |
| ¿Error conocido de antemano? | Sí. N. H. Abel, 1826 (contraejemplo Σ(−1)^{n+1} sin(nx)/n); Seidel y Stokes, 1847 (diagnóstico: convergencia "arbitrariamente lenta"); Weierstrass (convergencia uniforme); corrección del propio Cauchy, 1853 |
| Fecha de la auditoría | 26-09-2026 |
| Lectores / tramos | 1 lector, 1 tramo |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | La descomposición S(x') − S(x) = [S_N(x') − S_N(x)] + [R_N(x') − R_N(x)] |
| Conclusiones finales | S continua en x |
| Objetos finitos X_n | Sumas parciales S_N, continuas |
| Objeto límite | La suma S |
| Modo de convergencia τ | Puntual (única hipótesis del enunciado) |
| Estructura distinguida S_n | El punto x y su entorno; en el contraejemplo, el punto de salto x = π. Pesa cero en τ: la convergencia puntual no ve el entorno |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 4 |
| Operaciones encontradas | 1 (límite en N), 3 (límite doble: N y x' a la vez), 13 (uniformidad implícita) |
| Propiedades perdidas | "el resto es pequeño uniformemente en un entorno" (post) |
| Eslabones críticos | 1: "existe N válido para todos los x' del entorno" |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | Registro 3: "R_N(x') es tan pequeño como se quiera, para el mismo N, para todo x' cercano a x" |
| Propiedad P | Pequeñez del resto R_N en un entorno de x |
| Forma disponible | ∀x' ∀ε ∃N (convergencia en cada punto) |
| Forma necesaria | ∀ε ∃N ∀x' (convergencia uniforme) |
| Etiqueta ε | post |
| Paso posterior que invoca P | La conclusión: acotar R_N(x') − R_N(x) con N fijo mientras x' varía |
| Certificado K | ∅ |
| Certificado que faltaría | Convergencia uniforme en el entorno (Weierstrass); en la práctica, criterio M: \|términos\| ≤ M_n con Σ M_n < ∞ |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | Objeción (pérdida puntuada), con los cuatro datos: registro 3, propiedad "pequeñez uniforme del resto", paso posterior "continuidad de S", certificado ausente |
| ¿Coincide con el veredicto conocido? | Sí. El certificado que el procedimiento pide es exactamente la noción que Seidel, Stokes, Weierstrass y el propio Cauchy (1853) introdujeron para corregir el teorema |
| ¿Se obtuvo sin usar la refutación conocida? | Sí. La objeción sale del test de cuantificadores (Fórmula 4) sobre el registro 3; el contraejemplo de Abel solo confirma |
| Subproducto | Ninguno nuevo (caso histórico cerrado). Sirve como ejemplo didáctico canónico de "∀∃ usado como ∃∀" |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí |
| Entrada con certificado | g(x) = Σ sin(nx)/n², criterio M con M_n = 1/n² |
| Entrada sin certificado | Serie de Abel, Σ(−1)^{n+1} sin(nx)/n = x/2 en (−π, π) |
| Magnitud medida | En x = π: (i) S_N en un punto fijo; (ii) sup\|S_N − límite\|; (iii) trayectoria diagonal S_N(π − π/N) |
| Resultado | A: sup → 0, diagonal → 0, límite continuo. B: convergencia en cada punto real, pero sup ≥ π/2 = 1,5708 para todo N y diagonal → Si(π) = 1,8519 > π/2 (Gibbs). S_N(π) = 0 para todo N mientras los vecinos tienden a ±π/2 |
| Script y salida | `controles/cauchy_abel.py`, `controles/salida-cauchy-abel.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | Una tarde |
| Herramientas | Cálculo en Python (precisión doble, N hasta 5000); sin lectores paralelos ni extracción (texto breve) |

## H. Lecciones para el procedimiento
- La operación 3 (límite doble) y la 13 (uniformidad implícita) suelen aparecer juntas y sin señal
  textual explícita: Cauchy no escribe "uniformemente", simplemente reutiliza el N. La señal es
  gramatical: un cuantificador existencial fijado antes de una variable que después se mueve.
- En el modelo, medir el supremo con una malla fija falla: hay que refinar la malla con N cerca de la
  estructura distinguida, porque el fenómeno se estrecha con N sin desaparecer. Regla añadida al
  paso 7: la malla del modelo se ancla a S_n y se refina con el índice.
- No confundir dos efectos en el mismo punto: el hueco junto al salto (domina el supremo, tamaño
  π/2) y el sobrepaso de Gibbs (domina la diagonal, tamaño 0,28 por encima). Un error de atribución
  de este tipo se cometió y se corrigió durante la corrida.

## I. Archivos
- auditoría completa: `controles/control-positivo-historico.md`
- modelo: `controles/cauchy_abel.py`, `controles/salida-cauchy-abel.txt`
- fuentes: Cauchy 1821; Abel 1826; Seidel 1847; Stokes 1847; Cauchy 1853; Weierstrass, *Werke* I
