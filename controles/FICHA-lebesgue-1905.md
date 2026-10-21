# FICHA DE CONTROL · LEBESGUE-1905

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | LEBESGUE-1905 |
| Tipo de control | positivo histórico |
| Prueba auditada | H. Lebesgue, *Sur les fonctions représentables analytiquement*, J. Math. Pures Appl. (6) 1 (1905) |
| Enunciado auditado | La proyección de un conjunto boreliano del plano es un conjunto boreliano |
| Longitud del texto | Argumento de una página dentro de una memoria larga |
| ¿Error conocido de antemano? | Sí. M. Suslin, 1916–17: existen borelianos cuya proyección no es boreliana (conjuntos analíticos). Error identificado: suponer que la proyección conmuta con la intersección de una sucesión decreciente |
| Fecha de la auditoría | 26-09-2026 |
| Lectores / tramos | 1 lector, 1 tramo |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | "La clase C = {A : π(A) es boreliano} es cerrada por uniones e intersecciones numerables" |
| Conclusiones finales | Todo boreliano está en C |
| Objetos finitos X_n | Intersecciones finitas ∩_{n≤N} A_n de una sucesión decreciente en C |
| Objeto límite | ∩_n A_n |
| Modo de convergencia τ | Límite decreciente de conjuntos |
| Estructura distinguida S_n | Los testigos y_n(x) en las fibras verticales; pesan cero en τ porque π solo registra "fibra no vacía" |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 4 |
| Operaciones encontradas | 7 (intercambio con unión: sólido; intercambio con intersección: objeción), 13 (uniformidad implícita del testigo) |
| Propiedades perdidas | "existe un testigo común a todos los n" (post) |
| Eslabones críticos | 1: "existe y válido para toda la familia {A_n}" |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | Registro 3: π(∩A_n) = ∩π(A_n) para A_n decreciente |
| Propiedad P | Existencia de un testigo común en la fibra de x |
| Forma disponible | ∀n ∃y_n (un testigo por cada n) |
| Forma necesaria | ∃y ∀n (un testigo para todos) |
| Etiqueta ε | post |
| Paso posterior que invoca P | Cierre de C bajo intersecciones numerables; toda la inducción transfinita |
| Certificado K | ∅ |
| Certificado que faltaría | Compacidad de las fibras (propiedad de la intersección finita); con ella la igualdad es verdadera |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | Objeción (pérdida puntuada) en el registro 3, con los cuatro datos |
| ¿Coincide con el veredicto conocido? | Sí: la literatura describe el error exactamente como la conmutación indebida de proyección e intersección decreciente |
| ¿Se obtuvo sin usar la refutación conocida? | Sí: sale del test de cuantificadores; el registro vecino (unión) queda absuelto por el mismo test |
| Subproducto | Ninguno nuevo. Extensión del catálogo: la operación 7 cubre límites de conjuntos y la estructura distinguida puede ser un testigo existencial |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí |
| Entrada con certificado | A_n = {0 ≤ x ≤ 1, n x ≤ y ≤ M}, fibras compactas |
| Entrada sin certificado | A_n = {0 ≤ x ≤ 1, y ≥ n x}, fibras no acotadas |
| Magnitud medida | Medida de π(∩_{n≤N} A_n) y de ∩_{n≤N} π(A_n), N finito y límite |
| Resultado | A: iguales a cada N y en el límite. B: iguales (medida 1) a cada N; en el límite {0} contra [0,1], medida 0 contra 1. Los testigos y_n = n x escapan para todo x > 0; solo x = 0 los retiene |
| Script y salida | `controles/lebesgue_suslin.py`, `controles/salida-lebesgue.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | Una tarde |
| Herramientas | Ninguna especial; aritmética exacta con fracciones |

## H. Lecciones para el procedimiento
- La "estructura distinguida" no siempre es un punto o un borde: puede ser un testigo existencial
  que el modo de convergencia olvida. Añadir esa frase a la definición en la nota metodológica.
- Dos registros con la misma forma superficial (conmutar π con ∪, conmutar π con ∩) se distinguen
  solo por el orden de cuantificadores. El test de la Fórmula 4 vale también sin constantes ni
  derivadas: es un test lógico, no analítico.
- El certificado de compacidad es el análogo conjuntista de la convergencia uniforme de Cauchy 1821:
  en ambos casos lo que falta es algo que impida que el índice "escape".

## I. Archivos
- auditoría completa: `controles/control-positivo-lebesgue.md`
- modelo: `controles/lebesgue_suslin.py`, `controles/salida-lebesgue.txt`
- fuentes: Lebesgue 1905; Suslin 1917; Lusin 1930; Kechris 1995
