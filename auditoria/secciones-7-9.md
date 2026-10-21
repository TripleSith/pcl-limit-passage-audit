# Auditoría de límites: Secciones 7–9 (líneas 5070–8080)

Resultado: 38 pasajes revisados. Ninguno cumple la condición 5 del criterio. Tres puntos señalados
por el auditor, con mi evaluación:

1. "Uniform over its infinitely many dyadic labels" en (9.18) (líneas 7296–7325, 7962–7963).
   La uniformidad se reduce a una cota por banda diádica del tipo q^{-N} Q^{-M} S^C e^{-cS} más la
   agregación radial de "polinomialmente muchas etiquetas". El conteo polinómico y el solapamiento
   acotado de bandas vienen de la Sección 6 (pendiente de la auditoría 5–6). La uniformidad es
   intra-etapa (C_{j,m,N}), no en j; eso es exactamente lo que Lemma 5.4 exige, así que es coherente.
   Estructura ∀(j,m,N) ∃C. Sin objeción, pero es el eslabón que conecta "infinitas bandas" con q→0.

2. Texto corrupto en 7877–7880 (pesos σ^{-M} y ω = e^{-a/s²}): problema de extracción, no del paper.

3. Paso 5 de Prop. 9.9 (líneas 8064–8079): resto O(q^{2h}) con los cutoffs de la base (Sección 5).
   CERRADO: Prop. 5.5, ecuación (5.46) (línea ~4255): |D^I[χ(c_n q) q^{2nh} a_n]| ≤ 2^{-n} q^{nh}
   para n ≥ max{2,|I|}. Sumando n ≥ 2 la cola es ≤ q^{2h}; el término n=1 es O(q^{2h}) por definición.
   La frase "the summation cutoffs remain in this estimate" de (10.21) está justificada.

Observación propia (fila 38 del auditor): las dos integrales preservadas (9.10), momento angular
y flujo axial nulos, se prueban a cada etapa finita y el manuscrito NO enuncia que se preserven para
u_loc tras la suma con cutoffs. Seguiría término a término porque χ(a_j q) no depende de r, pero no
está escrito. No es necesario para el Teorema 1.1 (las integrales (9.10) sirven para cerrar el ciclo de
corrección, no para la conclusión), así que no cumple la condición 5. Es un ejemplo limpio de
"propiedad verificada a orden finito, no enunciada en el límite", pero inocuo.

Lugar donde q = 0 (el punto singular) queda fuera de todo argumento local: filas 10, 23, 28. En cada
caso la finitud local para q > 0 se usa y la extensión a q = 0 se delega a Lemma 5.4 (suma) y a
Lemma 10.2 (fuerza). Consistente con la lectura de que el ÚNICO límite genuino de la prueba es t → 1
en la Sección 10.
