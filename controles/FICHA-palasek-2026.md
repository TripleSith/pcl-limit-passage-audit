# FICHA DE CONTROL · PALASEK-2026

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | PALASEK-2026 |
| Tipo de control | **negativo moderno en ciego** (preprint vivo sin refutación conocida; modelo de capas; el lector no recibió información de estatus) |
| Prueba auditada | S. Palasek, *Finite-time blow-up in an elementary model of the 3D Navier–Stokes equations*, arXiv:2605.13827v1 (13-05-2026), 20 pp. |
| Enunciado auditado | Teoremas 1.3 (viscoso, forzado) y 1.8 (invíscido, sin fuerza): explosión en tiempo finito en el modelo de Obukhov con escalas N_k = N₀^{b^k} desde dato y fuerza "suaves" (rápidamente decrecientes en frecuencia) |
| Longitud del texto | 1243 líneas extraídas |
| ¿Error conocido de antemano? | No |
| Fecha de la auditoría | 1-10-2026 |
| Lectores / tramos | 1 lector (agente) en ciego, 56 registros; integrador con lectura del informe |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Cotas de barrera uniformes en la truncación K: Lema 3.2 ((14)–(17)) → Props. 3.3–3.4 ((19), (24)) |
| Conclusiones finales | X(0) ∉ C^s; X(t) ∈ C^∞ para t < 0; explosión en t = 0 (Def. 1.2, vía unicidad de la teoría local); fuerza f ∈ C_t C^∞ extendida por cero a través de t = 0 |
| Objetos finitos X_n | Truncaciones de Galerkin x^K del sistema infinito (7), resueltas hacia atrás desde el dato terminal en t = 0 |
| Objeto límite | Solución modo a modo del sistema infinito (7) en [−T, 0] (subsucesión diagonal, Arzelà–Ascoli) |
| Modo de convergencia τ | C¹ en cada modo k (uniforme en K); límite puntual de las cotas (19)/(24) |
| Estructura distinguida S_n | Instante t = 0 (dato terminal; tiempos de activación t_k ↑ 0; ventanas de la fuerza colapsan); índice de capa k → ∞ |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 56 |
| Operaciones encontradas | 1, 3, 5, 7, 8, 9→fuerte, 10 (heurística), 11, 13, 14 |
| Propiedades perdidas | Ninguna sin certificado |
| Eslabones críticos | Constantes 2, ¾, 5 de las barreras independientes de k y de K (prueba por inducción descendente sin degradación, con (12) uniforme en k por la doble exponencial); extensión por cero de f a través de t = 0 (el entorno de anulación colapsa con k: el certificado real es el decaimiento (12)) |

## D. Registro crítico (observación de redacción + perímetro de confianza, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | L202–209 (teoría local "completely standard fixed point arguments which we do not expound upon") y L990–992 (inferencia de explosión en t = 0) |
| Propiedad P | La solución construida por el límite K → ∞ coincide con la solución única de la teoría local y su tiempo maximal es 0 |
| Forma disponible | Pertenencia puntual X(t) ∈ C^∞ para cada t < 0 y X(0) ∉ C^s |
| Forma necesaria | Continuidad en t con valores en C^σ en [−T, t'] para cada t' < 0, y unicidad en esa clase |
| Etiqueta ε | post |
| Paso posterior que invoca P | Conclusión "blow-up at t = 0" de los Teoremas 1.3 y 1.8 |
| Certificado K | Existe por piezas: la cota (22) da la continuidad en C^σ en [−T, t'] (cola k > k_ε(t') uniforme); la unicidad es estándar para sistemas lacunares (no citada). Perímetro de confianza |
| Certificado que faltaría | Una frase que identifique la solución construida con la de la teoría local y una referencia para esta |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** 3 observaciones de redacción (identificación con la teoría local; extensión por cero con entornos que colapsan, cerrada por (12); positividad estricta del dato límite, cerrada por (17)); 1 perímetro de confianza (teoría local, [16]) |
| ¿Coincide con el veredicto conocido? | No hay veredicto externo |
| ¿Se obtuvo sin usar información externa? | Sí |
| Paso 6 | La prueba produce **más regularidad de la que enuncia**: (22) y la cota de la fuerza decaen como exp(−c N_k^θ) con θ = α(b−1)/b² > 0 (forma ∃C ∀k, tipo Gevrey en frecuencia), mientras el enunciado solo reclama C^∞ = ∩C^s (∀σ ∃C_σ). Candidato a enunciado derivado, calibrado: la clase no es un espacio del artículo y θ depende de (α, b) fijados por s. El enlace con Euler/Navier–Stokes (§4) está declarado abierto por el propio texto; no hay límite alguno en §4 |

## Archivos
- texto: `fuentes/arxiv-2605.13827.pdf`, `.txt`, `-raw.txt`
- informe íntegro: `controles/informes/palasek-2026-lector.md`
