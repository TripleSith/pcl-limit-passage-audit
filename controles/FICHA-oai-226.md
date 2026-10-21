# FICHA DE CONTROL · OAI-226

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OAI-226 |
| Tipo de control | **negativo moderno en ciego** sobre manuscrito generado por un modelo (openai/math, familia 226; sin Lean; no corregido ni retirado al 7-10) |
| Prueba auditada | OpenAI, *The curve scaling limit of half-plane double dimers*, 23-09-2026 |
| Enunciado auditado | Thm main: la colección de bucles del double-dimer en el semiplano Temperleyano (retículo cuadrado), transportada por F(z) = (z−i)/(z+i), es tirante cuando δ ↓ 0 en la topología de colecciones de curvas no parametrizadas y converge en ley a CLE₄ anidado, a lo largo de toda la malla, emparejando cada bucle macroscópico con multiplicidad uno |
| Longitud del texto | 2300 líneas de fuente LaTeX (≈ 35 pp.) |
| ¿Error conocido de antemano? | No. Contexto (`oai-etapa3-literatura.md` §B): Kenyon 2014 (observables), Dubédat 2019 (τ-funciones), Basok–Chelkak 2021 + Bai–Wan 2022 (eventos cilíndricos → CLE₄), Basok–Izyurov 2025 (nesting field; declaran abierta la convergencia de curvas "por falta de RSW") |
| Fecha de la auditoría | 9-10-2026 |
| Lectores / tramos | 1 lector en ciego (archivo completo), 85 registros; integrador con cotejo de Basok–Izyurov arXiv:2501.01574v1 (§2, Thm 4.2) y Basok–Chelkak arXiv:1809.00690v2 |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | (I) Prop localization (acoplamiento de Wilson con R independiente de δ) + Cor local-crossings + Prop local-opposite, que trasladan las dos estimaciones de rectángulo (Prop rectangle-crossings, Prop rectangle-short) a la ley del semiplano; (II) Thm cylindrical (externo: BI Thm 4.2(2)); Prop tightness |
| Conclusiones finales | Tirantez en S (colecciones interiores); convergencia en ley a CLE₄ anidado por toda la malla; bucles emparejados como curvas no parametrizadas con multiplicidad uno |
| Objetos finitos X_n | Rectángulos con esquina borrada, matriz de transferencia explícita (modos seno, Lema spectrum); árboles de Temperley / algoritmo de Wilson; registros binarios de punturas |
| Objeto límite | Colección límite en el disco cerrado (compacidad), luego en S; copia canónica de CLE₄ anidado acoplada por registros |
| Modo de convergencia τ | Métrica ρ sobre colecciones (ε-matchings; bucles de diámetro ≤ ε no emparejados); convergencia en ley; Skorokhod por subsucesión |
| Estructura distinguida S_n | Bucles microscópicos (peso nulo en ρ); contacto con ∂𝔻 y ∞ = F(∞); raíz que escapa por el borde; valores extremales de coordenadas (líneas test genéricas); pausas de parametrización |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 85 |
| Operaciones encontradas | 1, 2, 3, 4, 7, 8, 9, 11, 13, 14 |
| Propiedades perdidas | Bucles que colapsan a constantes y contacto macroscópico con el borde: el primero lo borra la topología a propósito; el segundo se hereda de CLE₄ (μ soportada en S), no de una estimación discreta |
| Eslabones críticos | Unicidad de la ley del semiplano para la exhaución por rectángulos con raíz en la esquina (BI §2 → Dubédat §5.4); Thm cylindrical (BI Thm 4.2(2) → Bai–Wan Cor 1.7); finitud macroscópica del ensamble anidado (BC); Lemma walk-attachment (p > 0 independiente de camino, malla y distancia al borde; Donsker + Portmanteau, esbozado); tres límites diagonales con trayectoria explícita |

## D. Registro crítico (perímetro de confianza, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | L264–284 (Thm cylindrical) y su uso en L1918, L1937, L1943; L1614–1618 (identificación del marginal del acoplamiento con la ley del semiplano) |
| Propiedad P | Convergencia en ley de la laminación reducida anidada relativa a punturas fijas; unicidad del límite local |
| Forma disponible | BI Thm 4.2(2), (4.17): convergencia uniforme en λ y en punturas en compactos; BI §2: ley única vía inversa de Kasteleyn que se anula en infinito [Dubédat §5.4] |
| Forma necesaria | La misma (punturas en centros de caras z_j^δ → z_j: cubierto por la uniformidad en compactos) |
| Etiqueta ε | post |
| Paso posterior que invoca P | Lemma visible-signatures → trace-identification → no-backtracking → Thm main |
| Certificado K | Presente en BI (cotejado); BI delega a Bai–Wan, Dubédat, Kenyon |
| Certificado que faltaría | Ninguno; una frase que diga que la exhaución por rectángulos con raíz en la esquina está cubierta por la unicidad de Dubédat §5.4 |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** 0 registros post sin certificado en 85; 3 perímetros con "verificar enunciado" (BI §2, BI Thm 4.2(2), BC p. 2788), los tres cotejados y coincidentes; 4 observaciones de redacción (rotación/reflexión "the same"; walk-attachment esbozado; nivel de grilla en no-backtracking; cinco "the same estimate"); 2 eslabones ∃∀ cerrados en el texto |
| ¿Coincide con el veredicto conocido? | No hay veredicto externo (sin Lean; sin comentario de expertos) |
| ¿Se obtuvo sin usar información externa? | Sí (lector); el integrador cotejó después |
| Paso 6 | Nada se afirma sobre bucles de diámetro ≤ ε (la métrica los ignora); sin tasas; solo semiplano Temperleyano con esta raíz (invariancia de escala 𝓛_δ = δ𝓛_1); el borde se controla por la ley límite, no discretamente; orientación y parametrización perdidas; convergencia en ley, no acoplada. Lo nuevo es la tirantez de curvas sin RSW y la identificación por acoplamiento con una copia canónica, no una caracterización de CLE₄ |

## Archivos
- fuente: `fuentes/openai-math/src/226/ALL.tex`, `PDF.txt`
- informe: `controles/informes/oai-226-lector.md`; literatura `oai-etapa3-literatura.md` §B; cotejo `oai-etapa1ter-cotejo-integrador.md` §F
- referencias cotejadas: `fuentes/refs/arxiv-2501.01574v1.pdf` (Basok–Izyurov), `arxiv-1809.00690v2.pdf` (Basok–Chelkak)
