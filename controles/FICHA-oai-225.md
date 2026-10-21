# FICHA DE CONTROL · OAI-225

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OAI-225 |
| Tipo de control | **negativo moderno en ciego** sobre manuscrito generado por un modelo (openai/math, familia 225; sin Lean; no corregido ni retirado al 7-10) |
| Prueba auditada | OpenAI, *The Gaussian free field limit of the balanced six-vertex model with variance multiplier 1/arcsin(c/2)*, 23-09-2026 |
| Enunciado auditado | Thm 1.1: para todo c ∈ (0, 2] fijo existe la ley balanceada iterada P_c y h_δ → σ(c)Γ con σ(c)² = 2/arccos Δ = 1/arcsin(c/2), en tres sentidos (marginales gaussianas de tests de masa cero y energía finita; convergencia en ley con tirantez en espacios de restricción; momentos) |
| Longitud del texto | 7234 líneas de fuente LaTeX (≈ 100 pp.) |
| ¿Error conocido de antemano? | No. Contexto (`oai-etapa3-literatura.md`): DKLM arXiv:2603.06268 (03-2026) ya prueba el GFF en el plano con la misma constante para c ∈ [√3, 2]; el manuscrito lo cita y reclama como propio 0 < c < 2 por Bethe ansatz (nuevo sobre todo 0 < c < 1, sin FKG) y una invariancia rotacional propia en c = 2 |
| Fecha de la auditoría | 8–9-10-2026 |
| Lectores / tramos | 3 lectores en ciego: tramo 1 (1–2500) 79 registros; tramo 2 (2400–4900) 86; tramo 3 (4800–7234) 94; integrador con cotejo de DKLM (Thms 2.2, 4.3, 4.4, 4.5, ec. (6)), DCKKMO 2012.11672v2 (Def 3.8, §3.6, §4.2), Lammers–Tassy 2004.15025v1 (Thm 13.16) |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | (I1) `prop:physical-plane` (representación de filas ⇒ probabilidades locales de P_c; ejes de cuantización coinciden); (I2) paquete espectral de §4 (μ = ds·ν con κ < ∞, banda baja, generador E, regla de suma, variograma 4κ log k + O(1)); (I3) `prop:normalization` κ = 1/(2π(π−λ)) para c < 1; (I4) corrientes quirales (`lem:chiral-forms`, `prop:two-scale`, `lem:current-limit`); en c = 2, Thm A.1 (invariancia por isometrías) + Prop A.5 |
| Conclusiones finales | Existencia de P_c (propia para c < 1; DKLM Thm 2.2 para c ≥ 1); covarianza −2κ log∣x−y∣ y multiplicador 4πκ; valor σ(c)² (propio para c < 1; DKLM Thms 4.3–4.4 "after convergence" para 1 ≤ c < 2); c = 2 por el Apéndice A + DKLM |
| Objetos finitos X_n | Filas finitas de longitud L (Bethe ansatz, Slavnov); toros M×L balanceados; arrays reales de paso d; ventanas de detectores |
| Objeto límite | Espacio de Hilbert H de palabras con vacío Ω; funciones espectrales interiores f; medida de corrientes μ; ley del plano P_c; campo σΓ |
| Modo de convergencia τ | Límites iterados declarados (M → ∞ luego L → ∞; L → ∞ a Q fijo luego Q → ∞; B → ∞ luego d ↓ 0 con N fijado antes); débil local; norma en H; convergencia en ley con tirantez (§7) |
| Estructura distinguida S_n | Fibra f = 1 (vacío, sin corriente); extremos 0, ∞ de las órbitas de dilatación; borde del array; polos de coincidencia; nails y bucles no triviales (c = 2) |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 259 |
| Operaciones encontradas | 1, 2, 3, 4, 7, 9, 10, 11, 12, 13 |
| Propiedades perdidas | Ninguna sin certificado; la masa en f = 1 se pierde en el límite de dilatación (declarado, inocuo) |
| Eslabones críticos | Existencia de P_c para c ≥ 1 (externo: DKLM Thm 2.2, cotejado); unicidad del minimizador de pendiente cero (DKLM tras (6) → She05; LT Thm 13.16, cotejado); κ fijado por dos desigualdades (Kohn + empaquetamiento) sin brecha subsucesional; símbolo de Toeplitz `overlap-toeplitz` enunciado sin derivación (t2 fila 75); c = 2 vía enunciado intermedio de DCKKMO §3.6 (cotejado: Def 3.8) |

## D. Registro crítico (perímetro de confianza, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | L6924–6965 (Lema A.4 `lem:rr-nails`) y L7168–7205 (Prop A.5); t3 (b)1–(b)2 |
| Propiedad P | Biyección ψ entre bucles no triviales de dos muestras (L(π/2), L(α)) que preserva palabras de cruce reducidas respecto de una grilla de nails, fuera de un evento O(N^{−c}); M_{π/2,α} = id |
| Forma disponible | DCKKMO Def 3.8 ("homotopically similar": biyección con w_N(γ) = w_{N′}(ψ(γ))) y lo que §3.6 prueba antes de aplicar la Prop 3.9; §4.2 M_{π/2,α} = id |
| Forma necesaria | La misma, con parámetros η = N^{−b}, t = N^{−b²} retenidos y nails estables "throughout the chain" |
| Etiqueta ε | post |
| Paso posterior que invoca P | Thm A.1 → DKLM Thm 4.1 en c = 2 → Prop A.5 → Thm 1.1 en c = 2 |
| Certificado K | Enunciado intermedio probado en DCKKMO §3.6 (más fuerte que "métodos", más débil que teorema numerado); estabilidad de los nails dentro de la prueba, no cotejada línea a línea |
| Certificado que faltaría | Un enunciado numerado en DCKKMO (o en el manuscrito) de "similitud homotópica con probabilidad → 1" |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** 0 registros post sin certificado en 259; "merece revisión": t1 B1 (existencia de P_c para c ≥ 1, cerrado por DKLM Thm 2.2), t2 filas 26–27 (LT 13.16, cerrado exacto), 67 (inducción no escrita), 75 (símbolo de Toeplitz afirmado), t3 (b)1 (nails, cerrado parcialmente por DCKKMO Def 3.8), (b)2–(b)4 (DKLM Thms 4.3–4.5, cerrados: enunciados para c ∈ [1,2] con suma sobre emparejamientos). Observaciones de redacción: ~8 |
| ¿Coincide con el veredicto conocido? | No hay veredicto externo (sin Lean; VibeMathed no lo lista) |
| ¿Se obtuvo sin usar información externa? | Sí (los lectores); el integrador cotejó referencias después |
| Paso 6 | La normalización propia vale solo para 0 < c < 1 (λ > 2π/3: límite de array y llenado regular); en 1 ≤ c < 2 la constante se importa de DKLM tras la convergencia; en c = 2 el argumento es otro. Ninguna constante uniforme en c (declarado: "no estimate uniform as c ↓ 0"). Candidato: delimitar qué paso de la cota superior de κ falla para K ≥ 0 (λ ≤ π/2) |

## Archivos
- fuente: `fuentes/openai-math/src/225/ALL.tex`, `PDF.txt`
- informes: `controles/informes/oai-225-tramo1.md`, `-tramo2.md`, `-tramo3.md`; literatura `oai-etapa3-literatura.md` §A; cotejo `oai-etapa1ter-cotejo-integrador.md` §C, C′, C″, E
- referencias cotejadas: `fuentes/refs/arxiv-2603.06268v1.pdf` (DKLM), `arxiv-2012.11672v2.pdf` (DCKKMO), `arxiv-2004.15025v1.pdf` (Lammers–Tassy)
