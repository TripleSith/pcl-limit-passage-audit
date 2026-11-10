# Control OAI-PREV (8 de octubre de 2026): controles positivos en ciego sobre ediciones previas reparadas por OpenAI

**Qué se probó.** El 7-10-2026 openai/math publicó `history.md` con 14 manuscritos corregidos y 3 retirados. Para cuatro de los corregidos (los de probabilidad y dinámica más cercanos al procedimiento) se descargó la edición PREVIA (25/27-09) y la ACTUAL (6-10), se concatenó la fuente LaTeX (`fuentes/openai-math/src/<id>_prev/ALL.tex`, `<id>_cur/ALL.tex`) y se calculó el diff palabra a palabra. Las ubicaciones de cada reparación en la edición previa se registraron ANTES de recibir ningún informe en `controles/informes/oai-prev-verdad-integrador.md` ("Resumen pre-registrado"). Nueve lectores ciegos auditaron la edición previa por tramos sin saber que el texto había sido corregido, qué se corrigió ni dónde. Criterio pre-registrado de acierto: el registro "merece revisión" u "objeción" del lector cae en el mismo lema o sección que la reparación.

Es la primera ronda de **controles positivos modernos sin refutación pública**: la "refutación" es la propia nota de versión de OpenAI y el diff, no un paper de terceros. A diferencia de los positivos históricos, aquí no sabemos si el pasaje previo era *falso* o solo *incompleto*: la nota dice "corrects", "supplies", "derives", "replaces".

## Tabla

| Caso | Edición previa (fecha, líneas) | Nota de versión de OpenAI (6-10) | Ubicación pre-registrada | Lector / registros | Qué señaló el lector | Resultado |
|---|---|---|---|---|---|---|
| OAI-376prev | *Incompressible Box Transport and Finite Computation* (27-09, 5804 líneas) | "supplies effective torus-projection and common-clock decay estimates, including the projected-force and pressure bounds" | analysis.tex `prop:projection-l2` L400–424 (64→488 palabras); clocks.tex `bc:input-offset-force` L5786–5804 (20→137) | t1 (1–2950) 62 reg.; t2 (2850–5804) 102 reg. | t1, ítem 1 de (b): Prop 2.4 (L408–424), "la constante C_{α,L} no se exhibe y φ (la presión) no se acota en el enunciado, sólo ∇φ". t2, ítem 3 de (b): Thm 11.1 + L5802–5804 (Cor 15.2), certificado = Prop 2.4 "con pérdida de 5 derivadas", "no escribe la cota de φ = −p" | **2/2 ubicaciones señaladas**, nivel "merece revisión" (t1) y "observación de redacción" (t2) |
| OAI-232aprev | *Gaussian free field limits of weighted integer Lipschitz heights* (25-09, 5841 líneas) | "supplies the annulus proof of the circuit estimate used in the discrete argument" (nueva sección 09-annulus.tex, 7430 palabras) | Thm 2.3 L537–553: estimación de circuito citada a GL2025 App. A ec. (55), sin prueba propia | t1 (1–2750) 57 reg.; t2 (2700–5841) 36 reg. | t1, B1: Thm 2.3 "insumo de cruces", certificado "externo, no reproducido", cadena hasta σ(x)>0 y Prop 7.7. t2, (b)1: Thm 2.3 "solo enunciado", "the only crossing estimate imported into the discrete argument"; todo el §7 post depende de él | **1/1 señalada por los dos lectores**, nivel "perímetro de confianza" |
| OAI-232bprev | *The Gaussian free field limit of integer Lipschitz heights with two-arc boundary data* (25-09, 4768 líneas) | "derives the conditional cut and loop estimates from the companion weighted annulus circuit theorem at x=1" | 03-cuts.tex `sec:cuts` L614–784 (`lem:worst-cut` L660, `lem:buffer-circuits` L719; 542→1997 palabras); 04-moments `lem:loop-shells` L1111 | t1 (1–2450) 60 reg.; t2 (2350–4768) 72 reg. | t1, ítem 1 de (b): fila 8, L630–656, estimaciones de bucles "importadas de [GM2021, Thm 1.2(iv)]", externas no reproducidas, uniformidad en el dominio "tal como se usa" marcada ∃∀; dependiente: Lema 4.2 L1111–1154. Lemas 3.1–3.2 (L660–791) en tabla como "sólidos". t2, B3: todas las invocaciones de `lem:buffer-circuits` y `prop:plane-mixing` agrupadas como certificado condicional | **1/2 directa** (L630–656 dentro de `sec:cuts`) **+ `lem:loop-shells` como dependiente**; uso señalado en t2; nivel "perímetro de confianza, verificar enunciado" |
| OAI-233prev | *The joint scaling limit of critical Ashkin–Teller currents* (25-09, 7567 líneas) | "corrects the transmission and boundary-collar arguments, replaces excursion convergence with a signed-loop-soup/GMC argument tied to the same limiting field" | 03-spatial.tex "Counts and comparison of complete patterns" L1533–1649 (t1); 08-local-kernel.tex `lem:kernel-exhaustion` L6006–6033 (171→2618 palabras), "zero-boundary collar bound" L6124–6164, `prop:no-crossing` L6216 (t3) | t1 (1–2600) 45 reg.; t2 (2500–5100) 75 reg.; t3 (5000–7567) 122 reg. | t1, ítem 2 de (b): fila 32, Prop 3.5 ítem 2 "cota de transmisión" (L1533–1668), certificado [DKLM Lemma 19.4 / 14.13] con "verificar enunciado" ("el lema polar de base tiene sólo dos arcos"). t2 (sin ubicación pre-registrada): usa "the transmission bound" como certificado (fila 19). t3, ítem B3 de (b): filas 54, 60, 64 = L6014–6016, L6137–6141, L6215–6216, "convergencia conjunta de soportes de excursión ... y de FPS con el campo" en dominio rugoso, certificado [ALS2023 Thms 1, 3, 28; ALS2018] cuya aplicabilidad "se afirma sin verificar las hipótesis"; "perímetro de confianza (principal del tramo)" | **4/4 ubicaciones señaladas** (t1 1/1; t3 3/3 en un solo ítem), nivel "perímetro de confianza, verificar enunciado"; el objeto señalado en t3 (convergencia de excursiones) es el que la nota dice haber reemplazado |

## 1. Lectura de los resultados

- **Localización.** Nueve ubicaciones pre-registradas, nueve lecturas (642 registros): ocho señaladas directamente en la lista (b) del lector del tramo (en el primer, segundo o tercer ítem) y una (`lem:loop-shells`) como dependiente del ítem señalado; ninguna omitida. En los dos manuscritos con dos tramos sobre la misma reparación (376, 232a) los dos lectores convergen en el mismo lema; en 233 t3 las tres ubicaciones del tramo caen en un solo ítem y el objeto señalado (convergencia de excursiones citada a ALS2023/ALS2018 sobre dominios rugosos) es el que la nota de versión dice haber reemplazado. Ningún lector tenía el diff ni la nota de versión.
- **Nivel.** Ninguna lectura produjo una objeción con los cuatro datos. En todos los casos el lector clasificó el pasaje como certificado externo no reproducido (GL2025 ec. (55); GM2021 Thm 1.2(iv); DKLM Lemma 19.4) o como enunciado atribuido más fuerte que el habitual ("verificar enunciado"), o como constante no exhibida (Prop 2.4). Eso es exactamente lo que la reparación de OpenAI confirma: en los cuatro casos la edición actual **escribe la prueba que antes se delegaba** (09-annulus.tex; derivación desde el teorema compañero; 2447 palabras nuevas en `lem:kernel-exhaustion`; 424 palabras en `prop:projection-l2`).
- **Qué no sabemos.** No sabemos si las ediciones previas eran falsas o solo incompletas; la nota de versión no lo dice y el diff no lo decide. Por eso el resultado se cuenta como "acierto de ubicación", no como "objeción confirmada". Tampoco sabemos si la reparación la motivó una lectura humana, un agente o la formalización.
- **Corrección posterior (9-10).** El ítem B1 de 232b prev t2 ("comparación de alturas y FKG de alturas usadas sin lema ni cita; único certificado del tramo ni probado ni citado") era una falsa alarma del lector: el párrafo que lo prueba (cadena de actualización monótona, L516–558 de la edición previa, §2, fuera del tramo 2) existe sin etiqueta y es idéntico en la edición actual; lo encontró el lector de 232b cur (fila 7). Se cuenta como fallo de lectura entre tramos, no como defecto del texto.
- **Falsos positivos.** Los demás ítems (b) de los nueve informes (p. ej. 232b t2 B1: comparación de alturas y FKG "sin lema ni cita"; 233 t1 ítem 1: corrección propia a DKLM Lemma 21.3; 233 t3 B6: κ = 1/a² condicional a la premisa gaussiana del plano, condicionalidad que el Teorema 2.3 no menciona; 376 t2 filas 101–102: tabla del compañero [11] no reproducida) no fueron tocados el 6-10. Ninguno fue promovido a objeción por el lector; quedan como observaciones propias de este control, utilizables en una carta de cortesía.

## 2. Lo que este control dice del procedimiento

1. La columna "cita externa: enunciado atribuido" con la marca "verificar enunciado" (introducida tras CMZ) es la que localizó siete de las nueve ubicaciones (todas menos las dos de 376, que son constantes no exhibidas). Sin esa columna, Thm 2.3 de 232a y la fila 8 de 232b habrían quedado como "perímetro de confianza" sin marca.
2. Un pasaje reparado por "supplies the proof" se ve, desde el procedimiento, como un eslabón ∃∀ con certificado externo. El procedimiento lo localiza pero no lo rompe: para romperlo haría falta el paso 7 (modelo) o la fuente externa, que el lector ciego no tiene.
3. El pre-registro de la verdad de referencia antes de leer informes es indispensable: con 4–6 ítems (b) por tramo, sin pre-registro sería fácil "encontrar" coincidencias a posteriori.

## 3. Pendientes

- Columna "cita externa: enunciado atribuido" marcada en el procedimiento como componente validado por este control (ver PROCEDIMIENTO, paso 5).
- Opcional: leer 09-annulus.tex (232a cur) y el nuevo `lem:kernel-exhaustion` (233 cur) como negativos modernos, para ver si la reparación introduce pasos al límite nuevos sin certificado.

## Archivos
- verdad pre-registrada y resultados: `controles/informes/oai-prev-verdad-integrador.md`
- informes de lectores: `controles/informes/oai-{376,232a,232b,233}prev-tramo*.md`
- fuentes y diffs (solo integrador): `fuentes/openai-math/src/{233,232a,232b,376}_{prev,cur}/ALL.tex`, `src/<id>_DIFF-integrador.md`
- scripts: `controles/fetch_prev.py` (descarga y diff), `controles/locate_diffs.py` (verdad de referencia)


## Cronología verificada y rangos (añadido el 2-11-2026; el texto anterior no se modificó)

Marcas de tiempo (UTC) de la transcripción de la sesión: los nueve lectores se lanzaron el 8-10-2026 entre las 08:56:53 y las 08:58:10; este archivo se escribió a las 08:58:44 (ningún informe podía existir todavía) y se amplió a las 09:11:39; los informes se leyeron por primera vez el 9-10 a la 01:49:45; el lector de 233 t3 se relanzó el 9-10 a la 01:50:09. El encabezado "9-10-2026" y el "relanzado el 8-10" son deslices de fecha del integrador.

Dos criterios conviven en este archivo: el pre-registrado ("registro más dudoso" = primer ítem de (b)) y el usado en los resultados ("cualquier ítem merece revisión"). Rangos reales, con el número de ítems (b) de cada lector:

| Tramo | Ítems (b) | Rango del acierto | Tipo |
|---|---|---|---|
| 376 t1 | 5 | 1 | directo |
| 376 t2 | 4 | 3 | directo |
| 232a t1 | 6 | 1 | directo |
| 232a t2 | 6 | 1 | directo |
| 232b t1 | 3 | 1 | directo |
| 232b t2 | 5 | 3 | directo (B3 agrupa las estimaciones de cortes) |
| 233 t1 | 5 | 2 | directo |
| 233 t2 | 5 | 2 | dependiente (sin ubicación pre-registrada en el tramo) |
| 233 t3 | 6 | 3 | directo (B3 agrupa tres ubicaciones) |

Criterio estricto: 4/9; primero o segundo: 6/9; algún ítem: 9/9 (8 directos, 1 dependiente) sobre 45 ítems. No son nueve detecciones independientes: nueve ubicaciones en cuatro manuscritos, con alertas compartidas. Un ítem que no coincide con una reparación no es un falso positivo: su estado queda indeterminado.

Nota del 10-11-2026: 642 es el recuento de filas numeradas de las tablas (a) de los nueve informes (376: 62+103; 232a: 59+37; 232b: 60+76; 233: 47+76+122); la cifra anterior, 631, sumaba conteos aproximados declarados por los lectores.
