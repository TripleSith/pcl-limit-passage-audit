# Candidatos para los próximos controles del procedimiento

Fecha: 26 de septiembre de 2026. Criterio de selección: relevancia, refutación pública que
identifique el paso (cuando exista), tamaño manejable, error de tipo límite cuando el objetivo es
un control positivo, y al menos un caso donde el error conocido NO es de tipo límite, para medir
que el procedimiento no produce falsas objeciones. Ese último tipo es el más informativo: es la
"posibilidad de negativo" sobre una prueba falsa.

Regla fija: la auditoría se hace ANTES de leer la refutación, y la ficha dice si coincidió.

---

## Tabla resumen

| # | ID | Prueba | Refutación conocida | Tipo de test | Veredicto esperado del PCL | Tamaño | Prioridad |
|---|---|---|---|---|---|---|---|
| 1 | LEBESGUE-1905 | Lebesgue, "las proyecciones de borelianos son borelianas" (1905) | Sí: Suslin 1916–17; error = suponer que la proyección conmuta con la intersección decreciente | Positivo histórico, límite de conjuntos (operación 7 del catálogo, en versión conjuntista) | Objeción en el paso de conmutación proyección/intersección | 1–2 páginas | Alta, inmediata |
| 2 | OTELBAEV-2013 | Otelbaev, existencia de soluciones fuertes de NS (Mat. Zh., 2013, ~100 pp., ruso; traducción parcial en GitHub) | Sí: Montgomery-Smith y Tao, 2014; contraejemplo al Teorema 6.1 (abstracto); el autor reconoce que (6.34), p. 56, es falsa y la Prop. 6.3 no está probada | **Especificidad**: el error es una desigualdad abstracta falsa, probablemente no de tipo límite | "Sin objeción de límite" en la sección abstracta (verdadero negativo) o, si aparece una uniformidad ∃∀ escondida en (6.34), objeción; cualquiera de los dos es un dato | Auditar solo §6 (Teorema 6.1 → Prop. 6.3 → (6.34)), ~10–15 pp. | Alta |
| 3 | RI-2026 | Myong-Hwan Ri, arXiv:2601.15685 (22-01-2026), "Global regularity for the Navier–Stokes equations with application to global solvability for the Euler equations": toda solución de Leray–Hopf en d ≥ 3 con dato en H^s es globalmente regular; método: espacio supercrítico con peso logarítmico inverso en frecuencia y estimaciones de energía de la parte de alta frecuencia | No pública (a 26-09-2026). Si el enunciado cubre el caso forzado, la construcción de OpenAI lo contradice (condicional); si solo el no forzado, es el problema de Clay A/B sin refutación | **Ciego** (candidato sin veredicto previo). El método es terreno de uniformidades en frecuencia (∃N ∀ frecuencias) y de límites de truncamiento: exactamente las operaciones 2, 3 y 13 | Desconocido. Si el PCL encuentra una objeción, hay que verificarla independientemente antes de decir nada | Verificar páginas cuando arXiv responda (estimado 20–40) | Alta: es el único candidato donde el procedimiento puede aportar algo nuevo |
| 4 | RAMM-2018 | A. G. Ramm, "Solution of the Navier–Stokes problem", Appl. Math. Lett. 87 (2019) 160–164, y "Navier–Stokes equations paradox" (Rep. Math. Phys. 2021): con datos que cumplen ciertas condiciones y fuerza nula, la velocidad inicial debe ser cero | Parcial: la reseña zbMATH Zbl 07026037 afirma que la prueba es incorrecta (una integral diverge); el autor responde que en sentido de distribuciones no diverge. No hay rebatimiento formal publicado; la comunidad no acepta el resultado | Positivo moderno probable, de tipo límite: el argumento pasa por una desigualdad integral y un límite t → ∞ (o una transformada) donde un intercambio o una integral divergente decide todo | Objeción en el paso de la integral / el límite; el PCL debe decir si la justificación "en sentido de distribuciones" es un certificado o no | 5 páginas (AML) + ~10 (RMP) | Media-alta |
| 5 | KULIK-2026 | Dean Kulik, Zenodo, febrero de 2026: "la viscosidad positiva garantiza regularidad global" | Sí, por contraejemplo (OpenAI, condicional): el propio autor retiró la afirmación en septiembre de 2026 sin identificar el paso erróneo | **Refutación sin paso identificado**: ¿puede el PCL localizar el paso que el contraejemplo solo implica? | Objeción en algún paso; si el texto no tiene estructura de prueba (lemas, límites), el PCL debe decir "no auditable" y eso también es un dato | Desconocido; texto no académico | Media-baja: riesgo de que no haya prueba que auditar |

---

## Detalle por candidato

### 1. LEBESGUE-1905
- **Enunciado**: en su memoria de 1905 sobre funciones representables analíticamente, Lebesgue
  afirma que la proyección sobre la recta de un conjunto boreliano del plano es boreliana.
- **Error conocido**: supone que la proyección conmuta con el límite de una sucesión decreciente
  de conjuntos: π(∩ A_n) = ∩ π(A_n). Es falso en general (la inclusión ⊂ vale; la igualdad no).
- **Quién lo encontró**: Mijaíl Suslin, 1916–17, y de ahí nacieron los conjuntos analíticos y la
  teoría descriptiva de conjuntos. Lebesgue lo reconoció después: "una demostración simple, corta,
  pero falsa; un error fecundo".
- **Por qué es buen control**: es la operación 7 del catálogo (intercambio de una operación con un
  límite) en su forma conjuntista, con un contraejemplo de una línea (A_n = {(x,y): y ≥ n}·…) y sin
  ninguna otra dificultad técnica. Extiende el catálogo a límites de conjuntos.
- **Veredicto esperado**: objeción en el registro "π(∩A_n) = ∩π(A_n)", propiedad "pertenecer a la
  proyección" invocada sobre el objeto límite ∩A_n sin certificado; certificado que faltaría:
  compacidad de las secciones (con secciones compactas la igualdad sí vale, y ése es exactamente
  el teorema correcto).
- **Fuentes**: Lebesgue 1905 (J. Math. Pures Appl.); Suslin 1917 (C. R. Acad. Sci. Paris 164);
  Kechris, *Classical Descriptive Set Theory*, §14; Encyclopedia of Mathematics, "Suslin theorem".

### 2. OTELBAEV-2013
- **Enunciado**: existencia global de soluciones fuertes de NS periódico, vía un teorema abstracto
  (Teorema 6.1) sobre ecuaciones u + L(u,u) = f en un espacio de Hilbert con un operador A y una
  no linealidad L con ciertas cotas.
- **Error conocido**: Montgomery-Smith construyó un contraejemplo al Teorema 6.1: u como suma de
  autofunciones con f_n = u_n para n ≤ 50 y f_n = u_n + 2^{−n/2} u_{n−1}² para 50 < n ≤ N; ‖A^θ u‖ y
  ‖u + L(u,u)‖ quedan acotadas mientras ‖u‖ es arbitrariamente grande. Otelbaev reconoció que la
  desigualdad (6.34), p. 56, es incorrecta y por tanto la Proposición 6.3 no está probada; intentó
  un axioma adicional que tampoco funcionó.
- **Por qué es buen control**: es el test de especificidad. La desigualdad falsa parece un error de
  estimación abstracta, no de límite. Si el PCL, aplicado a §6 sin leer el contraejemplo, dice "sin
  objeción de límite en esta sección; el error, si existe, no es de este tipo", es un verdadero
  negativo y prueba que el método no inventa objeciones. Si en cambio (6.34) esconde una
  uniformidad ∃∀ sobre los modos (cosa que el contraejemplo, que juega con n → ∞, sugiere), el PCL
  la marcaría, y también sería un dato.
- **Riesgo**: el texto está en ruso; la traducción pública cubre solo resumen, introducción y
  enunciado principal. Habrá que traducir §6 (10–15 páginas) o trabajar sobre la versión rusa con
  ayuda. Es el único costo real.
- **Fuentes**: Otelbaev, Mat. Zh. 13 (2013) no. 4; traducción parcial: github.com/myw/navier_stokes_translate;
  Nature News, feb. 2014; Math.SE 634890 (contraejemplo); The Aperiodical, jun. 2014.

### 3. RI-2026
- **Enunciado**: toda solución débil de Leray–Hopf de NS en R^d, d ≥ 3, con dato en H^s, s ≥ d/2 − 1,
  está en L^∞(0,∞; H^s) y es globalmente regular. Sería la solución del problema de Clay (A/B).
- **Método declarado**: un espacio supercrítico con peso logarítmico inverso "disperso" en
  frecuencia, y estimaciones de energía de las partes de alta frecuencia con la norma supercrítica
  como factor en las cotas.
- **Por qué es buen candidato**: es una prueba corta y reciente, sin refutación pública, cuyo método
  vive en el terreno del procedimiento: descomposición en frecuencias (operación 2/11), control de
  colas de alta frecuencia (operación 3: límite doble en tiempo y en frecuencia de corte), y una
  afirmación de uniformidad que necesariamente aparece al pasar de cada bloque de frecuencia a
  todos a la vez (operación 13, ∃C ∀ bloques). Es el candidato donde el PCL puede producir algo
  nuevo: una objeción concreta y verificable, o un "sin objeciones de límite" que obligue a buscar
  el problema en otro lado.
- **Reglas especiales**: si aparece una objeción, se verifica independientemente y se redacta con
  los cuatro datos antes de comunicar nada; no se publica ni se escribe al autor sin esa
  verificación. Si el enunciado cubre el caso forzado, anotar que la construcción de OpenAI lo
  contradice condicionalmente.
- **Pendiente**: descargar el PDF (arXiv no respondió el 26-09 por DNS), confirmar páginas, versión y
  si hay comentarios de retirada.

### 4. RAMM-2018
- **Enunciado**: (a) "Solution of the Navier–Stokes problem" (AML 2019): estimación a priori nueva y
  existencia-unicidad global en R³; (b) "paradoja": con datos regulares y fuerza nula, la velocidad
  inicial debe ser cero, luego el problema "no tiene solución para todo t".
- **Estado**: publicado en revistas; la reseña de zbMATH (Zbl 07026037) dice que la prueba es
  incorrecta porque una integral diverge; el autor replica que "en sentido de distribuciones" no.
  No hay rebatimiento formal; el resultado no es aceptado.
- **Por qué es buen candidato**: es corto (5 páginas), publicado, y el punto en disputa es
  exactamente un registro del procedimiento: una integral cuyo valor se toma por un límite
  (distribucional) sin certificado de que ese límite coincida con el que la desigualdad necesita.
  El PCL tiene que decidir si "en sentido de distribuciones" es un certificado válido para el paso
  siguiente o un cambio de topología τ que rompe la cadena.
- **Riesgo**: el autor discute públicamente con sus críticos; hay que mantener el tono estrictamente
  técnico y no escribirle. Solo auditoría interna.
- **Fuentes**: Ramm, Appl. Math. Lett. 87 (2019) 160–164; Ramm, Rep. Math. Phys. (2021) "Navier–Stokes
  equations paradox"; Ramm, Axioms (2021) "Comments on the Navier–Stokes problem" (respuesta a la
  reseña); zbMATH Zbl 07026037.

### 5. KULIK-2026
- **Enunciado**: viscosidad positiva ⇒ regularidad global (Zenodo, febrero de 2026).
- **Estado**: retirado por el autor el 10-09-2026 ("That claim is retracted") tras la construcción de
  OpenAI, sin identificar el paso erróneo; reconoce que faltaban condiciones sobre la fuerza.
- **Por qué está en la lista**: es el único caso de "refutación por contraejemplo sin paso
  identificado". Si el texto tiene estructura de prueba, el PCL debería encontrar el paso; si no la
  tiene, el PCL debe decir "no auditable", y esa es también una salida legítima del procedimiento
  que conviene documentar una vez.
- **Riesgo**: alto de que no haya prueba formal; en ese caso se cierra en una hora con veredicto
  "no auditable" y se pasa a la reserva.

---

## Reservas (por si alguno de los cinco falla)
- **SMITH-2006**: Penny Smith, "Immortal smooth solution of the 3D Navier–Stokes system", arXiv
  math/0609740, retirado el 8-10-2006 por "a serious flaw"; el fallo estaba en la aplicación de un
  resultado previo. Los detalles del error no están documentados públicamente: sirve como auditoría
  ciega, no como control.
- **arXiv:0711.2453** (2007), "Global regularity for the 3D Navier–Stokes and the 3D Euler
  equations", retirado por "a serious error in the proof". Autor y paso por confirmar cuando arXiv
  responda.
- **MOCHIZUKI / SCHOLZE–STIX (abc)**: la objeción al Corolario 3.12 es una pérdida de estructura bajo
  identificación de copias isomorfas, no un límite. Fuera del catálogo actual y fuera de escala
  (cientos de páginas, disputa abierta). Solo como comentario sobre el alcance del método.

---

## Orden propuesto
1. LEBESGUE-1905 (una tarde; segundo control positivo histórico; extiende el catálogo).
2. OTELBAEV-2013, sección 6 (test de especificidad; requiere traducir 10–15 páginas).
3. RI-2026 (auditoría ciega; el candidato con posibilidad de aporte real).
4. RAMM-2018 (positivo moderno probable; corto).
5. KULIK-2026 (una hora; probablemente "no auditable").

Con 1, 2 y 4 hechos, el procedimiento tendría: dos controles negativos de distinto tipo (OpenAI:
prueba correcta; Otelbaev: prueba falsa por otra causa), tres positivos (Cauchy, Lebesgue, Ramm) y
una auditoría ciega (Ri). Eso es una tabla de validación que un lector escéptico puede evaluar.


## Ronda 4 (1-10-2026): negativos modernos de la familia "explosion con fuerza"

| Id | Texto | Estado conocido (no revelado a los lectores) | Tramos |
|---|---|---|---|
| CMZ-2024 | Cordoba, Martinez-Zoroa, arXiv:2410.22920v3 (13-02-2025), 54 pp. | Resultado base citado como "breakthrough" por ABC y por OpenAI; v3 con "minor corrections"; sin referencia de revista en arXiv al 1-10-2026 | 2 (1-2200; 2150-4353) |
| PALASEK-2026 | Palasek, arXiv:2605.13827v1 (13-05-2026), 20 pp., modelo de capas | Preprint vivo, sin estatus conocido | 1 |
| ABC-2026 | Alpoge, Buckmaster, Coiculescu, arXiv:2609.16470v1 (15-09-2026), 57 pp. | Preprint; comentario de arXiv: "LLM-assisted and Lean formalized proof" | 2 (1-2050; 2000-4001) |

Informes en `controles/informes/{cmz-2024-tramo1,cmz-2024-tramo2,palasek-2026-lector,abc-2026-tramo1,abc-2026-tramo2}.md`.
El de Buckmaster-Alpoge sobre Euler (agosto 2026) no esta en arXiv al 1-10-2026.
