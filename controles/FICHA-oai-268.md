# FICHA DE CONTROL · OAI-268 (dos manuscritos)

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OAI-268-1, OAI-268-2 |
| Tipo de control | **negativo moderno en ciego** sobre manuscritos generados por un modelo (openai/math, familia 268 "The spin-one Haldane gap"; sin Lean; sin corrección ni retiro al 15-10) |
| Pruebas auditadas | (1) *The periodic spin-one Haldane gap* (24-09-2026, 2190 líneas); (2) *A boundary-field gap for the spin-one Heisenberg chain* (24-09-2026, 1967 líneas) |
| Enunciados auditados | (1) Thm 1.1: para todo L par ≥ 60 el estado fundamental de H_L (anillo de espín uno) es único y γ_L > (4/105)log(80/79); para L ≥ 2304, γ_L > log20/784; Δ_1 = liminf γ_L > 0; Cor.: todo límite subsecuencial local ω cumple ω(A*[H,A]) ≥ (log20/784)(ω(A*A) − ∣ω(A)∣²). (2) Thm 1.1: con campos de borde h = 3/5 y longitud impar 2L+1, L ≥ 960, E_1 − E_0 > log10/392 y fundamental simple; Cor.: índice de Tasaki −1 para todo límite subsecuencial |
| ¿Error conocido de antemano? | No. Contexto: la conjetura de Haldane (gap de la cadena antiferromagnética de espín uno) es un problema abierto clásico; DMRG da 0,41050(2); Tasaki 2025 pide exactamente la hipótesis de (2) (Assumption 2) |
| Fecha de la auditoría | 15-10-2026 |
| Lectores | 1 lector por manuscrito (archivo completo): 81 y 55 registros; integrador sin cotejo de referencias externas (las dos citas de carga son el propio 268-1 y Tasaki 2025; el resto son atribuciones reproducidas en el texto) |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | (1) Prop. bootstrap: de la doble representación Z_L(b) = Tr e^{−b(H_L+aL)} = Σ∣λ_i(b)∣^L (L par ≥ 4) y dos purezas iniciales S(n_0,b_0), T(2n_0,b_0) ≥ 1−u_0 con u_0 < 1/6, concluye fundamental único y γ_L > log(1/r)/b_0 ∀L par ≥ n_0. (2) Prop. co:purity: Y_n^s(b_{j+1})/Y_n^s(b_j)² ≥ 1−4x_j para j ≥ 5, n ∈ [M_j, 2M_j] |
| Conclusiones finales | Gap uniforme explícito; unicidad del fundamental; desigualdad local no estricta en límites subsecuenciales; (2) índice topológico −1 |
| Objetos finitos X_n | Anillos de longitud L (par) / cadenas abiertas de longitud impar; operador de transferencia espacial X_b (compacto, Hilbert–Schmidt) en L²(Ω_b, μ_b) de historias de Poisson; purezas S, T; escalas diádicas (n_j, b_j) con b_j = 2^j b_0 |
| Objeto límite | Listas espectrales infinitas de X_b; límite L → ∞ (liminf); estados ω por subsucesión diagonal |
| Modo de convergencia τ | Inducción diádica con defectos u_{j+1} = Cu_j² (doble exponencial); liminf; débil sobre observables locales |
| Estructura distinguida S_n | Paridad de L (representación de probabilidad espacial exige L par); costura y twists P, C; sectores I, O, N del operador espacial; campos de borde; (2) solapamiento c_j con la línea dominante (puede ser 0: la recurrencia divide solo por el viejo) |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 136 (81 + 55) |
| Operaciones encontradas | 1, 2, 3, 4, 5, 7, 9, 11, 13, 14 |
| Propiedades perdidas | Ninguna sin certificado; en el límite termodinámico se pierde la selección por borde (declarado) |
| Eslabones críticos | (1) gap-ratio: e^{−b_jγ_L} < r^{2^j} con b_j = 2^j b_0 ⇒ γ independiente de j (cerrado; C(1−3u_0) > 3 verificado en ambas filas de parámetros); (2) in:quadratic x_{j+1} = 10x_j² y per:G u_{j+1} = 6u_j² (constantes independientes de j); (2) fila 10: entrada numérica tomada de "[16, Cor 5.6] más una fila intermedia de su prueba" (verificar enunciado); Tasaki Thm 3 "with the subsequential interpretation specified in its End Matter, Equation (27)" (verificar) |

## D. Registro crítico (perímetro computacional, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | (1) L1672–1693, L1703–1723, L1899–1956, L2143–2167; (2) L980–1024 (in:table), L1420–1605 (apéndice A), L1899–1950 (apéndice B) |
| Propiedad P | Valores de 27 + 18 enteros y de las comparaciones racionales finales ("exact rational comparison gives"); tabla E_j, η_j (j = 2..5); E_0(72), E_0(120) < −aN |
| Forma disponible | Algoritmos enteros completamente especificados en el texto (Horner con empaquetado en 64 bits, cotas de desbordamiento verificadas, análisis de error riguroso en el texto: Frobenius < 2·10⁻¹⁰, colas de Poisson 2⁻¹¹⁶); archivos `verification/*.py`, `*.json` en el repositorio (fuera de `build/`), descargados y no ejecutados |
| Forma necesaria | Las mismas desigualdades con margen positivo; márgenes estrechos: 10⁻⁷ por enlace en el trial variacional, 0,0006 en S(60, 105/4) > 7/8, 8·10⁻⁷ frente a error 1,7·10⁻⁷ en c_0P_*(λ_0)² |
| Etiqueta ε | pre (datos) |
| Paso posterior que invoca P | Lemas thermal-inputs / trial-inputs → semillas seed60, seed2304 → bootstrap → Thm 1.1 |
| Certificado K | Procedimiento finito y reproducible; resultado numérico no verificado aquí |
| Certificado que faltaría | Reproducción en aritmética racional exacta (paso 7 candidato); "no floating-point eigenvalue estimate is a premise" (texto) |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción** en ambos. (1) 0 post sin certificado en 81; eslabón ∃∀ resuelto; 6 perímetros computacionales; 1 observación de redacción (orden cronológico de la traza, L603–606, cerrado por paridad de factores antisimétricos); 1 limitación declarada. (2) 0 post sin certificado en 55; 2 eslabones ∃∀ cerrados; perímetro = 268-1 (Cor 5.6 + fila intermedia) y Tasaki 2025; certificados numéricos remitidos a `verification/` |
| ¿Coincide con el veredicto conocido? | No hay veredicto externo (sin Lean; sin comentario de expertos localizado) |
| ¿Se obtuvo sin usar información externa? | Sí |
| Paso 6 | (1) Solo L par; condiciones periódicas; temperatura finita b_j ∝ L (no hay T → 0); límite termodinámico solo subsecuencial y local; el valor 0,0038 es de certificado, no de estimación; Prop. bootstrap no usa nada del modelo (exportable). (2) Un solo campo h = 3/5; longitudes impares ≥ 1921; no transfiere al gap periódico (la dirección es la inversa: 268-1 es la entrada); índice −1 solo para límites subsecuenciales; candidato a corolario no reclamado: gap para la cadena de campos opuestos en longitudes pares |

## Archivos
- fuentes: `fuentes/openai-math/src/268_1/ALL.tex`, `268_2/ALL.tex`, `PDF.txt`; `268_*/verification/` (inspección)
- informes: `controles/informes/oai-268-1-lector.md`, `oai-268-2-lector.md`; control: `control-oai-etapa4-2026.md`
