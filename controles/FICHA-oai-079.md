# FICHA DE CONTROL · OAI-079

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OAI-079 |
| Tipo de control | **negativo moderno en ciego** sobre manuscrito generado por un modelo (openai/math, familia 079; sin Lean; no corregido ni retirado al 15-10; sin árbitro automático ni comentario experto localizado por el agente de literatura) |
| Prueba auditada | OpenAI, *Critical local smoothing for the three-dimensional wave equation*, 24-09-2026 (publicado 6-10), 12737 líneas de fuente (≈ 165 pp.) |
| Enunciado auditado | Thm 1.1: ∀ε > 0 ∃C_ε: ‖Uf‖_{L³(ℝ³×[1,2])} ≤ C_ε‖J^ε f‖_{L³(ℝ³)} (U = half-wave e^{it√−Δ}); Cor 10.6 rango completo 2 < p < ∞, α > max{0, 1−3/p}; Cor 10.7 maximal del half-wave (s > 1−2/p, p ≥ 3) y convergencia c.t.p.; Thm 11.1 / Cor 11.2 Bochner–Riesz maximal y rango estricto en ℝ³; §11.2 extensión esférica diagonal 3 < r < ∞ y estimación maximal de Kakeya en ℝ³ con pérdida h^{−ε} |
| ¿Error conocido de antemano? | No. Contexto (`oai-079-078-literatura.md`): conjetura de Sogge 1991; ℝ² resuelto por Guth–Wang–Zhang 2020; en ℝ³ decoupling daba p ≥ 4, Gan–He–Li–Wu 2026 p ≥ 10/3, Gao–Liu–Miao–Xi α > 1/9 en p = 3; el punto crítico p = 3 con pérdida ε estaba abierto |
| Fecha de la auditoría | 15-10-2026 |
| Lectores / tramos | 6 lectores en ciego: t1 (1–2492) 66 registros; t2 (2400–4238) 78; t3 (4150–6442) 62; t4 (6350–9145) 89; t5 (9050–11855) 94; t6 (11780–12737) 57. Integrador: cotejo de GWZ Thm 1.3 (arXiv:1909.10693v4), Ren–Wang Thm 4.1 en forma dual (arXiv:2308.08819v3), Beltran–Hickman–Sogge Props 3.2/3.3 y (3.24) (arXiv:1812.11616v2); cruces entre tramos (`oai-079-078-notas-integrador.md` §5–6) |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Thm `thm:round` (Γ_cl,round, Γ_wav,round ≤ 100η para todo 0 < η < 1, con lista finita de contracciones de fila y multiplicidad Hilbert arbitraria) y, debajo, Thm `thm:cylinder` (Γ_cl, Γ_hyb ≤ η/2) |
| Conclusiones finales | Thm round + Prop `prop:phys-input-regularity` ⇒ (Lemma 2.2) constante C_{η,γ,ζ} uniforme en H ⇒ Prop `prop:phys-annular` ⇒ suma diádica en frecuencia ⇒ Thm 1.1 ⇒ Cor full-range (interpolación con L², L^∞) ⇒ {maximal half-wave vía BHS (3.24); Bochner–Riesz vía BHS Props 3.2/3.3} ⇒ {restricción esférica (Tao 1999); Kakeya maximal (Wolff 1999)} |
| Objetos finitos X_n | Setups polinomiales fijos a escala s = 2^{−n}: pilas finitas de máscaras, listas finitas de consultas, mallas finitas de profundidades, experimentos cilíndricos/redondos con energía e y regularidad κ; onda física anular a frecuencia H^{−1} |
| Objeto límite | Exponente superior Γ = sup_{setups} sup_{sucesiones} limsup_{s→0} (eq fw-upper-exponent); datos extremales (p, d) y costos mínimos (c₂, c₁) en la clausura exterior; perfiles Lipschitz u, n, D, J, E, m como límites c.t.p. de puntuaciones normalizadas; leyes límite de listas finitas de nombres |
| Modo de convergencia τ | Cotas de exponente (s^{−Γ−ε} ∀ε ∃s₀) convertidas en ∃C ∀s por finitud de escalas en un setup fijo (Lemma 2.2); límites en probabilidad de puntuaciones sobre listas finitas, luego diagonal; Arzelà–Ascoli sobre mallas; límites débiles de medidas; "no infinite product of operators has been taken" (L2229) |
| Estructura distinguida S_n | η > 0 en los pesos r^{3+η}f^{1−η} (degeneran en η = 0: ε = 0 fuera de alcance, declarado L104–105); número de máscaras n fijo en cada límite interno (pérdidas s^{−C_nε}, nunca s^{−c_n}); multiplicidad Hilbert arbitraria sin pérdida; plano de entrada transversal y = −t del dato físico; dimensión 3+1 rígida (conforme en dimensión 4, cuatro pines en ℝ⁴, incidencia plana) |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 446 |
| Operaciones encontradas | 1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 14 |
| Propiedades perdidas | Ninguna sin certificado; lo sacrificado está declarado: constante C_ε no efectiva (compacidad de exponentes + contradicción), ε = 0, realización de los extremizadores por un experimento (L701–706, L9511–9513), propiedades puntuales de los perfiles (solo c.t.p.), control sobre eventos de probabilidad potencia-pequeña |
| Eslabones críticos | (1) Lemma 2.2: ∀ε ∃s₀ por contradicción → ∃C_{ε,S} ∀s, válido solo con la familia en UN setup fijo (L479–481, advertencia L507–512); aplicado a la clase física en L12297–12317 con `prop:phys-input-regularity` verificando el setup (t6 fila 31); (2) L_*(η) independiente de la malla (Prop 3.10(iv), cadena de constantes explícita, explota como 1/η); (3) D₀ absoluto independiente del número de máscaras (Prop 4.6; O(r^{−2}) pares × potencia fija) con toda dependencia de n en exponentes s^{−C_nε} (t2 filas 38–47); (4) ∃Z ∀N en las integraciones por partes de §8 (ganancia P^C·H por paso, H ≤ δ^{2Z+1}); (5) orden de límites iterados declarado en §2.4 y respetado (lista finita → s→0 en setup fijo → errores → microcapa t↓0 / h↓0 → gap → parámetros de densidad); (6) `cyl:group-extraction` admite pérdidas de un límite exterior posterior solo si ε′/(j−i) → 0 (L1683–1686), que es la "forma cuantitativa" invocada en §7 (t4 fila 59) |

## D. Registro crítico (perímetro de confianza, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | L2521–2573 (Thm 4.1 = GWZ Thm 1.3 "in the smooth-cutoff form", extensión Hilbert-valuada y ponderada) y L3583–3660 (Thm 4.7 = Ren–Wang Thm 4.1 "point–line dual", versión con medidas) |
| Propiedad P | (GWZ) estimación wave-envelope L⁴ para el cono con pérdida L^ε, uniforme en la multiplicidad Hilbert; (RW) cota de recubrimiento Δ^{−F(a,b)+ω}, F(a,b) = a + min{1, b, (a+b)/2}, con holgura de no concentración Δ^{−σ} |
| Forma disponible | GWZ arXiv:1909.10693v4 Thm 1.3 (y Thm 1.5 local): existe con ese número y ese enunciado; Ren–Wang arXiv:2308.08819v3 Thm 4.1: configuraciones (δ,s,δ^{−η},M)-nice, s ∈ (0,1], t ∈ (0,2], ∣T∣ ≳ δ^{−min{t,(s+t)/2,1}+ε}M con η = η(ε,s,t) > 0 |
| Forma necesaria | GWZ con partición suave de solapamiento acotado, pesos y valores en Hilbert: derivadas en el texto (una frase para la partición y los pesos; prueba por vector gaussiano para Hilbert, verificada por t2). RW dual: a = s ≤ 1 (puntos), b = t ≤ 2 (rectas), F(a,b) = s + min{1, t, (s+t)/2}; la "cuarta parte de la holgura" es compatible con η > 0 |
| Etiqueta ε | post |
| Paso posterior que invoca P | (GWZ) → Lemma 4.2 (kin) → Prop 4.6, Lemma 4.10, Prop rt-plane (§8); (RW) → Lemma 4.9 (cond)/(inc) → Prop 4.11, Prop 5.19, §6–7, §9 |
| Certificado K | Presente y cotejado (ambos coinciden con la forma usual; las extensiones son derivaciones propias del texto, no atribuidas a la fuente) |
| Certificado que faltaría | Ninguno para Thm 1.1. Fuera de su cadena: Wolff 1999 Prop 4.1 y Tao 1999 (restricción/Kakeya) no cotejados |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** 0 registros post sin certificado en 446; 1 eslabón declarado (inducción en el número de máscaras con n fijo, Prop 4.3); ~15 observaciones de redacción, una, tomada del lector sin verificar y **retirada el 10-11-2026 (ver la corrección al final de esta ficha)**: L9044–9046 "if C₁ ≤ 1 … then L_raw ≤ 2, a case already excluded" es falsa para c > 3 aunque la conclusión C₁ > 1 vale por otra vía (J ≥ c−1 ≥ (c+1)/4, caso cubierto en L9032); remisiones "as in the preceding proof" en Props 3.9, 3.13, 3.16; Arzelà–Ascoli, Rademacher, Mikhlin–Hörmander, Riesz–Thorin no nombrados; dos constantes no exhibidas (C de (enl), A₀ de (shift)); perímetros: GWZ, Ren–Wang (cotejados), Bateman 1909, Ramsey 1930, Bertsekas–Shreve, BHS survey (cotejado), Tao 1999 y Wolff 1999 (no cotejados, fuera de Thm 1.1) |
| ¿Coincide con el veredicto conocido? | No hay veredicto humano ni árbitro automático. El manuscrito compañero 078 reclama el mismo rango de Bochner–Riesz por otra ruta y ambos se declaran mutuamente "not an input" (079 L12684; 078 L226–227) |
| ¿Se obtuvo sin usar información externa? | Sí (lectores); el integrador cotejó después |
| Paso 6 | Ninguna constante es efectiva: C_ε proviene de compacidad de exponentes y contradicción (Lemma 2.2, L12310–12317), sin tasa en ε ni pérdida logarítmica; ε = 0 fuera de alcance por construcción (pesos con η > 0; Γ ≤ 100η es ∀η ∃s₀, no ∃C ∀η); maximal a p = 3 solo con s > 1/3 (coste 1/p+ de la inmersión de Sobolev en tiempo, declarado); dimensión 3+1 rígida; los extremizadores nunca se realizan (solo desigualdades de exponente, nunca identidades en una configuración extremal); nada sobre eventos de probabilidad potencia-pequeña. Consecuencia registrada: si Thm 1.1 es correcto, el rango estricto de Bochner–Riesz en ℝ³ y la estimación maximal de Kakeya en ℝ³ con pérdida h^{−ε} se siguen por la cadena estándar (BHS Props 3.2/3.3 cotejadas; Tao 1999 / Wolff 1999 no); el procedimiento no audita esa cadena |

## Archivos
- fuente: `fuentes/openai-math/src/079/ALL.tex` (11 archivos con prefijo de carpeta), `PDF.txt`
- informes: `controles/informes/oai-079-tramo1..6.md`, `oai-079-078-literatura.md`, `oai-079-078-notas-integrador.md`
- referencias cotejadas: `fuentes/refs/arxiv-1909.10693v4.pdf` (GWZ), `arxiv-2308.08819v3.pdf` (Ren–Wang), `arxiv-1812.11616v2.pdf` (BHS)

## Corrección (10-11-2026)
**Corrección del 10-11-2026 (revisión final).** La observación «L9044–9046: justificación falsa para c > 3» procedía del lector del tramo 4 y se registró sin verificación del integrador. Es un error del lector: en el rango en cuestión (c > 1, 0 < J < (c+1)/4), C₁ = c − J ≤ 1 obliga a J ≥ c − 1, luego c − 1 < (c+1)/4, es decir c < 5/3; entonces (1+c)/2 < 4/3 y 1 + c − J = 1 + C₁ ≤ 2, de modo que L_raw = max{1, (1+c)/2, 1+c−J} ≤ 2, exactamente como dice el texto. El caso c > 3 que el lector invocó es incompatible con C₁ ≤ 1 en ese rango. **El texto de 079 es correcto en ese pasaje; la observación se retira.**
