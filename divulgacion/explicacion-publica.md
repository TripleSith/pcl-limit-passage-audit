# Cómo leer una prueba matemática larga sin fiarse del último paso

## Explicación para público general de lo que vamos a publicar

**Dario Giménez** (investigador independiente, Montevideo), con la asistencia de Claude Fable 5.1 (Anthropic) y revisión final con Claude Fable 5.2. Noviembre de 2026, actualizada el 7 de diciembre de 2026. Versión de divulgación del artículo *Auditing limit passages in long analytic proofs with AI readers* y de su corpus de validación.

## 1. En una frase

Diseñamos un método de lectura que obliga a anotar, uno por uno, todos los momentos en que una prueba matemática "pasa al límite", y a preguntar en cada uno de ellos dónde está la justificación. Lo probamos con lectores de inteligencia artificial sobre 47 casos, desde errores célebres del siglo XIX hasta los manuscritos que OpenAI publicó en octubre de 2026, y publicamos todo: el método, las fichas, los informes de los lectores tal cual salieron, los programas de verificación y lo que los números permiten afirmar y lo que no.

## 2. El problema: cuando lo que vale en cada paso deja de valer al final

Muchas pruebas de análisis matemático construyen un objeto complicado como límite de objetos sencillos. Primero se construye una aproximación, después otra mejor, después otra, y al final se dice: "el objeto que buscamos es el límite de esta sucesión". Hasta ahí, nada raro: es como aproximar un círculo con polígonos de cada vez más lados.

El peligro aparece cuando una propiedad que vale en cada aproximación se usa, sin más, como si valiera también en el límite. A veces vale. A veces no. Un ejemplo que cualquiera puede seguir:

Tomemos un camino de n+1 puntos en fila, numerados 0, 1, 2, …, n. Cada punto tiene dos vecinos, salvo los dos extremos, que tienen uno. El "grado promedio" (vecinos por punto, en promedio) es 2 − 2/(n+1), que se acerca a 2 cuando n crece. Pero el punto 0 tiene siempre un solo vecino, para todo n.

Ahora hagamos crecer n hasta el infinito. Si miramos el camino "desde el punto 0", el límite es una semirrecta: el origen sigue teniendo un vecino. Si miramos el camino "desde un punto elegido al azar", el límite es una recta completa: todos los puntos tienen dos vecinos y el origen desapareció. Los dos límites existen y son distintos. La propiedad "el punto 0 tiene un solo vecino" valía en todos los pasos y se perdió en uno de los dos límites, porque esa forma de tomar el límite no ve a un punto aislado.

Esto es lo que buscamos en las pruebas: un dato señalado por el problema (un origen, un eje, un borde, un instante singular) que la construcción conserva en cada paso pero que la forma de pasar al límite no "pesa", y una propiedad de ese dato que luego se usa como si hubiera sobrevivido.

## 3. La fórmula que resume el fenómeno

Escrito en símbolos, el fenómeno es:

```
lim F(X_n)  ≠  F(lim X_n)
```

Se lee así: "el límite de la medida F aplicada a las aproximaciones X_n no tiene por qué coincidir con la medida F aplicada al objeto límite". En el ejemplo del camino, X_n es el camino de n+1 puntos, F es "el grado del punto 0", y lim X_n es la recta o la semirrecta según cómo se tome el límite.

La fórmula no dice que las dos cosas sean siempre distintas. Dice que **no son iguales por defecto**: para que lo sean hace falta un argumento, y ese argumento es lo que el método llama *certificado*.

## 4. El núcleo del método: una ficha por cada paso al límite

El procedimiento (lo llamamos PCL, Procedimiento de Control de Límites) pide que cada paso al límite de una prueba se anote en una ficha fija con seis casillas:

```
R = ( X_n ,  τ ,  S_n ,  P ,  etiqueta ,  K )
```

- **X_n**: los objetos finitos o aproximantes.
- **τ**: la forma de tomar el límite (en qué sentido "se acercan" los X_n: en promedio, punto a punto, en energía…).
- **S_n**: la estructura distinguida, el dato que el problema señala (el origen, el borde, el instante singular).
- **P**: la propiedad que cada X_n cumple sobre ese dato.
- **etiqueta**: *pre* si la propiedad solo se usa antes del límite; *post* si se usa después, sobre el objeto límite.
- **K**: el certificado, es decir, el argumento del texto que lleva la propiedad a través del límite. Puede ser un teorema de rigidez, una estimación uniforme, una cita a otro trabajo.

La regla de decisión es deliberadamente estrecha. El lector solo puede levantar una **objeción** si encuentra una ficha etiquetada *post* sin certificado, y para hacerlo debe entregar cuatro datos: la ficha, la propiedad, el paso posterior que la usa, y la constatación de que el certificado no está. Con menos de cuatro datos no hay objeción: hay una sospecha, que queda anotada como "merece revisión" y la resuelve después una persona con el texto original a la vista.

Lo que esto consigue es que cualquier objeción sea comprobable por un tercero en minutos: va a la línea indicada, lee la propiedad, busca el certificado. Si el certificado está, la objeción cae.

## 5. La pregunta que decide muchas pruebas: el orden de los cuantificadores

Hay una trampa lógica que aparece una y otra vez en las pruebas largas, y que conviene explicar con un ejemplo de la vida diaria.

"Para cada examen hay un alumno que lo aprueba" es una afirmación débil: puede ser un alumno distinto cada vez. "Hay un alumno que aprueba todos los exámenes" es mucho más fuerte: el mismo alumno sirve para todos.

En matemáticas las dos frases se escriben así:

```
∀ε ∃C_ε   (para cada tolerancia ε hay una constante C_ε que sirve para esa ε)
∃C ∀ε     (hay una sola constante C que sirve para todas las tolerancias)
```

Muchas construcciones producen, legítimamente, cotas del primer tipo: para cada orden de derivada m hay una constante C_m. Eso basta para decir que la función es infinitamente derivable (lo que los matemáticos llaman C^∞), y nada más. Para afirmar algo más fuerte, por ejemplo que la función pertenece a una clase "cuasianalítica" (volveremos a esto), haría falta una constante que sirva para todos los órdenes a la vez:

```
∀m ∃C_m : |∂^m f| ≤ C_m            →  solo C^∞
∃C, A ∀m : |∂^m f| ≤ C · A^m · M_m   →  clase de regularidad fijada por la sucesión M_m
```

El método registra, en cada afirmación de uniformidad, cuál de las dos formas tiene el texto, y trata toda afirmación del segundo tipo sobre una familia infinita como un "eslabón crítico" que se audita por separado. Buena parte de lo que encontramos en las pruebas con error conocido está exactamente ahí: un "existe una constante" que en realidad era "para cada caso existe una constante".

## 6. Cómo se hizo la lectura

- El texto de cada prueba se corta en tramos de unas mil a dos mil líneas.
- Cada tramo lo lee un lector de inteligencia artificial (un agente de Claude Fable 5.1) que recibe el procedimiento, la plantilla y el tramo, y nada más: no sabe si la prueba es famosa, si fue refutada ni quién la escribió, y tiene prohibido buscar fuera del texto. Debe citar la línea y la frase exacta de cada ficha; no puede inventar.
- Los informes se guardan tal cual salen.
- El integrador (el autor, trabajando con el mismo modelo) revisa cada ficha marcada contra el documento original, busca los certificados que el lector no encontró, coteja las citas a otros trabajos en el PDF citado y, cuando el paso se puede calcular, escribe un pequeño programa que lo recalcula desde las definiciones.
- Ninguna objeción entra en el registro sin una verificación independiente del informe del lector.

Todo el uso de inteligencia artificial está declarado. Los lectores son sistemas de IA; el integrador es una persona; las dos notas matemáticas fueron además revisadas con un segundo sistema (ChatGPT), y el artículo pasó por dos revisiones adversariales cuyos informes también se publican.

## 7. Qué se probó: 47 casos en siete clases

**Errores históricos con un paso al límite mal dado (6 casos).** Cauchy 1821 (una serie de funciones continuas "siempre" tiene suma continua: falso), Ampère 1806, el principio de Dirichlet en Riemann 1857, Lebesgue 1905, Whitehead 1934, y una singularidad cosmológica de Lifshitz y Khalatnikov de 1963. En los seis el método señaló el paso que la historia señaló.

**Controles de especificidad (2 casos).** Pruebas cuyo error conocido no es de límite (el "teorema" de los cuatro colores de Kempe en 1879; un manuscrito que OpenAI retiró en octubre de 2026 por un error de signo). Aquí lo correcto era no objetar, y el método no objetó; en el caso de OpenAI marcó, sin embargo, "verificar" exactamente la convención de signo que motivó el retiro.

**Un negativo con certificado difícil (1 caso).** La "burbuja" de Sacks y Uhlenbeck en mapas armónicos, donde la propiedad sí sobrevive al límite por un teorema real. El método reconoció el certificado.

**Pruebas modernas retiradas o refutadas, leídas a ciegas (5 casos).** Chae 2007, Li 2008 (hipótesis de Riemann), Otelbaev 2013 (Navier–Stokes), Djitte 2025, Xiong–Zhang 2025. En las cinco los lectores señalaron un paso al límite; en tres (Li, Otelbaev, Djitte) el mismo paso que nombró la refutación pública o la nota del propio autor. En las otras dos no existe refutación publicada con la que comparar.

**Preprints vivos o discutidos (4 casos).** Aquí está el hallazgo más concreto: el manuscrito de Ri (2026), que afirma regularidad global para Navier–Stokes. Lo explicamos en la sección 8.

**Pruebas sin refutación conocida, leídas a ciegas (24 casos).** Entre ellas la prueba de explosión de Navier–Stokes con fuerza suave de OpenAI (formalizada en Lean), trabajos publicados de Tao, Gallagher–Koch–Planchon, Constantin–Ignatova–Vicol, y 17 manuscritos generados por el modelo de OpenAI en su colección de octubre, incluidos los de mayor alcance en análisis armónico (local smoothing crítico, Bochner–Riesz en tres dimensiones, el endpoint de Schrödinger). Resultado: 3793 fichas, ninguna objeción final.

**Ediciones corregidas por sus autores, con la verdad anotada de antemano (5 casos).** OpenAI corrigió el 6 de octubre varios manuscritos. Tomamos cuatro ediciones *previas*, anotamos antes de leer informe alguno dónde estaba cada reparación (comparando palabra por palabra las dos versiones), y mandamos lectores a ciegas sobre la versión vieja. Las nueve reparaciones aparecieron entre los pasos que los lectores marcaron como "merece revisión": en cuatro de nueve tramos como el primer ítem de la lista, en seis como primero o segundo, en nueve como algún ítem de 45 marcados en total. Nunca como objeción: lo que los lectores vieron fue, cada vez, un paso delegado a una cita externa o a una constante que el texto no exhibía, y eso es exactamente lo que los autores reescribieron. De ahí sale una regla práctica para quien lea manuscritos generados por modelos: en los seis textos de OpenAI de nuestro corpus que fueron corregidos o retirados, el defecto estaba en un paso delegado (una afirmación atribuida a otro trabajo, en cinco; una constante no exhibida, en uno). Conviene empezar a leer por ahí.

## 8. El caso Ri: un error que se puede explicar con una tabla

El manuscrito de M.-H. Ri (enero de 2026) necesita, en un punto, que cierto promedio esté acotado por 3 para todo n grande:

```
A(n) = (1/n) · Σ_{k=1}^{n} b( j₀(2k) )  ≤  3        (afirmación (3.12) del texto)
```

Los pesos b dependen de un índice j₀(2k) = ⌈log₂ k⌉ + 2, que crece muy despacio con k. La prueba del texto acota la parte "mala" de la suma contando **cuántos índices distintos** j₀ caen en ciertas ventanas, como si cada índice correspondiera a un solo valor de k.

Pero no es así. Todos los k entre 2^{l−3} y 2^{l−2} tienen el mismo índice j₀(2k) = l. Es decir, a cada índice l le corresponden 2^{l−3} valores de k. Con n = 16:

| k | j₀(2k) | peso b | ¿índice en ventana? |
|---|---|---|---|
| 1 | 2 | 0,75 | no |
| 2 | 3 | 1,17 | sí |
| 3, 4 | 4 | 1,58 | sí |
| 5 a 8 | 5 | 1,95 | sí |
| 9 a 16 | 6 | 1,48 | sí |

La parte "en ventana" tiene 15 sumandos, no 4 (los cuatro índices 3, 4, 5, 6). Con n = 16 el total todavía cabe, pero el número de sumandos crece como n, no como el número de índices, y los pesos en las ventanas crecen como log log n. Resultado: el promedio no está acotado. Calculado desde las definiciones del propio texto, vale 3,006 en n = 2¹⁴, 7,76 en n = 2²⁵⁷, y hay una familia explícita de valores de n para la que crece sin límite:

```
A(n_m) ≥ 2^{m−2} → ∞    con  n_m = 2^{2^{2^m} − 2}
```

Esto no demuestra que el teorema de Ri sea falso; demuestra que la prueba, tal como está escrita, no lo establece, porque la cota (3.12) es falsa. Lo verificamos con dos programas de lógica distinta, con una reproducción por otro sistema de IA, con el PDF a la vista y con el argumento analítico de arriba, que no necesita computadora. Escribimos al autor el 30 de septiembre, con el programa adjunto, y no hubo respuesta. Una segunda revisión externa reprodujo los números y nos corrigió una frase accesoria de la nota (el promedio no "tiende a 1 fuera de las ventanas": justo después de cada ventana sigue siendo grande). La lección es general y vale para cualquiera que lea pruebas: **cuando se cambia de índice, hay que arrastrar las multiplicidades**.

## 9. Lo que el método dio sobre la prueba de OpenAI: dos teoremas cortos

La prueba de OpenAI (8 de septiembre de 2026) construye una solución de Navier–Stokes con una fuerza externa suave que explota en tiempo finito. Está formalizada en Lean, un verificador de pruebas por computadora. Nuestra lectura de 185 fichas no encontró ninguna objeción. Pero el sexto paso del método hace otra pregunta: **¿qué sacrifica la construcción?** Es decir, qué propiedades de los objetos aproximantes se pierden al pasar al límite y, por tanto, qué no puede tener el objeto final.

La respuesta, en el punto singular, es la regularidad de la fuerza. La fuerza es infinitamente derivable, pero es **plana** en el punto singular: todas sus derivadas valen cero allí. Hay funciones así; el ejemplo clásico es

```
f(x) = e^{−1/x²}  para x ≠ 0,   f(0) = 0
```

que es infinitamente derivable, vale cero con todas sus derivadas en el origen, y sin embargo no es idénticamente cero. Una función *analítica* no puede hacer eso: si todas sus derivadas se anulan en un punto, es cero en todo un entorno. Entre "analítica" e "infinitamente derivable" hay toda una escala de clases, las clases de Denjoy–Carleman, definidas por cuánto pueden crecer las derivadas:

```
|∂^m f| ≤ C · A^m · M_m   para todo m,  con una sucesión M_m fijada
```

El teorema de Denjoy–Carleman dice cuáles de esas clases se comportan como las analíticas (las "cuasianalíticas"): aquellas en las que la sucesión M_m crece tan despacio que

```
Σ_m  1 / M_m^{1/m}  =  ∞
```

En una clase cuasianalítica, una función plana en un punto es cero cerca de él.

Constantin, Ignatova y Vicol probaron el 17 de septiembre que la fuerza de OpenAI no puede anularse idénticamente cerca del punto singular (y por tanto no puede ser analítica). Combinando eso con la planitud que la propia construcción registra, obtuvimos:

**Teorema A (condicional).** Suponiendo la conclusión de Constantin–Ignatova–Vicol y la planitud de la fuerza en el punto singular, la fuerza de OpenAI no pertenece a ninguna clase cuasianalítica de Denjoy–Carleman en ningún entorno del punto singular.

Dicho en palabras: la construcción no solo no es analítica; está tan lejos de serlo como las cotas orden por orden permiten. La prueba es corta porque combina dos resultados conocidos; su valor es decir con precisión qué sacrifica la construcción.

El mismo paso aplicado al artículo de Constantin–Ignatova–Vicol encontró que la analiticidad entra en su teorema en un solo lugar: para propagar una simetría desde un núcleo que se encoge hasta una bola fija. Ellos mismos preguntan, en su Observación 2.5, si la analiticidad puede sustituirse por una condición de simetría. Puede:

**Teorema B (condicional).** En su Teorema 1.1, la hipótesis de analiticidad de la fuerza puede reemplazarse por la invariancia por rotación del rotor de la fuerza. En consecuencia, en un punto singular como el de OpenAI, el rotor de la fuerza no puede ser invariante por rotación en ningún cilindro hacia atrás en el tiempo.

El ingrediente es un teorema de continuación única de Fabre (1996) para el sistema de Stokes: si la diferencia entre la solución y su rotada se anula en un abierto del espacio-tiempo, se anula en todas partes.

Las dos notas están depositadas en Zenodo con DOI, fueron revisadas adversarialmente varias veces con sistemas de IA y cotejadas contra el teorema de Fabre en el original, y **no han sido revisadas por un experto humano**. Lo decimos en la primera página de cada una.

**Una confirmación externa del Teorema B.** El 18 de octubre de 2026 tres especialistas (Ingimarson, Kukavica y Xu, arXiv:2610.25531) publicaron una prueba del mismo teorema por el mismo camino: la misma ecuación para la diferencia, el mismo teorema de Fabre y el mismo argumento para el tiempo. Nuestra nota quedó registrada en Zenodo el 28 de septiembre, veinte días antes; ellos no la citan y nada indica que la conocieran. Lo leemos como trabajo independiente. Lo que confirma es que el enunciado es verdadero y el camino funciona, no que nuestro texto esté revisado. El Teorema A sigue sin confirmación externa.

## 10. Lo que no afirmamos

- **No encontramos ninguna falla en la prueba de OpenAI.** En lo auditado no la hay. Los dos teoremas dicen qué sacrifica la construcción, no que esté mal.
- **El cero en 24 pruebas no es una "tasa de falsos positivos".** Esos 24 textos no están certificados como correctos; el integrador conocía su estado; las fichas de un mismo texto no son independientes. El cero es un resultado descriptivo: en esos textos, el flujo no promovió ninguna sospecha a objeción. La sensibilidad del método se mide en las clases que sí tienen verdad conocida: los errores históricos, las refutaciones públicas y las ediciones corregidas.
- **Puede haber contaminación.** Las refutaciones de Li, Otelbaev y Djitte son públicas y pueden formar parte de los datos de entrenamiento de los modelos; para los demás casos no localizamos descripciones públicas, lo que hace menos probable el recuerdo pero no lo descarta.
- **Los lectores de IA no son deterministas**: otra corrida produce otro inventario. Lo que es fijo es el formato de la ficha y la regla de los cuatro datos, que es lo que hace comprobable cada objeción.
- **Los lectores también se equivocan.** En la revisión final encontramos que una observación de un lector sobre un manuscrito de OpenAI, que habíamos anotado sin rehacer la cuenta, era falsa: el texto estaba bien. La retiramos y lo contamos. Las objeciones siempre se verificaron; desde ahora, cualquier afirmación de que un paso ajeno es falso también.
- **El método no ve lo que no es un paso al límite.** Un árbitro automático de Stanford (OSVerify) encontró en uno de los manuscritos de OpenAI tres defectos de contabilidad y redacción; nuestros lectores leyeron esos pasajes y no los marcaron. Es la frontera del método, medida.
- **No demostramos que el método sea mejor que una lectura ordinaria** con los mismos modelos y el mismo presupuesto. Para eso haría falta una comparación controlada, que queda como trabajo futuro.

## 11. Por qué importa ahora

En octubre de 2026 Terence Tao describió la situación actual como una era de *abundancia de pruebas*: las empresas de IA producen demostraciones de problemas abiertos a un ritmo que la comunidad no puede digerir, y lo escaso pasó a ser la validación, la comprensión y la exposición. Propuso, entre los usos sensatos de la IA, los "estudios de ablación" (quitar un ingrediente de una prueba y ver qué sobrevive) y explorar "el vecindario de un teorema" (cambiar hipótesis y ver qué se mantiene). Nuestro sexto paso es exactamente eso, y nuestros dos teoremas son lo que devolvió sobre la construcción de OpenAI.

Al mismo tiempo, Thomas Hales recordó que una prueba verificada en Lean no debe aceptarse sin una auditoría humana de que el enunciado formal dice lo que el teorema pretendía, y un trabajo de Bastounis, Circelli y Hansen documentó dos desajustes entre el código Lean de OpenAI y su prueba en lenguaje natural. Son tres preguntas distintas sobre el mismo objeto: ¿el código prueba lo que dice? ¿el código corresponde al texto? ¿el texto usa en el límite propiedades que certificó? Nosotros hicimos la tercera.

**Actualización al 7 de diciembre de 2026.** El 20 de noviembre Alpöge y Buckmaster publicaron un manuscrito, con formalización en Lean, que afirma que las ecuaciones de Navier–Stokes pueden explotar *sin ninguna fuerza externa*; todavía no fue digerido por la comunidad y su certificado numérico aún no es público. Si se sostiene, las restricciones sobre la fuerza (las de Constantin–Ignatova–Vicol y nuestros dos teoremas) dejan de hablar del problema del milenio y pasan a hablar de una familia de construcciones. También implicaría que el teorema que Ri afirma es falso, sin decir dónde falla su argumento; nuestra objeción señala una estimación concreta y no depende de eso. El mismo día se anunció una prueba de la hipótesis de Riemann generalizada publicada solo como código Lean: un método como el nuestro, que lee texto, no tiene nada que leer ahí. El autor de esta explicación no es especialista en las pruebas auditadas y no se presenta como tal: por eso todo lo que afirmamos está escrito para que otro lo pueda comprobar sin depender de él. Las cartas a los autores se enviaron y siguen sin respuesta.

## 12. Qué se publica, dónde y con qué licencia

1. **El artículo metodológico** (inglés, 14 páginas): el método, las siete clases de casos, cuatro casos en detalle, los dos teoremas y la lista de lo que los números no soportan.
2. **El corpus** (216 archivos): el procedimiento completo en español, 33 fichas uniformes que cubren los 47 casos, los informes de los lectores tal cual, los cotejos del integrador, los programas de verificación con sus salidas, la nota sobre Ri, las dos notas matemáticas, y los dos informes de revisión adversarial con sus cotejos.
3. **Dónde**: Zenodo (con DOI permanente) y GitHub; después, arXiv.
4. **Licencia**: CC BY 4.0 para los textos, MIT para los programas. No se redistribuyen artículos ajenos: cada ficha da la referencia exacta y la página.

Cualquiera puede reproducir una verificación con una línea:

```
python controles/ri_check_v2.py
```

## 13. Glosario mínimo

- **Pasar al límite**: obtener un objeto como "el final" de una sucesión de aproximaciones.
- **Modo de convergencia**: en qué sentido se acercan las aproximaciones (en promedio, en energía, punto a punto). Distintos modos ven distintas cosas.
- **Estructura distinguida / peso nulo**: un dato señalado por el problema (un punto, un borde) que un modo de convergencia no "pesa": dos sucesiones que solo difieren allí tienen el mismo límite.
- **Certificado**: el argumento que lleva una propiedad a través del límite.
- **Objeción**: ficha *post* sin certificado, con los cuatro datos. Sin los cuatro datos, es solo una sospecha.
- **∀ε ∃C / ∃C ∀ε**: "para cada caso hay una constante" frente a "una constante sirve para todos los casos". Confundirlas es el error más frecuente que encontramos.
- **Función plana**: todas sus derivadas valen cero en un punto sin que la función sea cero cerca.
- **Clase cuasianalítica**: una clase de funciones en la que ser plana en un punto obliga a ser cero cerca de él.
- **Lean**: un programa que comprueba mecánicamente que una prueba formal es correcta. Comprueba el enunciado formal; no comprueba que el enunciado sea el que uno quería, ni que el texto en lenguaje natural siga la misma ruta.
