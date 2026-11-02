# Control positivo histórico (física): Lifshitz y Khalatnikov (1963), "la singularidad cosmológica no es genérica"

Aplicación del Procedimiento de Control de Límites a un argumento físico con error reconocido por
sus propios autores. Auditoría estructural hecha primero desde fuentes secundarias (Belinski,
arXiv:0910.0374; Landau–Lifshitz, *Teoría clásica de los campos*, §§117–119; BKL 1970) y cotejada
después con el **texto primario en ruso** (Лифшиц, Халатников, "Проблемы релятивистской космологии",
УФН 80(3), 1963, 391–438; `controles/fuentes/lifshitz-khalatnikov-1963-ufn-ru.pdf`, texto extraído
en `.txt`). La versión inglesa (Adv. Phys. 12, 185–249) sigue bajo suscripción; las páginas se dan
en la numeración de УФН. Fecha: 27 de septiembre de 2026.

---

## 1. El argumento auditado

**Pregunta (Landau, fines de los años 50).** ¿La singularidad cosmológica es un fenómeno general de
la relatividad general, o aparece solo en soluciones particulares con simetría?

**Argumento de Lifshitz y Khalatnikov (1963), en esquema.**
1. Cerca de una singularidad temporal, en coordenadas sincrónicas, se busca la solución de las
   ecuaciones de Einstein en vacío como expansión asintótica en potencias de t con exponentes de
   Kasner (p₁, p₂, p₃), p₁ + p₂ + p₃ = p₁² + p₂² + p₃² = 1, dependientes del punto del espacio
   ("solución de Kasner generalizada").
2. Se supone que cerca de t = 0 dominan los términos con derivadas temporales y que los términos con
   derivadas espaciales son despreciables ("solo importan las derivadas temporales").
3. Se cuenta el número de funciones arbitrarias de las tres coordenadas espaciales que contiene la
   solución así construida: resultan **tres**.
4. La solución general de las ecuaciones de Einstein en vacío debe contener **cuatro** funciones
   arbitrarias de tres variables (tras fijar el gauge). Como 3 < 4, la solución con singularidad no es
   general: la singularidad es propia de soluciones especiales.

**Refutación.** Penrose (1965): bajo condiciones genéricas hay incompletitud geodésica (singularidad
en otro sentido, sin decir nada sobre la estructura de los campos). Belinski, Khalatnikov y Lifshitz
(1970): el paso 2 es falso en el límite. En una época de Kasner uno de los exponentes es negativo y
el término espacial correspondiente, despreciable al principio, crece hasta dominar y produce un
"rebote" a otra época de Kasner; el régimen es oscilatorio e interminable (mixmaster), y la solución
oscilatoria general contiene las cuatro funciones arbitrarias. Los autores corrigieron su propia
conclusión. Belinski (2009): "Landau nos preguntó si la singularidad es general; la respuesta
emergió en 1969 en la forma de la conjetura BKL".

---

## 1 bis. Citas del texto primario (УФН 1963) que sostienen cada registro

| Registro | Página УФН | Cita (ruso, abreviada) | Qué establece |
|---|---|---|---|
| Conteo general | 393 | "общее решение уравнений гравитации должно содержать восемь различных физически произвольных функций пространственных координат"; para el campo gravitatorio libre "четырьмя функциями" (nota: prueba formal en el apéndice A, p. 426) | 8 funciones con materia, 4 en vacío: el entero de referencia |
| Registro 1 (ansatz) | 400–401 | Métrica (3,6) g_αβ = t^{2p₁} l_α l_β + t^{2p₂} m_α m_β + t^{2p₃} n_α n_β con exponentes de Kasner (3,2), funciones de las coordenadas; "особенность… действительно является истинной особенностью при всех значениях показателей, за исключением (0, 0, 1)" | La solución de Kasner generalizada, con un exponente negativo (p₁ < 0 < p₂ < p₃, (3,3)) |
| **Registro 2 (descarte uniforme)** | 405 | "легко проверить, что отброшенные в уравнениях (3,31)–(3,32) члены действительно малы по сравнению с оставленными"; los términos espaciales proyectados (3,34) tienen órdenes t^{−2(1−p₃)}, t^{−(1+2p₂−p₃)}, t^{−(1+p₃)}, "которые все меньше, чем t^{−2}" | La pequeñez se comprueba **con los exponentes p₁, p₂, p₃ fijos** de una época; es exactamente la forma ∀ época ∃ cota, usada después como ∃ cota ∀ t → 0 |
| **Registro 2, caso vacío** | 402 | "При выполнении условия (3,20) главные члены в компонентах тензора P_αβ оказываются имеющими порядки величины [t^{−2p₂}, t^{−2p₃}…] и не отражаются в главном порядке на уравнениях (3,15)"; nota: los términos de corrección "меньшего порядка, чем t^{−2p₃}, и потому малы по сравнению с написанными" | En vacío el término de curvatura espacial peligroso (el asociado al exponente negativo p₁, de orden t^{−2p₁} → ∞) no se descarta por pequeñez: se **anula imponiendo la condición (3,20) l·rot l = 0**. Esa condición es la ligadura extra que reduce las cuatro funciones a tres. El certificado que hace válido el descarte es exactamente lo que cuesta la función que falta |
| Registro 3 (conteo) | 406 | "Оно содержит семь произвольных функций координат: помимо трех функций, фигурировавших уже в отсутствие материи…" | 3 en vacío, 7 con materia, para la solución de una época |
| Registro 4 (conclusión) | 406, 409 | "Это число, однако, на 1 меньше, чем требовалось бы для общего случая, так что это решение не является общим"; "Решения же, имеющие физическую особенность, обладают степенью общности, недостаточной… «мерой нуль»" | La conclusión de no genericidad, apoyada en el conteo de una época |
| Apéndice E | 434 | "метрика (Е,1)–(Е,2) содержит всего три физически независимые функции" | Confirma el 3 en la otra parametrización |

El cotejo confirma lo que la auditoría estructural había supuesto, y lo afina. Con materia
(p. 405) el descarte se justifica comparando potencias de t a exponentes fijos, sin estimación
uniforme en t hasta la singularidad. En vacío (p. 402) el texto es más explícito: el término que
crecería (curvatura espacial asociada al exponente negativo) se elimina imponiendo la condición
(3,20), y esa condición es la que quita la cuarta función. Es decir, el propio texto muestra que
"descarte válido" y "una función menos" son la misma operación. BKL 1970 hacen lo contrario:
no imponen (3,20), dejan crecer el término, y el régimen oscilatorio recupera la cuarta función.
El registro 2 queda localizado en dos páginas del original, con el mecanismo a la vista.

---

## 2. Paso 0: preparación

- **Interfaz**: el conteo de funciones arbitrarias de la solución asintótica.
- **Conclusión final**: la singularidad no es genérica.
- **Objetos finitos X_n**: la solución en una época de Kasner dada, o equivalentemente los términos
  de la expansión hasta un orden fijo, en un intervalo de tiempo alejado de la singularidad.
- **Objeto límite**: el comportamiento cuando t → 0.
- **Modo de convergencia τ**: expansión asintótica formal en t; "términos despreciables" en el orden
  dominante.
- **Estructura distinguida S_n**: los términos con derivadas espaciales, de peso nulo en el orden
  dominante de cada época (por eso se descartan), pero de peso creciente cuando t → 0 a lo largo de
  la dirección del exponente negativo.
- **El entero determinante**: el número de funciones arbitrarias (3 frente a 4).

---

## 3. Paso 1: inventario de registros

| # | Pasaje | Operación | Modo τ | Estructura | Propiedad P | Justificación | Uniformidad | pre / post | Certificado | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Ansatz de Kasner generalizado | 2 (expansión asintótica) | formal | — | la métrica cerca de t = 0 tiene forma de potencias | ecuaciones a orden dominante | a cada época | pre | cálculo | sólido como ansatz local |
| 2 | "Los términos con derivadas espaciales son despreciables cerca de la singularidad" | 13 (uniformidad) + 6 (descartar el comportamiento subdominante) | orden dominante | los términos espaciales | pequeñez relativa de los términos descartados | comparación de potencias de t a exponentes fijos | se afirma: ∃ época ∀ t posteriores hasta 0 (uniforme en el camino a la singularidad) | **post**: se usa para describir el límite t → 0 | **ninguno**: los exponentes de Kasner incluyen uno negativo, y el término espacial asociado crece como t^{2p_min} con p_min < 0 | **objeción** |
| 3 | Conteo: 3 funciones arbitrarias | 12 (constantes fijadas por condición) | — | — | número de funciones libres de la solución construida | ligaduras de las ecuaciones 0-0 y 0-α sobre los coeficientes | exacto para la solución del registro 1 | pre | álgebra | sólido para esa solución |
| 4 | "Luego la solución con singularidad no es general" | conclusión sobre el límite | — | — | genericidad | 3 < 4 | depende de 2 | post | depende de 2 | rota si 2 falla |

---

## 4. Pasos 2–4: etiquetado, certificados, eslabón

La propiedad "los términos espaciales son despreciables" tiene dos versiones:

- **P_época**: en una época de Kasner fija, para t en un intervalo dado, los términos espaciales son
  pequeños frente a los temporales. Vale (registro 1–2 a etapa finita). Forma: ∀ época ∃ intervalo.
- **P_límite**: existe una época a partir de la cual los términos espaciales siguen siendo pequeños
  para todo t hasta la singularidad. Forma: ∃ época ∀ t → 0. Es lo que el registro 4 necesita para
  que el conteo hecho en una época describa el límite.

El argumento pasa de P_época a P_límite sin certificado. El certificado que faltaría es la
acotación uniforme de los términos descartados a lo largo de todo el camino a t = 0, y es
precisamente falsa: con un exponente de Kasner negativo, el término descartado crece sin cota y
fuerza una transición a otra época (el "rebote contra una pared de potencial" en la imagen de BKL y
Misner). La estructura distinguida, de peso nulo en el orden dominante de cada época, tiene peso
dominante en el límite.

**Eslabón crítico**: el registro 2, una uniformidad ∃∀ sobre la familia infinita de épocas que
separan cualquier instante de la singularidad. Es la Fórmula 4 del procedimiento en una expansión
asintótica: "cada orden es pequeño" (∀ orden ∃ cota) usado como "existe una cota para todos los
órdenes a lo largo del límite" (∃ ∀).

---

## 5. Paso 5: veredicto

**Objeción**, con los cuatro datos:
1. **Registro**: #2, el descarte uniforme de los términos con derivadas espaciales.
2. **Propiedad**: pequeñez de los términos descartados a lo largo de todo el camino a t = 0.
3. **Paso posterior que la invoca**: #4, el conteo de funciones arbitrarias trasladado al límite y la
   conclusión de no genericidad.
4. **Certificado ausente**: acotación uniforme de los términos espaciales; falsa por el exponente de
   Kasner negativo.

Clasificación: **pérdida puntuada** con entero determinante. El entero (número de funciones
arbitrarias) vale 3 en cada época y 4 en el límite oscilatorio: no se pierde una función, se gana
una, porque la estructura descartada aporta un grado de libertad que ninguna época ve por separado.
Es la semirrecta al revés: el promedio (una época) dice 3, el límite (todas las épocas encadenadas)
dice 4.

---

## 6. Comprobación contra la refutación conocida

BKL 1970 describen exactamente el mecanismo del registro 2: el término espacial asociado al exponente
negativo crece, produce la transición de Kasner y el régimen oscilatorio contiene las cuatro funciones
arbitrarias. Belinski (2009) resume: la afirmación literal "solo importan las derivadas temporales"
es correcta únicamente en los casos no oscilatorios (materia rígida, dimensión mayor que diez, modelos
subcríticos), es decir, exactamente cuando el certificado existe. Coincidencia completa con el
registro 2 como origen del error.

---

## 7. Modelo de entrada y salida (estructural; el numérico requiere el sistema de Bianchi IX)

| | Entrada A (con certificado) | Entrada B (sin certificado) |
|---|---|---|
| Situación | Materia rígida p = ε, o dimensión de espacio-tiempo > 10: todos los exponentes efectivos positivos | Vacío en 3+1: un exponente de Kasner negativo |
| Términos espaciales cuando t → 0 | decrecen uniformemente | uno crece sin cota |
| Régimen | asintótica de potencias monótona | oscilatorio (mixmaster), infinitas épocas |
| Funciones arbitrarias | las que dice el conteo de una época | una más que el conteo de una época |
| Conclusión sobre genericidad | el conteo por época vale en el límite | el conteo por época no vale en el límite |

Un modelo numérico (integrar Bianchi IX en vacío y medir el crecimiento del término espacial
descartado en cada época) es posible; no es necesario para la objeción, que es estructural y que el
texto primario confirma.

---

## 8. Lectura para el documento de física

Es el caso más limpio de la lista para la pregunta "dónde el universo real diverge del matemático":
- El "infinito" aquí es t → 0 con curvatura divergente. La conclusión física (genérica o no) dependía
  de una uniformidad en el camino al límite que no existía.
- Con un cutoff (Planck), el número de épocas de Kasner es finito y el argumento de 1963 vuelve a ser
  "correcto en cada época": la pregunta física real es cuántos rebotes caben antes del cutoff, y qué
  conteo de grados de libertad describe el estado allí. Es una pregunta de certificado con cutoff, no
  de infinito.
- Penrose y BKL son dos lados: incompletitud geodésica (global, sin estructura de campos) y
  asintótica local (estructura de campos, sin globalidad). El procedimiento distingue las dos
  propiedades y los dos tipos de límite.

## Referencias
- E. M. Lifshitz, I. M. Khalatnikov, *Investigations in relativistic cosmology*, Adv. Phys. 12 (1963)
  185–249. (Pendiente de lectura directa.)
- V. A. Belinski, I. M. Khalatnikov, E. M. Lifshitz, *Oscillatory approach to a singular point in the
  relativistic cosmology*, Adv. Phys. 19 (1970) 525–573.
- V. Belinski, *Cosmological singularity*, arXiv:0910.0374 (2009). Fuente secundaria usada.
- L. D. Landau, E. M. Lifshitz, *The Classical Theory of Fields*, 4ª ed., §§117–119.
- R. Penrose, Phys. Rev. Lett. 14 (1965) 57.
- C. W. Misner, Phys. Rev. Lett. 22 (1969) 1071 (mixmaster).
