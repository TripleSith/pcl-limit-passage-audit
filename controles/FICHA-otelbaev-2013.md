# FICHA DE CONTROL · OTELBAEV-2013

## A. Identificación
| Campo | Valor |
|---|---|
| Identificador | OTELBAEV-2013 |
| Tipo de control | refutación conocida CON paso identificado, auditada en ciego; texto en ruso leído como imágenes; análisis funcional abstracto |
| Prueba auditada | M. Otelbaev, *Существование сильного решения уравнения Навье-Стокса*, Мат. журнал (Almaty) 13, № 4 (50), 2013, 5–104; sección 6, pp. 48–73 leídas (inicio de la sección antes de la 48, no leído) |
| Enunciado auditado | Teorema 6.1: estimación a priori ‖u⁰‖ ≤ C₁(1 + ‖f⁰‖ + ‖f⁰‖^l) con C₁, l independientes de la dimensión, bajo (У.1)–(У.4) y ‖A^θu⁰‖ ≤ C_θ |
| Longitud del texto | 54 páginas renderizadas (26 de la sección 6) |
| ¿Error conocido de antemano? | Sí: (6.34) p. 56 incorrecta ⇒ Утверждение 6.3 p. 54 no probada (nota del autor, 14-02-2014); contraejemplo de Montgomery-Smith al Teorema 6.1 (21-01-2014). **El lector no recibió esta información** |
| Fecha de la auditoría | 27-09-2026 |
| Lectores / tramos | 1 lector (agente) en ciego, 37 registros; integrador con cotejo de las pp. 54 y 56 |

## B. Preparación
| Campo | Valor |
|---|---|
| Interfaz | Утверждение 6.3 (ρ ≠ 0) dentro del Lema 6.10 (crecimiento estricto de ‖S(u)‖) |
| Conclusiones finales | Teorema 6.1 en dimensión finita → por proyectores P_N en Ĥ → Teorema 6.2 → sección 7 (Navier–Stokes) |
| Objetos finitos X_n | Espacios H^{(N)} = P_N Ĥ; el flujo u(ξ); los pasos del proceso iterativo |
| Objeto límite | Ĥ de dimensión infinita; la constante C₁ "para todo N"; el vector u_ε del Следствие 6.1 |
| Modo de convergencia τ | P_N → I fuertemente; ξ → ξ₁; ε → 0; series Σφ(r_{0j})δ_j² |
| Estructura distinguida S_n | La componente z ⊥ G_{λ₁} de S(u₁) (puede ser arbitrariamente pequeña); el índice espectral n → ∞ en el contraejemplo |

## C. Inventario
| Campo | Valor |
|---|---|
| Registros totales | 37 |
| Operaciones encontradas | 13 (constantes universales ∃C∀u, ∀N), continuación en ξ, compacidad (dim finita), proyectores, límites de series |
| Propiedades perdidas | Cota cuadrática en ‖z‖ (post, sin certificado); ≥ 12 registros de perímetro de confianza (lema 6.6, (У.2)–(У.3), lemas 6.1, 6.4, 6.7–6.9 fuera de las imágenes) |
| Eslabones críticos | 1: (6.34) |

## D. Registro crítico
| Campo | Valor |
|---|---|
| Ubicación | (6.34), p. 56; deducida de (6.33) "usando ‖A^{2θ}z‖ ≤ λ₂^{2θ}‖z‖, ‖M̂(u₁)‖ ≤ 1/(2Ĉ), P_{u₁}e = (1 − 1/(5Ĉ))e + M̂(u₁) y las desigualdades del lema 6.6" |
| Propiedad P | |⟨P_{u₁}M_{u₁}S(u₁), z⟩| ≤ (1/5)K̃(u₁)‖S(u₁)‖‖z‖² |
| Forma disponible | Los tres términos de (6.33) con las cotas citadas: orden ‖z‖ |
| Forma necesaria | Orden ‖z‖², con constante ≤ 1/5, para que (6.35) ≤ (4/5)‖z‖² contradiga ‖z‖²/r ≥ ‖z‖² |
| Etiqueta ε | post (se usa sobre toda la familia de u₁ y, vía proyectores, en dimensión infinita) |
| Paso posterior que invoca P | (6.35) → z = 0 → Утв. 6.3 → (6.28) → Lema 6.10 → Следствие 6.1 → (6.50)–(6.52) → Teorema 6.1 (dim finita) → Teorema 6.1 (Ĥ) → Teorema 6.2 → sección 7 |
| Certificado K | ∅; y el contraejemplo en ℓ₂ (‖u_n‖ = n√2 → ∞ con f_n = 0) muestra que el Teorema 6.1 es falso: no hay reparación local |
| Certificado que faltaría | Cotas de M̂(u₁) y del término con L proporcionales a ‖z‖; el texto da cotas uniformes |

## E. Veredicto
| Campo | Valor |
|---|---|
| Veredicto del procedimiento | **Objeción** en (6.34): constante universal afirmada sin certificado, con la potencia de ‖z‖ equivocada. Secundarios: dirección invertida de "‖z‖²/r > √2‖z‖²" en p. 57 (reparable), paréntesis de p. 59 incompatible con la línea anterior, límite del caso (ii) en p. 67 tomado sobre los puntos equivocados del flujo (reparable en dimensión finita), P_{u₁}e con "=" donde debe ser "≥", errata de signo en L_P (p. 72) |
| ¿Coincide con el veredicto conocido? | **Sí, exactamente**: el registro más dudoso del lector es (6.34), p. 56, y su cadena pasa por la Утверждение 6.3, p. 54, que es lo que el autor declaró no probado |
| ¿Se obtuvo sin usar la refutación conocida? | Sí |
| Subproducto | Tercera coincidencia exacta en ciego; primera sobre imágenes y en ruso; muestra que "desigualdad abstracta de constantes" cae dentro del catálogo (operación 13) cuando la constante se afirma para una familia infinita |

## F. Modelo de entrada y salida
| Campo | Valor |
|---|---|
| ¿Se construyó? | No hizo falta: el contraejemplo publicado de Montgomery-Smith es el modelo (para cada n, u_n cumple las hipótesis con f_n = 0; ‖u_n‖ = n√2 no acotado). Se conserva su PDF e imagen |

## G. Esfuerzo
| Campo | Valor |
|---|---|
| Tiempo total | ~40 min de agente (54 imágenes); 20 min de verificación sobre dos páginas |
| Herramientas | PyMuPDF para renderizar; lectura de imágenes por el modelo |

## H. Lecciones para el procedimiento
- El procedimiento funciona sobre imágenes de páginas cuando la extracción de texto falla; el costo
  es mayor pero el registro es el mismo. Renderizar siempre la sección completa (aquí faltó el
  inicio de la 6: enunciado y condiciones).
- Las desigualdades con "constante universal" en pruebas por proceso iterativo deben registrarse
  con la potencia de la cantidad pequeña que controlan: el test es "¿la cota citada es uniforme o
  proporcional a la cantidad?". Uniforme ⇒ orden 1; proporcional ⇒ orden 2. Aquí decide todo.
- Un contraejemplo publicado a un teorema abstracto es el mejor modelo de entrada y salida posible:
  conviene reproducirlo en el catálogo de modelos.
- No fiarse de los rangos de páginas que da un informe de IA (Gemini dio 48–101 para la sección 6;
  es antes-de-48 a 73).

## I. Archivos
- auditoría: `controles/control-ciego-otelbaev-2013.md`
- informe íntegro del lector: `controles/informes/otelbaev-2013-seccion6-lector.md`
- fuentes: `controles/fuentes/otelbaev-2013-ru.pdf`, `otelbaev-p/*.png`, `otelbaev-counterexample-montgomery-smith.pdf`, `otelbaev-translation-github-article-0.1.pdf`
