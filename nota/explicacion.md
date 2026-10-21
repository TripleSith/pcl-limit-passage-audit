# Explicación de la nota, línea por línea

Objetivo de este documento: que puedas defender cada afirmación de `nota-cuasianalitica.tex` sin ayuda. Está organizado siguiendo la nota, con la pregunta que un lector experto haría en cada punto y la respuesta.

---

## 0. Qué dice la nota en una frase

La fuerza de OpenAI es plana en el punto singular (todas sus derivadas valen cero allí) y no es idénticamente nula cerca (CIV). Ninguna función de una clase cuasianalítica puede ser las dos cosas. Luego la fuerza no está en ninguna clase cuasianalítica cerca del punto singular.

Todo lo demás es hacer preciso cada término de esa frase.

---

## 1. Por qué la nota está en inglés y por qué es corta

Los destinatarios son los autores de CIV y los lectores de arXiv math.AP. Una observación de este tamaño se escribe en el idioma en que la van a leer. Es corta porque su valor está en ser exacta: una nota de dos teoremas con pruebas de tres líneas se lee entera y se cree o se refuta en diez minutos. Si la estiráramos, un lector sospecharía que estamos inflando.

---

## 2. Sección 1: el planteo

**Qué se cita de OpenAI.** Teorema 1.1: fuerza C^∞ de soporte compacto, solución suave hasta t = 1, energía acotada, velocidad no acotada. Teorema 3.1(ii): lejos del origen todas las derivadas tienen límite unilateral en t = 1. Eso hace que el punto singular sea aislado y sea (0,1).

**Qué se cita de CIV.** Las dos propiedades estructurales (cotas de tipo II anisotrópicas de la media angular, ecuación (1.7); axisimetría exacta en el núcleo B(c√(1−t)), ecuación (1.8)); su Teorema 1.1 (con fuerza C² y analítica en espacio, el punto es regular); su Corolario 2.3 y sección A.6 (condicional al blow-up: la fuerza de OpenAI no es analítica en ese sentido y no se anula en ningún cilindro).

**Pregunta que te van a hacer:** "¿Esto no es simplemente el resultado de CIV?"
**Respuesta:** No. CIV excluyen analiticidad *espacial*, uniforme en tiempo, *antes* del instante singular, y lo hacen con el teorema de Kahane, que propaga la analiticidad de la fuerza a la solución usando la ecuación. Ese mecanismo no existe para clases cuasianalíticas generales. Nuestro mecanismo es otro: planitud en el punto marcado más Denjoy–Carleman, sin ecuación. El resultado cubre todas las clases cuasianalíticas, conjuntamente en espacio y tiempo, en el punto singular. Para el caso analítico, ambos resultados se solapan; lo nuevo es la generalidad y el mecanismo.

**Pregunta:** "¿Por qué la versión en el semiespacio t ≤ 1 es la más fuerte?"
**Respuesta:** Porque no usa la extensión de la fuerza más allá de t = 1 (que es una construcción tipo Borel del Lemma 10.3 y podría verse como artificial). Solo usa la fuerza donde la solución existe. Y como C^M(bola) ⊂ C^M(bola ∩ {t ≤ 1}), excluir la clase en el semiespacio excluye la clase en la bola.

**Pregunta:** "¿Qué pasa con la viscosidad?"
**Respuesta:** OpenAI obtiene el caso ν general por dilatación espacial, ecuación (10.22): f_ν(x,t) = √ν f(x/√ν, t) (comprobación: con u_ν = √ν u(x/√ν,t) y p_ν = ν p(x/√ν,t), cada término de la ecuación queda multiplicado por √ν). Multiplicar por una constante y dilatar no cambia la planitud en (0,1), ni la pertenencia a C^M (solo cambia la constante A), ni si la fuerza se anula o no en cilindros. Por eso trabajamos con ν = 1.

---

## 3. Sección 2: las clases y los tres lemas

### 3.1 La definición
C^M(Ω) son las funciones C^∞ con |∂^α f| ≤ C A^{|α|} M_{|α|} en cada compacto, con C y A dependientes del compacto. Para un semiespacio, se pide que las derivadas se extiendan continuamente al borde y que las cotas valgan hasta él.

Quasianalítica: si todas las derivadas se anulan en un punto de un intervalo, la función es cero en todo el intervalo. Es una propiedad de unicidad: la serie de Taylor en un punto determina la función.

**Pregunta:** "¿Cuáles son las clases cuasianalíticas?"
**Respuesta:** Teorema de Denjoy–Carleman: para M logarítmicamente convexa (M_n² ≤ M_{n−1} M_{n+1}) con M_0 = 1, C^M es cuasianalítica si y solo si Σ M_{n−1}/M_n = ∞. Ejemplos: n! (analíticas) sí; (n!)^s con s > 1 (Gevrey) no, porque M_{n−1}/M_n = n^{−s} es sumable. Referencia: Carleman 1926; Hörmander, tomo I, Teorema 1.3.8. En la nota solo usamos la definición, no el criterio: por eso podemos decir "any sequence for which the class is quasianalytic" sin más hipótesis sobre M.

### 3.2 Lema de restricción a rectas
Si f ∈ C^M en dimensión d, la restricción g(s) = f(p + sv) a una recta está en C^M en una variable, con A reemplazado por A√d.

**Por qué:** g^{(n)}(s) = Σ_{|α|=n} (n!/α!) v^α ∂^α f(p+sv) por la regla de la cadena iterada (fórmula multinomial de la derivada direccional). Acotando cada ∂^α f por C A^n M_n y sumando Σ_{|α|=n} (n!/α!) |v^α| = (|v_1| + … + |v_d|)^n ≤ (√d)^n porque |v| = 1 (Cauchy–Schwarz: Σ|v_i| ≤ √d (Σ v_i²)^{1/2}).

**Pregunta:** "¿Por qué (Σ|v_i|)^n y no otra cosa?"
**Respuesta:** Es el teorema multinomial aplicado a (|v_1| + … + |v_d|)^n = Σ_{|α|=n} (n!/α!) |v|^α. Es una identidad exacta.

### 3.3 Lema de planitud unilateral
Si g es C^∞ en [0,a) con cotas C^M y todas sus derivadas se anulan en 0, la extensión por cero a (−a, a) es C^∞ con las mismas cotas.

**Por qué:** a la izquierda de 0 todas las derivadas son cero; a la derecha son las de g; en 0 las derivadas unilaterales de todo orden coinciden (ambas valen cero). Una función C^∞ a cada lado con derivadas unilaterales coincidentes de todo orden es C^∞: se prueba por inducción con el teorema del valor medio (si g̃^{(n)} es continua y tiene derivada a cada lado de 0 que tiende al mismo valor, entonces g̃^{(n+1)}(0) existe y es ese valor).

**Pregunta:** "¿Para qué sirve este lema?"
**Respuesta:** Para poder aplicar Denjoy–Carleman, que está enunciado en intervalos abiertos con el punto plano en el interior, cuando nuestro punto plano está en el borde del semiespacio t ≤ 1. Sin este lema tendríamos que usar la extensión de Borel de OpenAI más allá de t = 1, y el resultado sería más débil (dependería de esa extensión).

### 3.4 Lema de propagación
Si C^M es cuasianalítica y f ∈ C^M en una bola centrada en p (intersecada o no con un semiespacio que tiene a p en su borde), y f es plana en p, entonces f ≡ 0 en toda la bola (intersecada).

**Por qué:** para cada punto x de la bola, el segmento de p a x está dentro de la bola ∩ semiespacio (por ser bola centrada en p y semiespacio con p en el borde: la condición "estar en el semiespacio" es lineal y se conserva a lo largo del segmento). Sobre ese segmento, la restricción g está en C^M en una variable (Lema de rectas), es plana en 0 (por planitud de f), se extiende por cero (Lema unilateral), y por cuasianaliticidad es cero. Luego f(x) = 0.

**Pregunta:** "¿Por qué necesitás que la bola esté centrada en p?"
**Respuesta:** Para que todo punto se alcance desde p por un segmento contenido en el dominio. Con un dominio conexo cualquiera habría que encadenar segmentos, que también funciona pero es más largo de escribir. Para la nota basta la bola.

**Pregunta:** "¿Por qué a' < a?"
**Respuesta:** Las cotas C^M valen en compactos; el segmento cerrado [0,a'] es compacto dentro del dominio. Como a' es arbitrario, se cubre todo el segmento abierto.

---

## 4. Sección 3: los dos hechos citados

### 4.1 Hecho de planitud (OpenAI)
Tres citas, las tres verificadas sobre el texto del manuscrito:

- (a) Lemma 10.2 y ecuación (10.6): las derivadas ∂_x^α ∂_t^j f convergen uniformemente cuando t → 1⁻ a ∂^α F_j, y ∂^α F_j(0) = 0. Texto literal del manuscrito: "For every spatial multi-index α and integer j ≥ 0, ∂_x^α ∂_t^j f converges uniformly on R³ as t → 1. There are functions F_j ∈ C_c^∞(R³;R³), all supported in K, such that lim ∂_x^α ∂_t^j f(x,t) = ∂^α F_j(x), ∂^α F_j(0) = 0."
- (b) Ecuación (10.9): |∂_x^α ∂_t^j f| ≤ C_{α,j,N} (τ + |z|^{1/D})^N en un entorno fijo de (0,1), para todo N.
- (c) Lemma 10.3: f se extiende a C_c^∞(R³ × (0,∞)) con las derivadas en t = 1 iguales a los límites de (a).

**Conclusión:** f es C^∞ hasta t = 1 (convergencia uniforme de todas las derivadas = extensión continua de todas las derivadas al borde) y es plana en (0,1) (todas valen ∂^α F_j(0) = 0).

**Pregunta:** "¿Planitud conjunta en (x,t) o solo en x?"
**Respuesta:** Conjunta. (a) cubre todas las derivadas mixtas ∂_x^α ∂_t^j, y todas valen cero en (0,1). No hay ninguna derivada que quede fuera.

**Pregunta:** "¿Por qué es plana? ¿No es sospechoso?"
**Respuesta:** Es por diseño. La fuerza es el residuo de un ansatz corregido a todo orden; el residuo se hace plano en la singularidad (Lemma 5.4, (5.36); Prop. 9.9, (9.20); Teorema 3.1(iii)) precisamente para que la fuerza se pueda extender suavemente por t = 1 (Lemma 10.2 usa (3.4) para obtener (10.9)). Es el mecanismo que esta construcción usa para obtener la extensión; en general, extender suavemente una función no exige que sea plana. La planitud es una propiedad adicional del esquema, y es la que nosotros explotamos.

### 4.2 Hecho de no anulación (CIV)
Corolario 2.3 de CIV: bajo (1.5) [cota C²], (1.7) [tipo II anisotrópico] y (1.8) [axisimetría en el núcleo], si (0,0) es singular entonces f viola (1.6) [analiticidad] y "does not vanish identically on any cylinder B(R) × (−δ, 0)". Sección A.6: la construcción de OpenAI cumple (1.5), (1.7), (1.8), y "conditionally on the blowup (A.13), the force violates (1.6) and vanishes identically on no cylinder around (0,0)".

**Pregunta:** "¿Por qué no se anula? ¿Cuál es el argumento de CIV?"
**Respuesta:** Si f ≡ 0 en un cilindro, entonces en ese cilindro la solución cumple Navier–Stokes sin fuerza con las propiedades (1.7) y (1.8). La fuerza cero es analítica, así que el Teorema 1.1 de CIV aplica y da regularidad del punto, contra el blow-up. Es el contrarrecíproco de su teorema de regularidad aplicado a la fuerza nula.

**Pregunta:** "¿La conclusión de la nota depende de que OpenAI tenga razón?"
**Respuesta:** Sí, y lo decimos en la primera página. Los teoremas de CIV son incondicionales; lo condicional es su aplicación a la construcción de OpenAI, que depende de que ésta tenga las propiedades que anuncia (CIV lo dicen: no verificaron la construcción). Si la construcción de OpenAI fallara, la nota sería vacía pero no falsa: sus teoremas son implicaciones.

---

## 5. Sección 4: las pruebas

### 5.1 Teorema A
Supongamos f ∈ C^M en la semibola B_r(0,1) ∩ {t ≤ 1} con C^M cuasianalítica. Por el Hecho 4.1, f es C^∞ hasta t = 1 y plana en (0,1). Por el Lema de propagación (dimensión 4, p = (0,1), semiespacio t ≤ 1), f ≡ 0 en la semibola. La semibola contiene un cilindro B(R) × (1−δ, 1). Contradicción con el Hecho 4.2.

**Pregunta:** "¿Por qué la semibola contiene un cilindro?"
**Respuesta:** Geometría: la bola de radio r centrada en (0,1) en R⁴ contiene el producto B(r/2) × (1 − r/2, 1) por la desigualdad triangular (|x|² + τ² < r²/4 + r²/4 < r²).

### 5.2 Teorema B
Misma prueba con (x₀, T) en lugar de (0,1) y la hipótesis de rigidez en lugar de CIV.

**Pregunta:** "¿Qué es exactamente la hipótesis de rigidez?"
**Respuesta:** Que la anulación idéntica de la fuerza en un cilindro alrededor del punto singular implique regularidad del punto. CIV la prueban bajo (1.7), (1.8) y la cota C². Cualquier otro teorema de regularidad para el problema sin fuerza bajo hipótesis estructurales serviría igual.

### 5.3 Corolario
Las funciones analíticas y la función cero están en la clase M_n = n!, que es cuasianalítica. Luego Teorema B las excluye.

---

## 6. Sección 5: las observaciones

### 6.1 Relación con CIV
Ya explicada en el punto 2. Lo esencial: el único uso de la ecuación en toda la nota está en el Hecho 4.2, y ese hecho es el contrarrecíproco del teorema de CIV con fuerza cero.

### 6.2 Por qué la planitud es intrínseca al mecanismo
La observación con U(q) = Σ χ(2^j q) q^j muestra que sumar con cutoffs de escala decreciente produce una función que difiere de la suma formal en algo plano y no nulo, aunque cada término sea un polinomio por un cutoff y la suma formal sea analítica. (Las sumas parciales con cutoffs coinciden con un polinomio solo cerca de 0; en sus zonas de transición contienen los cutoffs.)

**Cálculo que tenés que poder hacer en el pizarrón:** en q_k = 2^{−k}, el argumento del cutoff j es 2^{j−k}. Si j ≤ k−1 es ≤ 1/2 y χ = 1; si j ≥ k es ≥ 1 y χ = 0. Así U(q_k) = Σ_{j=1}^{k−1} q_k^j = q_k(1 − q_k^{k−1})/(1 − q_k) = q_k/(1−q_k) − q_k^k/(1−q_k). La diferencia con q/(1−q) es −q_k^k/(1−q_k), y |q_k^k| = 2^{−k²}.

**Por qué U es C^∞ y tiene la serie de Taylor de q/(1−q):** en q ≤ 2^{−k−1} los primeros k términos tienen cutoff 1, y la cola Σ_{j>k} χ(2^j q) q^j con sus derivadas hasta orden k/2 es O(q^{k/2}) (cada derivada de χ(2^j q) cuesta 2^j ≤ 1/q en su soporte, donde 2^j q ≤ 1). Así todas las derivadas en 0 coinciden con las del polinomio Σ_{j≤k} q^j para k arbitrario.

**Refuerzo Gevrey (nuevo en la nota):** h = U − q/(1−q) es plana; si estuviera en G^s, Taylor daría |h(q)| ≤ C exp(−c q^{−1/(s−1)}), es decir exp(−c 2^{k/(s−1)}) en q_k, mucho menor que 2^{−k²}. Luego U ∉ G^s para todo s > 1. Es el mecanismo de la planitud lenta: exp(−c log²(1/q)) frente a exp(−c q^{−b}).

**Por qué esto excluye clases cuasianalíticas:** si U ∈ C^M con C^M conteniendo las analíticas, entonces U − q/(1−q) ∈ C^M, es plana en 0 y no nula: imposible si C^M es cuasianalítica.

### 6.3 La pregunta de Gevrey
Lo que se prueba: si f ∈ G^s es plana en p, entonces |f(x)| ≤ C exp(−c |x−p|^{−1/(s−1)}).

**Cálculo:** fórmula de Taylor con resto de Lagrange de orden n en p: |f(x)| ≤ sup|∂^n f| · |x−p|^n / n! ≤ C A^n (n!)^s |x−p|^n / n! = C A^n (n!)^{s−1} |x−p|^n. Esto vale para todo n; tomamos el mínimo. Con (n!)^{s−1} ≈ (n/e)^{n(s−1)}, el mínimo de (A|x−p| (n/e)^{s−1})^n se alcanza en n ≈ (A|x−p|)^{−1/(s−1)} · e y vale exp(−(s−1) n) ≈ exp(−c |x−p|^{−1/(s−1)}).

**Consecuencia (condición suficiente, no equivalencia):** si existen puntos P_k → (0,1), con d_k = |P_k − (0,1)|, y una constante C_0 tales que |f(P_k)| ≥ exp(−C_0 log²(1/d_k)), entonces f no está en ningún G^s, porque exp(−c d^{−1/(s−1)}) acaba siendo menor que eso para todo s > 1. El recíproco es falso: una función plana puede cumplir la cota de tamaño y no ser Gevrey por el crecimiento de sus derivadas (sumas de funciones de soporte cada vez más estrecho). Así que la pregunta de Gevrey NO queda reducida a una cota inferior; una cota inferior es una vía suficiente para la respuesta negativa.

**Lo que sabemos:** el manuscrito solo da cotas superiores, y no atribuimos ninguna tasa a su fuerza. Las colas de cutoff temporales llevan un factor e^{−cS} con S = ℓ², y los términos de derivada de cutoff de la suma son q^{g_j} en q ≈ 1/a_j; pero a_j ≥ 2 a_{j−1} es solo una cota inferior de crecimiento (con a_j = e^{j²} la tasa sería exp(−log^{3/2})), así que de ahí no sale ninguna tasa concreta en q.

**Lo que falta:** una cota inferior, es decir, no cancelación de los términos residuales cerca del punto singular. El manuscrito solo tiene cotas superiores. Por eso queda abierto, y la nota lo dice.

**Pregunta:** "¿Por qué no lo probás?"
**Respuesta:** Porque requiere cotas inferiores sobre objetos que el manuscrito solo acota por arriba, y eso es un trabajo distinto. Una nota corta no debe prometer más de lo que prueba. Dejar el problema bien planteado es parte del aporte.

---

## 7. Agradecimientos y uso de IA

Declaramos el uso de Claude Fable 5.1 para localizar enunciados, auditar y redactar, y que el autor verificó todo. Es lo que hicieron CIV (declararon Claude Opus 5, Fable 5.1, ChatGPT), y es lo que arXiv exige: la IA no es autora y el humano responde por el contenido.

---

## 8. Lista de comprobación antes de enviar

- [ ] Puedo enunciar Denjoy–Carleman y dar el ejemplo de n! (sí) y (n!)^s (no).
- [ ] Puedo hacer en el pizarrón la restricción a rectas con el multinomio.
- [ ] Puedo explicar por qué la extensión por cero de una función plana es C^∞.
- [ ] Puedo decir de memoria qué dicen (10.6), (10.9) y Lemma 10.3 de OpenAI.
- [ ] Puedo decir de memoria qué dicen el Corolario 2.3 y la sección A.6 de CIV, y por qué son condicionales.
- [ ] Puedo hacer el cálculo de U(q_k) en el pizarrón.
- [ ] Puedo derivar la tasa de planitud Gevrey con Taylor.
- [ ] Puedo explicar en una frase qué es nuevo respecto de CIV y qué no.
- [ ] Puedo explicar por qué el resultado no dice nada sobre Gevrey y qué haría falta.

---

## 9. Pasos prácticos

1. Compilar el LaTeX (pdflatex dos veces) y leer el PDF entero una vez.
2. Correo a Vlad Vicol (dirección pública en su página del Courant Institute), con copia a Constantin e Ignatova: dos párrafos, el PDF adjunto, y la pregunta explícita de si prefieren incorporarlo como observación en su artículo con crédito o que salga como nota aparte; en ese segundo caso, pedir el endoso para arXiv math.AP.
3. Esperar una o dos semanas.
4. Subir a arXiv con el endoso, categoría math.AP, con el disclaimer de condicionalidad en la primera página tal como está.
5. Después, y solo después, decidir si se ataca la pregunta de Gevrey.
