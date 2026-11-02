# El libro de límites: un protocolo para auditar la pérdida de estructura distinguida en pasos al límite

**Autor:** Dario Giménez
**Asistencia:** Claude Fable 5.1 (Anthropic)
**Versión:** 1, 23 de septiembre de 2026. Nota metodológica, independiente de cualquier aplicación concreta.

---

## 0. Propósito

Muchas pruebas y muchos modelos físicos toman un límite: una serie que se suma, una sucesión de aproximaciones que converge, un promedio sobre configuraciones cada vez mayores, un reescalado hacia un punto, una extensión suave a través de un instante. En cada uno de esos pasos, propiedades que valían para los objetos finitos pueden dejar de valer para el objeto límite. Esta nota da un vocabulario para registrar esos pasos, un criterio para decidir cuándo una propiedad perdida rompe la cadena de razonamiento y cuándo es inocua, y un catálogo de mecanismos que permiten certificar que una propiedad sí sobrevive.

La nota no introduce un concepto matemático nuevo. Que una propiedad sea o no cerrada bajo un modo de convergencia es una cuestión clásica. Lo que la nota aporta es el protocolo: la forma de aplicar esa cuestión sistemáticamente a una prueba larga o a un modelo, con una regla de decisión que no depende del gusto del lector.

---

## 1. La imagen guía

Un camino finito P_n con vértices 0, 1, …, n. Su grado medio es 2 − 2/(n+1) y tiende a 2. El vértice 0 tiene grado 1 para todo n.

- Con la raíz fija en 0, el límite es la semirrecta ℕ: el origen sigue teniendo grado 1.
- Con la raíz elegida al azar (límite de Benjamini–Schramm), el límite es el camino biinfinito ℤ: todo vértice tiene grado 2.

Los dos límites existen y son distintos. No hay conflicto con "1,999… = 2". Son dos funcionales distintos sobre la misma sucesión, y la topología en la que se toma el límite decide cuál sobrevive. Suponer que el origen "pierde" su grado 1 en el límite equivale a convertir la semirrecta en un círculo: cómodo para el cálculo, falso para el objeto.

Forma general:

    lim_n F(X_n) ≠ F(lim_n X_n)

cuando F depende de una estructura distinguida que la noción de convergencia empleada no conserva.

---

## 2. Definiciones

**Estructura distinguida.** En una sucesión de objetos X_n, un subconjunto o dato S_n señalado por el problema: un origen, un eje, un borde, un defecto, una condición inicial, un punto singular, un instante terminal.

**Peso de una estructura en un modo de convergencia.** Dado un modo de convergencia τ (norma, convergencia débil, promedio, convergencia local en compactos, reescalado), decimos que S_n tiene peso nulo en τ si dos sucesiones que coinciden fuera de S_n tienen el mismo límite en τ. Ejemplos: un punto tiene peso nulo en L^p; un núcleo de radio r_n → 0 tiene peso nulo en cualquier norma sobre una bola fija; el borde de un grafo tiene peso nulo en el promedio de grados.

**Propiedad.** Un predicado P sobre objetos. P vale "sobre S_n" si su enunciado solo involucra el objeto restringido a S_n o anclado en S_n.

**Pérdida puntuada.** P vale sobre S_n para todo n, S_n tiene peso nulo en τ, y ningún certificado (sección 4) lleva P a un conjunto de peso positivo independiente de n. En ese caso el límite en τ no tiene por qué cumplir P, y en general no la cumple.

**Registro de límite.** Una terna (sucesión X_n, modo τ, propiedad P) con una etiqueta:

- **pre**: P solo se usa sobre los objetos finitos X_n, antes del límite (por ejemplo para construir X_{n+1} o para verificar las hipótesis del lema que toma el límite);
- **post**: P se invoca sobre el objeto límite lim X_n en algún paso posterior.

**Certificado.** Para un registro post, una de dos cosas: (a) una demostración directa de P para el límite, sin heredarla; (b) un mecanismo de rigidez explícito (sección 4) que propaga P desde S_n a un conjunto fijo.

**Libro de límites de una prueba.** La lista de todos sus registros, con etiquetas y certificados.

**Prueba sana respecto de límites.** Una prueba cuyo libro no tiene ningún registro post sin certificado.

**Eslabón crítico.** Toda afirmación de la forma "existe una constante (o un exponente, o un entorno) válida para todos los miembros de una familia infinita". Se marca aparte porque es la forma lógica más frecuente en que un certificado se afirma sin probarse.

---

## 3. Cuatro lemas elementales

**Lema 1 (ceguera de los observables gruesos).** Si S_n tiene peso nulo en τ y el funcional I es continuo en τ, entonces I no distingue entre sucesiones que cumplen P sobre S_n y sucesiones que no. En particular, ninguna cota en una norma donde S_n pesa cero puede certificar P. *Prueba:* por definición de peso nulo, ambas sucesiones tienen el mismo límite en τ, y I es continuo.

**Lema 2 (conmutación de límites exige uniformidad).** Sean a_{n,m} con lim_m a_{n,m} = b_n para cada n y lim_n a_{n,m} = c_m para cada m. Los límites iterados coinciden si una de las convergencias es uniforme en el otro índice (Moore–Osgood). Sin uniformidad pueden diferir: a_{n,m} = n/(n+m). *Consecuencia:* un límite diagonal (n → ∞ y m = M(n) → ∞ a la vez) no está determinado por los límites en cada índice por separado.

**Lema 3 (la brecha ∀∃ / ∃∀).** Las cotas "para todo orden m existe C_m con |∂^m f| ≤ C_m" caracterizan C^∞ y no controlan la familia de órdenes en conjunto. Las cotas "existen C, A con |∂^m f| ≤ C A^m M_m para todo m" definen una clase de Denjoy–Carleman C^M; si Σ M_{m−1}/M_m = ∞ la clase es cuasianalítica y una función plana en un punto es nula alrededor. Una construcción orden por orden, con constantes y entornos que dependen del orden, produce lo primero y, en general, destruye lo segundo.

**Lema 4 (Borel).** Toda sucesión de datos de Taylor se realiza por una función C^∞. Por tanto, un esquema que solo controla cada orden por separado no puede producir más regularidad que C^∞ a menos que aporte uniformidad adicional. El esquema típico (sumar términos con cutoffs de escala decreciente χ(a_j q), a_j → ∞) es exactamente la prueba del lema de Borel.

---

## 4. Catálogo de certificados (mecanismos de rigidez)

Un certificado es lo único que permite escribir "post" al lado de una propiedad sin romper la prueba.

| Mecanismo | Qué propaga | Requisito | Ejemplo típico |
|---|---|---|---|
| Teorema de identidad | Anulación o simetría desde un abierto o un punto plano a todo el dominio conexo | Analiticidad o cuasianaliticidad | Simetría en un núcleo que colapsa ⇒ simetría global |
| Continuación única | Anulación desde un abierto a todo el dominio | Ecuación elíptica o parabólica con coeficientes adecuados | Soluciones de la ecuación del calor |
| Ley de conservación exacta | Un invariante integral | Ecuación con estructura conservativa y decaimiento | Masa, momento, energía sin disipación |
| Semicontinuidad inferior | Desigualdad en el límite (no igualdad) | Convexidad, Fatou, Γ-convergencia | Energía del límite ≤ lim inf de energías |
| Compacidad + unicidad | Existencia y valor del límite | Cotas uniformes y un problema límite con solución única | Límites de reescalado, soluciones antiguas |
| Monotonía | Existencia del límite y comparación | Orden parcial preservado | Principio del máximo |
| Estimación uniforme "∃C ∀n" | Cualquier propiedad expresable por esa estimación | Prueba de la uniformidad | Cotas independientes de la etapa |
| Invariancia por simetría | Propiedades invariantes | El límite respeta la acción del grupo | Axisimetría, periodicidad |

Lo que **no** es un certificado: "la propiedad vale para cada n", "la propiedad vale en cada escala fija", "el promedio de la propiedad converge", "la propiedad vale a cada orden de derivación".

Tres formas de no-certificado que aparecieron en los controles y conviene reconocer por su frase:
"no está formulado explícitamente en [ref], pero se sigue de sus métodos" (una cita que sustituye
al teorema; si además la cita tiene una inconsistencia bibliográfica, nadie la comprobó);
"por convergencia dominada" aplicado a una norma que contiene un supremo (no hay integral que
dominar); y "el método de [autores] se aplica igual" cuando el método se traslada a un espacio en el
que alguna propiedad del espacio original (continuidad absoluta, decaimiento, medida positiva del
soporte) ya no vale.

---

## 5. Catálogo de operaciones que pierden estructura

| Operación | Qué se pierde típicamente | Cómo se detecta |
|---|---|---|
| Promedio sobre configuraciones (raíz al azar, media angular, Haar) | Todo dato anclado en un conjunto de peso nulo | Comparar límite enraizado y promediado |
| Suma con cutoffs de escala decreciente | Uniformidad entre órdenes; la salida difiere de la suma formal por una función plana no nula | Evaluar en puntos donde los cutoffs valen exactamente 0 o 1 |
| Extensión de Borel a través de un instante | Cuasianaliticidad; solo se conservan datos de Taylor | Comprobar si los datos de Taylor determinan la función |
| Renormalización por sustracción del comportamiento límite | La constante regularizada depende del esquema, salvo que la sustracción esté forzada | Preguntar si otra sustracción deja el integrando integrable |
| Intercambio límite/derivada, límite/integral | Validez de la identidad si no hay majorante o uniformidad | Buscar la majorante o la convergencia uniforme |
| Reescalado hacia un punto (zoom, tangent cone) | Todo lo que no escala como el objeto principal (fuerzas acotadas, términos de orden inferior) | Calcular el exponente de cada término bajo el reescalado |
| Convergencia débil | Concentración: la norma del límite puede ser menor que el límite de las normas | Medida de defecto, energía de concentración |
| Homogeneización, coarse-graining | Defectos, bordes, condiciones de compatibilidad locales | Comparar el modelo efectivo con el microscópico en el defecto |
| Localización con cutoffs espaciales | Conectividad del soporte, momentos globales | Recalcular momentos tras el cutoff |
| Extensión por cero a un espacio ambiente donde el conjunto de partida tiene medida nula (ideles dentro de adeles; uniones numerables de productos infinitos) | Todo lo que se integre después: transformadas, trazas, inversión | Calcular la medida del conjunto de partida en el espacio grande (∏(1 − ε_n) = 0 si Σ ε_n = ∞) |
| Exponente ∞ en una variable (supremos, L^∞ en una dirección, L^{p,∞}) | Continuidad absoluta y decaimiento por convergencia dominada; la norma sobre conjuntos que se contraen ya no tiende a 0 | Buscar un perfil invariante de escala que pertenezca al espacio: si existe, la norma sobre cilindros que se contraen es constante |

---

## 6. Ejemplos trabajados (independientes entre sí)

### 6.1 El camino y sus dos límites
Sección 1. Registro: (P_n, promedio de grados, "el origen tiene grado 1"). Etiqueta pre si solo se usa para contar aristas; post si alguien deduce del límite que "no hay vértice de grado 1". Sin certificado, esa deducción es falsa.

### 6.2 Sumas con cutoffs: la huella plana
Sea χ = 1 en [0, 1/2], χ = 0 en [1, ∞), a_j = 2^j, y U(q) = Σ_j χ(a_j q) q^j. Cada término es un polinomio por un cutoff; las sumas parciales coinciden con un polinomio solo cerca de 0. U es C^∞ con la misma serie de Taylor en 0 que 1/(1−q) − 1. En q_k = 2^{−k} los cutoffs valen exactamente 1 para j < k y 0 para j ≥ k, así que

    U(q_k) − (1/(1−q_k) − 1) = −q_k^k/(1−q_k) ≠ 0,   |q_k^k| = 2^{−k²}.

La diferencia es plana y no nula: U no está en ninguna clase cuasianalítica que contenga a las analíticas. Entradas analíticas en cada etapa, salida no cuasianalítica. El origen recuerda los cutoffs con una huella invisible para todo dato de Taylor. Registro: (sumas parciales, convergencia en C^m sobre compactos de q > 0, "la suma es analítica"): pre a cada etapa, post sin certificado si alguien lo afirma del límite.

### 6.3 Sustracción del límite en series divergentes
Sea α_k → 2 una sucesión con Σ α_k divergente. Las cantidades D = Σ (2 − α_k) y C = Σ (1/α_k − 1/2) pueden converger. Son "renormalizaciones" de sumas divergentes por sustracción del comportamiento límite. La pregunta del protocolo: ¿la sustracción está forzada? Si Σ (c − α_k) converge para un único c, la constante D está determinada y no depende del esquema. Si varias sustracciones convergen (por ejemplo restando c + ε_k con ε_k sumable), la cantidad regularizada depende de la elección y hay que registrar esa dependencia. En integrales radiales, la sustracción está forzada cuando cualquier otra deja el integrando no integrable; entonces no hay constante libre.

### 6.4 Concentración y convergencia débil
Sea φ ∈ C_c^∞(ℝ³) con ‖φ‖_{L²} = 1 y u_n(x) = n^{3/2} φ(n x). Entonces ‖u_n‖_{L²} = 1 para todo n, u_n ⇀ 0 débilmente en L², y ‖u_n‖_{L^∞} = n^{3/2} ‖φ‖_∞ → ∞. El límite débil es cero: ha perdido la energía y la singularidad, ambas concentradas en un núcleo de radio 1/n, de peso nulo en la topología débil. El límite puntuado (reescalar por n) recupera φ. Registro: (u_n, débil L², "hay una singularidad en el origen"): post sin certificado si se deduce del límite débil que no la hay.

### 6.5 Γ-convergencia y salto de energía
Sea E_n(u) = ∫ (u_x)² + n · 1_{u(0) ≠ 0} sobre funciones en [−1, 1]. Para cada n la penalización fuerza u(0) = 0 en los minimizadores. El Γ-límite en la topología L² puede ignorar la condición puntual si la topología no la ve. La condición "u(0) = 0" es una estructura distinguida de peso nulo en L². Certificado posible: semicontinuidad inferior en una topología más fina (H¹), donde la evaluación en un punto es continua.

### 6.6 Intercambio de límite y derivada
f_n(x) = sen(n x)/n → 0 uniformemente, pero f_n'(x) = cos(n x) no converge. La propiedad "la derivada del límite es el límite de las derivadas" requiere convergencia uniforme de las derivadas. Registro: (f_n, uniforme, "f_n' → f'"): post sin certificado.

### 6.7 Reescalado hacia un punto en un modelo físico
Un modelo con una fuerza externa acotada y una solución que concentra en un punto con escala λ → 0. Bajo el reescalado natural, la solución tiende a un perfil no trivial y la fuerza, multiplicada por una potencia positiva de λ, tiende a cero. El límite puntuado es una solución del problema sin fuerza. Conclusión válida: el perfil singular es descrito por el problema homogéneo. Conclusión inválida sin certificado: "la fuerza no interviene en la formación de la singularidad". La fuerza puede ser exactamente lo que hace posible el perfil y ser invisible en el zoom.

### 6.8 Coarse-graining y defectos
Un cristal con una dislocación aislada. Toda cantidad promediada por celda (densidad, energía media) converge al valor del cristal perfecto cuando el tamaño del sistema crece. La dislocación, de medida nula, sigue existiendo y determina propiedades mecánicas (plasticidad). Registro: (cristal finito, promedio por celda, "no hay defectos"): post sin certificado. El certificado sería un invariante topológico (vector de Burgers) que no se promedia.

---

## 7. El protocolo, paso a paso

1. **Inventario.** Recorrer la prueba o el modelo y anotar cada límite, serie, promedio, cutoff, extensión, renormalización, intercambio de operaciones y reescalado. Anotar el modo de convergencia τ de cada uno.
2. **Estructuras.** Para cada entrada, identificar la estructura distinguida S_n y decidir si tiene peso nulo en τ.
3. **Propiedades.** Listar las propiedades P que valen para los objetos finitos y que aparecen en cualquier lugar de la prueba.
4. **Etiquetas.** Para cada P, buscar todos los lugares donde se usa. Si todos son anteriores al límite, etiqueta pre. Si alguno es posterior y se aplica al objeto límite, etiqueta post.
5. **Certificados.** Para cada post, localizar el certificado: una demostración directa para el límite, o un mecanismo del catálogo de la sección 4. Anotar la forma lógica de toda uniformidad involucrada: ∀∃ o ∃∀.
6. **Eslabones críticos.** Marcar toda afirmación ∃∀ sobre una familia infinita y verificarla por separado, porque es la forma en que un certificado se afirma sin probarse.
7. **Veredicto.** Clasificar cada hallazgo:
   - **Objeción**: registro post sin certificado. La cadena está rota en ese punto.
   - **Limitación de alcance**: registro pre, o propiedad nunca reclamada, que se pierde. La prueba se sostiene; la propiedad perdida marca hasta dónde llega el resultado y qué no puede afirmarse de él.
   - **Inocuo**: registro pre cuya pérdida no afecta ninguna afirmación posterior.

Plantilla de tabla:

| # | Ubicación | Operación | Modo τ | Estructura S_n | Propiedad P | pre / post | Forma de la uniformidad | Certificado | Veredicto |
|---|---|---|---|---|---|---|---|---|---|

---

## 8. Cómo leer el resultado de una auditoría

Una auditoría sin objeciones no es una auditoría vacía. Su producto útil es la lista de limitaciones de alcance: las propiedades que la construcción sacrifica para cerrar. Esa lista dice exactamente qué no puede afirmarse del resultado y en qué dirección no puede extenderse, y con frecuencia coincide con los teoremas de rigidez que otros prueban después por caminos independientes. Cuando una limitación de alcance puede convertirse en un teorema ("ninguna construcción de este tipo puede tener la propiedad P"), la auditoría ha producido un resultado propio.

Una auditoría con una objeción tiene que señalar el registro, la propiedad, el paso posterior que la invoca y la ausencia de certificado. Sin esos cuatro datos, no es una objeción; es una sospecha.

---

## 9. Relación con la formalización y con las pruebas generadas por IA

Un asistente de pruebas (Lean, Coq, Isabelle) impone el protocolo automáticamente: no se puede usar una propiedad del objeto límite sin haberla demostrado para él. El libro de límites es lo que el asistente hace, aplicado al manuscrito informal que la comunidad lee y revisa. Es útil precisamente cuando la formalización no está disponible, o cuando está disponible pero nadie ha comprobado que formaliza el mismo enunciado que el manuscrito.

Para pruebas generadas o asistidas por IA el protocolo tiene una ventaja específica: es mecánico. Puede ejecutarse por tramos, en paralelo, por lectores que no dominan toda la prueba, y sus resultados son comparables. Lo que no puede hacer es sustituir la verificación de cada estimación; solo decide qué estimaciones son eslabones y cuáles son decoración.

---

## 10. Lo que esta herramienta no es

- No es una definición matemática nueva. La cuestión de fondo (qué propiedades son cerradas bajo un modo de convergencia) es clásica.
- No detecta errores de cálculo dentro de una estimación. Detecta usos indebidos de propiedades a través de un límite.
- No decide por sí sola si un modelo físico es correcto. Decide si una conclusión del modelo depende de un límite que borra estructura, y obliga a hacer explícito el certificado o a rebajar la conclusión.

---

## 11. Aplicación de referencia

El protocolo se aplicó completo al manuscrito *Finite Time Blowup for Navier–Stokes* (OpenAI, 2026): alrededor de 185 registros, ninguna objeción, seis aclaraciones menores, un eslabón crítico verificado, y una limitación de alcance convertida en teorema (la fuerza de toda construcción de residuo plano queda fuera de toda clase cuasianalítica en el punto singular). El detalle está en `documento-tecnico.md` y en la carpeta `auditoria/` del mismo proyecto. Esa aplicación es un caso; la herramienta es esta nota.

---

## 12. Validación: qué muestran los controles

El procedimiento se probó sobre 21 casos (`controles/README.md`). En pruebas históricas con error
conocido (Cauchy, Lebesgue, Dirichlet, Whitehead, Ampère, Lifshitz–Khalatnikov) el registro marcado
es el paso que la historia corrigió, sin usar el contraejemplo. En ocho textos modernos con error,
leídos en ciego (uno de ellos en ruso, sobre imágenes de página), la objeción se localizó y se
verificó con un cálculo independiente; en los tres casos con paso público (Djitte 2025, Li 2008,
Otelbaev 2013) coincide exactamente con lo publicado. En un caso
condicional honesto (Ramm 2017) y en uno combinatorio (Kempe 1879) el procedimiento no objetó. En
dos pruebas modernas correctas y densas en límites (Gallagher–Koch–Planchon 2013, Tao 2016) no
emitió ninguna objeción en 164 registros; señaló cuatro pasajes de redacción, uno de ellos una
inconsistencia de constantes real que el propio texto permite cerrar.

Tres lecciones de método salieron de los controles y están incorporadas en las secciones 4 y 5:
la no trivialidad del objeto límite se comprueba antes de auditar (Mishra); toda EDO de comparación
se reintegra y toda constante de la que dependa una condición de pequeñez se recomputa (Chae, Tao);
un exponente ∞ en una variable y una extensión por cero a un espacio donde el soporte tiene medida
nula son operaciones de límite disfrazadas (Xiong–Zhang, Li).

## Referencias
- I. Benjamini, O. Schramm, *Recurrence of distributional limits of finite planar graphs*, Electron. J. Probab. 6 (2001).
- T. Carleman, *Les fonctions quasi analytiques*, Gauthier-Villars, 1926.
- L. Hörmander, *The Analysis of Linear Partial Differential Operators I*, Springer, 1983, Thm 1.3.8 (Denjoy–Carleman).
- E. H. Moore, H. L. Smith, *A general theory of limits*, Amer. J. Math. 44 (1922); W. F. Osgood, *Lehrbuch der Funktionentheorie*, 1907 (teorema de Moore–Osgood).
- G. Dal Maso, *An Introduction to Γ-convergence*, Birkhäuser, 1993.
- P.-L. Lions, *The concentration-compactness principle in the calculus of variations*, 1984–85.
- M. Gromov, *Metric Structures for Riemannian and Non-Riemannian Spaces*, Birkhäuser, 1999 (límites puntuados).
