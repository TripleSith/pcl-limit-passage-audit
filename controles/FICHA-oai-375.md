# FICHA DE CONTROL · OAI-375

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OAI-375 |
| Tipo de control | **negativo moderno en ciego** sobre manuscrito generado por un modelo (openai/math, familia 375; sin Lean) |
| Prueba auditada | OpenAI, *A positive resolution of De Giorgi's conjecture in dimension eight*, 26-09-2026, 97 pp. |
| Enunciado auditado | Thm 1.1 (De Giorgi en ℝ⁸ sin hipótesis de límite); Thm 1.2 (soluciones estables en ℝ⁷ son ±1 o heteroclínicas planas, sin cota de energía); Thm 1.3 (rigidez estable con densidad finita, 4 ≤ n ≤ 7) |
| Longitud del texto | 7379 líneas de fuente LaTeX |
| ¿Error conocido de antemano? | No; es el salto más grande de la etapa (la literatura describía 5 ≤ n ≤ 7 como fuera de alcance incluso con densidad acotada); un issue no verificado en formal-conjectures |
| Fecha de la auditoría | 8-10-2026 |
| Lectores / tramos | 3 lectores en ciego: tramo 1 (1–2718) 101 registros; tramo 2 (2650–5251) 74; tramo 3 (5200–7379) 84; integrador con cotejo de FSS (arXiv:2509.02739v1), Wang 2017 (1401.6480), Wang–Wei 2019 (1810.09599) |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Thm 1.2 (`thm:stable`); dentro: Thm 1.3 + Cor. 6.6 (constantes de clase) como puente a la Parte III; Prop. 9.1 (M1) como salida de §9; contradicción (R8) de §10 |
| Conclusiones finales | Thm 1.1 vía Parte I (Alberti–Ambrosio–Cabré, Jerison–Monneau, Savin, Wang); Thm 1.2 por casos; Apéndice A (compatibilidad con DPKW en ℝ⁹) |
| Objetos finitos X_n | Blow-down u(x/ε) (Parte I); defectos normalizados; ventanas de densidad; capas diádicas s_j = 2^jR; cortes B |
| Objeto límite | Parte I: borde minimizante E con cono dirigido; Partes II–IV: ninguno (contradicción con estimaciones uniformes; orden B→∞ a R fijo, luego R→∞) |
| Modo de convergencia τ | L¹_loc + Γ-convergencia (Parte I); C^k_loc por compacidad por contradicción; series diádicas |
| Estructura distinguida S_n | Dirección e₈ con ∂₈u > 0 (se pierde la estrictez en el blow-down); ceros singulares y conjunto malo X (solo por conteo N_R); collar de Z |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 259 |
| Operaciones encontradas | 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 13, 14 |
| Propiedades perdidas | Ninguna sin certificado; estrictez de ∂₈u > 0 perdida y recuperada por Sing C ⊂ {0} (dimensión 8) |
| Eslabones críticos | M_∞ < ∞ (declarado en Thm 1.3); (M1) ∃C∀R (cadena (L11)+(M2)+(M7) con orden de elecciones escrito); constantes sharp 32, 4, 1/(2√2) solo con tolerancias; margen numérico de §10 (3.34 < 3.44, .087853 < .100) |

## D. Registro crítico (perímetro de confianza, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | L1946–2000 (Lema 6.1(i)), L2685–2716 (Cor. 6.6), L1920–1925 |
| Propiedad P | Uniformidad en los centros malos y escasez r^{2−m}\|B₁(Z)∩B_r(y)\| → 0; constantes de clase; curvatura media O(r^{−2}) |
| Forma disponible | FSS Props 3.9–3.10 (modulo ω independiente de z ∈ Z), Prop 5.2 + Lema 5.1 (R^{3−n}\|B₁(Z)∩B_{3R/4}\| ≤ C H_{4R}(z)² → 0), Thm 3.2 (n ≤ 7, constantes de K_f, n); Wang–Wei Thm 1.1: \|H\| ≤ Cε(log\|log ε\|)² |
| Forma necesaria | Las mismas; para la curvatura, solo C_ι r^{−2+ι} |
| Etiqueta ε | post |
| Paso posterior que invoca P | L2184–2187, L2543–2545, L2742–2745, L3076–3083 |
| Certificado K | Presente en las referencias (cotejado); la curvatura "O(r^{−2})" es una sobreatribución inocua |
| Certificado que faltaría | Ninguno |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** 1 eslabón declarado; 5 observaciones de redacción (mayorantes de exhaución no escritos; caso K(d) acotado en Lema 7.3; etc.); 1 contabilidad de exponentes no exhibida ((7.11), fuera del objeto); perímetro de confianza cotejado |
| ¿Coincide con el veredicto conocido? | No hay veredicto externo |
| ¿Se obtuvo sin usar información externa? | Sí |
| Paso 6 | La dimensión entra en la Parte II solo vía FSS, y en la Parte IV solo en la comparación de coeficientes de §10: con las identidades del texto el margen cierra si y solo si m < 6.17 (cálculo del lector del tramo 3; pendiente de modelo propio), coherente con Pacard–Wei en dimensión 8. Nada se afirma del conjunto singular de v; sin tasa para K(R) |

## Archivos
- fuente: `fuentes/openai-math/src/375/ALL.tex`
- informes: `controles/informes/oai-375-tramo1.md`, `-tramo2.md`, `-tramo3.md`; literatura §C
- referencias cotejadas: `fuentes/refs/arxiv-2509.02739v1.pdf`, `arxiv-1401.6480.pdf`, `arxiv-1810.09599.pdf`
