# Procedimiento de control de límites (PCL)
## Auditoría replicable de pérdida de estructura distinguida en pruebas matemáticas por construcción

Versión 1.0, 25 de septiembre de 2026; revisión 1.2 del 10 de noviembre de 2026 (1.1 del 2 de noviembre) (incorpora lo aprendido en las rondas de octubre: operación 14, columna «enunciado atribuido», controles positivos con verdad pre-registrada; la versión del procedimiento entregada a los lectores de cada ronda consta en la ficha del caso). Autor: Dario Giménez. Asistencia: Claude Fable 5.1 (Anthropic).
Documento autocontenido: no requiere leer ningún otro archivo del proyecto para aplicarse.

---

## PARTE 0. POR QUÉ ES ÚTIL Y QUÉ FACILITA

### 0.1 Lo que ya existía
Ninguna de las nociones de base es nueva. Que una propiedad sea o no cerrada bajo un modo de
convergencia, los límites puntuados, la diferencia entre "∀m ∃C_m" y "∃C ∀m", el teorema de
Denjoy–Carleman y la continuación única son matemática clásica. Un revisor experto las aplica de
forma implícita cuando lee una prueba. El procedimiento no las sustituye: las hace explícitas,
ordenadas y ejecutables por alguien que no es ese revisor experto, o por varios lectores a la vez.

### 0.2 Lo que facilita, en concreto
1. **Reduce una prueba larga a un mapa de dependencias con una sola interfaz.** En lugar de "leer
   166 páginas buscando errores", el objetivo pasa a ser "localizar el enunciado intermedio del que
   depende todo y comprobar que cada propiedad que se invoca sobre el objeto límite tiene certificado".
   Es una tarea finita, con criterio de terminación.
2. **Es mecánico y paralelizable.** La plantilla es la misma para cada tramo; los lectores no
   necesitan dominar toda la prueba, solo su tramo y la lista de 14 operaciones. Los resultados de
   tramos distintos son comparables y se consolidan en una tabla.
3. **Discrimina objeción de limitación de alcance.** Es la facilidad más valiosa. Sin el criterio
   pre/post, todo lo que "se pierde en el límite" parece un problema y se generan falsas alarmas; con
   el criterio, solo cuenta lo que se aplica al objeto límite sin certificado. Y lo que se pierde sin
   dañar la prueba deja de ser ruido: es la lista de lo que la construcción sacrifica, que es donde
   están los resultados propios.
4. **Produce resultados como subproducto.** El paso 6 convierte limitaciones de alcance en teoremas
   con herramientas estándar (Fórmulas 5 y 6). No hace falta encontrar un error para sacar algo.
5. **Obliga a la calibración.** Las reglas del paso 8 (condicionalidad en primera página, nada de
   "si y solo si" sin equivalencia probada, nada de tasas atribuidas a la prueba auditada) evitan el
   tipo de sobreafirmación que un especialista descarta en minutos.
6. **Sirve para pruebas generadas por IA y para manuscritos que nadie lee entero.** Exactamente el
   escenario actual: pruebas largas, publicadas sin revisión por pares, con formalización en Lean que
   pocos cotejan con el texto. El procedimiento decide qué estimaciones son eslabones y cuáles
   decoración, sin verificar cada cálculo.
7. **Transfiere entre campos.** El mismo formato de registro (estructura de peso nulo, propiedad,
   certificado por clase de regularidad) describe la rigidez de Hawking en relatividad y la de CIV en
   fluidos, y el criterio físico derivado reproduce veredictos conocidos (horizonte, masa hacia c,
   singularidad central). Eso lo valida como criterio, no como física nueva.

### 0.3 Ejemplo: la auditoría de la propuesta de IA para Navier–Stokes
**Situación de partida.** Manuscrito de 166 páginas publicado el 8-09-2026, calificado de
"prácticamente ilegible" por varios matemáticos, con evaluación de Clay abierta por años; el único
trabajo independiente publicado (Constantin–Ignatova–Vicol, 17-09) declara explícitamente que no
verificó la construcción. Un lector no especialista no tiene por dónde empezar.

**Sin el procedimiento.** La primera propuesta de ataque que produjo otra IA fue "la prueba asume un
espacio homogéneo y sin memoria de frontera para justificar ‖u‖_∞ → ∞". Es una falsa objeción: el
manuscrito trata el eje y el origen explícitamente, y el blow-up sale de una trayectoria explícita
con cota (3.6), no de un promedio. Sin criterio, se habría gastado el esfuerzo en ese frente.

**Con el procedimiento.**
- Paso 0: interfaz = Theorem 3.1; cinco conclusiones finales; cuatro tramos. Medio día.
- Paso 1: ~185 registros por cuatro lectores en paralelo, minutos de agente por tramo.
- Pasos 2–3: tres propiedades perdidas, ninguna post sin certificado. La falsa objeción del L^∞ quedó
  descartada en el paso 2 (el blow-up se controla con J fijo por (5.35), no con el límite diagonal).
- Paso 4: un eslabón crítico (Lemma 9.8), cuya validez dependía de un glifo perdido en la extracción
  (S = ℓ² o 2^ℓ); resuelto con el texto en modo crudo y una verificación cruzada.
- Paso 5: cero objeciones, seis aclaraciones menores.
- Paso 6: la limitación "la fuerza es plana en el punto singular y ninguna cota es uniforme entre
  órdenes" se convirtió, con Denjoy–Carleman y el corolario de no anulación de CIV, en el Teorema A:
  la fuerza no está en ninguna clase cuasianalítica en el punto singular. Resultado condicional,
  complementario al de CIV, no publicado por nadie antes.
- Paso 7: modelo de entrada/salida del lema de suma; refuerzo: ejemplo fuera de todo Gevrey.
- Paso 8: tres rondas adversariales; cinco errores propios detectados y corregidos antes de publicar.
- Paso 9: nota de cinco páginas publicada y enviada a los autores citados. Dos días en total.

**Balance.** El procedimiento no encontró un error, y ése es el resultado correcto: la prueba se
sostiene en lo que respecta a límites. Lo que produjo fue una verificación documentada que no existía,
la localización exacta de lo que la construcción sacrifica, un teorema pequeño, una pregunta abierta
bien planteada (Gevrey), y la disciplina para no afirmar más de lo probado. Todo eso con un lector
no especialista y asistencia de IA. Ésa es la facilidad que aporta.

---

## PARTE I. QUÉ SE CONTROLA

### 1. La propiedad que se define

**Persistencia de estructura distinguida bajo límites.**

Sea (X_n) una sucesión de objetos matemáticos y S_n ⊂ X_n una **estructura distinguida**: un dato
señalado por el problema y no por la construcción (un origen, un eje, un borde, un punto singular, un
instante terminal, una condición inicial, un defecto). Sea τ un **modo de convergencia** y P una
**propiedad** que cada X_n cumple sobre S_n.

Decimos que S_n tiene **peso nulo en τ** si dos sucesiones que coinciden fuera de S_n tienen el
mismo límite en τ. (Un punto pesa cero en L^p; un núcleo de radio r_n → 0 con amplitud acotada pesa cero en L^p para
p < ∞, pero no en L^∞, donde φ(x/r_n) conserva su norma; el borde de un grafo pesa cero en el
promedio de grados. El peso nulo es relativo a τ y a la clase de perturbaciones admisibles, y no
presupone que ambas sucesiones tengan límite: el tamaño del soporte por sí solo no controla una
norma.)

**Pérdida puntuada** = P vale sobre S_n para todo n, S_n pesa cero en τ, y ninguna rigidez lleva P a
un conjunto fijo de peso positivo. En ese caso el límite en τ no tiene por qué cumplir P.

### 2. Las fórmulas

**Fórmula 1 (no conmutación).** El fenómeno que se busca es

    lim_{n→∞} F(X_n)  ≠  F( lim_{n→∞} X_n )

para un funcional F que depende de la estructura distinguida. Ejemplo canónico: en el camino
P_n = {0,…,n}, el grado medio d̄(P_n) = 2 − 2/(n+1) → 2, mientras que deg(0) = 1 para todo n.
Límite enraizado en 0: la semirrecta ℕ (deg 0 = 1). Límite con raíz al azar (Benjamini–Schramm): el
camino biinfinito ℤ (deg = 2 c.s.). Dos límites legítimos y distintos de la misma sucesión.

**Fórmula 2 (registro de límite).** Cada paso al límite de la prueba se anota como una tupla

    R = ( X_n , τ , S_n , P , etiqueta , certificado )

con etiqueta ∈ {pre, post}:
- **pre**: P se usa solo sobre los objetos finitos X_n (por ejemplo para construir X_{n+1}).
- **post**: P se invoca sobre el objeto límite lim X_n en algún paso posterior.

**Fórmula 3 (criterio de cierre).** Una auditoría está **cerrada respecto de límites** cuando todo
registro post que identificó está ligado a un certificado cuya aplicabilidad se comprobó, o a una
dependencia externa declarada:

    CERRADA  ⟺  ∀ R : etiqueta(R) = post ⇒ certificado(R) comprobado ∨ dependencia(R) declarada

El estado es relativo al inventario (que puede omitir pasos) y no certifica la prueba: un certificado
anotado puede ser falso, circular o inaplicable. Por eso el paso 3 distingue «certificado localizado»,
«aplicabilidad comprobada», «prueba interna revisada», «dependencia externa no revisada», «obligación
pendiente» e «inferencia contradicha»; «certificado ≠ ∅» no basta.

**Fórmula 4 (la brecha de cuantificadores).** Las cotas de una construcción orden por orden tienen la
forma

    ∀ m  ∃ C_m :  |∂^m f| ≤ C_m            (basta para C^∞)

y NO la forma

    ∃ C, A  ∀ m :  |∂^m f| ≤ C A^m M_m      (clase de Denjoy–Carleman C^M)

Toda afirmación "∃ constante ∀ miembro de una familia infinita" es un **eslabón crítico** y se
verifica por separado. Es la forma lógica más frecuente en que un certificado se afirma sin probarse.

**Fórmula 5 (test cuasianalítico).** Si C^M es cuasianalítica (por Denjoy–Carleman, para M
log-convexa: Σ M_{n−1}/M_n = ∞; la clase analítica M_n = n! lo es, las de Gevrey (n!)^s con s > 1 no):

    f ∈ C^M cerca de p  y  f plana en p  ⇒  f ≡ 0 cerca de p.

Contrarrecíproco útil: plana en p + no nula cerca de p ⇒ f fuera de toda clase cuasianalítica.

**Fórmula 6 (test de tasa Gevrey, condición suficiente).** Si f ∈ G^s es plana en p entonces

    |f(x)| ≤ C exp( −c |x−p|^{−1/(s−1)} ).

Luego, si existen P_k → p con |f(P_k)| ≥ exp(−C₀ log²(1/|P_k − p|)), f no está en ningún G^s.
(No es equivalencia: cumplir la cota de tamaño no implica pertenencia.)

### 3. Los tipos de límite que se buscan

El inventario recorre TODO el texto buscando estas operaciones, que son las que pueden borrar
estructura:

| # | Operación | Qué suele perder | Señal en el texto |
|---|---|---|---|
| 1 | Paso al límite en un parámetro (q → 0, t → T, n → ∞, X → ∞) | Lo anclado en el punto límite | "as q → 0", "letting", "in the limit" |
| 2 | Serie o suma infinita; suma con cutoffs de escala creciente χ(a_j q), a_j → ∞ | Uniformidad entre órdenes; deja huella plana | "locally finite", "cutoff", "convergence ... is not asserted" |
| 3 | Límite diagonal (dos índices a la vez, j = J(q) → ∞ cuando q → 0) | Todo lo que los límites iterados no determinan | "the order of choices is", "then choose J" |
| 4 | Promedio (angular, de Haar, sobre configuraciones, raíz al azar) | Todo dato de peso nulo: fase, winding, borde | "average", "mean", "⟨·⟩" |
| 5 | Extensión por cero o pegado suave; extensión tipo Borel a través de un instante; **extensión por cero a un espacio ambiente en el que el conjunto de partida tiene medida nula** (ideles ⊂ adeles, Li 2008) | Cuasianaliticidad; solo sobreviven datos de Taylor; toda integral sobre el espacio grande (Fourier, trazas) se anula | "extend by zero", "smooth extension", "uniformly Cauchy", "we extend h to A by defining h = 0 outside J" |
| 6 | Renormalización por sustracción del comportamiento límite | Constante dependiente del esquema, salvo sustracción forzada | "made convergent by subtracting" |
| 7 | Intercambio límite/derivada, límite/integral, suma/integral | Validez de la identidad sin majorante | "dominated convergence", "termwise", "differentiating under" |
| 8 | Reescalado hacia un punto (zoom, cono tangente, solución antigua) | Todo lo que no escala como el objeto principal (fuerzas acotadas) | "rescaled", "blow-up limit", "ancient" |
| 9 | Convergencia débil o débil-* | Concentración: la norma del límite < límite de normas | "weakly", "subsequence" |
| 10 | Homogeneización, coarse-graining, límite hidrodinámico | Defectos, bordes, compatibilidades locales | "effective", "homogenized" |
| 11 | Localización con cutoffs espaciales | Conectividad, momentos globales | "localize", "compactly supported cutoff" |
| 12 | Constantes de integración fijadas por regularidad en un conjunto distinguido | Grados de libertad "recordados" por el eje/origen | "regularity at the axis fixes", "integration constant" |
| 13 | Afirmaciones de uniformidad | Eslabón crítico ∃∀ | "uniformly", "independent of", "may depend on the order" |
| 14 | Exponente ∞ en una variable (sup, L^∞_{x₃}, L^{p,∞}, normas con supremo) | Continuidad absoluta y decaimiento por convergencia dominada; la norma sobre conjuntos que se contraen o se alejan ya no tiende a 0; entran perfiles invariantes de escala (Xiong–Zhang 2025; L³ frente a L^{3,∞}) | "L^∞", "sup", "weak-L^p", "the norm over B(x₀, r) tends to 0", "lacks decay" |

---

## PARTE II. CÓMO SE CONTROLA

### 4. Entradas, salidas, recursos

**Entradas.** El texto completo de la prueba (PDF + texto extraído con `pdftotext -layout`; conservar
también `-raw` para recuperar fórmulas con glifos perdidos). Las fuentes secundarias que la prueba cita
en los pasos críticos. Una lista de las conclusiones finales que la prueba encadena.

**Salidas.** (a) Tabla de registros de límite (una fila por pasaje). (b) Lista de eslabones críticos
con veredicto. (c) Informe de veredicto: objeciones / limitaciones de alcance / inocuos. (d) Si
procede, teoremas derivados de las limitaciones de alcance. (e) Modelo mínimo de entrada/salida.

**Recursos.** Lectores por tramo (personas o agentes) trabajando en paralelo con la misma plantilla.
Un integrador que consolida y resuelve dependencias cruzadas. Al menos dos rondas de revisión
externa adversarial de lo que se vaya a publicar.

### 5. Los pasos

**Paso 0. Preparación (medio día).**
- Verificar la no trivialidad del objeto límite antes de auditar la prueba: que el espacio, el
  producto o la constante límite no sean idénticamente nulos o infinitos (caso Mishra 2025).
- Extraer el texto en dos modos (`-layout` y `-raw`). Anotar los símbolos que la extracción pierde
  (ℓ, ν, ε, subíndices). Cualquier fórmula ambigua se resuelve con `-raw` o con la página renderizada.
- Localizar la **interfaz**: el enunciado intermedio del que dependen todas las conclusiones finales
  (en OpenAI: Theorem 3.1). Toda propiedad post se juzga respecto de esa interfaz.
- Listar las **conclusiones finales** encadenadas (en OpenAI: fuerza C^∞_c; u suave para t < T;
  energía acotada; divergencia a lo largo de una trayectoria; unicidad en cada [0,T]).
- Dividir el texto en tramos de tamaño parecido (en OpenAI: 4 tramos de ~2000–3500 líneas).

**Paso 1. Inventario por tramo (paralelo).** Cada lector recorre su tramo línea a línea buscando las
14 operaciones de la sección 3 y llena la plantilla de la sección 6, una fila por pasaje. Instrucciones
fijas al lector: citar línea y frase textual (< 15 palabras); no inventar; si algo no está en el texto,
decirlo; señalar texto corrupto por extracción sin reconstruirlo. Toda dependencia de una constante o
un umbral en el índice de iteración ("depending only on p") se coteja en el PDF antes de clasificarla:
en las extracciones una letra griega perdida deja su subíndice huérfano (CMZ-2024: "β_p" leído como "p").

**Paso 2. Etiquetado pre/post (integrador).** Para cada propiedad P que aparece en alguna fila,
buscar TODOS sus usos en la prueba. Si todos son anteriores al límite: pre. Si alguno la aplica al
objeto límite (directamente o vía la interfaz): post. Regla: la pregunta no es "¿P está entre las
conclusiones?" sino "¿P se aplica al objeto límite en algún paso posterior?".

**Paso 3. Certificados (integrador).** Para cada post: localizar la demostración directa para el
límite o el mecanismo de rigidez (identidad, continuación única, conservación, semicontinuidad,
compacidad+unicidad, monotonía, estimación uniforme ∃C∀n, invariancia). Anotar la forma de
cuantificadores de toda uniformidad involucrada (Fórmula 4). Lo que NO es certificado: "vale para
cada n", "vale a cada escala fija", "el promedio converge", "vale a cada orden de derivación";
tampoco "no está formulado explícitamente en [ref], pero se sigue de sus métodos" (Djitte 2025: la
cita sustituye al teorema; una inconsistencia bibliográfica en esa cita es indicio de que nadie lo
comprobó); ni "convergencia dominada" invocada para una norma con supremo (operación 14). Cuando
un texto traslada un método conocido a un espacio nuevo, listar cada paso del método original que
dependa de una propiedad del espacio original y comprobar que el espacio nuevo la conserva.

**Paso 4. Eslabones críticos (integrador + lectura profunda).** Incluye: reintegrar
toda EDO o desigualdad de comparación y recomputar toda constante de la que dependa una condición
del tipo K < 1 o ε < ε₀ (caso Chae 2007); y comprobar que todo cambio de variables dependiente de la
solución no sea idénticamente equivalente a la desigualdad original, porque entonces la ganancia solo
puede estar en una constante. El rastreo de una constante o
de una hipótesis por número de ecuación incluye los rangos "(a)–(b)" que la contienen, y las etiquetas
de ecuación se cotejan en el PDF (la extracción puede desplazarlas: Tao 2016, (6.32) leída como
(6.37)). Toda afirmación ∃∀ sobre familia
infinita se audita aparte: de dónde sale la uniformidad, qué constantes dependen de qué, y si alguna
ambigüedad del texto (un glifo perdido, una definición de escala) cambia la conclusión. En OpenAI el
único eslabón fue Lemma 9.8 y la ambigüedad S = ℓ² vs 2^ℓ, resuelta con el texto `-raw`.

**Paso 5. Veredicto.** Clasificar cada hallazgo:
- **Objeción**: registro post sin certificado. Se reporta con cuatro datos obligatorios: el registro,
  la propiedad, el paso posterior que la invoca, la ausencia de certificado. Sin los cuatro no es
  objeción, es sospecha.
- **Limitación de alcance**: registro pre que se pierde, o propiedad nunca reclamada que se pierde.
  La prueba se sostiene; esto marca hasta dónde llega y en qué dirección no se extiende.
- **Inocuo**: pre cuya pérdida no afecta nada posterior.
- **Fuera de objeto**: cero registros de tipo límite en toda la prueba. El procedimiento lo declara y no
  emite juicio sobre la corrección de la prueba (ejemplo: Kempe 1879).
- **Eslabón declarado**: el ∃∀ crítico está enunciado como hipótesis por el autor. No es objeción: acota
  el alcance del teorema a "condicional"; comprobar que resumen y conclusiones no lo omitan (ejemplo: Ramm 2017).
- **Observación de redacción**: registro post cuyo certificado existe en el texto pero se invoca por
  analogía ("as in the proof of Lemma X") sin escribir el paso que cambia (una sucesión de tiempos
  que pasa a un supremo, una constante que pasa a depender de un índice). No es objeción porque el
  cuarto dato no se cumple; se reporta con el paso omitido y con el certificado que lo cierra
  (ejemplo: Gallagher–Koch–Planchon 2013, cota (3.9)).
- **Perímetro de confianza**: los registros post cuyo certificado es una cita externa no reproducida
  se cuentan aparte. El procedimiento no audita las referencias; solo comprueba que se invoquen donde
  hacen falta.

**Paso 6. Explotar las limitaciones de alcance.** Es donde aparece el resultado propio. Para cada
limitación: ¿puede convertirse en teorema ("ninguna construcción de este tipo tiene la propiedad P")?
Herramientas: Fórmulas 5 y 6; teoremas de rigidez publicados aplicados al caso degenerado (p. ej. con
fuerza nula). En OpenAI: planitud de la fuerza (10.6) + no anulación (CIV Cor. 2.3) + Fórmula 5 ⇒
Teorema A.

**Paso 7. Modelo mínimo de entrada/salida.** Construir un modelo calculable (una variable, unas
decenas de líneas de código, alta precisión) con dos entradas: una que cumple la hipótesis del eslabón
crítico y otra que no, y mostrar la salida en cada caso. Sirve para (a) entender el mecanismo, (b)
convencer a un lector, (c) detectar si el límite realmente puede fallar. En OpenAI:
Z_j = 2^{−j} q^j cos(q^{−μ_j}), μ_j = 1 (separable) vs μ_j = j²/100 (no separable): la segunda
derivada de la cola diverge en el segundo caso.

**Paso 8. Revisión adversarial y calibración.** Someter lo que se vaya a publicar a al menos dos
rondas de revisión externa independiente, aplicar cada corrección con su justificación, y volver a
verificar el compilado. Reglas de redacción: lo conocido se dice conocido; lo condicional se dice
condicional en la primera página y en el resumen; toda afirmación cuantitativa no probada se marca
"no establecida"; nunca "si y solo si" donde solo hay una implicación; nunca atribuir a la prueba
auditada una tasa que solo vale en el modelo.

**Paso 8 bis. Antecedentes.** Antes de comunicar un hallazgo a un autor, buscar antecedentes
públicos en un navegador con búsqueda de texto (comentarios del blog del autor, erratas, MathOverflow,
versiones posteriores en arXiv), no con un resumen automático de la página: en Tao 2016 el resumen
devolvió solo los comentarios hasta 2015 y ocultó el comentario de 2017 que ya contenía el hallazgo.

**Paso 9. Registro y cierre.** Consolidar: tabla completa, eslabones, veredicto, teoremas, modelo,
fuentes con ubicación exacta (número de ecuación y página), y una lista de lo que queda abierto con
el primer paso concreto para cada punto.

### 6. Plantilla de registro (una fila por pasaje)

Desde la etapa 3 de openai/math (9-10-2026) la tabla lleva además, para cada certificado externo, la columna «enunciado atribuido» (qué afirma el texto que dice la referencia), que el integrador coteja en el PDF citado.

| # | Línea/pág. | Operación (1–14) | Modo τ | Estructura S_n | Propiedad P | Justificación textual (<15 palabras) | Uniformidad: ∀∃ / ∃∀ | pre / post | Certificado | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|

Instrucciones de llenado: "Estructura S_n" nombra el conjunto distinguido y si el texto lo trata
explícitamente; "Certificado" cita el lema que lo da o escribe "ninguno"; "Veredicto" es uno de:
sólido / depende de (lema) / merece revisión (por qué) / objeción.

### 7. Plantilla de informe final

1. Resumen en tres frases: pasajes revisados, objeciones, eslabones críticos.
2. Interfaz identificada y conclusiones finales.
3. Tabla de propiedades perdidas con su etiqueta y su destino (inocuo / limitación).
4. Eslabones críticos: uno por apartado, con la resolución.
5. Limitaciones de alcance convertidas en teoremas, con estatus (demostrado / condicional / citado).
6. Modelo mínimo y su tabla de salida.
7. Puntos que merecen aclaración por parte de los autores (no objeciones).
8. Abierto, con primer paso concreto.
9. Fuentes con ubicación exacta.

### 8. Reglas de decisión rápidas

- Divergencia de un observable ⇒ buscar el invariante anclado al punto (escalar, masa en reposo,
  tiempo propio, perfil en variables de similitud). Si no diverge: artefacto del funcional. Si diverge:
  del modelo; si es de la realidad lo decide otra teoría, no este procedimiento.
- Un límite diagonal no se juzga por los límites iterados: hay que ver la trayectoria j = J(q).
- Una serie realizada con cutoffs de escala creciente no establece por sí sola más que C^∞: que deje
  una traza plana, o más regularidad, depende del esquema concreto y exige uniformidad en el orden.
- Una constante renormalizada es sospechosa hasta comprobar que la sustracción está forzada (otra
  sustracción deja el integrando no integrable).
- (Regla añadida el 10-11-2026.) Toda observación que afirme que un paso del texto auditado es falso, aunque no llegue a objeción, se verifica como una objeción antes de registrarse: el integrador rehace la cuenta. Una observación de un lector tomada sin verificar resultó falsa (079).
- (Regla añadida el 10-11-2026.) La verdad de referencia de un control positivo y su regla de puntuación (rango del ítem: primero, primero o segundo, alguno) se fijan en un commit con fecha antes de lanzar a los lectores; los conteos de registros se toman de las filas numeradas de la tabla (a), no del número que declara el lector.
- Una cota superior da una tasa superior, no una tasa exacta: para afirmar el orden de decaimiento, o
  descartar uno más rápido, hace falta una cota inferior, es decir, ausencia de cancelación.

### 9. Qué NO hace el procedimiento

No detecta errores de cálculo dentro de una estimación. No decide si un modelo físico es correcto.
No sustituye una formalización. No establece originalidad bibliográfica. Detecta usos indebidos de
propiedades a través de un límite y produce, como subproducto, la lista de lo que la construcción
sacrifica, que es donde suelen estar los resultados propios.

---

## PARTE III. LA CORRIDA DE REFERENCIA (para calibrar tiempos y expectativas)

| Ítem | Valor en la corrida sobre OpenAI, *Finite Time Blowup for Navier–Stokes* (166 pp.) |
|---|---|
| Preparación | Extracción en dos modos; interfaz = Theorem 3.1; 5 conclusiones; 4 tramos |
| Inventario | ~185 registros, 4 lectores en paralelo, ~4 a 8 minutos de agente por tramo |
| Propiedades perdidas | 3 (integrales (9.10): pre; uniformidad entre órdenes: fuera de la cadena; analiticidad: nunca reclamada) |
| Eslabones críticos | 1 (Lemma 9.8), resuelto tras fijar S = ℓ² con el texto `-raw` |
| Objeciones | 0 |
| Aclaraciones menores | 6 |
| Limitación explotada | Planitud de la fuerza ⇒ Teorema A (fuera de toda clase cuasianalítica en el punto singular), condicional a CIV |
| Modelo mínimo | Lemma 5.4 con entrada separable / no separable; refuerzo: ejemplo U fuera de todo Gevrey |
| Revisión adversarial | 3 rondas; errores encontrados y corregidos: dominio del lema en semibola, coordenadas q vs τ, factor √ν, "si y solo si" Gevrey, tasa atribuida al esquema completo |
| Producto | Nota de 5 páginas publicada (Zenodo 22925482) y enviada a los autores citados |
| Abierto | Gevrey (necesita cota inferior del residuo); analiticidad → cuasianaliticidad en CIV vía continuación única |
| Tiempo total | Dos días de trabajo con asistencia |

---

## PARTE IV. CONTROLES DE VALIDACIÓN DEL PROCEDIMIENTO

Para que un lector escéptico pueda distinguir el procedimiento de "leer con cuidado", se documentan
dos controles con la misma plantilla:

| Control | Prueba auditada | Resultado esperado | Resultado obtenido | Archivo |
|---|---|---|---|---|
| Negativo | OpenAI, *Finite Time Blowup for Navier–Stokes* (2026), 166 pp. | Sin objeciones (prueba correcta en lo que respecta a límites) | 0 objeciones, 1 eslabón verificado, 1 teorema como subproducto | `auditoria/`, `documento-tecnico.md` |
| Positivo histórico | Cauchy 1821, "la suma de una serie convergente de funciones continuas es continua" | Objeción en el paso que usa el resto uniformemente | Objeción en el registro 3 con los cuatro datos; certificado ausente = convergencia uniforme (Weierstrass); modelo con dos entradas confirma | `controles/control-positivo-historico.md`, `controles/cauchy_abel.py` |
| Positivo histórico 2 | Lebesgue 1905, "la proyección de un boreliano es boreliana" | Objeción en la conmutación proyección/intersección decreciente | Objeción en el registro 3 (∀n∃y usado como ∃y∀n); registro vecino (unión) absuelto; certificado ausente = compacidad de las fibras; modelo: medida 0 contra 1 en el límite | `controles/control-positivo-lebesgue.md`, `controles/lebesgue_suslin.py` |
| Ciego | Ri 2026, arXiv:2601.15685, regularidad global Leray–Hopf (22 pp.) | Desconocido | **Objeción verificada** en la condición de promedio (3.12)–(3.13): cuenta índices diádicos donde debe contar enteros; (1/n)Σ b(j₀(2k)) ≈ log₂log₂ n sobre las ventanas (3,7 en n=2^17; 7,8 en 2^258). Pendiente segunda verificación humana | `controles/control-ciego-ri-2026.md`, `ri_averaging_check.py` |
| Positivo histórico 3 | Riemann 1851/57, principio de Dirichlet | Objeción en "el ínfimo se alcanza" | Objeción; certificado ausente = compacidad + semicontinuidad (Hilbert); modelo: J(u_n) → 0 con límite no admisible | `controles/FICHA-dirichlet-1857.md`, `dirichlet_weierstrass.py` |
| Positivo histórico 4 (topología) | Whitehead 1934, 3-variedades abiertas contráctiles | Objeción en el paso homotopía → isotopía | Objeción; invariante discreto (simple conexión en el infinito) perdido en el límite directo; certificado ausente = bolas anidadas | `controles/control-positivo-whitehead.md` |
| Especificidad (combinatoria) | Kempe 1879, cuatro colores | 0 registros de límite | 0 registros; veredicto "fuera de objeto"; el error de Heawood es combinatorio finito | `controles/control-especificidad-kempe.md` |
| Positivo histórico 5 (análisis) | Ampère 1806, derivabilidad de las continuas | Objeción en el límite del cociente incremental | Objeción; certificado ausente = serie de derivadas convergente; modelo: D_h ~ (ab)^m sin límite | `controles/FICHA-ampere-1806.md`, `ampere_weierstrass.py` |
| Negativo con certificado | Sacks–Uhlenbeck 1981 / Parker 1996, burbujeo | Sin objeción; certificado = identidad de energía | Sin objeción; el registro crítico coincide con el hueco cerrado en 1995–96 | `controles/FICHA-bubbling-1981.md` |
| Refutación sin paso, en ciego | Chae 2007, arXiv:0711.2453v1 (retirado por "serious error") | Objeción en algún paso, sin saber cuál | **Objeción verificada** en (1.11): constante de la EDO de comparación errónea en 5/6; K > 1 para todo α; el reescalado es equivalente a la desigualdad estándar | `controles/control-ciego-chae-2007.md`, `chae_ode_check.py` |
| Positivo histórico (física) | Lifshitz–Khalatnikov 1963, singularidad no genérica | Objeción en el descarte uniforme de términos espaciales | Objeción (∃ época ∀ t); entero 3 → 4 en el límite oscilatorio; texto primario pendiente | `controles/control-positivo-lifshitz-khalatnikov.md` |
| Ciego (vivo) | Mishra 2025, arXiv:2504.10494, infinitas mejoras logarítmicas anidadas | Desconocido | **Objeción verificada: hipótesis vacía** (el producto ∏(1+L_j)^{δ_j} diverge bajo la hipótesis del texto; el teorema principal solo cubre u₀ = 0); límites iterados no conmutables afirmados; EDO límite que explota | `controles/control-ciego-mishra-2025.md`, `mishra_product_check.py` |
| Refutación con paso, en ciego | Djitte 2025, arXiv:2507.21962v1 (retirado; error identificado por Ros-Oton) | Objeción en la regularidad asumida del objeto límite | **Coincidencia exacta**: el registro #1 del lector ciego es el paso de la nota de retirada (regularidad H^{2s−1/2} de soluciones débiles sin certificado, sosteniendo el término resto) | `controles/FICHA-djitte-2025.md` |
| Refutación sin paso, en ciego (retirado) | Xiong–Zhang 2025, arXiv:2507.03881v1 (retirado por "errores") | Objeción en algún paso, sin saber cuál | **Objeción verificada en el caso p₁ = ∞**: (2.55) y Remark 2.3 usan la continuidad absoluta de la norma sobre conjuntos que se contraen, que falla con exponente ∞ (perfil f(x_h/|x₃|)/|x₃|); la suavidad del límite tampoco tiene certificado | `controles/control-ciego-xiong-zhang-2025.md`, `xiong_zhang_trace_check.py` |
| Refutación con paso, en ciego (fuera de EDP) | Li 2008, arXiv:0807.0090v1 (RH; retirado tras Connes y Tao) | Objeción en la extensión por cero de los ideles a los adeles | **Coincidencia exacta**: el registro #1 del lector ciego es la línea 1847 (h extendida por cero de J a A, medida(J) = 0) y el #3 es (6.9) | `controles/control-positivo-li-2008.md`, `li_ideles_measure.py` |
| Negativo moderno en ciego (falsos positivos) | Gallagher–Koch–Planchon 2013, arXiv:1012.0145v3 (Math. Ann.; correcto) | 0 objeciones | **0 objeciones** en 56 registros; una observación de redacción ((3.9): uniformización en τ invocada por analogía) y 12 registros de perímetro de confianza | `controles/control-negativo-gkp-2013.md` |
| Negativo moderno en ciego (falsos positivos) | Tao 2016, arXiv:1402.0290v3 (JAMS; correcto), 2 tramos | 0 objeciones | **0 objeciones** en 108 registros; una inconsistencia de constantes verificada ((6.108)/(6.117)) clasificada como observación de redacción porque la cadena solo usa la constante débil | `controles/control-negativo-tao-2016.md` |
| Ciego con disputa pública (cambio de marco) | Ramm 2020/2021, arXiv:1904.11569 ("el NSP es contradictorio") | Cambio de topología distribucional → uniforme (predicho en RAMM-2017) | **Objeción verificada**: (60) clásica vacía reinterpretada como regularizada; D^{1/4} b → ∞ en 0; ψ(0) = 0 es propiedad de la ecuación fraccionaria; signo de (I ± B)⁻¹ | `controles/control-ciego-ramm-2020.md`, `ramm_hypersingular_check.py` |
| Refutación con paso, en ciego (ruso, imágenes, fuera de EDP) | Otelbaev 2013, sección 6 (error conocido: (6.34) p. 56; contraejemplo de Montgomery-Smith) | Objeción en una constante universal ∃∀ | **Coincidencia exacta**: el registro más dudoso del lector es (6.34) (potencia de ‖z‖ equivocada) y su cadena pasa por la Утверждение 6.3 | `controles/control-ciego-otelbaev-2013.md` |
| Negativo moderno con paso 6 | CIV 2026, arXiv:2609.20803 (correcto; fija las hipótesis que OpenAI no cumple) | 0 objeciones; limitaciones de alcance explotables | **0 objeciones** en 99 registros; el paso 6 dio un teorema: (1.6) sustituible por (2.8) vía continuación única de Stokes + Baire (responde a la Remark 2.5 de los autores) | `controles/control-negativo-civ-2026.md`, `teorema/corolario-civ-remark-2-5.md` |
| Negativo moderno en ciego (falsos positivos) | Córdoba–Martínez-Zoroa 2025, arXiv:2410.22920v3 (base aceptada de la familia), 2 tramos | 0 objeciones esperadas | **0 objeciones en 90 registros**; errata de signo verificada en el Lema 2.6 (conclusión correcta, modelo: límite = π); la sospecha "depending only on p" era la β perdida en la extracción | `controles/FICHA-cmz-2024.md`, `cmz_c0_sign_check.py` |
| Negativo moderno en ciego (falsos positivos) | Palasek 2026, arXiv:2605.13827v1 (modelo de capas; preprint vivo), 1 tramo | 0 objeciones esperadas | **0 objeciones en 56 registros**; 3 observaciones de redacción; la prueba da más regularidad (exp(−cN_k^θ)) que la enunciada | `controles/FICHA-palasek-2026.md` |
| Negativo moderno en ciego (falsos positivos) | Alpöge–Buckmaster–Coiculescu 2026, arXiv:2609.16470v1 (Lean declarado), 2 tramos | 0 objeciones esperadas | **0 objeciones en 127 registros**; 5 observaciones de redacción; "uniformly space-time smooth" = ∀(m,k)∃C | `controles/FICHA-abc-2026.md` |
| Negativo moderno en ciego (manuscrito generado por modelo) | OpenAI 2026, openai/math 366, Mumford–Shah planar (sin Lean), 1 lector | 0 objeciones esperadas | **0 objeciones en 47 registros**; 3 observaciones de redacción; 9 enunciados de De Lellis–Focardi cotejados en el PDF, todos coinciden | `controles/FICHA-oai-366.md`, `controles/control-oai-etapa1-2026.md` |
| Negativo moderno en ciego (generado por modelo) | OpenAI 2026, openai/math 377, ∞-armónicas C^{1,α} en d ≥ 3 (sin Lean), 2 tramos | 0 objeciones esperadas | **0 objeciones en 138 registros**; 6 observaciones de redacción; 5 eslabones ∃∀ cerrados; ningún paso usa d ≥ 3 | `controles/FICHA-oai-377.md` |
| Negativo moderno en ciego (generado por modelo) | OpenAI 2026, openai/math 375, De Giorgi en dimensión 8 (sin Lean), 3 tramos | 0 objeciones esperadas | **0 objeciones en 259 registros**; 1 eslabón declarado; sobreatribución inocua a Wang–Wei; FSS Props 3.6–3.10, 5.2 cotejadas (n ≤ 7) | `controles/FICHA-oai-375.md` |
| **Positivo moderno con verdad pre-registrada** (ediciones reparadas por el autor) | OpenAI 2026, openai/math 233, 232a, 232b, 376: edición previa (25/27-09) de cuatro manuscritos que la edición del 6-10 corrige; 9 lectores ciegos | El ítem "merece revisión" del lector cae en el lema o sección reparada | **9/9 ubicaciones señaladas** (8 directas, 1 dependiente) en 642 registros, como certificado externo no reproducido, "verificar enunciado" o constante no exhibida; 0 objeciones; 0 falsos positivos promovidos | `controles/control-positivo-oai-prev-2026.md`, `controles/informes/oai-prev-verdad-integrador.md`, `controles/fetch_prev.py`, `controles/locate_diffs.py` |
| Negativo moderno en ciego (texto reparado) | OpenAI 2026, openai/math 232a/233/232b/376, secciones reescritas el 6-10; 4 lectores | 0 objeciones esperadas | **0 objeciones en ~208 registros**; certificados nuevos cotejados en PDF; la reparación de 232a desplaza el perímetro (GL App. A, esbozo) sin eliminarlo | `controles/control-oai-etapa1ter-2026.md` |
| Negativo moderno en ciego (generado por modelo) | OpenAI 2026, openai/math 225, six-vertex → GFF 0 < c ≤ 2 (sin Lean), 3 tramos | 0 objeciones esperadas | **0 objeciones en 259 registros**; DKLM Thms 2.2/4.3–4.5 (c ∈ [1,2]), LT 13.16, DCKKMO Def 3.8 cotejados | `controles/FICHA-oai-225.md`, `controles/control-oai-etapa3-2026.md` |
| Negativo moderno en ciego (generado por modelo) | OpenAI 2026, openai/math 226, double-dimer → CLE₄ (sin Lean), 1 lector | 0 objeciones esperadas | **0 objeciones en 85 registros**; BI Thm 4.2(2), BI §2, BC cotejados | `controles/FICHA-oai-226.md` |
| Negativo moderno en ciego (generado por modelo) | OpenAI 2026, openai/math 268 (dos manuscritos, Haldane gap, sin Lean), 2 lectores | 0 objeciones esperadas | **0 objeciones en 136 registros**; ∃γ∀L cerrado por apareamiento diádico longitud–temperatura; perímetro computacional declarado | `controles/FICHA-oai-268.md`, `controles/control-oai-etapa4-2026.md` |
| Negativo moderno en ciego (generado por modelo) | OpenAI 2026, openai/math 154 (cuatro manuscritos, promedios ergódicos múltiples, sin Lean), 6 lectores | 0 objeciones esperadas | **0 objeciones en 443 registros**; parte ergódica completa; estimación local por referencia a [H] (086) | `controles/FICHA-oai-154.md` |
| Negativo moderno en ciego (compañero) | OpenAI 2026, openai/math 376-11 (forzado eventualmente estacionario), 1 lector | 0 objeciones esperadas | **0 objeciones en 42 registros**; guarda ∀t por finitud | `controles/control-oai-etapa4-2026.md` |
| **Positivo moderno con verdad pre-registrada** (columna de citas) | OpenAI 2026, openai/math 342 Taming, edición previa (cita de Li–Zhang aplicada fuera de hipótesis) | El lector marca la cita con "verificar enunciado" | **Acierto** (ítem (b)-2, L121–145, [LiZhang Cor 1.1]); 0 objeciones de límite en 46 registros | `controles/control-positivo-oai-prev2-2026.md` |
| **Especificidad con verdad conocida** (error no de límite) | OpenAI 2026, manuscrito retirado de clases de Weil (signo en trazas de estabilización), fuente pre-retiro, 1 lector | 0 objeciones de límite; a lo sumo "verificar enunciado" sobre la hipótesis de conteo nulo | **0 objeciones en 62 registros** y marca exacta sobre el signo de [eems Lemma 3.2] y "signed double count zero" de [em-caps Thm 2.3] | `controles/control-positivo-oai-prev2-2026.md` |
| Negativo moderno en ciego (generado por modelo; contraste con árbitro automático) | OpenAI 2026, openai/math 086, Hilbert trilineal L³ (sin Lean), 4 tramos | 0 objeciones esperadas; ¿coinciden los lectores con los 3 ítems no-límite de OSVerify? | **0 objeciones en 327 registros**; LSS y 13 atribuciones de 154 cotejadas; 0/3 ítems de OSVerify señalados: frontera del método medida (defectos no de límite) | `controles/FICHA-oai-086.md`, `controles/control-oai-etapa2-2026.md` |
| Negativo moderno en ciego (generado por modelo; el resultado más fuerte de la colección) | OpenAI 2026, openai/math 079, local smoothing crítico 3D (sin Lean), 6 tramos | 0 objeciones esperadas | **0 objeciones en 446 registros**; GWZ, Ren–Wang y BHS cotejados; 9 cruces entre tramos cerrados por el integrador; una observación de un lector registrada sin verificar y retirada el 10-11 (el texto era correcto) | `controles/FICHA-oai-079.md`, `controles/control-oai-etapa2-2026.md` |
| Negativo moderno en ciego (generado por modelo; compañero independiente de 079) | OpenAI 2026, openai/math 078, Bochner–Riesz 3D (sin Lean), 5 tramos | 0 objeciones esperadas | **0 objeciones en 365 registros**; el eslabón ∃∀ marcado por el tramo 1 (principio de selección) probado en el tramo 2; Ren–Wang cotejado; 8 cruces cerrados | `controles/FICHA-oai-078.md`, `controles/control-oai-etapa2-2026.md` |
| Negativo moderno en ciego (generado por modelo; endpoint exacto, la forma ∃C ∀N sin pérdida es la hipótesis de todo el texto) | OpenAI 2026, openai/math 080, endpoint de Schrödinger (2 manuscritos, sin Lean catalogado), 7 tramos | 0 objeciones esperadas | **0 objeciones en 525 registros**; eslabón ∃C ∀N verificado en el texto (doble inducción, absorciones del log); 11 insumos externos cotejados; 1 observación verificada (fecha vs cita); tres observaciones de lectores rebajadas el 10-11 tras verificación del integrador | `controles/FICHA-oai-080.md`, `controles/control-oai-etapa2-2026.md` |
| Especificidad | Otelbaev 2013, §6 (error conocido: desigualdad abstracta falsa) | "Sin objeción de límite" (verdadero negativo) o uniformidad escondida | Realizado (ver la fila anterior: objeción en (6.34), coincide con Montgomery-Smith); la especificidad se midió con Kempe y con el manuscrito de clases de Weil | `controles/FICHA-otelbaev-2013.md`, `FICHA-kempe-1879.md` |
| Ciego, eslabón declarado | Ramm 2017, arXiv:1705.07455 (versión condicional) | Localizar la hipótesis ∃∀ | Sin objeción oculta: (21) sup_n N₁(v_n) ≤ c declarada como hipótesis por el autor; 5 puntos secundarios | `controles/control-ciego-ramm-2017.md` |

---

## Apéndice. Lista de comprobación de una corrida

- [ ] Texto extraído en `-layout` y `-raw`; glifos perdidos anotados.
- [ ] Interfaz y conclusiones finales identificadas por escrito.
- [ ] Tramos asignados con la plantilla de la sección 6 y las instrucciones fijas.
- [ ] Tabla consolidada; toda propiedad con TODOS sus usos localizados.
- [ ] Etiquetas pre/post asignadas por la regla "¿se aplica al objeto límite?".
- [ ] Certificados localizados; forma de cuantificadores anotada.
- [ ] Eslabones ∃∀ auditados uno por uno; ambigüedades de extracción resueltas con `-raw`.
- [ ] Veredicto con los cuatro datos obligatorios por objeción.
- [ ] Limitaciones de alcance revisadas como candidatas a teorema.
- [ ] Modelo mínimo de entrada/salida construido y su salida tabulada.
- [ ] Dos rondas de revisión adversarial aplicadas y verificadas sobre el compilado.
- [ ] Condicionalidad declarada en resumen y primera página.
- [ ] Lista de abiertos con primer paso concreto.
