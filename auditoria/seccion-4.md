# Auditoría de límites: Sección 4 (líneas 1558–3088 del texto extraído)

Resultado: 57 pasajes revisados. Ninguno cumple la condición 5 del criterio (propiedad necesaria que
vale a orden finito y se pierde en el límite). Tres puntos merecen seguimiento:

1. Renormalización del momento angular I (líneas 2003–2016, 2230–2240, 2360–2372, 2410–2420).
   H ~ X^{-h} no es integrable; se resta H_pow = 2cX^{1-A} y se impone ∫_0^∞ (H − H_pow) dX = 0.
   La equivalencia entre esa identidad y la anulación del residuo total (que permite integrar la
   tensión "hacia atrás" en el Lema 4.9) no se prueba en la Sección 4: descansa en Lema A.8 y Prop A.7.
   No queda constante libre (c es la amplitud del exterior de calor, Π_0 se fija por Π(∞)=0, C_p es
   integral emparejada), pero la consistencia entre el I acumulativo (desde 0) y el I renormalizado se
   usa sin enunciarla. ESTE es el pasaje más cercano a las constantes C y D del trabajo multinacci.

2. Estructura de uniformidad (líneas 2270–2276, 2445–2455, 2545–2560). La pequeñez se garantiza solo
   para una colección finita de órdenes prescritos; los demás órdenes solo tienen finitud. Hay que
   verificar que el Step 3 (k = 0, 2, que requiere orden 3 de las entradas) agota los órdenes donde se
   necesita pequeñez. Estructura "∀k ∃C_k", coherente con C^∞ y no con analiticidad.

3. Lema 4.4 aplicado a un perfil temporal no regular en el eje (líneas 2338–2342 y 1876–1884). La
   suavidad de las integrales desde X = 0 se asume como hipótesis, no se verifica para ese perfil.

Constantes de integración fijadas por regularidad en el eje: C_Q = C_N = 0 (líneas 1706–1716), forzadas
porque una constante no nula produciría una singularidad X^{-2}. El origen/eje está explícitamente
"recordado" aquí. Sin constante libre.
