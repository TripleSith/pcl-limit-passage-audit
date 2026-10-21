# Obstrucción cuasianalítica para fuerzas planas en singularidades de Navier–Stokes

Autor: Dario Giménez. Asistencia: Claude Fable 5.1 (Anthropic). 23-09-2026. Borrador.

Convención: (x,t) ∈ R³ × R. El punto singular de la construcción de OpenAI [O] es (0,1). Citamos
[O] = OpenAI, *Finite Time Blowup for Navier–Stokes* (2026) y [CIV] = Constantin, Ignatova, Vicol,
arXiv:2609.20803. Los teoremas de [CIV] son incondicionales; su aplicación a la construcción de [O]
(Apéndice A de [CIV]) depende de que esa construcción tenga las propiedades que [O] enuncia, y lo mismo
vale para todo lo que sigue.

---

## 1. Definiciones

**Clases de Denjoy–Carleman.** Sea M = (M_n)_{n≥0} una sucesión positiva. Para Ω ⊂ R^d abierto,
f ∈ C^M(Ω) si f ∈ C^∞(Ω) y para todo compacto K ⊂ Ω existen C, A > 0 con

    |∂^α f(x)| ≤ C A^{|α|} M_{|α|}    para todo x ∈ K, todo multi-índice α.

Ejemplos: M_n = n! da las funciones analíticas; M_n = (n!)^s, s > 1, da la clase de Gevrey G^s.

**Cuasianaliticidad.** C^M es cuasianalítica si toda f ∈ C^M(I), I intervalo abierto, con
f^{(n)}(p) = 0 para todo n en algún p ∈ I, es idénticamente nula en I. Teorema de Denjoy–Carleman:
para M logarítmicamente convexa, C^M es cuasianalítica si y solo si Σ_n M_{n-1}/M_n = ∞
(equivalentemente Σ_n M_n^{-1/n} = ∞). La clase analítica es cuasianalítica; ninguna clase de
Gevrey G^s con s > 1 lo es.

**Planitud.** f es plana en p si ∂^α f(p) = 0 para todo α.

**Versión en un semiespacio.** Para B bola abierta y H semiespacio cerrado, f ∈ C^M(B ∩ H) significa
f ∈ C^∞(B ∩ H) (todas las derivadas extendidas continuamente hasta la cara plana) con las cotas de
Denjoy–Carleman en todo compacto de B ∩ H, incluidos los que tocan la cara.

---

## 2. Lema de propagación (Denjoy–Carleman en varias variables, con punto de borde)

**Lema 1.** Sea C^M cuasianalítica, B ⊂ R^d una bola abierta centrada en p, y H un semiespacio
cerrado con p ∈ ∂H (o H = R^d). Sea f ∈ C^M(B ∩ H): esto es, f ∈ C^∞(B ∩ H) con todas las derivadas
extendidas continuamente hasta la cara plana, y con las cotas de Denjoy–Carleman en todo compacto de
B ∩ H, incluidos los que tocan la cara. Si f es plana en p, entonces f ≡ 0 en B ∩ H.

(Exigir las cotas hasta la cara es esencial: cuasianaliticidad solo en el interior abierto no basta,
porque la restricción a un segmento desde p debe estar en C^M en [0,a), no en (0,a).)

*Prueba.* Sea v un vector unitario con p + sv ∈ B ∩ H para 0 ≤ s < a. Definimos g(s) = f(p + sv)
en [0,a). Por la regla de la cadena,

    |g^{(n)}(s)| ≤ Σ_{|α|=n} (n!/α!) |v^α| |∂^α f| ≤ C A^n M_n (|v_1|+…+|v_d|)^n ≤ C (A√d)^n M_n,

de modo que g ∈ C^M([0,a)) con cotas uniformes hasta 0, y g^{(n)}(0) = 0 para todo n. Extendemos g
por 0 a (−a,0): como g es plana en 0, la extensión es C^∞ en (−a,a) y satisface las mismas cotas, luego
pertenece a C^M((−a,a)) y es plana en 0. Por Denjoy–Carleman, g ≡ 0 en (−a,a). Como B ∩ H es unión
de tales segmentos desde p, f ≡ 0 en B ∩ H. ∎

Observación: el argumento no usa la ecuación. Solo usa que la clase es cerrada por restricción a
rectas y por extensión plana por cero.

---

## 3. Planitud de la fuerza de OpenAI en el punto singular

**Hecho 2 ([O], Lemma 10.2, ecuaciones (10.6) y (10.9); Lemma 10.3).** La fuerza f de [O] es C^∞ en
R³ × [0,∞), con soporte compacto, y para todo multi-índice espacial α y todo j ≥ 0 existen funciones
F_j ∈ C_c^∞(R³) con

    lim_{t→1⁻} ∂_x^α ∂_t^j f(x,t) = ∂^α F_j(x)   uniformemente en x,     ∂^α F_j(0) = 0.

Además, en un entorno fijo de (0,1),

    |∂_x^α ∂_t^j f(x,t)| ≤ C_{α,j,N} (τ + |z|^{1/D})^N    para todo N,   τ = 1 − t.

Por tanto f es plana en (0,1): todas sus derivadas espacio-temporales existen, son continuas y valen
cero en ese punto (tanto la restricción a t ≤ 1 como la extensión de Borel de Lemma 10.3).

**Hecho 3 ([CIV], Corollary 2.3 y Sección A.6).** Bajo las hipótesis estructurales (i) cotas de tipo II
anisotrópicas de la media angular, (ii) axisimetría exacta en un núcleo B(c√τ), y cota C² de la fuerza
hasta el instante singular, si (0,1) es singular entonces f no se anula idénticamente en ningún
cilindro B(R) × (1−δ, 1). La construcción de [O] satisface (i), (ii) y la cota C².

---

## 4. Teorema A: la fuerza de OpenAI no está en ninguna clase cuasianalítica en el punto singular

**Teorema A.** Sea f la fuerza de [O]. Para toda clase cuasianalítica C^M y toda bola B centrada en
(0,1) ∈ R³ × R, se tiene

    f ∉ C^M(B ∩ {t ≤ 1}),     y en particular   f ∉ C^M(B).

*Prueba.* Supongamos f ∈ C^M(B ∩ {t ≤ 1}) con derivadas continuas hasta t = 1 (que las tiene, por el
Hecho 2). Por el Hecho 2, f es plana en (0,1). Por el Lema 1 con H = {t ≤ 1}, f ≡ 0 en B ∩ {t ≤ 1},
que contiene un cilindro B(R) × (1−δ,1). Esto contradice el Hecho 3. ∎

**Comentarios.**
1. [CIV] prueban que f no puede ser real-analítica *en x, localmente uniforme en t, antes del instante
   singular* (su (1.6)), usando el teorema de Kahane sobre analiticidad de soluciones con fuerza
   analítica. El Teorema A es una obstrucción distinta: *conjunta en (x,t), en el punto singular*, y
   alcanza a todas las clases cuasianalíticas, no solo a la analítica. No usa propagación de
   regularidad por la ecuación; usa que el punto singular está marcado por la planitud.
2. Las dos obstrucciones son complementarias. Kahane no se extiende a clases cuasianalíticas
   generales sin resultados de propagación que no están disponibles; la planitud sí.
3. Todo el contenido de PDE del Teorema A está en el Hecho 3. La aportación es notar que el diseño
   "residuo plano" de [O] (Lemma 5.4, Prop. 9.9, Lemma 10.2) deja una huella en el punto singular que
   ninguna clase cuasianalítica tolera.

---

## 5. Teorema B: "toda construcción de este tipo"

Definimos **construcción de tipo residuo plano**: una terna (u,p,f) suave en R³ × [0,T), con f = R(u,p)
el residuo de momento, tal que (x₀,T) es singular para u y f se extiende C^∞ a través de (x₀,T) con
todas sus derivadas nulas en (x₀,T). La extensión suave por sí sola no exige planitud; la planitud es
una propiedad adicional de los esquemas que hacen desaparecer el residuo a todo orden en la
singularidad, y es así como [O] obtiene la extensión suave (Lemma 5.4, Prop. 9.9, Lemma 10.2).

**Teorema B.** Sea (u,p,f) de tipo residuo plano en (x₀,T). Supóngase que u satisface, cerca de (x₀,T),
hipótesis estructurales bajo las cuales la anulación idéntica de f en un cilindro alrededor de (x₀,T)
implica regularidad de (x₀,T) (por ejemplo las hipótesis (i), (ii) y la cota C² de [CIV], Thm 1.1 con
f = 0). Entonces f no pertenece a ninguna clase cuasianalítica en ningún entorno de (x₀,T), ni en
ningún semientorno {t ≤ T}.

*Prueba.* Idéntica a la del Teorema A: planitud + Lema 1 ⇒ f ≡ 0 en un cilindro ⇒ regularidad, contra
la hipótesis de singularidad. ∎

**Corolario B2.** Ninguna construcción de tipo residuo plano con las propiedades estructurales de [CIV]
puede tener fuerza analítica, ni cuasianalítica de ningún tipo, ni nula, cerca del punto singular.
En particular no produce una singularidad con fuerza idénticamente nula cerca del punto, y por tanto
no puede servir de contraejemplo a la regularidad global sin fuerza, la alternativa (A) de Clay.

Lo que el Teorema B NO dice: no excluye clases no cuasianalíticas (Gevrey G^s, s > 1). Existen
funciones de Gevrey planas y no nulas (por ejemplo exp(−x^{−1/(s−1)})), así que la planitud sola no
obstruye. Ese es el problema abierto real; véase §8.

---

## 6. Complemento geométrico: los dos límites del mismo objeto

Sea u la velocidad de [O] y τ = 1 − t.

**Proposición C (límite a escala fija).** Existe u₁ ∈ L²(R³) tal que u(·,t) ⇀ u₁ débilmente en L² a
lo largo de una sucesión t_n → 1, con ‖u₁‖_{L²} ≤ lim inf ‖u(t_n)‖_{L²}, y u(·,t) → u₁ en C^∞ sobre
compactos de R³ ∖ {0}. El campo u₁ es suave fuera del origen. No está acotado en el origen: sobre el
plano z = 0 y para r pequeño, u₁ es el giro exterior terminal K(r,0) e_θ = H_ext(0) r^{−1−2h} e_θ,
por [O] (3.5). Lo que u₁ no registra es la dinámica del colapso: ni la tasa τ^{−A} ni el perfil E.

*Prueba.* Energía acotada ([O], Lemma 10.4) da compacidad débil en L² y la semicontinuidad de la
norma. Convergencia suave lejos del origen es [O], Theorem 3.1(ii) y Lemma 10.2. En z = 0 y r > 0
fijo, cuando τ → 0 se tiene X = r²/(2q) → ∞, luego el punto está en la región exterior X ≥ X_ext
donde u = K(r,τ) e_θ exactamente ((3.5)); K(r,0) = H_ext(0) r^{−1−2h}. ∎

**Proposición C2 (límite reescalado, anclado en (0,1)).** Con las variables de similitud de [O] (3.2),
τ = q(1−η²), z = q^D η, X = r²/(2q), la media angular reescalada

    q^A ⟨u_θ⟩(√(2qX), q^D η, 1 − q(1−η²))  →  E(X,η)   cuando q → 0,

localmente uniformemente en (X,η) en el núcleo interior (0 ≤ X ≤ X_c < X_a, |η| ≤ η_c < 1, donde las
correcciones anulares se anulan), con E(X_in,0) = e₀ > 0. En η = 0 y X = X_in se tiene q = τ y el
enunciado es exactamente [O] (3.6). El reescalado correspondiente
de la fuerza, q^{A+1} f, tiende a cero.

*Prueba.* En el núcleo las correcciones anulares se anulan ([O] Prop. 9.9 paso 5) y el campo es la
base axisimétrica; la expansión (5.1) con cutoffs da u_θ = q^{−A}(E + O(q^{2h})) uniformemente en
compactos del núcleo por (5.42) y (5.46). En η = 0 es (3.6). La fuerza está acotada en C² hasta t = 1
(Hecho 2) y q^{A+1} → 0; nótese que esto vale para cualquier fuerza acotada y no dice nada sobre su
planitud. Es el mecanismo de "zoom" de [CIV], Sección 4. ∎

**Lectura (heurística, no demostrada).** Las dos proposiciones muestran dos límites legítimos de la
misma familia, con información distinta:

| | Límite a escala fija | Límite reescalado, anclado en (0,1) |
|---|---|---|
| Conserva | La fuerza terminal F₀ y una cota de energía; un perfil singular estático r^{−1−2h} | El perfil dinámico E y la tasa τ^{−A} |
| Pierde | La tasa del colapso y el perfil E | La fuerza (cualquier fuerza acotada desaparece en el zoom) |

Que la fuerza plana sea "la conciliación" entre ambos es una lectura, no un teorema: lo que el
Teorema A prueba es solo que esa fuerza no puede ser cuasianalítica. La analogía con "grado medio
→ 2, grado del origen = 1" es una analogía; los grados no están definidos aquí.

---

## 7. Las series infinitas con cutoffs dejan huella plana (Proposición D)

Presentamos un modelo de suma con cutoffs, del tipo del Lemma 5.4 de [O], que produce salidas no
cuasianalíticas, y ni siquiera de Gevrey, aunque cada término sea un polinomio por un cutoff y la suma formal sea analítica.
(Las sumas parciales con cutoffs coinciden con un polinomio solo cerca de 0, donde todos los cutoffs
valen 1; en sus zonas de transición contienen los cutoffs.) El origen "recuerda" los cutoffs.

**Proposición D.** Sea χ ∈ C^∞ con χ = 1 en [0,1/2] y χ = 0 en [1,∞), y a_j = 2^j. Sea
U(q) = Σ_{j≥1} χ(a_j q) q^j para q > 0, y U(0) = 0. Entonces U es C^∞ en [0,∞), su serie de Taylor en 0
es Σ q^j (la de la función analítica 1/(1−q) − 1), y sin embargo U − (1/(1−q) − 1) es plana en 0 y no
nula en puntos que se acumulan en 0. En consecuencia U no pertenece a ninguna clase cuasianalítica
C^M que contenga a las funciones analíticas (M_n ≥ c A^{−n} n!).

*Prueba.* Suavidad: la suma es localmente finita en q > 0; en q ≤ 2^{−k−1} los términos j ≤ k tienen
cutoff 1 y la cola Σ_{j>k} χ(a_j q) q^j y todas sus derivadas de orden ≤ k/2 son O(q^{k/2}) (cada
derivada de χ(a_j q) cuesta a_j ≤ q^{−1} en su soporte), luego U ∈ C^∞ con U(0) = 0 y U^{(n)}(0) = n! para n ≥ 1.
En q_k = 2^{−k}: a_j q_k = 2^{j−k}, así que χ = 1 para j ≤ k−1 y χ = 0 para j ≥ k, exactamente.
Por tanto U(q_k) = Σ_{j<k} q_k^j, y

    U(q_k) − (1/(1−q_k) − 1) = − q_k^k/(1 − q_k) ≠ 0,     |q_k^k| = 2^{−k²}.

La diferencia es C^∞, plana en 0 (mismas series de Taylor) y no nula en q_k → 0. Si U ∈ C^M con C^M
conteniendo las analíticas, la diferencia estaría en C^M, sería plana en 0 y no nula: imposible si C^M
es cuasianalítica. ∎

**Proposición D' (refuerzo Gevrey).** U no pertenece a ninguna clase de Gevrey G^s, s > 1, cerca de 0.

*Prueba.* Sea h = U − q/(1−q). Si U ∈ G^s, entonces h ∈ G^s y es plana en 0. Taylor con resto da
|h(q)| ≤ C A^n (n!)^{s−1} q^n para todo n, y minimizando en n, |h(q)| ≤ C' exp(−c q^{−1/(s−1)}). En
q_k = 2^{−k} eso es exp(−c 2^{k/(s−1)}), que para k grande es menor que |h(q_k)| = 2^{−k²}/(1−q_k).
Contradicción. ∎

El mecanismo en el modelo: la discrepancia que dejan cutoffs de escala exactamente geométrica es
"lentamente plana", exp(−c log²(1/q)) y no exp(−c q^{−b}). Esto NO se traslada a la fuerza de [O]: allí
solo hay cotas superiores, y los a_j se eligen recursivamente con a_{j+1} ≥ 2a_j, lo que no fija ninguna
tasa. El modelo sugiere buscar una cota inferior; es la pregunta abierta de §8.

**Lectura.** Cada suma parcial coincide con un polinomio cerca de 0 y contiene los cutoffs en sus zonas de transición; la suma formal es analítica. El límite diagonal (q → 0, número de
términos activos → ∞) produce una función cuya distancia a la suma formal es plana y no nula:
2^{−k²} en q_k. Ninguna cantidad de datos de Taylor en el origen la detecta. Es la versión en series
del fenómeno de la semirrecta, y explica por qué el esquema de [O] no puede producir más que C^∞ sin
información adicional sobre la uniformidad entre etapas.

---

## 8. Lo que queda abierto

1. **Clases de Gevrey.** ¿Pertenece la fuerza de [O] a alguna G^s, s > 1, cerca de (0,1)? La planitud
   no lo obstruye. Una vía suficiente para la respuesta negativa es una cota inferior
   |f(P_k)| ≥ exp(−C_0 log²(1/d_k)) a lo largo de una sucesión P_k → (0,1); otra es el crecimiento de
   las derivadas. No es una reducción: cumplir la cota de tamaño no implica pertenencia. Cualquiera de
   las dos exigiría cuantificar el crecimiento de C_{m,N}, de los a_j (Lemma 5.4, (5.37)) y de las
   escalas b_j de la extensión de Borel (Lemma 10.3). Una respuesta positiva exigiría una versión Gevrey
   de todo el esquema. Todo es trabajo nuevo.
2. **Reemplazo de la cuasianaliticidad por invariancia.** [CIV] Remark 2.5 preguntan si la
   analiticidad puede reemplazarse por la invariancia rotacional de curl f. El Lema 1 sugiere probar
   con hipótesis de "propagación" más débiles que la cuasianaliticidad.
3. **Versión sin [CIV].** ¿Puede probarse directamente desde la construcción de [O] que el residuo
   no se anula idénticamente cerca de (0,1)? Eso haría el Teorema A autocontenido.

---

## 9. Resumen de estatus
| Enunciado | Estatus |
|---|---|
| Lema 1 | Demostrado (clásico, prueba incluida) |
| Hecho 2 | Citado de [O] y verificado en el texto |
| Hecho 3 | Citado de [CIV], condicional a [O] |
| Teorema A | Demostrado a partir de 1, 2, 3 |
| Teorema B, Corolario B2 | Demostrados a partir de 1 y de la hipótesis de rigidez |
| Proposiciones C, C2 | Demostradas por cita de [O] |
| Proposición D | Demostrada (prueba incluida; verificada numéricamente en modelo/) |
| Gevrey | Abierto |
