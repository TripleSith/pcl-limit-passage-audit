# Revisión adversarial 1 del borrador `publicacion/paper/pcl-paper.md` (v0.1, 1-10-2026)

Paso 8 del PCL. Revisor: Claude Fable 5.1 (agente), 1 de octubre de 2026.
Fuentes cotejadas (solo estas cuatro, en este orden): `publicacion/VALIDATION.en.md`,
`RESUMEN-HALLAZGOS.md`, `controles/control-negativo-ronda4-2026.md`,
`publicacion/PLAN-publicacion.md` (§1 y §2 "Qué afirmar y qué no").
Postura: árbitro escéptico de una revista de matemática aplicada / taller de IA para matemáticas.

Convención: **[CONTRADICE]** = un archivo del proyecto dice otra cosa; **[SIN RESPALDO]** = ninguno
de los cuatro archivos leídos respalda la afirmación (no significa que sea falsa; significa que
el corpus leído no la sostiene y hay que citar la fuente o quitarla).

---

## 1. Errores factuales (número, fecha, atribución, ecuación)

### 1.1 El total de casos: "25" no cuadra con la enumeración del propio artículo **[CONTRADICE / aritmética interna]**
- §4.1 dice "Twenty-five cases in five classes" y enumera (a) 6 + (b) 1 + (c) 5 + (d) 4 + (e) 7 = **23**.
  El resumen, las contribuciones y §7 ("25 case sheets") repiten 25.
- `RESUMEN-HALLAZGOS.md` dice "25 casos" en el encabezado pero su §1.5 habla de una campaña de
  "19 casos", y su tabla incluye dos ítems que el artículo omite: **BUBBLING-1981** (negativo con
  certificado no trivial, ítem 11) y **KULIK-2026** (descartado, ítem 22). `PLAN-publicacion.md` §3.B
  habla de "22 fichas".
- `VALIDATION.en.md` no da total; sus tablas suman 23.
- Conclusión: el artículo debe enumerar exactamente lo que cuenta y usar ese número. Con Bubbling-1981
  (que además es un caso útil: un certificado real reconocido como tal) serían 24; Kulik no es un
  caso. "25" no está respaldado por ningún archivo con una enumeración explícita.

### 1.2 "7/7" vs "6 de 7" **[CONTRADICE]**
- Borrador (resumen, contribuciones, §6): "7/7 blind modern errors located".
- `VALIDATION.en.md` §5: "7 of 7 ... (Chae, Li, Otelbaev, Djitte, Xiong–Zhang, Ri, Mishra)".
- `RESUMEN-HALLAZGOS.md` §3: "localizó el paso erróneo en **seis de siete** casos con error".
- `PLAN-publicacion.md` §2.1 (lista "Afirmar"): "**6 de 7** pruebas modernas con error".
- Tres documentos del mismo día dan dos cifras. El artículo no dice cuáles son los siete ni por
  qué Ramm 2020 (objeción verificada, "consistent with the zbMATH review") no cuenta y Mishra sí.
  Hay que fijar la definición y el conjunto, y corregir el archivo que esté mal (ver §3.4 abajo).

### 1.3 Rondas de revisión de las dos notas **[CONTRADICE]**
- Borrador §5: "Both results ... were reviewed adversarially (five passes with AI systems ...)".
- `RESUMEN-HALLAZGOS.md` ítem 3: Teorema A, "**3 rondas** de revisión adversarial"; ítem 25: la nota
  de simetría, "**Cinco pasadas** de revisión (adversarial propia; cuatro de OpenAI)".
- `PLAN-publicacion.md` §2 ("No afirmar"): "cinco pasadas de revisión con IA" se dice de "los
  corolarios" sin distinguir. El dato primario (RESUMEN) distingue: 3 y 5.

### 1.4 Quién revisó cada nota con ChatGPT **[SIN RESPALDO parcial]**
- Borrador (cabecera y Agradecimientos): "the two mathematical notes ... were additionally reviewed
  with ChatGPT (OpenAI)".
- RESUMEN ítem 25 documenta cuatro pasadas de OpenAI para la nota G2. Para el Teorema A (ítem 3)
  solo dice "3 rondas de revisión adversarial", sin nombrar el sistema. Ningún archivo leído
  confirma que la nota G1 fue revisada con ChatGPT.

### 1.5 Registro de Li 2008 que coincide con Tao **[CONTRADICE entre fuentes]**
- Borrador §4.3: "the reader's **third record**, equation (6.9), is Tao's".
- `VALIDATION.en.md`: "record #3: (6.9)". `RESUMEN-HALLAZGOS.md` ítem 19: "**fila 20** = (6.9)".
  Una de las dos fuentes internas está mal; el artículo sigue a VALIDATION. Verificar en el informe
  del lector antes de publicar.

### 1.6 Ecuación de Alpöge–Buckmaster–Coiculescu **[CONTRADICE]**
- Resumen del borrador: "Alpöge–Buckmaster–Coiculescu's **IPM** blowup".
- `PLAN-publicacion.md` §3.D: "Buckmaster–Alpöge (**Euler**, verificado en Lean), Córdoba–Martínez-Zoroa
  (**IPM**, arXiv:2410.22920)". Ronda 4 no nombra la ecuación de ABC.
- No puedo decidir con los archivos leídos cuál es correcta; cotejar con el abstract de
  arXiv:2609.16470 antes de publicar. Tal como está, una de las dos atribuciones del proyecto es
  falsa.

### 1.7 "Lean-formalized" como hecho vs "formalización en Lean declarada" **[matiz]**
- Borrador: "two of them Lean-formalized". Ronda 4 y RESUMEN ítem 28 dicen "con formalización en Lean
  **declarada**" para ABC. El proyecto no verificó la formalización; el artículo debería decir
  "with a declared Lean formalization" (para OpenAI, PLAN §1 añade que Armstrong–Kuusi cotejaron el
  apéndice A de CIV contra el código Lean, lo que es citable vía CIV).

### 1.8 Li 2008 "withdrawn" **[CONTRADICE parcialmente]**
- Referencia [Li]: "arXiv:0807.0090v1 (2008), withdrawn". `RESUMEN-HALLAZGOS.md` §4: "Li 2008 v5–v10
  (2024–2025): texto nuevo, candidato ciego vivo no auditado". Si existen versiones posteriores, el
  trabajo no está "retirado" sino revisado; lo auditado es v1 y así debe decirse.

### 1.9 Cifras de la corrida de OpenAI **[SIN RESPALDO en el artículo; respaldo en PLAN con regla]**
- Borrador §1: "on the order of ten thousand concurrent agents over about 88 hours, followed by 17
  hours of formalization [Quanta]" con la referencia "[exact citation to be inserted]".
- `PLAN-publicacion.md` §1 da las mismas cifras atribuidas a "Quanta, citado por prensa secundaria"
  y fija la regla: "citar agentes, horas y tokens con fuente". El artículo cumple la regla solo
  si se inserta la cita exacta; hoy la referencia es un marcador. Nota: PLAN dice "~88 h hasta el
  resultado (5-09)" y anuncio el 8-09; el artículo funde ambas fechas sin decirlo.

### 1.10 Detalles no cotejables con los cuatro archivos **[SIN RESPALDO]**
Ninguno de los archivos leídos contiene estos datos; se requiere cotejo con las notas G1/G2 o el PDF:
- Teorema A: "not even on the half-neighbourhood t ≤ 1"; "conditional on ... [CIV, Appendix A]"
  (PLAN §2 dice "condicionales a CIV y a **(A.13)**": citar la ecuación precisa).
- G2: "Fabre ... ESAIM COCV 1 (1996) **Theorem 1.4**", páginas 267–302.
- OpenAI "their equation (10.6)"; CIV "Corollary 2.3" como enunciado de no anulación en cilindros
  (los archivos solo dicen "condicional a CIV Cor. 2.3").
- Tao: "Proposition 6.13" (los archivos solo citan (6.108), (6.117), (6.148), (6.123)).
- §3: "segments of 1000–2500 lines"; "told not to search outside the text".
- §4.3 Otelbaev: "counterexample **in ℓ₂**" (los archivos solo dicen "contraejemplo de Montgomery-Smith").
- §4.4: "C^∞ by **Weierstrass** series" y "all three forced-blowup papers" (ver §3.9 abajo).

### 1.11 Fechas y etiquetas menores
- "Ramm 2020" en el texto vs "[Ramm] ... Reports on Math. Phys. (2021)" en referencias; VALIDATION
  usa "Ramm 2020/2021". Unificar.
- "Córdoba–Martínez-Zoroa 2025" en el artículo vs "CMZ-2024" en Ronda 4 y RESUMEN (arXiv 2410, v3 de
  2025). Aceptable si se dice "arXiv:2410.22920v3 (2025)"; evitar dos años para el mismo caso.
- Ri: "The author was informed before this report" — VALIDATION fecha el contacto el 30-09-2026;
  poner la fecha.
- CIV: "informed on 28 September 2026" coincide con RESUMEN y PLAN; falta "sin respuesta al 1-10"
  (PLAN §2).

### 1.12 Ecuaciones comprobadas (sin error)
- Grado medio de P_n: 2n/(n+1) = 2 − 2/(n+1). Correcto.
- Ri: con j₀(2k) = ⌈log₂k⌉+2, el índice diádico l agrupa 2^{l−2} − 2^{l−3} = 2^{l−3} valores de k. Correcto.
- CMZ: (2π/√2)∫₀^∞ J₁(√2R) dR = (2π/√2)(1/√2) = π. Correcto y coincide con Ronda 4.
- Valores 3.006 / 3.710 / 7.761 y la familia n_m = 2^{2^{2^m}−2} con promedio ≥ 2^{m−2}: coinciden con VALIDATION.
- Suma 185+56+108+99+90+56+127 = 721. Correcta.

---

## 2. Afirmaciones infladas o no calibradas (contra la lista "No afirmar" del plan)

Cotejo punto por punto con `PLAN-publicacion.md` §2 "No afirmar":

| Regla del plan | Estado en el borrador |
|---|---|
| No afirmar falla en OpenAI | **Cumple.** §1 "What this is not" y §6 lo niegan explícitamente. Matiz: §1 "the OpenAI force **violates** their hypothesis (1.6)" puede leerse como defecto; mejor "falls outside". |
| No afirmar superioridad sobre OpenAI/CIV | **Cumple** en §1 y §6. Riesgo residual: el resumen dice que el paso 6 "yielded two short conditional theorems that extend the obstruction of CIV" sin decir ahí que son no revisados; un lector apurado lee "extendimos a CIV". Añadir "(deposited, not peer reviewed)" en el resumen. |
| No tasas con decimales | **Cumple.** Solo conteos (0/721, 7/7, 3). Pero "7/7" como fracción titular es él mismo un número inestable (§1.2). |
| No validación experta de los corolarios | **Cumple** en §5 y §6. **No cumple** en la palabra "published separately [G1, G2]" (Contribuciones): Zenodo es un depósito, no una publicación revisada. Usar "deposited". |

Otras inflaciones no cubiertas por el plan:

- **Título**: "validated on withdrawn and **correct** proofs". El cuerpo dice siempre "without known
  refutation"; cuatro de los siete negativos son preprints de 2025–2026. "Correct" es un juicio que
  el proyecto no hizo. Proponer "unrefuted".
- **"every objection verified independently"** (resumen, §3). El verificador es el autor con el
  mismo modelo (§3 lo admite). "Independently" aquí significa "con un artefacto distinto del informe
  del lector", no "por un tercero". Decirlo así.
- **"No objection entered the record without an independent verification artefact"** (§3).
  VALIDATION lista Whitehead 1934 como "structural" y RESUMEN ítem 12 dice de Lifshitz–Khalatnikov
  "sin modelo numérico" (cotejo con el texto ruso). Para dos objeciones el artefacto es una lectura.
  Precisar "numerical model or primary-text check".
- **"Erroneous step located in each, without using the counterexample"** (§4.2, clase (a)).
  RESUMEN solo documenta "sin usar el contraejemplo" para Cauchy (ítem 5). Generalización sin respaldo.
- **"in our experience the step that fails is almost always a property of a finite object silently
  transferred to its limit"** (§1). La experiencia es un corpus seleccionado por el autor *porque*
  los errores eran de tipo límite (clase (c)) o históricos canónicos de ese tipo (clase (a)). Es
  circular como evidencia. O se quita o se enmarca como hipótesis de trabajo.
- **"its step 6 produces statements on correct proofs as well as on flawed ones"** (§6, "Supported").
  Los tres productos del paso 6 documentados (Teorema A sobre OpenAI, G2 sobre CIV, decaimiento
  exp(−cN_k^θ) en Palasek) son todos sobre pruebas sin refutación. Ningún archivo leído muestra un
  producto del paso 6 sobre una prueba fallida. **[SIN RESPALDO]**.
- **"an external reproduction"** (Ri, §4.3) sugiere reproducción humana externa. RESUMEN ítem 13:
  "reproducción externa independiente (**OpenAI**)", es decir, otro sistema de IA. Hay que decirlo.
  Además RESUMEN §3.2 y §4 condicionan el valor de Ri a una "segunda verificación humana" aún
  pendiente; el artículo no menciona que esa verificación no existe.
- **"one verified objection matching the zbMATH review (Ramm 2020)"** (§4.2). VALIDATION dice
  "consistent with"; RESUMEN dice "precisa la objeción de zbMATH". "Matching" sube un escalón.
- **Mishra y Ri nombrados con objeción completa antes del plazo de cortesía.** PLAN §0 y §3.C: Ri
  publicable "a partir del 14-10-2026 si no hay respuesta"; Mishra "solo carta de cortesía; no nota
  pública" y la carta está "pendiente de envío" (PLAN §4). El borrador del 1-10 publica ambas con
  nombre y detalle. Esto no es un error matemático sino un incumplimiento del propio plan; un
  árbitro lo vería como falta de cortesía académica hacia autores vivos.

---

## 3. Huecos lógicos y de presentación que un árbitro señalaría

### 3.1 Contaminación por datos de entrenamiento (el hueco más grave; el artículo no lo menciona)
Las tres "coincidencias exactas" son sobre los casos más famosos del corpus: Li 2008 (discutido
públicamente por Connes y Tao en 2008), Otelbaev 2013 (ampliamente discutido en 2014), Djitte 2025
(nota de retirada pública). Un lector de IA cuyo entrenamiento incluye esas discusiones puede
reproducir la objeción publicada sin "localizarla". La ceguera que el artículo discute (§3: autores
reconocibles) es la menor de las dos; la mayor es que **la refutación misma puede estar en el
modelo**. El artículo necesita un párrafo que (i) reconozca esto, (ii) señale la evidencia que no
puede explicarse por memorización: Chae 2007 y Xiong–Zhang 2025 (paso nunca publicado, VALIDATION
§2), Ri 2026 (sin refutación pública), las erratas de Tao §6 y CMZ p. 13 (no publicadas), y
(iii) diga que las tres coincidencias exactas son por eso la evidencia *más débil*, no la más
fuerte, del conjunto. Tal como está, el resumen las presenta como el resultado principal.

### 3.2 Selección de casos y especificidad n = 1
Todos los casos fueron elegidos por el autor (§6 lo dice en una línea). La clase (c) se eligió,
presumiblemente, entre pruebas cuyo error conocido era de tipo límite; entonces "5/5" mide la
capacidad de encontrar un error de límite *sabiendo que lo hay*, no la de distinguir. El único
control de especificidad (Kempe) es un solo caso. Hay que decir ambas cosas en §4.1, no solo en §6.

### 3.3 El protocolo no estuvo congelado durante la validación
RESUMEN documenta que la validación modificó el procedimiento: la operación 14 del catálogo
(exponente infinito en una variable) nació de Xiong–Zhang (ítem 18); el paso 0 incorporó la "no
trivialidad del objeto límite" tras Mishra (ítem 16); el paso 1 incorporó la lección de la β perdida
tras CMZ (Ronda 4 §1.2); la versión "medida" del principio (extensión por cero a conjunto de medida
nula, que el artículo §4.3 presenta como ya listada en el catálogo) se formuló con Li (ítem 19,
"versión medida del principio"). Además la auditoría de OpenAI (RESUMEN §1.3) precede a la campaña
de controles (§1.5), es decir, se hizo con una versión anterior del protocolo. El artículo §2
presenta un catálogo fijo y §4.3 dice del caso Li que "The protocol lists this operation in its
catalogue", lo que sugiere que estaba listada antes de leer a Li. Un árbitro pedirá: versión del
protocolo usada en cada caso y qué ítems se añadieron después de qué caso. Sin eso, parte de la
validación es circular.

### 3.4 Qué son los "7/7" y qué es un "exact match"
- El denominador 7 no se define en el artículo. Con VALIDATION §5 son 5 refutados + Ri + Mishra.
  Pero: Ramm 2020 también tiene objeción verificada (¿por qué no 8/8?); Ramm 2017 es un eslabón
  declarado (¿cuenta como acierto, como en RESUMEN "no objetó el caso condicional honesto"?); y
  Ri/Mishra son "verifiable" solo porque el proyecto mismo los verificó: el método se califica a sí
  mismo. Propuesta: abandonar el "7/7" titular y reportar por clase (ver §5, cambio 2).
- "Exact match" no está definido. Para Li y Djitte hay una fuente publicada que nombra el paso
  (Connes p. 31 / Tao (6.9); nota de retirada). Para Otelbaev, VALIDATION dice "the known gap;
  Montgomery-Smith's counterexample as model": un contraejemplo al teorema abstracto no nombra
  (6.34). ¿Qué fuente publicada identifica (6.34), p. 56? Si ninguna, Otelbaev es "coincide con la
  brecha conocida" y no "exact". Definir: *exact match = el registro señalado por el lector es la
  misma ecuación/paso que la refutación publicada nombra, con cita*.
- Chae y Xiong–Zhang: "Step located in each" (§4.2) sin paso publicado con el que comparar. Es
  "localizado y verificado con modelo propio", categoría distinta de "coincide con refutación".

### 3.5 Ceguera relativa y ceguera frente al integrador
§3 reconoce que los autores son reconocibles. Falta decir que el integrador (el autor) **no** estaba
ciego en ningún caso, y que es él quien decide "objeción" vs "merece revisión". El dato de 0/721 es
por tanto "0 objeciones tras integración por alguien que sabía que las pruebas no tenían
refutación". El propio artículo admite que dos sospechas de lectores en negativos (C₀, β_p) fueron
cerradas por el integrador; en un positivo esas mismas sospechas habrían sido promovidas. El
remedio no es rehacer todo, sino decirlo y reportar cuántas "merits review" hubo en negativos vs
positivos y cómo se cerraron.

### 3.6 No determinismo sin dato
§3 dice "a second run produces a different inventory" pero no reporta ninguna repetición. El único
dato de replicación en el corpus es Mishra ("dos lectores coincidieron", RESUMEN ítem 16) y los
tramos solapados de ABC (tramo 1 cerró lo que tramo 2 dejó abierto, Ronda 4 §1.3). O se reporta eso
como lo que hay, o se corre un positivo y un negativo dos veces y se da la tasa de coincidencia del
registro objetado. Un árbitro de taller de IA pedirá lo segundo.

### 3.7 "Merits review" no existe en §2.5
§4.3 y VALIDATION usan la categoría "merits review" (lo que el lector marca y el integrador cierra),
central para el argumento de que la regla de cuatro datos "funciona". §2.5 no la lista. Añadirla
como marca de nivel lector, distinta de los veredictos del integrador.

### 3.8 OpenAI como caso "ciego"
§4.1 pone OpenAI 2026 en "read blind". Fue el primer texto auditado, el motivo del proyecto, y el
más reconocible posible. VALIDATION §4 lo etiqueta ciego, RESUMEN ítem 2 no. Decir que para OpenAI
la ceguera es nominal.

### 3.9 "All three forced-blowup papers" y Palasek
§4.4: "in all three forced-blowup papers the force is C^∞ ... order by order". Ronda 4 §2 habla de
CMZ, ABC y Palasek, y de Palasek dice lo contrario: "prueba decaimiento exp(−cN_k^θ), ∃C ∀k: más
regularidad de la reclamada". Si "three" = OpenAI, CMZ, ABC, hay que nombrarlos; si incluye
Palasek, la frase es falsa para él. Y "Weierstrass" no aparece en ningún archivo.

### 3.10 Errata de Tao y versión JAMS
§4.4 reporta la incompatibilidad (6.108)/(6.117) citando a la vez "J. Amer. Math. Soc. 29 (2016);
arXiv:1402.0290v3". PLAN §3.C ordena "comprobar su página de erratas y la versión JAMS" antes de
escribir a Tao; RESUMEN ítem 24: "si no está corregida en JAMS". El artículo debe decir que la
observación es sobre arXiv v3 y que no se cotejó la versión publicada. Lo mismo para GKP (Math.
Ann. vs arXiv v3).

### 3.11 El eslabón crítico de OpenAI desaparece
§5 reporta de la auditoría de OpenAI "no objection and one scope limitation". VALIDATION y RESUMEN
ítem 2 añaden "one critical link (Lemma 9.8, glyph S = ℓ² resolved from raw text)": el único ∃∀ del
manuscrito, localizado y cerrado. Es el dato más interesante de la auditoría para el lector técnico
y muestra el paso 4 en acción; omitirlo empobrece el caso.

### 3.12 Condicionalidad de los teoremas
Teorema A y G2 se enuncian "conditional on [CIV, Corollary 2.3] and ... [CIV, Appendix A]". PLAN §2
dice "condicionales a CIV y a (A.13)". Un árbitro quiere la hipótesis exacta (A.13), no un apéndice
entero, y quiere saber si esa hipótesis fue verificada por alguien contra el código Lean (PLAN §1:
Armstrong–Kuusi, citable a través de CIV).

### 3.13 Referencias incompletas
[Chae], [Xiong–Zhang], [Mishra], [Ramm 2017] y los seis históricos remiten "to the case sheets".
Una revista exige referencias completas; un taller también. VALIDATION ya tiene los arXiv de Chae
(0711.2453v1) y Mishra (2504.10494).

---

## 4. Redacción: frases ambiguas o que prometen más

1. Título: "withdrawn and correct proofs" → "withdrawn and unrefuted proofs".
2. Resumen: "with every objection verified independently before being recorded" → "with every
   objection checked against the PDF and, where possible, a numerical model before being recorded".
3. Resumen: "it located the erroneous step in all seven modern proofs with a known or verifiable
   error" — "verifiable" es ambiguo (¿verificable por quién?); ver cambio 2.
4. §1: "a human integrator verified every flagged step" y §3 "The integrator (the author with the
   same model, interactively)": la primera frase omite que el integrador trabajó con el mismo
   modelo. Unificar.
5. §1: "the OpenAI force violates their hypothesis (1.6)" → "the OpenAI force does not satisfy their
   hypothesis (1.6)".
6. Contribuciones (iii): "published separately [G1, G2]" → "deposited separately (Zenodo, not peer
   reviewed) [G1, G2]".
7. §4.2 fila (c): "Step located in each" mezcla dos cosas; separar "exact match (3)" de "step located
   and verified by own model, no published step to compare (2)".
8. §4.2 fila (d): "matching the zbMATH review" → "consistent with the zbMATH review".
9. §4.3 Li: "the match was obtained outside PDE and outside the analysis the catalogue was built on"
   junto con "The protocol lists this operation in its catalogue": decir si el ítem "measure-zero
   ambient" estaba en el catálogo antes de Li (RESUMEN ítem 19 sugiere que la versión medida del
   principio se formuló con Li).
10. §4.3 Ri: "an external reproduction" → "an independent reproduction by a second AI system
    (OpenAI)"; añadir "no human verification yet" si sigue siendo cierto.
11. §4.3 Ri: "The author was informed before this report" → "The author was informed on 30 September
    2026; no reply at the time of writing".
12. §4.4: "Two are Lean-formalized" → "Two declare a Lean formalization".
13. §5: "five passes with AI systems" → "three (Theorem A) and five (G2) review passes with AI
    systems"; añadir "no reply from the authors of [CIV] as of 1 October 2026".
14. §5: "They refute nothing" está bien; "which is what a machine-checked statement does not say" es
    retórica aceptable pero conviene cerrar con lo condicional, no con la comparación con Lean.
15. §6 "Supported": quitar "on flawed ones" de la frase del paso 6 (sin respaldo).
16. §7: "deposited at Zenodo [corpus DOI] and on GitHub" con marcador; no publicar con marcadores.
17. Uso de "proof" para Lifshitz–Khalatnikov 1963 (argumento físico) y "historical proofs" en
    general: "historical arguments" es más exacto.

---

## 5. Lista priorizada de cambios concretos (con texto sustituto)

**P1 — Corregir el total de casos y enumerarlo (resumen, contribuciones, §4.1, §7).**
Sustituir en §4.1: "Twenty-five cases in five classes." por
"Twenty-four cases in six classes. ... (f) One negative with a non-trivial certificate (bubbling,
1981), where the post property carries a real certificate (no loss on the necks) and the protocol
correctly records it. One further candidate (Kulik 2026) was discarded because the text could not
be located and is not counted."
Y en resumen/contribuciones/§7: "25" → "24" (o "23" si se decide no incluir Bubbling, en cuyo caso
quitar la clase (f)). Cualquiera de las dos, pero igual en todo el texto y en VALIDATION.en.md y
RESUMEN-HALLAZGOS.md.

**P2 — Reemplazar el "7/7" por un reporte por clase, y reconciliar los archivos.**
Resumen, sustituir "On 25 cases it located the erroneous step in all seven modern proofs with a
known or verifiable error, with three exact matches against published refutations (Li 2008, Otelbaev
2013, Djitte 2025)" por:
"On 24 cases, read blind where the status was not public: in all five modern proofs with a published
refutation it pointed at a limit step, in three of them (Li 2008, Otelbaev 2013, Djitte 2025) the
same step the published refutation names, in the other two (Chae 2007, Xiong–Zhang 2025) a step the
refutation never published, verified here with a numerical model; in three live or disputed texts it
produced objections verified with numerical models and, for Ri 2026, an analytic counterexample
family; and it correctly declined to object in one text (Ramm 2017) whose critical uniformity is an
explicit hypothesis."
Contribuciones (ii) y §6 "Supported": misma reformulación, sin "7/7".
Además: corregir `RESUMEN-HALLAZGOS.md` §3 y `PLAN-publicacion.md` §2.1 ("6 de 7") o
`VALIDATION.en.md` §5 ("7 of 7") para que digan lo mismo, y anotar en el artículo qué caso explica
la diferencia si la hubo.

**P3 — Añadir un párrafo sobre contaminación de entrenamiento (nuevo, al final de §3).**
Texto propuesto:
"A second limit on blindness is specific to AI readers: the published refutations of Li 2008,
Otelbaev 2013 and Djitte 2025 are public and may be part of the readers' training data, so an
exact match on those cases cannot be distinguished from recall. The evidence that does not admit
this explanation is the rest of the corpus: the steps located in Chae 2007 and Xiong–Zhang 2025
were never published; the Ri 2026 objection has no public refutation to recall; and the verified
typographical inconsistencies in Tao 2016 and Córdoba–Martínez-Zoroa 2025 are not, to our
knowledge, documented anywhere. We therefore treat the three exact matches as consistency checks,
not as the main evidence."
Y en el resumen, bajar las "three exact matches" de resultado principal a dato secundario.

**P4 — Declarar la evolución del protocolo durante la validación (nuevo párrafo en §4.1 o §6).**
"The catalogue and the steps were amended during the campaign: operation 14 (infinite exponent in
one variable) was added after Xiong–Zhang 2025; the non-triviality check of the limit object in
step 0 after Mishra 2025; the subscript-orphan check in step 1 after Córdoba–Martínez-Zoroa 2025;
and the measure-theoretic form of the principle was written down with Li 2008. The OpenAI audit
predates the campaign and used the earlier version. Cases read before an amendment do not test
it." Y en §4.3 Li, sustituir "The protocol lists this operation in its catalogue as ..." por "This
operation is now listed in the catalogue as ...; the measure-theoretic form was written down with
this case".

**P5 — Definir "exact match" y justificar Otelbaev (§4.2 o §4.3).**
Añadir tras la tabla de §4.2: "*Exact match* means that the record the blind reader flagged is the
same equation or step that the published refutation names, with the citation given in the case
sheet: Connes (p. 31) and Tao ((6.9)) for Li; the withdrawal note for Djitte; [source naming (6.34)]
for Otelbaev." Si no hay fuente publicada que nombre (6.34), cambiar la fila de Otelbaev a "matches
the known gap; the published counterexample (Montgomery-Smith 2014) refutes the abstract theorem
without naming the step" y contar **dos** coincidencias exactas en todo el texto.

**P6 — Corregir las rondas de revisión y el estado de respuesta (§5).**
Sustituir "were reviewed adversarially (five passes with AI systems, the cited unique-continuation
theorem checked in the original); neither has yet been reviewed by a human expert, and the authors
of [CIV] were informed on 28 September 2026." por
"were reviewed adversarially with AI systems (three passes for Theorem A; five for the second
result, including four with a second system), and the cited unique-continuation theorem was
checked in Fabre's original; neither has been reviewed by a human expert. The authors of [CIV]
were informed on 28 September 2026 and had not replied at the time of writing."
Cabecera y agradecimientos: decir "the second note was additionally reviewed with ChatGPT" salvo
que se confirme que G1 también lo fue.

**P7 — Ri y Mishra: cumplir el plazo de cortesía del propio plan.**
Opción (a): no circular el artículo antes del 14-10-2026 y añadir "The author was informed on 30
September 2026; this report was not made public before the two-week courtesy period". Opción (b):
anonimizar Mishra ("a 2025 preprint on ...") y mantener Ri solo si la fecha de publicación es
posterior al 14-10. Añadir en §4.3 Ri: "An independent reproduction was obtained with a second AI
system; no human verification of the count has been done yet."

**P8 — Título y palabras "correct", "published", "independently".**
- Título: "...validated on withdrawn and unrefuted proofs".
- Contribuciones (iii): "deposited separately (Zenodo, not peer reviewed) [G1, G2]".
- Resumen y §3: "verified independently" → "checked against the PDF and, where possible, a numerical
  model, before being recorded (the checker is the author, working with the same model)".
- §3: "No objection entered the record without an independent verification artefact" → "No objection
  entered the record without a verification artefact distinct from the reader's report: a numerical
  model where the step is computable, otherwise a check against the primary text (Whitehead 1934,
  Lifshitz–Khalatnikov 1963)."

**P9 — Precisar la condicionalidad de los teoremas (§5).**
"Conditional on [CIV, Corollary 2.3] and on hypothesis (A.13) of [CIV, Appendix A], which records
the properties of the construction (checked against the Lean code by Armstrong and Kuusi, as
reported in [CIV])". Confirmar en la nota G1 que la hipótesis citada es (A.13) y no otra.

**P10 — Corregir la ecuación de ABC y "Lean-formalized".**
Cotejar arXiv:2609.16470 y poner "Euler" o "IPM" según corresponda; corregir el archivo del
proyecto que esté mal (PLAN §3.D o el borrador). Sustituir "Lean-formalized" por "with a declared
Lean formalization" en resumen, §4.1 y §4.4.

**P11 — §4.4, frase de los cuantificadores.**
Sustituir "in all three forced-blowup papers the force is C^∞ by Weierstrass series order by order
(∀m ∃C_m)" por "in the three forced-blowup constructions (OpenAI 2026, Córdoba–Martínez-Zoroa 2025,
Alpöge–Buckmaster–Coiculescu 2026) the force is C^∞ by series with cutoffs of increasing scale,
order by order (∀m ∃C_m), and no Denjoy–Carleman class is claimed or follows; in Palasek 2026 the
proof gives exp(−cN_k^θ) decay, more than the C^∞ stated."

**P12 — Tao/GKP: versión auditada.**
§4.4: añadir "(arXiv v3; the published JAMS version and the author's errata page were not checked)"
y lo análogo para GKP.

**P13 — Añadir "merits review" a §2.5 y reportar su conteo.**
Nueva viñeta en §2.5: "- **Merits review** (reader level): a row the reader cannot close from the
text; it is promoted to objection or closed by the integrator against the PDF, never recorded as
is." Y en §4.4: cuántas filas "merits review" hubo en los siete negativos y cómo se cerró cada una
(hoy se citan dos de CMZ; Ronda 4 lista cinco en total: C₀, β_p, ABC (56), ABC ℓ, Palasek teoría local).

**P14 — Replicación: reportar lo que hay.**
§3, tras "a second run produces a different inventory": "The only replication data in this corpus
are Mishra 2025, where two readers independently flagged the empty hypothesis, and
Alpöge–Buckmaster–Coiculescu 2026, where two segment readers overlapped on (56) and one closed what
the other left open. No systematic repeat runs were made." (O hacerlos: un positivo y un negativo,
dos corridas cada uno, y dar la coincidencia del registro objetado.)

**P15 — Restaurar el eslabón crítico de OpenAI (§5, primera frase).**
"The OpenAI audit (185 records, four segments) produced no objection, one critical ∃∀ link (Lemma
9.8, where a glyph S read as ℓ² had to be resolved from the raw extraction) closed within the text,
and one scope limitation: ..."

**P16 — Menores.**
- Corregir "Li 2008 ... withdrawn" → "arXiv:0807.0090v1 (2008); later versions (v5–v10, 2024–2025)
  exist and were not audited".
- Unificar "Ramm 2020/21" en texto y referencias; "Córdoba–Martínez-Zoroa, arXiv:2410.22920v3 (2025)".
- Completar [Chae] arXiv:0711.2453v1, [Mishra] arXiv:2504.10494, [Xiong–Zhang], [Ramm 2017] y los
  históricos con cita completa.
- Insertar la cita exacta de Quanta o quitar agentes/horas (regla de PLAN §1).
- Resolver el marcador "[corpus DOI]" antes de cualquier circulación.
- §4.2 fila (a): "without using the counterexample" → "the counterexample was used only as the
  verification model, not as input to the reader (documented for Cauchy; assumed for the rest)" o
  verificar en las fichas y afirmarlo para todos.
- §1: "the OpenAI force violates their hypothesis (1.6)" → "does not satisfy".

---

## 6. Lo que sí está bien y conviene no tocar

- La negación explícita de superioridad y de falla en OpenAI (§1, §6) cumple el plan.
- Las cifras por caso (registros, páginas, ecuaciones, valores numéricos de Ri y CMZ) coinciden con
  VALIDATION y Ronda 4; las ecuaciones que pude recomputar son correctas (§1.12).
- "Seven negatives are a measure, not an estimate" está en el texto, como pide el plan.
- La cronología OpenAI → CIV → G1 → G2 coincide con PLAN §1.
- La sección 6 existe y tiene la forma correcta; solo necesita las correcciones P2, P4 y la
  eliminación de "on flawed ones".

Veredicto como árbitro: el artículo es publicable como preprint metodológico tras P1–P7 (todos son
correcciones de hecho, de conteo o de calibración, ninguna de fondo matemático). Sin P3 y P4, un
revisor de taller de IA para matemáticas lo devolvería por circularidad de la validación.
