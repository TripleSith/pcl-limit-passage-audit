# FICHA DE CONTROL · OAI-366

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OAI-366 |
| Tipo de control | **negativo moderno en ciego** sobre manuscrito generado por un modelo (colección openai/math, familia 366; sin formalización Lean; el lector no recibió información de estatus) |
| Prueba auditada | OpenAI, *Interior regularity of planar Mumford–Shah minimizers*, 24-09-2026, 20 pp. (versión de carpeta "September-24-2026"; sin cambios en history.md del 7-10) |
| Enunciado auditado | Thm 1.1: todo punto interior del conjunto de discontinuidad de un minimizante absoluto reducido con dato acotado tiene un entorno que es un arco C^{1,α}, un extremo de grieta o tres arcos a 120°; (1.4) finitud local de componentes; Cor. 6.3 ∇u ∈ L^{4,∞}_loc |
| Longitud del texto | 1431 líneas de fuente LaTeX |
| ¿Error conocido de antemano? | No; preprint humano con ChatGPT Astra con la misma idea (Deangelis, arXiv:2609.26732, 22-09) citado por el manuscrito |
| Fecha de la auditoría | 8-10-2026 |
| Lectores / tramos | 1 lector (agente) en ciego, 47 registros; integrador con cotejo de los 9 enunciados de De Lellis–Focardi en el PDF de arXiv:2308.14660v2 |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Cor. 6.1 (clasificación de minimizantes globales generalizados: ∅, recta, triodo, semirrecta) + Prop. 3.1(5) (ε-regularidad); interfaz propia: Prop. 5.1 (exclusión de una pieza compacta aislada) |
| Conclusiones finales | Thm 1.1 (i)–(iii), (1.4), Remark 6.2, Cor. 6.3 |
| Objetos finitos X_n | Reescalados K_j = (K−x)/r_j, u_j = u(x+r_j·)/√r_j; competidores trasladados A_t |
| Objeto límite | Minimizante global generalizado (v, H, {p_kl}) |
| Modo de convergencia τ | Hausdorff bilateral local (conjuntos); W^{1,2} en D∖H por compacidad DF |
| Estructura distinguida S_n | Punto x ∈ K (origen del blow-up); término de fidelidad (peso r_j → 0); constantes aditivas por componente |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 47 |
| Operaciones encontradas | 1, 2, 5, 6, 7, 8, 9, 11, 13, 14; continuación única |
| Propiedades perdidas | Ninguna sin certificado |
| Eslabones críticos | Ninguno propio; perímetro de confianza concentrado en DF (Thm 2.2.3, 2.1.3, 1.4.1, 1.5.2, 1.4.6, 4.4.1, Cor 4.4.3, 1.3.3, B.3.1(c)) |

## D. Registro crítico (perímetro de confianza, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | L329–348 (Lema 2.2, (2.3)): "boundary density theorem" sin cita |
| Propiedad P | H¹-nulidad de la porción de borde de J̄_z ∖ J_z |
| Forma disponible | DF Thm B.3.1(c): densidad inferior en x ∈ S̄_u ∖ Σ, Σ ⊂ ∂U cerrado H¹-nulo |
| Forma necesaria | La misma con Σ = ∅ (dato w ∈ C¹_c) |
| Etiqueta ε | post (alimenta H¹(K∖J_u) = 0 y Prop. 3.1(1)) |
| Paso posterior que invoca P | L517, L530–537 |
| Certificado K | Presente en DF B.3.1(c) (cotejado en el PDF, p. 193) |
| Certificado que faltaría | Ninguno; citar el teorema por número |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** 3 observaciones de redacción (cita del borde; "length convergence" no enunciada en Prop. 3.1(1); notación o(ρ)); 9 citas externas cotejadas, todas coinciden con lo atribuido |
| ¿Coincide con el veredicto conocido? | No hay veredicto externo (sin Lean, sin comentario de expertos; VibeMathed dejó "en espera" al pariente Deangelis) |
| ¿Se obtuvo sin usar información externa? | Sí |
| Paso 6 | Prop. 5.1 es un teorema de Liouville para el campo exterior de E₀ con hipótesis mínimas; la exclusión de ∂Ω es declarada y no se sabe si es esencial; no se usa unicidad del blow-up |

## Archivos
- fuente: `fuentes/openai-math/src/366/ALL.tex`; PDF en `fuentes/openai-math/pdf/`
- informe: `controles/informes/oai-366-lector.md`; literatura: `oai-etapa1-literatura.md` §A
- referencia cotejada: `fuentes/refs/arxiv-2308.14660v2.pdf` (p. 193 renderizada en `fuentes/refs/df-B31.png`)
