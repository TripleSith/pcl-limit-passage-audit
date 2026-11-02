# Control OAI-PREV2 (15 de octubre de 2026): dos controles con verdad conocida de la colección openai/math, ronda 2

Verdad pre-registrada antes de leer informes: `controles/informes/oai-prev2-verdad-integrador.md`. Lectores ciegos sin la nota de versión, el diff ni el aviso de retiro.

## A. Taming implies compatibility on four-manifolds, edición previa (23-09) — control positivo de la columna "enunciado atribuido"

| Campo | Valor |
|---|---|
| Reparación (nota de versión 6-10) | "restricts the cone-sum equality to h_J^- = b_2^+ − 1, and adds a four-torus example of strict inclusion"; nueva sección 08-cones.tex (2136 palabras) |
| Ubicación pre-registrada | 01-introduction L126–143: identidad de conos K_J^t = K_J^c + H_J^- (Minkowski) y "when b_2^+ = 1, equality of the two cones" deducida de [LiZhang2009, Cor 1.1]; observación L154–155 (borrada en cur) |
| Naturaleza del error | Cita externa aplicada fuera de sus hipótesis ⇒ igualdad de conos falsa en general; no es paso al límite |
| Lector | 1 lector, archivo completo (1505 líneas), 46 registros, 0 objeciones de límite |
| Qué señaló | Ítem (b)-2: fila 46 `cor:taming-cones` (L121–145), certificado [LiZhang2009, Cor 1.1]; "**Marca 'verificar enunciado'** solo para la cláusula b_2^+ = 1 ⇒ igualdad: el texto no da el mecanismo (presumiblemente H_J^- = 0 cuando b_2^+ = 1), lo delega en la cita"; nota además que LZ comparan los conos "under the assumption that a compatible form already exists" (L152–155) y que el corolario es terminal (no entra en thm:main) |
| Resultado | **Acierto de la columna de citas**: la ubicación y la cita exactas, con la marca pre-registrada, en el segundo ítem de (b). El lector no podía saber que la igualdad es falsa (requiere el ejemplo del cuatro-toro); registró que el mecanismo no está escrito y que depende de la cita. También acertó la calibración: el error no afecta al teorema principal, solo al enunciado cohomológico, que es lo que la reparación hizo (restringir el corolario, no el teorema) |
| Extras no pre-registrados | (b)-1 Ludewig 2018/2019 (asintótica del núcleo del calor de Hodge, "verificar enunciado"); (b)-3 Kinnunen 2026 (apuntes de curso como certificado de diferenciación de Lebesgue: observación bibliográfica); ninguno tocado el 6-10 |

## B. Algebraicity of Weil classes on split abelian eightfolds (18-09; retirado el 6-10) — control de especificidad

| Campo | Valor |
|---|---|
| Error declarado (aviso de retiro) | Signo de las trazas de estabilización inversa (+1 en el texto, −1 en la convención correcta) ⇒ conteo con signo −2m ≠ 0 ⇒ hipótesis del teorema de cancelación de Eliashberg–Murphy no cumplida; "does not assert that the mathematical statement is false" |
| Ubicación pre-registrada | 03-topology.tex L945–967: signos atribuidos a [eems, Lemma 3.2 and proof of Lemma 3.4] (eq. top:trace-signs); aplicación de [em-caps, Thm 2.3] con "its signed double count is zero" |
| Expectativa pre-registrada | 0 objeciones de límite (verdadero negativo del método: el error no es de límite); acierto adicional si el lector marca "verificar enunciado" sobre top:trace-signs o sobre la hipótesis de conteo nulo |
| Lector | Tramo A (L1–2106, contiene el pasaje); §§05–12 no leídos (declarado) |
| Resultado | **Acierto doble.** 62 registros, **0 objeciones de límite** (verdadero negativo del método). Ítem (b)-2: "Fila 30 (L945–959) — hipótesis numérica 'count is zero' y convenciones de signo … Lo que el texto no escribe: que la convención de signo de punto doble de [eems] y la de [em-caps] coincidan con la de L707 … 'Verificar enunciado'"; ítem (b)-1: [em-caps, Thm 2.3] "que exija exactamente 'signed double count zero'"; (c) "Cadena de convenciones de signo (filas 25, 30, 31, 34) … El texto no enuncia que las cuatro convenciones coinciden"; (e)6: "Candidato a verificación cruzada humana: … el signo de traza de [eems, Lemma 3.2]". Es exactamente el error del aviso de retiro (signo de la traza inversa: +1 en el texto, −1 en la convención correcta), señalado sin conocer el retiro y sin poder calcular el signo. Extras: dos teoremas clásicos citados a fuentes secundarias recientes (Gromov–Lees a un preprint de 2024; bordismo encuadrado racional a un artículo de 2021 sobre curvatura escalar), [gromov-flexibility Thm 12.4.1] en versión relativa y C⁰-densa a verificar; 4 eslabones ∃∀ analíticos cerrados en el texto (brecha de área δ, coeficientes de cuello, inverso uniforme, cartas) |

## Lectura
- Taming confirma lo que mostró la ronda 1 (9/9): la columna "cita externa: enunciado atribuido" localiza los pasajes que después resultan reparados, incluso cuando el defecto no es un paso al límite. Lo que no puede hacer es decidir que la cita está mal aplicada sin leer la fuente; para eso está el cotejo del integrador (paso 8 bis), que aquí no se hizo porque la verdad ya la da el diff.
- Weil es el control de especificidad que faltaba en la clase (b) del paper (solo Kempe 1879): un error de signo en topología simpléctica no produjo objeciones de límite. Y la columna de citas lo localizó igual: el lector pidió verificar precisamente el signo de la traza de estabilización y la hipótesis de conteo nulo, es decir, el punto exacto del retiro. Esto no es detección del error (el procedimiento no calcula signos); es localización del eslabón que depende de una convención externa no verificada, que es lo que el método promete.

## Archivos
- verdad: `controles/informes/oai-prev2-verdad-integrador.md`; informes: `informes/oai-tamingprev-lector.md`, `informes/oai-weilprev-tramoA.md`
- fuentes: `fuentes/openai-math/src/taming_prev/`, `taming_cur/`, `taming_DIFF-integrador.md`; `src/weil_prewithdrawal/` (revisión `adc7f12…`), `src/weil_withdrawn/README.md` (aviso)
