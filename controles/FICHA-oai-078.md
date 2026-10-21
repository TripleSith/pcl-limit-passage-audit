# FICHA DE CONTROL · OAI-078

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OAI-078 |
| Tipo de control | **negativo moderno en ciego** sobre manuscrito generado por un modelo (openai/math, familia 078; sin Lean; no corregido ni retirado al 15-10; sin árbitro automático ni comentario experto localizado) |
| Prueba auditada | OpenAI, *Bochner–Riesz multipliers in three dimensions*, 24-09-2026 (publicado 6-10), 9021 líneas útiles de fuente (≈ 110 pp.; después un archivo de glifos) |
| Enunciado auditado | Thm 1.1: ∀δ > 0 ∃C_δ: ‖T_δ f‖_{L³(ℝ³)} ≤ C_δ‖f‖_{L³(ℝ³)} con T_δ el multiplicador (1−∣ξ∣²)_+^δ; Cor 12.4: rango estricto completo δ > max{3∣1/p−1/2∣−1/2, 0}, 1 ≤ p ≤ ∞, uniforme en el radio, y convergencia en norma T_{δ,R}f → f (1 ≤ p < ∞) |
| ¿Error conocido de antemano? | No. Contexto (`oai-079-078-literatura.md`): conjetura de Bochner–Riesz en ℝ³ abierta en el rango crítico; resultados parciales por bilineal/multilineal, decoupling y polinomial partitioning; el texto cita a Zipeng Wang (arXiv:2501.12742v6) como "proposed proof" en toda dimensión (atribución cotejada en el PDF v6: coincide con lo que el autor reclama en el cuerpo) |
| Fecha de la auditoría | 15-10-2026 |
| Lectores / tramos | 5 lectores en ciego: t1 (1–1421) 55 registros; t2 (1421–2898) 70; t3 (2898–4994) 81; t4 (4994–6982) 80; t5 (6982–9021) 79. Integrador: cotejo de Ren–Wang Thm 4.1 / Def 3.1 (arXiv:2308.08819v3) frente al "Theorem [Ren–Wang, discrete form]" (L1215–1245); regla de selección ponderada (L6660–6680) frente a los factores de selección de §11; cruces entre tramos (`oai-079-078-notas-integrador.md` §5) |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Thm 9.1 `thm:packet-growth` (β_q ≤ γ/2) en su forma finita "∀ν > 0 ∃ε₀ > 0: P_t ≤ K₀ + (γ/2+ν)t para 0 < ε < ε₀", y debajo Thm 4.2 `thm:classical-growth` (β_c ≤ γ, sup-limsup sobre sucesiones de sistemas de líneas con cotas fijas) |
| Conclusiones finales | Thm 3.1 (Ren–Wang discreto) → Thm 4.2 → (Prop 4.8 dicotomía m = 0 / m > 0; Prop 5.1 excluye m = 0; §6–8 excluyen m > 0 en un punto de contacto único) → Lemma 10.3, Prop 10.4 → §11 cadena finita de q cortes → Thm 9.1 → Thm 12.1 (∀ν ∃C_ν ∀λ ≥ 2) → normas de capa C_{δ,ν}λ^{−δ+ν} → Thm 1.1 por suma diádica con ν = δ/2 → Lemma 12.3 + Stein 1956 → Cor 12.4 |
| Objetos finitos X_n | Leyes finitas de precisión ε (entropías normalizadas por log(1/ε)); sistemas de líneas exactas con aperturas, menús finitos, mallas angulares ξ; paquetes de onda a escala λ = 2^j con amplitudes Gevrey; cadenas finitas de q cortes de longitud 2h |
| Objeto límite | β_c, β_q = sup limsup_{ε→0} de tasas de puntuación; "extremal" = sucesión de leyes finitas saturadas, nunca una medida (L1603–1604); perfiles límite reales (e(u), b(u), S_u, f sobre el plano Π_m, F_A, F_B) Lipschitz/BV; constantes límite m (aspecto mínimo), κ, σ, s, τ |
| Modo de convergencia τ | Uniformidad ∃ω_ε ∀ sistema por contradicción sobre sucesiones (principio de selección L1176–1190 + `eq:classical-uniform` L1565–1596); convergencia de perfiles por listas densas y extensión Lipschitz; límites débiles de medidas sobre el plano característico; ∃ε₀ ∀ datos por contradicción desde la definición de β_q (Thm 12.1) |
| Estructura distinguida S_n | El "plano característico" Π_m(i,u) en el espacio de profundidades está íntegramente en la **frontera** del dominio de trazas (toda desigualdad de (trace-domain) es igualdad allí, L2955–2956): estructura de peso nulo tratada con signos de derivadas mixtas (Thm 6.1), no con diferenciabilidad c.t.p. ambiente; la componente con reloj c_j = p(u₀) no tiene traza (Lemma 6.3) y se neutraliza porque su coeficiente (c_j − p) en (8.4) es nulo; bloque h no uniforme en los perfiles (∀f ∃h, L3438–3444); clase Gevrey-10 (constante 100) de los símbolos canónicos, amplitudes Gevrey-5 (verificadas, no asumidas); γ ∈ (0,1) fijo (K_γ, c_γ degeneran en γ → 0) |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 365 |
| Operaciones encontradas | 1, 2, 3, 4, 5, 7, 8, 9, 11, 13 |
| Propiedades perdidas | Ninguna sin certificado; lo sacrificado está declarado: ninguna tasa en ε ni en δ (C_δ no efectiva; "no uniformity as the order tends to zero is needed", L8707); el extremal no es un objeto (solo números y perfiles reales existen); masa descartada ε^{o(1)} en cada recorte ("on the trimmed laws"); κ, s, τ dependen de la componente homogénea seleccionada (L2997–2999) |
| Eslabones críticos | (1) Principio de selección (L1176–1190, marcado por t1): la cota ∃∀ por contrarrecíproco exige "common deterministic envelopes within the array", que "compactness alone does not supply"; **cerrado por t2 fila 5**: `eq:classical-uniform` (L1565–1596) lo prueba con continuidad en parámetros (coste C_{K,γ}ν + o(1)) y menú/malla "deterministic functions of ε, common to all systems"; (2) existencia del aspecto mínimo m por ínfimo real + diagonal + coarsening de coste C_γ∣e_j−m∣ (Prop 4.6), no por compacidad de medidas; (3) ∃K_γ ∀r,t (coherencia) y ∃κ > 0 ∀(u,h) (orientation-growth), certificados propios por contradicción; (4) ∀f ∃h del bloque afín, escrito como tal y respetado (sucesión (h_n, ε_n) con h_n primero, L3889–3900); (5) módulo ω^cl_B de clase fija en Lemma 10.3 (L6719–6724), no nombrado en §10 pero igual a `eq:classical-uniform` con duración mínima 2h; (6) factores de selección "bounded across the subsequence" en la cadena de q cortes (L8303–8307): la regla de L6660–6680 divide déficits solo por masas p fijas de uniones calificadas (certificado por referencia, reconstruible: complementos con déficit ≥ gap fijo tienen masa ≤ Δ_j/gap → 0); (7) Thm 12.1 uniforme en λ y en la clase: admisibilidad de los sistemas de §12 en el sentido de §9 verificada por t5 (Planck = t = L = 1, soporte acotado, amplitudes uniformes) |

## D. Registro crítico (perímetro de confianza, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | L1215–1245, "Theorem [Ren–Wang, discrete form]" (Thm 3.1): "This is Theorem 4.1 of RenWang2025, expressed using its Definition 3.1 of a nice configuration"; invocado en Thm 4.2 (L1237) y, transitivamente, en Lemma 10.3 (L6775–6780) y §11 (L8120–8146) |
| Propiedad P | Para P conjunto (ρ,d,ρ^{−η₀}) de cuadrados y familias T(p) de tubos (ρ,s,ρ^{−η₀}) de cardinal ~M: #∪T(p) ≳_α ρ^{−min{1,d,(d+s)/2}+α}M, con T(p) subfamilia seleccionada |
| Forma disponible | arXiv:2308.08819v3 Thm 4.1: ∀ε ∃η(ε,s,t) > 0, ∀δ < δ₀: (P,T) (δ,s,δ^{−η},M)-nice con s ∈ (0,1], P (δ,t,δ^{−η})-set, t ∈ (0,2] ⇒ ∣T∣ ≳ δ^{−min{t,(s+t)/2,1}+ε}M; Def 3.1: para cada p existe un (δ,s,C)-set T(p) ⊂ T con ∣T(p)∣ ≥ M ("T(p) does not need to be all tubes in T passing through p") |
| Forma necesaria | La misma con d = t, α = ε, η₀ = η; "cardinal comparable a M" frente a "∣T(p)∣ ≥ M" se absorbe en constantes; las variantes "fixed-factor" las deriva el texto |
| Etiqueta ε | post |
| Paso posterior que invoca P | Thm 4.2 → Prop 4.8 → §5–8 → Lemma 10.3 → Prop 11.4 → Thm 9.1 → Thm 12.1 → Thm 1.1 (único insumo externo portante de toda la cadena) |
| Certificado K | Presente y cotejado (coincide; la cláusula de subfamilia seleccionada está en la Def 3.1 de la fuente) |
| Certificado que faltaría | Ninguno. Otros perímetros: Loomis–Whitney 1949 (reproducido con prueba), Stein 1956 (solo Cor 12.4, forma estándar), GOWWZ 2025 (cita de método; fórmulas (12.9)–(12.11) re-derivadas y verificadas por t5) |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** 0 registros post sin certificado en 365; 3 eslabones declarados (Lemma 2.9(3) ∀h ∃ε₀(h) sin tasa; ∀f ∃h del bloque; dependencia de κ en la componente); ~10 observaciones de redacción: certificado de (isotropic-velocity-mass) atribuido a Prop 4.8 cuando está en Lemas 4.3/4.4 y Rem 4.9; ω^cl_B sin enunciado finito de Thm 4.2 análogo a (9.8); L6990 "capacity at most 2h" (es h en el caso elongado, inocuo); constante 28 de L7273 absorbida en C_* sin reunirlo en un lugar; existencia del perfil g_h(u) vía profile-diagonal(2) no repetida; notación β/β_c; "Interchanging the two shears" con el paso que cambia nombrado. Álgebra de todas las contradicciones (filas 16, 50, 56, 66, 70 de t2; Lemma 8.3, Props 9.5, 9.6, 10.1 de t4; cadena L8316–8329 de t5) recomputada por los lectores |
| ¿Coincide con el veredicto conocido? | No hay veredicto humano ni árbitro automático. El compañero 079 reclama el mismo rango por otra ruta y se declaran independientes ("These results are not inputs to the argument here", L226–227) |
| ¿Se obtuvo sin usar información externa? | Sí (lectores); el integrador cotejó después |
| Paso 6 | Ninguna constante es efectiva (ε₀(ν) y C_ν por contradicción; C_δ ≈ C_{δ,δ/2}·2/δ sin cota de C_{δ,δ/2}); solo p = 3 es directo, el resto por Stein y Riesz–Thorin, y los extremos δ = 3∣1/p−1/2∣−1/2 excluidos; sin maximales ni convergencia puntual (atribuidas a 079, "not inputs"); δ entra una sola vez (ν = δ/2); el método es cualitativo por diseño (sin módulo de diferenciabilidad uniforme en los perfiles, sin tasa en ω_ε); m = 1 solo da la tasa conjunta q (sin trazas y, w separadas); nada sobre la componente con reloj c_j = p en el punto de contacto. No hay clases cuasianalíticas ni planitud explotables con las Fórmulas 5–6 |

## Archivos
- fuente: `fuentes/openai-math/src/078/ALL.tex` (archivos con prefijo de carpeta; líneas útiles 1–9021), `PDF.txt`
- informes: `controles/informes/oai-078-tramo1..5.md`, `oai-079-078-literatura.md`, `oai-079-078-notas-integrador.md`
- referencias cotejadas: `fuentes/refs/arxiv-2308.08819v3.pdf` (Ren–Wang), `arxiv-2501.12742v6.pdf` (Z. Wang, atribución)
