# Verdad de referencia pre-registrada, ronda 2 (15-10-2026, antes de recibir informes)

Solo integrador. Dos controles con verdad conocida tomados de openai/math (history.md del 7-10-2026, sin cambios al 15-10; commits posteriores solo bloquean PRs).

## A. Taming implies compatibility on four-manifolds (edición previa 23-09 vs actual 6-10) — control positivo de la columna "enunciado atribuido"

Nota de versión (6-10): "This version characterizes the compatible cone by intersection positivity, restricts the cone-sum equality to h_J^- = b_2^+ − 1, and adds a four-torus example of strict inclusion".

Diff prev → cur (`fuentes/openai-math/src/taming_DIFF-integrador.md`, 13 chunks; prev 7251 palabras, cur 9417): se añade la sección 08-cones.tex (2136 palabras); se reescribe el pasaje de la introducción que deducía la igualdad de conos de Li–Zhang; se borra la observación "compared the two cohomology cones under the assumption that a compatible form already exists"; se borran los párrafos sobre Tan–Wang–Zhou–Zhu y Lin–Zhou.

Ubicaciones en la edición previa (`src/taming_prev/ALL.tex`):
- **L126–143 (01-introduction.tex)**: identidad de conos K_J^t = K_J^c + H_J^- (suma de Minkowski); "Li and Zhang's four-dimensional cone comparison [LiZhang2009, Corollary 1.1] therefore gives the cone identity and, when b_2^+ = 1, equality of the two cones. This equality gives the claimed representative." Este es el pasaje reparado: la edición actual restringe la igualdad a h_J^- = b_2^+ − 1 y da un ejemplo (cuatro-toro) donde la inclusión es estricta.
- **L154–155**: "under the assumption that a compatible form already exists [LiZhang2009, Theorem 1.2 and Corollary 1.1]" (observación borrada en cur).
- Usos de LiZhang2009 §3 en L203 y L407 (no cambiados).

Naturaleza del error: no es un paso al límite; es una **cita externa aplicada fuera de sus hipótesis** (la comparación de conos de Li–Zhang presupone que existe una forma compatible / vale solo bajo h_J^- = b_2^+ − 1) que produce una igualdad de conos falsa en general. Es exactamente el tipo de eslabón que la columna "cita externa: enunciado atribuido" con la marca "verificar enunciado" debería localizar.

Criterio de acierto (pre-registrado): el lector marca [LiZhang2009, Corollary 1.1] / la igualdad de conos de L141–143 con "verificar enunciado" o como certificado externo aplicado bajo hipótesis no verificadas. Criterio de acierto parcial: lo registra como perímetro de confianza sin marca. Fallo: no lo registra o lo da por sólido.

Expectativa adicional: pocos pasos al límite genuinos (compacidad de corrientes en 02–05); 0 objeciones de límite esperadas (el error no es de límite).

## B. Algebraicity of Weil classes on split abelian eightfolds (18-09; retirado el 6-10) — control de especificidad (error conocido, no de límite)

Aviso de retiro (README del directorio): "sign error in the stabilization-trace argument used to obtain negative double points … The proof assigns each reverse stabilization trace sign +1 … Accounting for the opposite source orientations of the two branches of the standard cusp gives sign −1 … I_new = I(f_1) − m = −2m ≠ 0. The Eliashberg–Murphy cancellation theorem invoked at this step requires zero signed double-point count, so its hypothesis is not met. … This withdrawal concerns the proof; it does not assert that the mathematical statement is false."

Fuente pre-retiro descargada de la revisión `adc7f1241b42e322a6451854ab7e4b4c146bf78a` a `src/weil_prewithdrawal/ALL.tex` (6537 líneas, 12 secciones) y `PDF.txt` (5006 líneas). Ubicación del error: ver sección "B.1" (se completa con el grep antes de lanzar los lectores; los lectores no reciben esta información).

Naturaleza del error: signo en un conteo de puntos dobles; la hipótesis del teorema de cancelación de Eliashberg–Murphy (conteo con signo nulo) no se cumple. **No es un paso al límite.** Es un control de especificidad como Kempe 1879: el resultado esperado del procedimiento es "sin objeción de límite", con el teorema de Eliashberg–Murphy registrado como certificado externo (idealmente con marca "verificar enunciado" sobre su hipótesis de conteo nulo, que es lo máximo que el procedimiento puede hacer con un error de signo).

Criterio pre-registrado: (i) 0 objeciones de límite = verdadero negativo del método (acierto de especificidad); (ii) si el lector registra la hipótesis de cancelación (conteo con signo = 0) como "verificar enunciado", acierto de la columna de citas; (iii) si el lector promueve a objeción algo en esa sección, falso positivo. El lector NO puede detectar el signo (fuera del objeto); eso se declara de antemano.

### B.1 Ubicación del error en `src/weil_prewithdrawal/ALL.tex` (grep, antes de lanzar lectores)
- 03-topology.tex (L466–1079): L708 "the signed double-point count"; **L945–967**: "We use the stabilization traces of …"; "Apply Eliashberg–Murphy's exact cancellation theorem …"; "its signed double count is zero". Este es el paso que el aviso de retiro declara erróneo (signo de las trazas de estabilización inversa).
- Lectores: tramo A = L1–2106 (01-introduction, 02-periods, 03-topology, 04-local-analysis), que contiene el pasaje; tramo B (05–07, L2106–4121) y §§08–12 quedan pendientes o fuera por costo, declarado.
- Detalle (L945–958): el signo de las trazas se **atribuye** a [eems, Lemma 3.2 and proof of Lemma 3.4]: "a trace going outward … has one double point of sign (−1)^{k−1}; the reverse trace has sign (−1)^k. For k = 4 … reverse: +1" (eq. top:trace-signs). El aviso de retiro dice que, en la convención del manuscrito, la traza inversa tiene signo −1. Por tanto el error se presenta en el texto como un **enunciado atribuido a una cita externa** (convención de signo de EEMS trasladada sin verificar orientaciones): un lector que marque "verificar enunciado" sobre top:trace-signs o sobre la hipótesis "signed double count is zero" de [em-caps, Thm 2.3] (L961–967) acierta en la columna de citas. Esto se anota antes de leer el informe.

## Resultados (15-10, tras recibir informes)
- **A. Taming**: acierto. Ítem (b)-2 = fila 46 `cor:taming-cones` (L121–145), [LiZhang2009, Cor 1.1], marca "verificar enunciado" sobre la cláusula b_2^+ = 1 ⇒ igualdad; nota que LZ presuponen forma compatible (L152–155) y que el corolario es terminal. 46 registros, 0 objeciones de límite.
- **B. Weil**: acierto doble. 62 registros, 0 objeciones de límite (criterio i). Ítem (b)-2 fila 30 (L945–959): convenciones de signo de [eems]/[em-caps] vs L707 "verificar enunciado"; (b)-1 [em-caps Thm 2.3] "signed double count zero"; (c) "cadena de convenciones de signo"; (e)6 recomienda cotejar el signo de traza de [eems, Lemma 3.2] (criterios ii). Ningún falso positivo (criterio iii).
