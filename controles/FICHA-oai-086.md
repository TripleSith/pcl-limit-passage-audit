# FICHA DE CONTROL · OAI-086

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OAI-086 |
| Tipo de control | **negativo moderno en ciego** sobre manuscrito generado por un modelo (openai/math, familia 086; sin Lean; no corregido ni retirado al 15-10; VibeMathed "Unreviewed"; un árbitro automático externo (OSVerify, Stanford) reporta 1 mayor + 2 menores sin confirmación humana) |
| Prueba auditada | OpenAI, *An L³ bound for the trilinear Hilbert transform*, 5-10-2026, 8052 líneas de fuente (≈ 90 pp.) |
| Enunciado auditado | Thm 1.1: ∃C: ‖T(f₁,f₂,f₃)‖_{L¹(ℝ)} ≤ C ∏‖f_j‖_{L³(ℝ)} para f_j ∈ 𝒮, T(f₁,f₂,f₃)(x) = p.v.∫ f₁(x−t)f₂(x−2t)f₃(x−3t) dt/t; extensión trilineal acotada única L³×L³×L³ → L¹. Es el caso (3,3,3) con pendientes (1,2,3) de la conjetura de la transformada de Hilbert trilineal (Hu–Lie Conj. 1.7) |
| ¿Error conocido de antemano? | No. Contexto (`oai-086-literatura.md`): cualquier cota L^p del trilineal rectilíneo estaba abierta (Tao 2007; cancelación o(log) Tao 2015, potencia DKT 2019; modelos diádicos parciales); sin preprint humano equivalente; entra el teorema inverso cuasipolinómico de Leng–Sah–Sawhney 2024 en grado 2 |
| Fecha de la auditoría | 15-10-2026 |
| Lectores / tramos | 4 lectores en ciego: t1 (1–2402) 73 registros; t2 (2300–4445) 90; t3 (4350–6740) 96; t4 (6650–8052) 68. Integrador: cotejo de LSS Thm 1.2 en arXiv:2402.17994v3; cotejo de las ~13 atribuciones de la familia 154 a este texto (`oai-086-cotejo-154.md`); contraste con OSVerify pre-registrado (`oai-086-verdad-externa.md`) |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Prop 2.3 (Normalized absorption estimate): para un q ∈ (2,3) fijo adecuado y todo c > 0 pequeño fijo, ∃A < ∞ independiente de N con Σ∣I∣∣H_I(f)∣ ≤ (A + cC_N)∣I_*∣ en subárboles finitos normalizados de ≤ N profundidades; Thm 2.2 (Uniform local estimate): "For some q ∈ (2,3), the constants C_N(q) are bounded independently of N" |
| Conclusiones finales | Prop 2.3 ⇒ Thm 2.2 (absorción C_N ≤ CA + CcC_N con C_N ≲ N previa) ⇒ Thm 1.1 (reducción exterior, núcleo Gevrey, convergencia dominada para el p.v., densidad de Schwartz) |
| Objetos finitos X_n | Árboles diádicos finitos de celdas con horarios; catálogos de columnas con presupuesto D por camino; cartas cuadráticas (átomos) de complejidad H; niveles de precisión k_{t+1} = k_t^A; modos lineales con presupuesto D_* |
| Objeto límite | Triple: N → ∞ (uniformidad de C_N); corte de niveles de actualización → ∞ sobre árbol finito fijo; sumas infinitas en profundidad dentro de las pruebas (telescopías, series de Fourier) |
| Modo de convergencia τ | Cotas uniformes ∃C ∀N (ninguna convergencia de proyecciones a las entradas se supone: "no convergence of P_hF_a to F_a is being assumed", L2736); límites de sumas finitas de reales con resto → 0; convergencia dominada en la reducción exterior |
| Estructura distinguida S_n | Clase Gevrey de núcleos y amplitudes (cotas (C₀(n+2))^{C₀(n+2)} para todo orden); exponente q ∈ (2,3) "tan cerca de 2 que C₁₉C₅(q−2) < 1/8" (constantes divergen cuando q → 2); parámetros reales de oscilación no acotados (λ, β, θ); ramas disjuntas con número de etiquetas no acotado |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 327 |
| Operaciones encontradas | 1, 2, 5, 7, 8, 9, 11, 13, 14 |
| Propiedades perdidas | Ninguna sin certificado; lo sacrificado está declarado (ningún rango de q, ninguna constante efectiva, ningún exponente distinto de (3,3,3), clase Gevrey) |
| Eslabones críticos | (1) Grados C, C₄, C₅, C₁₉ absolutos antes de elegir q (§10.3 L7953–7956; mecanismo de no circularidad L7971–7988; verificado en los tramos para Lemma 4.12, Prop 9.3, (19); C₅ remitido a §§5–8); (2) absorción con finitud previa C_N ≲ N (L237, L269–275); (3) LSS Thm 1.2 (cotejado: coincide); (4) clase Gevrey como hipótesis ∃∀ (eslabón declarado; con ∀n∃C_n las colas del Lema 4.4 no serían cuasipolinómicas); (5) θ, A independientes de q (t2 filas 26–28, cerrado); (6) reservas (d+1)² de Prop 9.2 remitidas a la cota de d_max de §§4/8 (t4 fila 39) |

## D. Registro crítico (perímetro de confianza, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | L1745–1766 (Thm 4.7, Leng–Sah–Sawhney) y su conversión a cartas L1880–1905; cadena 4.9 → 4.10 → 4.12 → 5.4 → §10 |
| Propiedad P | Correlación cuasipolinómica con una nilsecuencia de grado 2, uniforme en L, con base de Malcev racional de altura ≤ complejidad y sin hipótesis de media cero |
| Forma disponible | LSS arXiv:2402.17994v3 Thm 1.2: d ≤ log(1/δ)^{O_s(1)}, ε⁻¹, K, M ≤ exp(log(1/δ)^{O_s(1)}) para f:[N] → ℂ 1-acotada con ‖f‖_{U^{s+1}[N]} ≥ δ; Def 3.5: complejidad ≤ M incluye base de Malcev de racionalidad ≤ M |
| Forma necesaria | La misma con s = 2 |
| Etiqueta ε | post |
| Paso posterior que invoca P | Lema 4.9 (L1888) → Lema 4.12 → Lema 5.4 → toda la base y la elección de parámetros de §10 ("Detection changes a power of an accuracy log by an absolute amount") |
| Certificado K | Presente y cotejado (coincide) |
| Certificado que faltaría | Ninguno |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** 0 registros post sin certificado en 327; 2 eslabones declarados (clase Gevrey); ~12 observaciones de redacción (argumentos "por analogía" con Lemma 3.3/3.4 en versión fila; C_τ después de C₃; "bounded number of levels" que es poly(k); cota de coeficientes en celda u_b sin nombrar Lemma 3.2; condición m₀(2δ_*)^{1/m₀} < 1 no escrita); perímetros: LSS (cotejado), CUMP2011 Thm 3.9 (extrapolación de Rubio de Francia, forma habitual), MM2011, Henk2002, Petridis (prueba reproducida) |
| ¿Coincide con el veredicto conocido? | No hay veredicto humano. **Contraste con OSVerify** (pre-registrado): sus 3 ítems (Lema 8.6 hipótesis "(i<N)" ambigua; Lema 5.3 identidad μ_h = εa_{h,p}; §9.1 convención "first failing role" invertida) **no fueron señalados** por los lectores ciegos; los tres son defectos que no son de tipo límite (contabilidad de índices, identidad algebraica, redacción de una máscara). El integrador leyó el "mayor": la hipótesis impresa es ambigua, la prueba usa P_{i,h} ⊆ C_{i,h} para todo i, y la aplicación (L6246–6250) la suministra para cada evento de la cadena; reparación trivial de redacción, no laguna. Los dos menores no se verificaron |
| ¿Se obtuvo sin usar información externa? | Sí (lectores); el integrador cotejó después |
| Paso 6 | La estimación local uniforme vale para *algún* q ∈ (2,3) cerca de 2, sin rango ni constantes (C_q ∋ exponente q/(q−2) de Lema 4.12 diverge en q → 2); M_q acotado en L³ solo porque q < 3: nada para otros exponentes ni pendientes; sin tasa ni constante efectiva (k₁ "sufficiently large"); clase Gevrey necesaria (no C^∞); uniformidad en los parámetros reales de oscilación = ninguna información sobre ellos; el Lema 9.1 (masa dispersa, exponente 1/2080) es un enunciado finito aislable, candidato a verificación independiente |

## Archivos
- fuente: `fuentes/openai-math/src/086/ALL.tex` (12 archivos con prefijo de carpeta), `PDF.txt`
- informes: `controles/informes/oai-086-tramo1..4.md`, `oai-086-literatura.md`, `oai-086-cotejo-154.md`, `oai-086-verdad-externa.md`
- referencia cotejada: `fuentes/refs/arxiv-2402.17994v3.pdf` (LSS)
