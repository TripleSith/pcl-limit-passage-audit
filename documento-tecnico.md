# Persistencia de estructura distinguida bajo límites: un protocolo de auditoría y una obstrucción cuasianalítica para la singularidad forzada de Navier–Stokes

**Autor:** Dario Giménez
**Asistencia:** Claude Fable 5.1 (Anthropic), sesiones de Claude Code, 22–23 de septiembre de 2026
**Estado:** borrador técnico, versión 1

---

## Resumen

Formulamos un principio elemental sobre límites que no conmutan con estructuras distinguidas (un origen, un eje, un borde, un punto singular) y lo convertimos en un protocolo verificable para auditar pruebas por construcción iterativa. Aplicamos el protocolo al manuscrito de OpenAI *Finite Time Blowup for Navier–Stokes* (8 de septiembre de 2026, 166 páginas), recorriendo alrededor de 185 pasos al límite. No encontramos ninguna propiedad necesaria que valga a orden finito y se pierda en el límite; el resultado se sostiene. Sí localizamos con precisión la única estructura que la construcción sacrifica, la uniformidad entre órdenes de derivación, y probamos que ese sacrificio es forzoso: la fuerza de la construcción no pertenece a ninguna clase cuasianalítica de Denjoy–Carleman en ningún entorno espacio-temporal del punto singular (Teorema A), y lo mismo vale para toda construcción de "residuo plano" bajo las hipótesis de rigidez de Constantin, Ignatova y Vicol (Teorema B). Complementamos con una formulación geométrica de los dos límites, a escala fija y reescalado anclado en el punto singular, de la misma familia de campos (Proposiciones C y C2) y con una demostración de que el esquema de suma con cutoffs deja una huella plana no nula incluso con entradas analíticas (Proposición D). Queda abierto el caso de las clases de Gevrey.

---

## 1. El principio

### 1.1 Enunciado intuitivo
En una semirrecta con origen, el grado medio de los vértices de un camino finito tiende a 2, pero el origen tiene grado 1 para siempre. Asumir que "en el límite todo vértice tiene grado 2" equivale a convertir la semirrecta en un círculo: cómodo para el cálculo, falso para el objeto.

### 1.2 Lema modelo
Sea P_n el camino con vértices {0,…,n} y raíz o = 0.

- Grado medio: d̄(P_n) = 2 − 2/(n+1) → 2.
- Grado de la raíz: deg(0) = 1 para todo n.
- Límite enraizado (raíz fija en 0): la semirrecta N, con deg(0) = 1.
- Límite de Benjamini–Schramm (raíz uniforme al azar): el camino biinfinito Z, con grado 2 casi seguramente.

Ambos límites existen y son distintos. No hay conflicto con 1,999… = 2: son dos funcionales distintos sobre la misma sucesión, y la topología elegida decide cuál sobrevive. En general,

    lim F(X_n) ≠ F(lim X_n)

cuando F depende de una estructura distinguida que la noción de convergencia no conserva.

### 1.3 Versión analítica
Sea {u_τ} una familia de campos y S_τ un conjunto distinguido con |S_τ| → 0. Sea P una propiedad que u_τ cumple sobre S_τ para todo τ.

- **Hecho 1 (ceguera).** Un funcional continuo en una topología donde S_τ tiene peso nulo no distingue campos con P de campos sin P.
- **Hecho 2 (rigidez).** P sobrevive al límite sobre un conjunto fijo solo si un mecanismo de rigidez la propaga desde S_τ: teorema de identidad (analiticidad, cuasianaliticidad), continuación única, ley de conservación exacta, monotonía.
- **Hecho 3 (la brecha C^∞ / cuasianalítica es esta pérdida).** Las cotas "∀m ∃C_m: |∂^m f| ≤ C_m" bastan para C^∞ y no controlan la familia completa de órdenes. Una construcción orden por orden con constantes y entornos dependientes del orden produce lo primero y destruye lo segundo.

---

## 2. El protocolo de auditoría

Para cada límite, suma infinita, cutoff de orden creciente, promedio, extensión por cero o integral renormalizada de una prueba:

1. Identificar la estructura distinguida involucrada.
2. Listar las propiedades P que valen antes del límite.
3. Clasificar cada P como **pre** (usada solo sobre los objetos finitos) o **post** (invocada sobre el objeto límite).
4. Para cada P post, exigir un certificado: o bien P se demuestra directamente para el límite, o bien hay un mecanismo de rigidez explícito.
5. Marcar toda afirmación "∃ constante ∀ miembro de una familia infinita" como eslabón crítico y verificarla por separado.

**Criterio de objeción.** Una prueba tiene un hueco si y solo si existe una P post sin certificado. Una P pre que se pierde es un fenómeno real pero inocuo. La formulación ingenua "P está entre las conclusiones finales" es demasiado estrecha; la correcta es "P se aplica al objeto límite en algún paso posterior".

Observación: una formalización en Lean impone este protocolo automáticamente. El protocolo es lo que Lean hace, aplicado al manuscrito informal que la comunidad lee.

---

## 3. Aplicación al manuscrito de OpenAI

### 3.1 Estructura de la prueba
Teorema 1.1: para toda viscosidad existe una fuerza f ∈ C_c^∞ y una solución (u, p) en R³ × [0,1), de soporte compacto, con energía acotada y sup|u(t)| → ∞ cuando t → 1. Coordenadas de similitud X = r²/(2q), η = z/q^D, q ≍ τ + |z|^{1/D}, exponentes A = 1/2 + h, D = 1/2 − h, 0 < h < 1/100. Arquitectura: perfil principal (Sección 4), correcciones a todo orden (Sección 5), pulsos oscilatorios sobre un toro auxiliar (Secciones 6–7), correcciones medias (Sección 8), ciclo de mejora del residuo y suma con cutoffs (Sección 9), localización y extensión suave de la fuerza por t = 1 (Sección 10).

La interfaz entre la construcción local y la conclusión es única: la Sección 10 usa exclusivamente los cuatro ítems del Teorema 3.1 (representación por potenciales y regularidad en el eje; regularidad unilateral lejos del origen; residuo plano y exterior exacto; crecimiento interior (3.6)).

### 3.2 Resultados de la auditoría
Cuatro lecturas independientes por tramos (Sección 4; Secciones 5–6; 7–9; 10 y apéndices), ~185 pasajes. Archivos: `auditoria/`.

| Tramo | Pasajes | Objeciones (P post sin certificado) | Aclaraciones pendientes |
|---|---|---|---|
| Sección 4 | 57 | 0 | Renormalización del momento angular (constante única, Lema A.8); pequeñez solo en órdenes prescritos |
| Secciones 5–6 | 40 | 0 | Uniformidad en banda de la extensión de la base a μ = ±1; dependencia de c_n en X_max |
| Secciones 7–9 | 38 | 0 | Conteo de etiquetas (Lema 6.3); texto corrupto en extracción, reconstruido |
| Sección 10 y apéndices | 50 | 0 | Lemma 10.5: topologías del paso al límite en la presión |

Todas las estructuras distinguidas están tratadas explícitamente: eje r = 0 (representantes cartesianos, constantes de integración C_Q = C_N = 0 forzadas por regularidad), bordes de soporte (extensión por cero con planitud), bordes del anillo (pesos ϖ, ℓ), t = 1 (límites unilaterales y cubrimiento finito con bola alrededor del origen), q = 0 (finitud local para q > 0 y Lemma 5.4).

### 3.3 Las tres propiedades perdidas y por qué son inocuas
| Propiedad perdida | Dónde se usa | Clasificación |
|---|---|---|
| Integrales (9.10): momento angular y flujo axial nulos | Prop. 9.6, para cerrar el ciclo j → j+1 | pre |
| Uniformidad entre órdenes al extender la fuerza por t = 1 | Nunca (Lemma 10.3 usa órdenes separados; 10.4 usa C²; 10.5 usa H³) | no está en la cadena |
| Analiticidad | Nunca reclamada | no está en la cadena |

### 3.4 El eslabón crítico: Lemma 9.8
Lemma 5.4 exige pérdidas separables |Z_j|_m ≤ C_{j,m} q^{g_j − λ_m} con λ_m independiente de la etapa j. Es la única afirmación "∃ ∀ familia infinita" que la cadena necesita para tomar el límite. Lemma 9.8 la proporciona:

    |Z_j|_m + |u_j|_m ≤ C_{j,m} q^{g_j − θ_m} (1 + |log q|)^{P_{j,m}},  g_j = hj/10,  θ_m = 2A + (m+1)(1 + 3h/2).

**Verificación.** Las clases de coeficientes (Def. 6.4, 6.5) acotan |∂^I a| ≤ C_{j,I} ε^ν S^{b_{j,I}} σ^{−d_{j,I}} con b dependiente de (j, I). La ambigüedad crítica era si S es potencia de 1/Q (pérdida dependiente de la etapa) o logarítmica. La fórmula de planitud de la página 87, recuperada en modo crudo, es

    q^{−N} Q^{−M} S^C e^{−cS} ≤ C_N exp(−cℓ² + (M+N) ℓ log 2 + 2C log ℓ) → 0,

que solo cuadra con S = ℓ², Q = 2^{−ℓ}. Verificación cruzada: la condición S²(ε + ε² + k^{−1}) ≪ 1 de la Sección 7.1 exige S subpolinomial. Por tanto S^{b_{j,I}} = (log 1/q)^{2b} es el factor logarítmico de (9.17), absorbido por Lemma 5.4 con una potencia extra de q. Las pérdidas reales θ_m vienen de la regla de la cadena (6.6) y de la fase e^{ikφ}, k ≍ 2Q^{−h/2}: tabla (9.19), fija por derivada, independiente de j. La separabilidad está incorporada en las clases (mismo ε^ν para todo I) y preservada por cada operación (Prop. 6.6, 7.2, Lemmas 8.2, 8.6, Prop. 9.1, 9.6); el único operador que toca ε es D_r, con costo s = 10^{−5}, absorbido por la ganancia 1/10 por ciclo. **Veredicto: sólido.** Archivo: `auditoria/lemma-9-8.md`.

### 3.5 Modelo mínimo de entrada y salida
Correcciones Z_j(q) = 2^{−j} q^j cos(q^{−μ_j}), suma con cutoffs χ(2^j q), evaluación en q_k = 2^{−k} (etapas activas 1..k−1). Entrada A: μ_j = 1 (separable). Entrada B: μ_j = j²/100 (no separable). Cola más allá de J = 10:

| Orden m | Entrada A | Entrada B |
|---|---|---|
| 0 | → 0 (10^{−237} en k = 70) | → 0 |
| 1 | → 0 | → 0 hasta k = 70 |
| 2 | → 0 (10^{−153}) | diverge desde k = 50: 10³, 10⁹¹, 10²¹³, 10⁵⁷⁴ |

En B el límite existe, es C¹ y no es C² en el origen. Los cutoffs no lo rescatan: valen 1 cerca de q = 0 por diseño. Archivo: `modelo/`.

---

## 4. La obstrucción cuasianalítica

Notación: [O] = OpenAI 2026; [CIV] = Constantin, Ignatova, Vicol, arXiv:2609.20803 (17-09-2026), cuyos teoremas son incondicionales; su aplicación a [O] (Apéndice A de [CIV]) depende de que [O] tenga las propiedades que enuncia, y lo mismo vale para todo lo que sigue.

### 4.1 Definiciones
C^M(Ω): f ∈ C^∞ con |∂^α f| ≤ C A^{|α|} M_{|α|} en compactos. Cuasianalítica si planitud en un punto implica anulación idéntica; por Denjoy–Carleman (M log-convexa), si y solo si Σ M_{n−1}/M_n = ∞. Analítica: M_n = n!, cuasianalítica. Gevrey G^s, M_n = (n!)^s, s > 1: no cuasianalítica.

### 4.2 Lema 1 (propagación, varias variables, punto de borde)
Sea C^M cuasianalítica, B bola centrada en p, H semiespacio cerrado con p ∈ ∂H (o R^d). Si f ∈ C^M(B ∩ H), es decir C^∞ hasta la cara plana con las cotas de Denjoy–Carleman en todo compacto de B ∩ H (incluidos los que tocan la cara), y f es plana en p, entonces f ≡ 0 en B ∩ H. Exigir las cotas hasta la cara es esencial.

*Prueba.* Para v unitario con p + sv ∈ B ∩ H, g(s) = f(p + sv) satisface |g^{(n)}| ≤ C (A√d)^n M_n por la regla de la cadena y multinomial, y g^{(n)}(0) = 0. Extendida por cero a s < 0, g ∈ C^M((−a, a)) y plana en 0, luego g ≡ 0 por Denjoy–Carleman. B ∩ H es unión de tales segmentos. ∎

### 4.3 Hechos citados
- **Hecho 2 ([O] Lemma 10.2, (10.6), (10.9); Lemma 10.3).** f ∈ C^∞(R³ × [0,∞)), soporte compacto; lim_{t→1} ∂_x^α ∂_t^j f = ∂^α F_j uniformemente, con ∂^α F_j(0) = 0; y |∂_x^α ∂_t^j f| ≤ C_{α,j,N} (τ + |z|^{1/D})^N cerca de (0,1). Así f es plana en (0,1).
- **Hecho 3 ([CIV] Cor. 2.3, §A.6).** Bajo (i) cotas de tipo II anisotrópicas de la media angular, (ii) axisimetría exacta en un núcleo B(c√τ), y cota C² de la fuerza hasta t = 1, si (0,1) es singular entonces f no se anula idénticamente en ningún cilindro B(R) × (1−δ, 1). [O] cumple (i), (ii) y la cota.

### 4.4 Teorema A
Sea f la fuerza de [O]. Para toda clase cuasianalítica C^M y toda bola B centrada en (0,1) ∈ R³ × R,

    f ∉ C^M(B ∩ {t ≤ 1}),  en particular f ∉ C^M(B).

*Prueba.* Si f ∈ C^M(B ∩ {t ≤ 1}), como es plana en (0,1) (Hecho 2), el Lema 1 con H = {t ≤ 1} da f ≡ 0 en B ∩ {t ≤ 1} ⊃ B(R) × (1−δ, 1), contra el Hecho 3. ∎

**Relación con [CIV].** [CIV] excluyen la analiticidad espacial, localmente uniforme en t, antes del instante singular, vía el teorema de Kahane sobre propagación de analiticidad. El Teorema A excluye todas las clases cuasianalíticas, conjuntamente en (x,t), en el punto singular, sin usar la ecuación: usa que el punto está marcado por la planitud. Son complementarias; Kahane no se extiende a clases cuasianalíticas generales sin resultados de propagación no disponibles.

### 4.5 Teorema B (toda construcción de este tipo)
Construcción de **tipo residuo plano**: (u,p,f) suave en R³ × [0,T), f = R(u,p), (x₀,T) singular, f extendible C^∞ a través de (x₀,T) con todas sus derivadas nulas allí. La extensión suave no exige planitud por sí sola; la planitud es una propiedad adicional de los esquemas que hacen desaparecer el residuo a todo orden, como el de [O].

**Teorema B.** Si (u,p,f) es de tipo residuo plano en (x₀,T) y satisface cerca de (x₀,T) hipótesis de rigidez bajo las cuales f ≡ 0 en un cilindro implica regularidad de (x₀,T) (por ejemplo (i), (ii) y la cota C² de [CIV] con f = 0), entonces f no pertenece a ninguna clase cuasianalítica en ningún entorno ni semientorno de (x₀,T).

**Corolario B2.** Ninguna construcción de tipo residuo plano con las propiedades estructurales de [CIV] puede tener fuerza analítica, cuasianalítica ni nula cerca del punto singular; en particular no produce una singularidad con fuerza idénticamente nula cerca del punto, y por tanto no puede servir de contraejemplo a la regularidad global sin fuerza, la alternativa (A) de Clay.

### 4.6 Complemento geométrico: los dos límites
- **Proposición C (escala fija).** Existe u₁ ∈ L² con u(·,t) ⇀ u₁ débilmente en L² por subsucesiones, ‖u₁‖ ≤ lim inf ‖u(t_n)‖, y u(·,t) → u₁ en C^∞ sobre compactos de R³ ∖ {0}. u₁ no está acotado en el origen: en z = 0, u₁ = H_ext(0) r^{−1−2h} e_θ por (3.5). Lo que u₁ no registra es la tasa τ^{−A} ni el perfil E. ([O] Lemma 10.4, Thm 3.1(ii), Lemma 10.2, (3.5).)
- **Proposición C2 (reescalado anclado en (0,1)).** Con (3.2), τ = q(1−η²), z = q^D η, X = r²/(2q): q^A ⟨u_θ⟩(√(2qX), q^D η, 1−q(1−η²)) → E(X,η) localmente uniformemente en el núcleo, con E(X_in,0) = e₀ > 0; en η = 0 es (3.6). El reescalado q^{A+1} f → 0, como para cualquier fuerza acotada. ([O] (3.6), (5.42), (5.46); [CIV] §4.)

| | Escala fija | Reescalado anclado |
|---|---|---|
| Conserva | fuerza terminal, cota de energía, perfil estático r^{−1−2h} | perfil dinámico E y tasa τ^{−A} |
| Pierde | tasa y perfil del colapso | la fuerza |

Que la fuerza plana "concilie" ambos límites es una lectura heurística, no un teorema.

### 4.7 Proposición D (huella plana de los cutoffs)
Con χ = 1 en [0,1/2], 0 en [1,∞), a_j = 2^j y U(q) = Σ_j χ(a_j q) q^j: U ∈ C^∞, su serie de Taylor en 0 es la de 1/(1−q) − 1, y en q_k = 2^{−k}

    U(q_k) − (1/(1−q_k) − 1) = −q_k^k/(1−q_k) ≠ 0,  |q_k^k| = 2^{−k²}.

La diferencia es plana y no nula, luego U no está en ninguna clase cuasianalítica que contenga a las analíticas. Cada término es un polinomio por un cutoff y la suma formal es analítica; la salida no es cuasianalítica. Más aún, U ∉ G^s para todo s > 1: h = U − q/(1−q) ∈ G^s sería plana y por Taylor |h(q)| ≤ C exp(−c q^{−1/(s−1)}), pero |h(q_k)| = 2^{−k²}/(1−q_k) decae más lento. El origen recuerda los cutoffs. Verificado numéricamente (`modelo/salida.txt`).

---

## 5. Problemas abiertos
1. **Gevrey.** ¿Está la fuerza de [O] en alguna G^s, s > 1, cerca de (0,1)? La planitud no lo obstruye (existen funciones de Gevrey planas no nulas). Una cota inferior |f(P_k)| ≥ exp(−C_0 log²(1/d_k)) a lo largo de una sucesión bastaría para la respuesta negativa (condición suficiente, no equivalencia); requeriría cuantificar C_{m,N}, los cutoffs a_j de (5.37) y las escalas b_j de la extensión de Borel (Lemma 10.3). No atribuimos ninguna tasa a la fuerza de [O].
2. **Autocontención.** Probar directamente desde [O] que el residuo no se anula idénticamente cerca de (0,1), evitando [CIV].
3. **Invariancia en lugar de analiticidad.** [CIV] Remark 2.5: **resuelto** (27-09-2026) mediante un lema de propagación de simetría por continuación única para sistemas de Stokes linealizados (Saut–Temam, Fabre–Lebeau, Fabre 1996) y un argumento de Baire que extrae de (1.8) el espesor temporal sin regularidad del radio del núcleo. El Teorema 1.1 de [CIV] vale con (1.6) sustituida por (2.8) y contiene al original. Consecuencia: en un punto singular de ese tipo curl f no es invariante por rotaciones en ningún cilindro; para [O], tercera obstrucción sobre la fuerza. Dos rondas de revisión (adversarial propia; modelo de OpenAI). Nota publicada en Zenodo el 28-09-2026, doi:10.5281/zenodo.23021281 (`nota/nota-curl-invariancia.tex`, `.pdf`); carta enviada a CIV el mismo día. Borrador con historial: `teorema/corolario-civ-remark-2-5.md`. Pendiente: respuesta de los autores.

---

## 6. Estatus
| Enunciado | Estatus |
|---|---|
| Protocolo y criterio de objeción | Definidos; aplicados a ~185 pasajes |
| Auditoría de [O] | Sin objeciones; 6 aclaraciones menores |
| Lemma 9.8 | Verificado en estructura; S = ℓ² establecido |
| Lema 1 | Demostrado |
| Teorema A | Demostrado (cita Hechos 2 y 3) |
| Teorema B, Corolario B2 | Demostrados bajo hipótesis de rigidez |
| Proposiciones C, C2, D | Demostradas |
| Gevrey | Abierto |

## 6 bis. Validación del procedimiento: la campaña de controles

El procedimiento de la sección 2 se sometió a 21 controles con ficha uniforme (`controles/`),
verificación independiente de cada objeción y, cuando procede, modelo de entrada y salida.

| Tipo | Casos | Resultado |
|---|---|---|
| Negativo largo (no ciego) | OpenAI 2026, 185 registros | 0 objeciones; 1 limitación de alcance → Teorema A |
| Positivos históricos | Cauchy 1821, Lebesgue 1905, Dirichlet 1857, Whitehead 1934, Ampère 1806, Lifshitz–Khalatnikov 1963 (cotejado con el original ruso) | En todos, el registro marcado es el paso que la historia corrigió |
| Especificidad | Kempe 1879 | 0 registros: fuera de objeto |
| Negativo con certificado | Sacks–Uhlenbeck / Parker (bubbling) | Sin objeción; certificado reconocido |
| Ciegos modernos con error | Ri 2026, Chae 2007, Mishra 2025, Djitte 2025, Xiong–Zhang 2025, Li 2008, Otelbaev 2013 (ruso, imágenes), Ramm 2020 | Objeción localizada y verificada en los ocho; en los tres con paso público (Djitte, Li, Otelbaev) coincide exactamente; Ramm 2020 precisa la objeción de zbMATH |
| Ciego condicional | Ramm 2017 | Eslabón declarado, sin objeción |
| **Negativos modernos en ciego** | Gallagher–Koch–Planchon 2013 (56 registros), Tao 2016 (108 registros) | **0 objeciones en 164 registros**; cuatro observaciones de redacción, una de ellas una inconsistencia de constantes real ((6.108)/(6.117) de Tao, arXiv v3) |

Lo que esto permite afirmar, con cautela: el criterio "objeción = registro post sin certificado con
cuatro datos" localiza el paso erróneo en pruebas modernas con error y no dispara sobre pruebas
correctas densas en límites. Con dos negativos modernos es una primera medida de falsos positivos,
no una estimación. Lo que no permite afirmar: nada sobre errores que no sean de tipo límite (Kempe),
ni sobre la corrección de las referencias que una prueba invoca (perímetro de confianza).

Resumen con valor por caso: `RESUMEN-HALLAZGOS.md`.

## 7. Referencias
- OpenAI, *Finite Time Blowup for Navier–Stokes*, 8-09-2026. https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf
- P. Constantin, M. Ignatova, V. Vicol, *Regularity of asymptotically axisymmetric solutions to the 3D Navier–Stokes equations with analytic forcing*, arXiv:2609.20803, 17-09-2026.
- Clay Mathematics Institute, Navier–Stokes announcement, 11-09-2026.
- T. Carleman, *Les fonctions quasi analytiques*, 1926. L. Hörmander, *The Analysis of Linear Partial Differential Operators I*, Thm 1.3.8.
- I. Benjamini, O. Schramm, *Recurrence of distributional limits of finite planar graphs*, 2001.

## 8. Archivos del proyecto
`principio-formal.md`, `notas-verificacion.md`, `auditoria/` (RESUMEN, seccion-4, secciones-5-6, secciones-7-9, seccion-10-apendices, lemma-9-8), `modelo/` (lemma54_toy.py, salida.txt, README), `teorema/obstruccion-cuasianalitica.md`, `fuentes/` (PDF y texto extraído).
- `controles/`: 21 fichas de control, auditorías, scripts de verificación e informes íntegros de los lectores; `RESUMEN-HALLAZGOS.md`: tabla de hallazgos con valor.
