# FICHA DE CONTROL · OAI-154 (cuatro manuscritos)

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OAI-154-1 … 154-4 |
| Tipo de control | **negativo moderno en ciego** sobre manuscritos generados por un modelo (openai/math, familia 154 "Pointwise multiple ergodic averages for mixing transformations"; sin Lean; sin corrección ni retiro al 15-10) |
| Pruebas auditadas | (1) *Pointwise Multiple Ergodic Averages for Mixing Transformations* (4-10, 1852 líneas tras corregir la descarga); (2) *Pointwise convergence of fourfold ergodic averages for mixing transformations* (4-10, 2802); (3) *Triple ergodic averages with distinct integer slopes* (4-10, 3623); (4) *Pointwise convergence of triple ergodic averages for mixing transformations* (4-10, 5355) |
| Enunciados auditados | Thm 1.1 en cada uno: para T mezclante (orden 2, conjuntos, sin tasa) y f_j acotadas, los promedios A_N = N⁻¹Σ f_1(T^{k}x)⋯f_n(T^{nk}x) (o con pendientes enteras distintas en (3)) convergen c.t.p. a ∏∫f_j, por todos los enteros N |
| ¿Error conocido de antemano? | No. Contexto: convergencia puntual de promedios múltiples es un problema abierto clásico (Bourgain para dos términos; Furstenberg); la familia reduce todo a una estimación local uniforme que a su vez es "proof by reference" al manuscrito del L³ de la transformada de Hilbert trilineal [H] (familia 086) |
| Fecha de la auditoría | 15-10-2026 |
| Lectores | (1) 1 lector, 67 registros; (2) 1 lector, 101; (3) 2 tramos, 65 + 75; (4) 2 tramos, 63 + 72. Total 443. Integrador: cotejo interno (compañeros de la colección), sin cotejo de [H] (pendiente: etapa 2) |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | (3) Thm 2.2 / (4) Thm 3.2: estimación local con variación en profundidad, constante independiente del retículo, árbol, rango de profundidades, núcleos y particiones W_j; (1) correlación no nula de soporte mínimo k ≥ 4 sobre un canal saturado (eq:role-correlation) y la contradicción de §6; (2) Prop A.1 ("the sole analytic input to the local-to-orbit argument") |
| Conclusiones finales | Convergencia c.t.p. por todos los N; conjunto nulo dependiente de la tupla (declarado); sin tasa; sin estandaridad del espacio |
| Objetos finitos X_n | Promedios suaves V_k^φ a escalas diádicas; segmentos finitos de órbita (transferencia de Calderón escrita completa); árboles finitos de celdas diádicas con horarios de entrada; detectores de soporte compacto |
| Objeto límite | Límite c.t.p. (por contradicción con selectores medibles y oscilación ∃C ∀w); leyes seleccionadas λ_Y por ultrafiltro (1); extensión saturada Y_* |
| Modo de convergencia τ | Oscilación en L¹ del máximo por bloques ⇒ Cauchy c.t.p. (Bourgain–Demeter por contradicción); subsucesiones ⌊c2^k⌋ con c racional + relleno determinista ∣A_N − A_n∣ ≤ 2(N−n)/N; L² (van der Corput) solo para identificar el límite |
| Estructura distinguida S_n | Perfiles con tres momentos nulos (clase Gevrey, no cuasianalítica por soporte compacto); pendientes (constantes no uniformes, declarado); W_j (número de cambios por horario); q ∈ (2,3) fijo "cerca de 2" |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 443 |
| Operaciones encontradas | 1, 2, 3, 4, 5, 7, 9, 11, 13, 14 |
| Propiedades perdidas | Ninguna sin certificado; lo que se pierde está declarado (sin desigualdad maximal, sin tasa, sin uniformidad en pendientes) |
| Eslabones críticos | Todos externos a la familia o internos a ella: [H §2 "Uniform local estimate"] enunciado "for some q ∈ (2,3)" y usado al q concreto de (7.1) ("its proof permits the choice required here"); [H §10.3]/[V §7.3] grados C, C_4, C_5, C_19 independientes de q; [V Lemma 6.1, Cor 6.2, Lemma 6.3] constantes sin factor en W_j ni en D_*; [MC Thm 1.1] mezcla de todo orden desde orden 2 (Rokhlin); [FourfoldCompanion Prop 2.2] estructura no ergódica; [HostKra Thm 1.1] en caso no ergódico |

## D. Registro crítico (perímetro de confianza, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | (4) L5207–5240 (eq:h-uniform-fixed); (3) L3398–3418 (eq:budget-hierarchy) |
| Propiedad P | sup_N C_N(q) < ∞ al único q elegido por max{C_19^H C_5^H, C_19 C_5}(q−2) < 1/8; grados fijados antes de q |
| Forma disponible | [H] enuncia la estimación uniforme "for some q ∈ (2,3)"; el texto afirma que la prueba de H permite elegir ese q |
| Forma necesaria | Validez al q de (7.1), con sup en N |
| Etiqueta ε | post |
| Paso posterior que invoca P | (h-retained-estimate) → (h-quality-gain) → Thm 3.2 → Prop 2.2 → Thm 1.1; sin ella la oscilación daría C(w)√w y la contradicción de Lema 2.3 no cierra |
| Certificado K | Cita a [H §2, §10] + Prop. de absorción normalizada; no reproducido; los lectores verificaron que las circularidades aparentes (C_N(q) usada para su propia cota; presupuestos definidos por su radio de truncación) están evitadas por el orden declarado |
| Certificado que faltaría | Cotejo en [H] (familia 086): enunciado de la estimación uniforme y de §10 "Order of the parameters" |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción** en los cuatro (0 post sin certificado en 443). Perímetro de confianza concentrado en [H] y en una decena de atribuciones "verificar enunciado" a compañeros; partes ergódicas verificadas línea a línea (oscilación → Cauchy; transferencia; identificación por mezcla; relleno racional); eslabones ∃∀ propios cerrados (constantes 5𝔪, (40/3)log₂(2D), 760, C_*; grafo de grado acotado en (1)); ~6 observaciones de redacción |
| ¿Coincide con el veredicto conocido? | No hay veredicto externo (sin Lean; sin comentario de expertos localizado) |
| ¿Se obtuvo sin usar información externa? | Sí |
| Paso 6 | Sin desigualdad maximal ni variacional para A_N (el método no produce operador maximal acotado); solo funciones acotadas (sin extensión a L^p); la mezcla entra una sola vez, sin tasa, para identificar el límite: la convergencia c.t.p. de los promedios suaves vale en todo sistema invertible (afirmado por los textos, no enunciado como teorema aparte); constantes no uniformes en pendientes; q fijo cerca de 2 sin cota L^p. Siguiente paso: auditar [H] (086), nodo raíz del grafo de dependencia |

## Archivos
- fuentes: `fuentes/openai-math/src/154_1/ALL.tex` (reconstruido con `sections/square.tex`), `154_2/`, `154_3/`, `154_4/`, `PDF.txt`
- informes: `controles/informes/oai-154-1-lector.md`, `oai-154-2-lector.md`, `oai-154-3-tramo1.md`, `-tramo2.md`, `oai-154-4-tramo1.md`, `-tramo2.md`; control: `control-oai-etapa4-2026.md`
