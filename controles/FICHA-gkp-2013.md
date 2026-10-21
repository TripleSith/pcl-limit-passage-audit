# FICHA DE CONTROL · GKP-2013

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | GKP-2013 |
| Tipo de control | **negativo moderno en ciego** (prueba arbitrada, aceptada como correcta; el lector no recibió esa información) |
| Prueba auditada | I. Gallagher, G. S. Koch, F. Planchon, *A profile decomposition approach to the L^∞_t(L³_x) Navier–Stokes regularity criterion*, arXiv:1012.0145v3; Math. Ann. 355 (2013) |
| Enunciado auditado | Teorema 4 (criterio ESS vía perfiles) y sus versiones en Besov (Teoremas 5, 6, 9) |
| Longitud del texto | ~40 páginas (2143 líneas extraídas) |
| ¿Error conocido de antemano? | No hay error conocido; el artículo está publicado y citado |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector (agente) en ciego, 56 registros; integrador con lectura del pasaje señalado |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Teorema 3 (cotas uniformes hasta el tiempo de vida mínimo) y Claim 3.3 (superaditividad asintótica) |
| Conclusiones finales | Teorema 4: L^∞_t L³_x ⇒ no explosión; Teoremas 5, 6, 9 |
| Objetos finitos X_n | Sucesión u_{0,n} de datos críticos; perfiles φ^j; soluciones U_j = NS(φ^j) reescaladas Λ_{j,n} |
| Objeto límite | Perfiles (límites débiles), restos ψ_n^J, r_n^J; límites iterados lim_J limsup_n |
| Modo de convergencia τ | Débil en L³ y Besov; fuerte en B^{s_p}_{p,p}; subsucesiones diagonales; n → ∞ a J fijo, luego J → ∞ |
| Estructura distinguida S_n | Escalas λ_{j,n} → 0/∞ y núcleos x_{j,n}; el perfil de vida más corta; tiempos t_n |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 56 |
| Operaciones encontradas | 1, 2, 7, 8, 9, 11, 13; límites iterados |
| Propiedades perdidas | Ninguna sin certificado |
| Eslabones críticos | (3.9): sup_{J, n ≥ N(J)} ‖r̃_n^J‖_{B^1_{3/2,∞}} < ∞, certificado por analogía |

## D. Registro crítico (observación de redacción, no objeción)
| Campo | Valor |
|---|---|
| Ubicación | (3.9), líneas 1735–1791 |
| Propiedad P | Cota uniforme en J y n del resto r̃_n^J en B^1_{3/2,∞} |
| Forma disponible | (3.8) y Lema 3.2: cotas y casi-ortogonalidad en la sucesión de tiempos t_n |
| Forma necesaria | Las mismas, uniformes en τ ∈ (0, t_n] (lo pide (3.10)) |
| Etiqueta ε | post |
| Paso posterior que invoca P | Claim 3.3 → Teorema 6 → Teorema 4 |
| Certificado K | Presente en el artículo aunque no escrito en este paso: compacidad en L³ de las trayectorias de los perfiles (continuidad + Teorema 8; tiempos lejos de la explosión) + argumento de densidad del Lema 3.2 con red finita |
| Certificado que faltaría | Ninguno nuevo: solo explicitar la uniformización en τ |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Sin objeción.** Una observación de redacción ((3.9), certificado por analogía); tres menores (factor 2 en (3.6); subsucesión dependiente de ε; índice 20/3 vs 10) |
| ¿Coincide con el veredicto conocido? | Sí: el artículo es correcto |
| ¿Se obtuvo sin usar información externa? | Sí, con la salvedad de que los autores son reconocibles |
| Subproducto | Primera medida de falsos positivos: 0 objeciones en una prueba correcta con 56 registros de límite |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | No procede; la observación es de uniformidad en τ, verificada por lectura (Σ‖φ^j‖³ < ∞ no implica Σ‖φ^j‖ < ∞: ‖φ^j‖ = j^{−1/2}) |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | ~10 min de agente; 20 min de verificación |
| Herramientas | pdftotext en dos modos |

## H. Lecciones para el procedimiento
- Añadir al paso 5 una salida intermedia entre "objeción" e "inocuo": **observación de redacción**,
  para un registro post cuyo certificado existe en el texto pero se invoca por analogía ("as in the
  proof of Lemma X") sin escribir el paso que cambia (aquí: de una sucesión de tiempos a un supremo).
  No es objeción porque el cuarto dato (ausencia de certificado) no se cumple.
- Los registros "depende de [cita externa]" deben contarse aparte: son el perímetro de confianza de
  la auditoría, no hallazgos.
- Un negativo moderno debe elegirse por su corrección y su densidad de límites, no por su tema;
  este tiene los mismos objetos (perfiles, ESS, L³) que Xiong–Zhang, lo que permite comparar
  directamente cómo trata cada texto el paso "norma sobre conjuntos que se contraen".

## I. Archivos
- auditoría: `controles/control-negativo-gkp-2013.md`
- informe íntegro del lector: `controles/informes/gkp-2010-lector.md`
- fuentes: `controles/fuentes/gallagher-koch-planchon-2010-arxiv-1012.0145.pdf`, `.txt`, `-raw.txt`
