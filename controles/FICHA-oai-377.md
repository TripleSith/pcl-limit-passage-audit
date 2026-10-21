# FICHA DE CONTROL · OAI-377

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OAI-377 |
| Tipo de control | **negativo moderno en ciego** sobre manuscrito generado por un modelo (openai/math, familia 377; sin Lean) |
| Prueba auditada | OpenAI, *Uniform interior C^{1,α} estimates for infinity-harmonic functions*, 4-10-2026, 46 pp. |
| Enunciado auditado | Thm 1.1: ∃α_d ∈ (0,1/3], C_d: ‖∇u‖_{L^∞(B_{1/2})} + [∇u]_{C^{0,α_d}(B_{1/2})} ≤ C_d osc_{B_1} u para toda ∞-armónica acotada, d ≥ 3; Cor. 1.2 C¹_loc |
| Longitud del texto | 3281 líneas de fuente LaTeX |
| ¿Error conocido de antemano? | No; VibeMathed lo registra como "Unreviewed" |
| Fecha de la auditoría | 8-10-2026 |
| Lectores / tramos | 2 lectores en ciego: tramo 1 (1–1990) 93 registros; tramo 2 (1900–3281) 45 registros |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Thm 3.1 (Liouville anisótropo: toda solución viscosa de D²v[(∇_x v,1)] = 0 con fits afines en todo centro y radio con una sola constante es afín); subinterfaz Prop. 5.4 (contacto extremal) y Prop. 7.1 (localización) |
| Conclusiones finales | Thm 1.1, Cor. 1.2, versión escalada |
| Objetos finitos X_n | Reescalados anisótropos u_i en cilindros; paseos discretos de paso ε_N; marcos ajustados v̄_j |
| Objeto límite | v ∈ 𝒜_{m,C₀} (clase con fits, C₀ = 256); ley μ sobre un producto compacto; v_∞ afín |
| Modo de convergencia τ | Localmente uniforme (viscosidad estable); débil de leyes (Portmanteau); límites de envolventes a ℓ fijo |
| Estructura distinguida S_n | Borde t = 0 (punto terminal); contacto z_* = (0,1); marcas (x_j, δ_j); todo el paseo discreto (solo sobreviven coordenadas numerables) |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 138 |
| Operaciones encontradas | 1, 3, 5, 6, 7, 8, 9, 11, 13, 14 |
| Propiedades perdidas | Ninguna sin certificado |
| Eslabones críticos | ∃C₀ ∀(z,R) de los fits (fila 35 t1, C₀ = 8Λ, Λ = 32 uniforme); c = 1/(16(1+log 2)) absoluta; cotas uniformes en el número de pasos ~T/ε_N (suma de Riemann de \|log s\|²); orden T→R→M→K antes de N |

## D. Registro crítico (observación de redacción, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | L813 (Prop. 3.6) y L608 (Lema 3.2): estabilidad de viscosidad con operadores variables |
| Propiedad P | v = lim v_i resuelve (3.1) en viscosidad |
| Forma disponible | Esbozo de estabilidad citado a CIL §6, escrito una vez y reutilizado |
| Forma necesaria | La misma |
| Etiqueta ε | post |
| Paso posterior que invoca P | Toda la clase 𝒜 y la contradicción final |
| Certificado K | Presente (CIL §6 + esbozo) |
| Certificado que faltaría | Ninguno |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** 6 observaciones de redacción; 5 eslabones ∃∀ cerrados en el texto; perímetro de confianza = CIL Thm 3.2 (enunciado habitual), Doob L², ruina del jugador, compacidad de 𝒫(𝒳), Portmanteau |
| ¿Coincide con el veredicto conocido? | No hay veredicto externo |
| ¿Se obtuvo sin usar información externa? | Sí |
| Paso 6 | El exponente α_d sale de dos contradicciones por compacidad: ninguna prueba de esta forma da el endpoint 1/3. Ningún paso usa d ≥ 3 (la prueba daría d = 2 con exponente no explícito; no afirmado). En t = 0 no se propaga un contacto sino una cota inferior s.c.s.; el paseo entero se sacrifica en el límite débil |

## Archivos
- fuente: `fuentes/openai-math/src/377/ALL.tex`
- informes: `controles/informes/oai-377-tramo1.md`, `oai-377-tramo2.md`; literatura §B
