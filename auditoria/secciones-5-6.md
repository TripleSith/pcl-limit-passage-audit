# Auditoría de límites: Secciones 5–6 (líneas 3089–5069)

Resultado: 40 pasajes revisados. Lemma 5.4 y el orden (m,N) → J → entorno: sólidos. Prop. 5.5 paso 3:
(5.46) son cotas reales en [−1,1] que no necesitan entornos complejos; la frase "The analytic
neighborhoods may depend on the order" solo advierte que no hay un entorno complejo común en n.

Tres puntos que merecen aclaración (no son errores detectados; son pasos donde el texto no
reconcilia dos afirmaciones):

1. Líneas 4527–4529 vs 4191/4304–4315. La Sección 6 usa "the smooth base extension from
   Proposition 5.5" en ensanchamientos del dominio de coordenadas con cotas uniformes en banda
   diádica. Prop. 5.5 solo garantiza la extensión a μ = ±1 en compactos con q > 0 (intersección de
   finitos entornos), sin afirmar uniformidad al variar la banda (q → 0). El manuscrito no lo concilia
   explícitamente. Dentro de cada banda q ≍ Q > 0, así que la extensión existe; lo que no está escrito
   es que las constantes sean independientes de la banda.

2. Línea 4227. Lemma 5.4 se aplica "on each fixed compact profile range" y deja implícito que la
   sucesión c_n (y por tanto u_B, p_B) no depende de X_max. Plausible porque los incrementos viven en
   X ≤ X_+, pero no se dice.

3. Compatibilidad de pérdidas. Lemma 5.4 exige pérdidas separables g_j − λ_m con λ_m independiente
   de j. Las clases de la Sección 6.4 admiten S^{b_{j,I}} con b dependiente conjuntamente de (j,I).
   CERRADO parcialmente: Prop. 9.9 paso 1 afirma "Lemma 9.8 supplies (5.30) with g_j = h_j/10 and
   exponent reductions independent of j" y (9.17) dice que la pérdida "depends on derivative order
   but is independent of the stage". La conversión existe; su prueba es Lemma 9.8, no auditada en
   profundidad.

Sobre el toro auxiliar: el texto NO afirma que ⟨·⟩_Y conmute con la evaluación en Y(r,t). El promedio
se toma en el dominio extendido y la parte oscilatoria f̃ = f − ⟨f⟩_Y se controla aparte vía la
inversión (6.7) en Lemma 8.2. No hay pérdida de información oculta en el promedio: la parte que el
promedio borra se retiene explícitamente como término oscilatorio.
