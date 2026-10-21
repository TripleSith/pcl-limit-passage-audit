# FICHA DE CONTROL · ABC-2026

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | ABC-2026 |
| Tipo de control | **negativo moderno en ciego** (preprint reciente de la familia "explosión con fuerza suave"; comentario de arXiv: "LLM-assisted and Lean formalized proof"; el lector no recibió esa información) |
| Prueba auditada | L. Alpöge, T. Buckmaster, M. P. Coiculescu, *Extending the Córdoba–Martínez-Zoroa IPM blow-up to uniformly space-time smooth forcing*, arXiv:2609.16470v1 (15-09-2026), 57 pp. |
| Enunciado auditado | Teorema 2.1: dato impar suave y fuerza impar F ∈ C^∞([0,1]×T²) con solución clásica en [0,1), ρ(t) → ρ̄ en C^α ∀α<1, y ‖∇ρ(t)‖_∞, ‖D_x u_T(ρ(t))‖_∞ → ∞ |
| Longitud del texto | 4001 líneas extraídas |
| ¿Error conocido de antemano? | No; preprint vivo sin refutación conocida al 1-10-2026 |
| Fecha de la auditoría | 1-10-2026 |
| Lectores / tramos | 2 lectores (agentes) en ciego: tramo 1 (1–2050) 74 registros; tramo 2 (2000–4001) 53 registros; integrador con cotejo en PDF de las pp. 11–12 y 17–18 |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Definición 4.1 (familia admisible, (53)–(60)) + Proposición 5.13 (extensión de un paso, (161)–(165)) + regla recursiva (172)–(174) con Lemas 6.2–6.3 |
| Conclusiones finales | Prop. 6.4 (estabilización en [0,T], F ∈ C^∞ hasta t = 1, convergencia C^α), Props. 6.5–6.6 (divergencias en puntos testigo y_q(t) → 0) |
| Objetos finitos X_n | Etapas ρ^{(q)}, F^{(q)}; perturbaciones ρ_q con cortes de Fourier S_{μ_{q+1}}; parámetros (λ_q, γ_q) |
| Objeto límite | ρ = Σ S_{μ_{i+1}}ρ_i, F = Σ S_{μ_{i+1}}G_i (179); ρ̄ = ρ(1) |
| Modo de convergencia τ | Series de Weierstrass en C^m_t C^k_x para cada (m,k) (F) y en C([0,1];C^α) (ρ); igualdad eventual en [0,T]; trayectoria diagonal γ_q → 0, λ_q → ∞ |
| Estructura distinguida S_n | Origen x = 0 (soportes B_{r_q} → {0}); instante terminal t = 1; instantes de activación s_q |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 127 |
| Operaciones encontradas | 1, 2, 3, 5, 7, 11, 13, 14 |
| Propiedades perdidas | Ninguna sin certificado |
| Eslabones críticos | (56) envolvente de constantes uniforme en etapas (cerrado: máximo sobre b ∈ {γ, 2γ}); umbrales independientes del orden de derivación (certificado propio en (84) y A.2; no necesario para C^∞); cotas de corte independientes de μ (Lema B.2) |

## D. Registro crítico (observación de redacción, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | (56), pp. 17–18; invocada en Prop. 5.13(i) y en A.1 (110) |
| Propiedad P | Finitud de C_{j,m}(γ) := sup_{b} C_{j,m}(b,γ), uniforme en el índice de etapa y en λ |
| Forma disponible | Constantes por par de exponentes (b, γ), finitas una a una |
| Forma necesaria | Una sola constante para todas las etapas i ≤ q |
| Etiqueta ε | pre (alimenta (110) → (163) → todo registro post) |
| Paso posterior que invoca P | Lema 5.1, Prop. 5.13, Prop. 6.4 |
| Certificado K | Presente: en la iteración b ∈ {γ, 2γ} (regla retener-o-dividir), luego el supremo es un máximo sobre dos valores |
| Certificado que faltaría | Ninguno; reescribir (56) como máximo sobre b ∈ {γ, 2γ} en lugar de "local uniformity" |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** 5 observaciones de redacción ((56); derivación "term by term" por analogía, p. 14; condición sobre Λ_flow repartida entre el Lema 4.5 y A.2; j+2m = n en el Lema 6.3; E^pert_q = 0 en [0,T] sin cita) |
| ¿Coincide con el veredicto conocido? | No hay veredicto externo; el preprint declara formalización en Lean (no cotejada aquí) |
| ¿Se obtuvo sin usar información externa? | Sí; los autores son reconocibles, la ceguera es relativa |
| Cuantificadores del título | "Uniformly space-time smooth" = ∀(m,k) ∃C_{m,k} con supremo en [0,1]×T² (uniforme en t hasta t = 1 inclusive, orden por orden). No se afirma ∃C ∀(m,k): Fórmula 4 del PCL, C^∞ y nada más |
| Paso 6 | (a) F es independiente de t en [0,s₁]; si no es estacionaria, t ↦ F(x,t) está fuera de toda clase cuasianalítica (elemental; limitación de alcance declarable, no teorema). (b) ρ̄ ∈ ∩C^α sin más información (abierto). (c) Ninguna clase de Denjoy–Carleman se sigue para F en espacio ni en tiempo |

## Archivos
- texto: `fuentes/arxiv-2609.16470.pdf`, `.txt`, `-raw.txt`; páginas renderizadas `controles/fuentes/abc-p/`
- informes íntegros: `controles/informes/abc-2026-tramo1.md`, `abc-2026-tramo2.md`, `abc-2026-integrador.md`
