# Auditoría de límites: Sección 10 y Apéndices A, B, C (líneas 8081–11540)

Resultado: 50 pasajes revisados. Ninguno cumple la condición 5 del criterio.

## Hallazgos relevantes para el principio

1. Renormalización del momento angular (líneas 9004, 9213–9218, 9841–9864). La resta es
   K_pow = c s^{-A} con c la amplitud del exterior de calor. Esa c es la ÚNICA admisible: con cualquier
   otra c' el integrando r^{1-2h} no es integrable. Integrabilidad en el eje porque H_pow ∝ X^{-h} con
   h < 1. Conclusión: no hay constante libre ni dependencia del esquema de sustracción; el análogo de
   las constantes C y D del trabajo multinacci aquí queda completamente determinado por la cola.
   La derivada temporal bajo la integral renormalizada se justifica por una majorante integrable
   (línea 9854). Sólido.

2. Lemma 10.2 (líneas 8294–8305): la cota (10.9) |∂^α ∂_t^j f| ≤ C_{α,j,N} (τ + |z|^{1/D})^N vale en
   "un entorno fijo de (0,1)", pero la bola pequeña y el tiempo tardío se eligen DESPUÉS de fijar
   (α, j, N). Estructura: ∀(α,j,N) ∃(C, bola, tiempo). Suficiente para C^∞. Es la realización exacta del
   Hecho 3 del principio formal: el punto (0,1) está marcado, todas sus derivadas de la fuerza son
   cero (F_j(0) = 0, ecuación (10.6)), y ninguna cota es uniforme entre órdenes.

3. Lemma 10.3 (líneas 8331–8377): la extensión de la fuerza a t ≥ 1 es una serie tipo Borel
   Σ_j θ_0(b_j τ) τ^j F_j / j! con b_j → ∞ elegidos para que cada cola diferenciada sea sumable. Mismo
   mecanismo que Lemma 5.4 (cutoffs de orden creciente). Es el lema de Borel clásico: cualquier
   sucesión de datos de Taylor se realiza por una función C^∞, y la función resultante no es analítica
   salvo que los datos lo permitan. Aquí los datos en el origen son todos cero.

4. La contradicción final (líneas 8640–8647) no usa ningún límite en t = 1: v = u en cada [0,T] y
   (10.21) da puntos con t < 1 donde |u| es tan grande como se quiera dentro de un compacto. No hay
   paso al límite que pueda perder estructura.

## Puntos técnicos menores señalados por el auditor (no afectan la conclusión)
- Lemma 10.5 (8453–8484, 8537–8540): la frase "∇π ∈ L_t^∞ H_x^{-2}" es imprecisa (solo la versión
  integrada en tiempo está en H^{-3}) y el paso "primero para cutoffs compactos de g, luego para g"
  no especifica topologías. Argumento estándar, redacción esquemática.
- Unicidad clásica H^3 "por aproximación de Sobolev" afirmada en una línea (8632–8637). Estándar.
- Remark B.9 / Prop C.2 (11000–11024, 11399–11402): "pequeñez solo para una lista finita de órdenes";
  su suficiencia depende de qué órdenes exigen las Secciones 5–9. Coherente con Sección 4, punto 2.

## Patrón global confirmado
Todas las uniformidades del manuscrito son "∀ orden ∃ constante". El propio texto lo declara en
Lema A.2 ("No simultaneous smallness of all derivative orders is required"), Cor. B.6 ("Neither t_c nor
radial derivative bounds are asserted uniform as C grows") y Remark B.9. El manuscrito nunca reclama
analiticidad de la fuerza y su arquitectura la excluye. CIV convierten esa exclusión en teorema.
