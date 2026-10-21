# FICHA DE CONTROL · CMZ-2024

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | CMZ-2024 |
| Tipo de control | **negativo moderno en ciego** (resultado base de la familia "explosión con fuerza suave", citado como "breakthrough" por Alpöge–Buckmaster–Coiculescu y usado por OpenAI; el lector no recibió esa información) |
| Prueba auditada | D. Córdoba, L. Martínez-Zoroa, *Finite time singularities of smooth solutions for the 2D incompressible porous media (IPM) equation with a smooth source*, arXiv:2410.22920v3 (13-02-2025), 54 pp. |
| Enunciado auditado | Teorema (p. 1) / Theorem 4.1: dato ρ₀ ∈ C_c^∞ y fuente F ∈ L^∞_t C^∞_x de soporte compacto tales que la única solución clásica en [0,1) cumple lim_{t→1} ‖ρ‖_{C¹} = ∞ |
| Longitud del texto | 4353 líneas extraídas |
| ¿Error conocido de antemano? | No; v3 con "minor corrections"; sin refutación conocida al 1-10-2026 |
| Fecha de la auditoría | 1-10-2026 |
| Lectores / tramos | 2 lectores (agentes) en ciego: tramo 1 (1–2200) 41 registros; tramo 2 (2150–4353) 49 registros; integrador con cotejo en PDF de las pp. 1–2, 12–14, 21, 33, 49, 51–52 y modelo numérico |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Lema 3.22 (paso inductivo de capas: solución p-capas → (p+1)-capas con las constantes absolutas de la Definición 3.8) |
| Conclusiones finales | §4: sucesión de capas bien definida; ρ = Σρ_l, F = ΣF_l resuelven IPM en [0,1); β_p → 0; F ∈ C^∞_x; ‖ρ(t_p)‖_{C¹} → ∞ |
| Objetos finitos X_n | Soluciones p-capas Σ_{l≤p}ρ_l; iteración finita de M = ⌈β_{p+1}^{−2}⌉ correcciones por capa; parámetros (N_p, β_p, k_p, K_p) |
| Objeto límite | ρ = Σ_p ρ_p, F = Σ_p F_p (sumas localmente finitas para t < 1); el instante t = 1 |
| Modo de convergencia τ | Igualdad eventual en t < 1 (número finito de capas activas); serie Σ‖F_l‖_{C^m} con mayorante geométrica para cada m; sucesión t_p → 1 |
| Estructura distinguida S_n | Origen x = 0 (soportes de las capas colapsan a 0); instante t = 1 (ventanas de activación anidadas) |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 90 |
| Operaciones encontradas | 1, 2, 4, 7, 8, 11, 12, 13, 14; continuidad de EDO respecto de parámetro para existencia |
| Propiedades perdidas | Ninguna sin certificado |
| Eslabones críticos | Umbral "N_p big enough" uniforme en el índice de capa (declarado en el enunciado del Lema 3.22: depende solo de β_p, β_{p+1}, k_{p+1}, f); constantes absolutas de la Def. 3.8 (1, 2, K₋, C̃ = 163/C₀); signo de C₀ (Lema 2.6) |

## D. Registro crítico (errata verificada, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | Lema 2.6, pp. 12–14: signo de C₀ = c^c_{0,0}(0,1) |
| Propiedad P | C₀ > 0, usada por toda la §3 (C̃ = 163/C₀, elección de ángulos del Lema 3.11) |
| Forma disponible | Integración por partes impresa con "+2∫ h₁h₂/\|h\|⁴ sin(h₁+h₂) g" (p. 13) y positividad de C_{K₁,K₂} probada para K₂ ≥ K₁ > 0 pero aplicada con K₁ = sinA+cosA ≥ K₂ = sinA−cosA |
| Forma necesaria | La integración por partes correcta da "−2∫ h₁h₂/\|h\|⁴ cos(h₁+h₂) g"; con Frullani el integrando angular es negativo; el producto de los dos signos es positivo |
| Etiqueta ε | post (constante del objeto límite N → ∞ de los núcleos) |
| Paso posterior que invoca P | Def. 3.8, Lemas 3.11–3.12, Remark 9, §3.3, §4 |
| Certificado K | Modelo del paso 7 (`cmz_c0_sign_check.py`): en polares el límite vale (2π/√2)∫₀^∞ J₁(√2R) dR = π > 0 exactamente; comprobado numéricamente (3.141593 para N ≥ 80) |
| Certificado que faltaría | Ninguno; corregir el signo y el sin/cos en la línea impresa y aplicar Frullani con valores absolutos |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** Una errata de signo intermedia verificada (conclusión correcta); 4 observaciones de redacción (transversalidad del tiempo de choque en Remark 9; enunciado del Lema 3.15 con N^j donde la prueba y el uso necesitan N^{j−i}; lim vs lim sup en §4; Theorem 4.1 escribe F ∈ C_c^∞ mientras p. 1 y Remark 1 dicen L^∞_t C^∞_x); 2 afirmaciones de la introducción sin prueba y sin uso (ρ(·,1) ∈ C^∞(R²∖0) ∩ C^α; "blow-up criteria" para ∫‖∇u‖_∞); 1 aclaración (ρ₀ como solución 0-capas, sin cálculo) |
| ¿Coincide con el veredicto conocido? | Sí en lo esencial: el artículo es la base aceptada de la familia; no hay refutación |
| ¿Se obtuvo sin usar información externa? | Sí; los autores son reconocibles, la ceguera es relativa |
| Lección | El lector del tramo 2 clasificó como eslabón ∃∀ no escrito la frase "depending only on p, …"; en el PDF es "depending only on β_p, β_{p+1}, …": la β se pierde en la extracción. Añadido al paso 1: toda dependencia en el índice de iteración se coteja en el PDF antes de clasificarla |
| Paso 6 | F ∈ L^∞_t C^∞_x por series orden por orden (∀m ∃C_m): ninguna clase de Denjoy–Carleman se sigue; la fuerza tiene saltos temporales acumulándose en t = 1 (rampa (52)), declarado por los autores en Remark 1; la solución en t = 1 no se construye (limitación de alcance) |

## Archivos
- texto: `fuentes/arxiv-2410.22920.pdf`, `.txt`, `-raw.txt`; páginas renderizadas `controles/fuentes/cmz-p/`
- informes íntegros: `controles/informes/cmz-2024-tramo1.md`, `cmz-2024-tramo2.md`, `cmz-2024-integrador.md`
- modelo: `controles/cmz_c0_sign_check.py`, `salida-cmz-c0-sign.txt`
