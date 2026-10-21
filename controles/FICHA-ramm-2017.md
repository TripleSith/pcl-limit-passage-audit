# FICHA DE CONTROL · RAMM-2017

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | RAMM-2017 |
| Tipo de control | ciego; resultado: eslabón ∃∀ declarado por el autor como hipótesis |
| Prueba auditada | A. G. Ramm, *Global existence, uniqueness and estimates of the solution to the Navier–Stokes equations*, arXiv:1705.07455 |
| Enunciado auditado | Teorema 1: unicidad en X y existencia "provided that sup_n N₁(v_n) < ∞"; Teorema 2: energía |
| Longitud del texto | ~12 páginas (524 líneas extraídas) |
| ¿Error conocido de antemano? | Disputa: la reseña zbMATH Zbl 07026037 del artículo de AML 2019 (texto distinto) dice que una integral diverge; el autor lo rechaza. No hay refutación del preprint auditado |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector (agente) en ciego; integrador con lectura del texto |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Iteración (20) y su convergencia en N₀ en [0,τ] |
| Conclusiones finales | Existencia y unicidad en X para todo T; energía finita |
| Objetos finitos X_n | Iteradas v_n; intervalos [kτ,(k+1)τ] |
| Objeto límite | v = lim v_n; solución en [0,T]; T → ∞ |
| Modo de convergencia τ | N₀ para la contracción, N₁ para la clase; t → s en el núcleo; \|x\| → ∞ con peso |
| Estructura distinguida S_n | Diagonal del núcleo (Calderón–Zygmund cuando t → s); infinito espacial (∫\|J\| diverge sin peso); n → ∞ |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 30 |
| Operaciones encontradas | 1, 4, 5, 6, 7, 12, 13; Grönwall con núcleo débilmente singular |
| Propiedades perdidas | Ninguna oculta; secundarias: contracción en N₀ vs N₁, (1) ⇒ (3), (17) para ∇J, v ∈ L² |
| Eslabones críticos | 1: (21) sup_n N₁(v_n) ≤ c, ∃c ∀n |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | (21), Sección 5 |
| Propiedad P | Cota uniforme en n de N₁(v_n) |
| Forma disponible | Ninguna (se asume) |
| Forma necesaria | ∃c ∀n |
| Etiqueta ε | post (toda la sucesión y su límite) |
| Paso posterior que invoca P | (22)–(23) contracción; continuación por pasos; Teorema 1 |
| Certificado K | ∅, **declarado como hipótesis por el autor** en resumen, introducción y Teorema 1 |
| Certificado que faltaría | Una cota a priori de N₁ independiente de n: es el contenido del problema |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción oculta**: el eslabón ∃∀ está correctamente etiquetado como hipótesis; el teorema es condicional. Puntos secundarios sin certificado (5), de gravedad baja a media |
| ¿Coincide con el veredicto conocido? | Con el propio texto, sí: el método localiza exactamente la hipótesis que el autor aísla. Con la reseña de zbMATH, no decidible sin el texto de AML 2019 |
| ¿Se obtuvo sin usar la refutación conocida? | Sí |
| Subproducto | Calibración: el procedimiento distingue "eslabón declarado" de "eslabón escondido" (Ri, Chae). Formato de comunicación si se audita AML 2019: buscar el cambio de topología distribucional → uniforme |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | No procede (el eslabón es una hipótesis explícita) |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | Una hora de agente, media hora de lectura |
| Herramientas | pdftotext en dos modos |

## H. Lecciones para el procedimiento
- Añadir un veredicto intermedio al paso 5: **"eslabón declarado"**: el ∃∀ crítico está enunciado
  como hipótesis por el autor. No es objeción ni inocuo: acota el alcance del teorema a "condicional"
  y hay que comprobar que las conclusiones y el resumen no lo omitan.
- Cuando existe una disputa pública sobre "una integral diverge", el registro a buscar es un cambio
  de topología (valor distribucional usado en una desigualdad uniforme). En esta versión no ocurre;
  puede ocurrir en la versión reseñada.
- Un preprint condicional honesto es un buen control: el método debe encontrar la hipótesis y nada más.

## I. Archivos
- auditoría completa: `controles/control-ciego-ramm-2017.md`
- fuentes: `controles/fuentes/ramm-2017-arxiv-1705.07455.pdf`, `.txt`, `-raw.txt`
