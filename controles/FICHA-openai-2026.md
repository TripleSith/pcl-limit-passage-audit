# FICHA DE CONTROL · OPENAI-2026

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OPENAI-2026 |
| Tipo de control | negativo (prueba sin objeciones de límite) |
| Prueba auditada | OpenAI, *Finite Time Blowup for Navier–Stokes*, 8-09-2026, https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf |
| Enunciado auditado | Teorema 1.1: para toda viscosidad existe una fuerza C_c^∞ y una solución suave con energía acotada cuya velocidad se hace no acotada en t = 1 |
| Longitud del texto | 166 páginas (11 637 líneas extraídas) |
| ¿Error conocido de antemano? | No. Evaluación de Clay abierta; Constantin–Ignatova–Vicol (arXiv:2609.20803) declaran no haber verificado la construcción |
| Fecha de la auditoría | 22–23-09-2026 |
| Lectores / tramos | 4 lectores (agentes) en paralelo; tramos: §4 / §5–6 / §7–9 / §10 + apéndices; 1 integrador |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Theorem 3.1: (i) potenciales y regularidad en el eje; (ii) regularidad unilateral lejos del origen; (iii) residuo plano y exterior exacto; (iv) crecimiento interior (3.6) |
| Conclusiones finales | f ∈ C_c^∞; u suave para t < 1; energía acotada; ‖u‖_∞ → ∞ a lo largo de (10.20); unicidad en cada [0,T] |
| Objetos finitos X_n | Sumas parciales de correcciones u^[j] (Sección 9); expansión de la base (Sección 5); campos para t < 1 |
| Objeto límite | u_loc (suma con cutoffs, Prop. 9.9); la fuerza f extendida por t = 1 (Lemma 10.3) |
| Modo de convergencia τ | Convergencia de cada derivada de orden fijo sobre compactos con q > 0; comparación con suma parcial fija cuando q → 0; límites unilaterales en t → 1 |
| Estructura distinguida S_n | Eje r = 0; punto singular (0,1) (q = 0); bordes de soporte y del anillo. Todos pesan cero en τ; todos tratados explícitamente en el texto |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | ≈185 (57 + 40 + 38 + 50) |
| Operaciones encontradas | 1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13 (todas salvo 9 y 10) |
| Propiedades perdidas | Integrales (9.10) (pre); uniformidad entre órdenes al extender por t = 1 (fuera de la cadena); analiticidad (nunca reclamada) |
| Eslabones críticos | 1: Lemma 9.8, pérdidas de derivadas independientes de la etapa (∃λ_m ∀j), hipótesis (5.30) del Lemma 5.4 |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | Lemma 5.4 (p. 57–59) y Lemma 9.8 (p. 113–114), ecuaciones (5.30), (9.17) |
| Propiedad P | Residuo plano en q = 0: O(q^N) para todo N |
| Forma disponible | ∀(m,N) ∃(C, entorno) para el residuo; ∃θ_m ∀j para las pérdidas (afirmada en 9.8) |
| Forma necesaria | Las mismas: el Lemma 5.4 solo necesita ∀∃ para la planitud y ∃∀ en j para las pérdidas |
| Etiqueta ε | post (la planitud se usa en Lemma 10.2 para extender la fuerza) |
| Paso posterior que invoca P | Lemma 10.2, cota (10.9) y límites de derivadas en t = 1 |
| Certificado K | Demostración directa: (5.36) por comparación con suma parcial J fija y cola (5.35). La uniformidad en j de Lemma 9.8 se verificó: S = ℓ² (no 2^ℓ) convierte los factores S^{b_{j,I}} en logaritmos; las pérdidas reales vienen de la regla de la cadena (9.19) y la fase, fijas por derivada |
| Certificado que faltaría | No aplica |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | Sin objeciones. 6 aclaraciones menores de redacción. Limitación de alcance: uniformidad entre órdenes (C^∞, nunca analítica) |
| ¿Coincide con el veredicto conocido? | No había veredicto previo. Consistente con CIV (que prueban la limitación por otra vía) y con Clay ("apparently settled", evaluación abierta) |
| ¿Se obtuvo sin usar refutación conocida? | No aplica |
| Subproducto | Teorema A: la fuerza no está en ninguna clase cuasianalítica en (0,1) (condicional a CIV Cor. 2.3). Pregunta abierta: Gevrey. Nota de 5 páginas publicada (Zenodo 22925482) y enviada a CIV |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | Sí |
| Entrada con certificado | Z_j = 2^{−j} q^j cos(q^{−1}): pérdida por derivada independiente de j |
| Entrada sin certificado | μ_j = j²/100: pérdida creciente con la etapa |
| Magnitud medida | Segunda derivada de la cola más allá de J = 10 en q_k = 2^{−k} |
| Resultado | A: → 0 (10^{−153} en k = 70). B: diverge desde k = 50 (10^{574} en k = 70); el límite es C¹ y no C² en el origen. Refuerzo: ejemplo U = Σχ(2^j q)q^j fuera de todo Gevrey |
| Script y salida | `modelo/lemma54_toy.py`, `modelo/salida.txt` |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | 2 días (auditoría + teorema + nota + 3 rondas de revisión) |
| Herramientas | pdftotext en dos modos; 4 agentes lectores; mpmath a 1200 dígitos; 3 rondas de revisión adversarial externa |

## H. Lecciones para el procedimiento
- La extracción de PDF pierde glifos y puede cambiar el veredicto de un eslabón (S = ℓ² vs 2^ℓ);
  conservar siempre el modo crudo y resolver ambigüedades con él.
- La primera "objeción" propuesta por otro sistema (el L^∞ "sin memoria de frontera") era una falsa
  alarma que el criterio pre/post descarta en el paso 2. El criterio evita perseguir frentes vacíos.
- Toda afirmación cuantitativa (tasas) que salga del modelo debe marcarse como "del modelo, no de la
  prueba": se cometió y corrigió una atribución indebida en revisión.
- Los "si y solo si" son sospechosos: se cometió y corrigió uno (tasa Gevrey).

## I. Archivos
- auditoría completa: `auditoria/RESUMEN.md` y tramos; `auditoria/lemma-9-8.md`
- modelo: `modelo/`
- teorema y nota: `teorema/obstruccion-cuasianalitica.md`, `nota/`
- fuentes: `fuentes/openai-navier-stokes.pdf`, `.txt`
