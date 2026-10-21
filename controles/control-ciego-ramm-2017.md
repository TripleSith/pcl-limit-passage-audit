# Auditoría ciega RAMM-2017: A. G. Ramm, "Global existence, uniqueness and estimates of the solution to the Navier–Stokes equations", arXiv:1705.07455

Estado: **eslabón ∃∀ localizado; el propio texto lo declara como hipótesis.** Sin objeción oculta en
la existencia. Varios puntos técnicos secundarios sin certificado. Fecha: 27 de septiembre de 2026.

Advertencia de alcance: esta versión de arXiv (2017) es distinta de las afirmaciones incondicionales
posteriores del mismo autor (*Solution of the Navier–Stokes problem*, Appl. Math. Lett. 87, 2019;
*Navier–Stokes equations paradox*, Rep. Math. Phys. 2021), que no tenemos. Lo que sigue vale para
1705.07455 y solo para él.

---

## 1. La prueba auditada

**Planteo.** La solución de Navier–Stokes en R³ se define como solución de una ecuación integral
(3) con un núcleo G en forma cerrada (Sección 2), obtenido del problema lineal (sin (v·∇)v) por
transformada de Fourier en x y de Laplace/distribucional en t. Clase X: funciones con
N₁(v) = sup_{x,t∈[0,T]} (1+|x|)(|v| + |∇v|) < ∞.

**Teorema 1 (texto literal).** "Problem (1) has a unique solution in X. The solution to (1) exists
in X **provided that** sup_{n>1} N₁(v_n) < ∞, where v_n is defined in (20). This solution has finite
energy E(t) for every t ≥ 0." El resumen dice: "existence of the solution is proved under some
assumption".

**Teorema 2.** Estimación de energía en [0,T] para todo T.

---

## 2. Paso 0: preparación

- **Interfaz**: la iteración (20) v_{n+1} = −∫₀ᵗ B(v_n,∇)v_n ds + F y su convergencia en N₀ en [0,τ].
- **Conclusiones finales**: existencia y unicidad en X en [0,T] para todo T; energía finita.
- **Objetos finitos**: las iteradas v_n; los intervalos [kτ, (k+1)τ].
- **Objeto límite**: v = lim v_n; la solución en [0,T]; T → ∞ ("for every t ≥ 0").
- **Modos de convergencia**: N₀ (sup en x,t de |v|+|∇v| sin peso) para la contracción; N₁ (con peso
  (1+|x|)) para la clase; t → 0⁺ en el núcleo; |x| → ∞ en las integrales con peso.
- **Estructuras distinguidas**: la diagonal t = s del núcleo (singularidad (t−s)^{−1/2}, y en el
  segundo término de G un núcleo de tipo Calderón–Zygmund cuando t → s); el infinito espacial (las
  integrales de |J| divergen logarítmicamente sin peso); n → ∞.

---

## 3. Inventario (30 registros; tabla completa en el informe de tramo)

| Zona | Veredicto agregado |
|---|---|
| Construcción de G, integrales I₁, I₂, fórmulas (10)–(12), Apéndice | Sólidos para t > 0: gaussianas, sin cálculo distribucional ni continuación analítica. **La reseña de zbMATH ("la integral diverge") apunta a ∫|J| sin peso, que efectivamente diverge; el texto usa siempre el peso (1+|y|)^{−1}, con el que converge (31). En esta versión no hay un valor distribucional asignado a una integral divergente** |
| Unicidad (16), Grönwall con núcleo (t−s)^{−1/2} | Sólido si (17) vale para ∇_x J, que el Apéndice no prueba (solo |J|); reparable por escala |
| **Existencia: hipótesis (21)** sup_n N₁(v_n) ≤ c | **Eslabón ∃∀ declarado como hipótesis** (§4) |
| Contracción (22)–(23) en la bola N₀ ≤ R | Sin certificado: la estimación de diferencias usa N₁(v_n), que la bola N₀ no controla; funciona solo para las iteradas concretas bajo (21) |
| Continuación por pasos τ "for any t ≥ 0" | Depende de (21) para iteradas reiniciadas desde F₁, no cubiertas por el enunciado de (21) |
| Equivalencia (1) ⇔ (3) | Solo se prueba (3) ⇒ (1); la unicidad para (1) en X necesita (1) ⇒ (3) |
| Energía (24)–(26), Lema 1 | N₁ < ∞ no implica v ∈ L²; requiere el decaimiento |x|^{−3} afirmado solo "for every fixed t"; constantes uniformes en t ≥ 0 solo si ∫₀^∞ N(f) dt < ∞ |

---

## 4. El registro crítico

**Ubicación**: (21), Sección 5, y su uso en (22)–(23).

**Forma de cuantificadores.** (21) afirma ∃c ∀n: N₁(v_n) ≤ c. Es la cota a priori uniforme en la
sucesión de iteradas, es decir, exactamente lo que una prueba de existencia global tiene que
demostrar. Sin ella, la contracción (23) tiene constante dependiente de n y el punto fijo no cierra.

**Certificado.** Ninguno en el texto: (21) se asume. **El autor lo declara**: "under some assumption"
(resumen), "using the new assumption (21)" (introducción), "provided that" (Teorema 1).

**Veredicto del procedimiento.** No es una objeción: es un **eslabón ∃∀ correctamente etiquetado como
hipótesis**. El teorema es condicional y el texto lo dice. El procedimiento hace lo que debe: señalar
que toda la existencia global cuelga de (21), que (21) es del tipo "existe una constante para toda
la familia infinita", y que no hay certificado. Que el autor y el método coincidan en el punto es
la calibración que interesa.

---

## 5. Puntos secundarios sin certificado (no cambian el veredicto principal)

1. **Contracción en la norma equivocada.** (23) se enuncia como contracción en la bola N₀ ≤ R, pero
   la estimación de la diferencia (v,∇)v − (u,∇)u requiere |∇v| ≤ c/(1+|y|), es decir N₁. Lo que se
   prueba es la convergencia de las iteradas concretas bajo (21), no una contracción en la bola.
2. **Continuación por pasos.** En [τ,2τ] las iteradas parten de F₁, y (21) está enunciada para las
   iteradas desde F. Además N₁(F₁) < ∞ exige que ∫₀^τ G(v,∇)v conserve el peso (1+|x|)^{−1}.
3. **Diagonal del núcleo.** Cuando t → s el segundo término de G tiende a (1/4π)∂_j∂_m(1/|x−y|),
   núcleo de Calderón–Zygmund; (13)–(14) lo copian sin aplicar L a ese término. Para (1) ⇒ (3) haría
   falta que p esté determinada por (14) bajo el decaimiento supuesto; solo se prueba (3) ⇒ (1).
4. **(17) para el gradiente.** El Apéndice acota ∫|J|(1+|y|)^{−1} ≤ c t^{−1/2}; (16) y (22) necesitan lo
   mismo para ∇_x J. Por escala sale igual, pero no está escrito.
5. **Energía.** N₁ < ∞ no da v ∈ L²(R³). (24) y el Lema 1 requieren |x|^{−3}, afirmado "for every
   fixed t"; la uniformidad en t ≥ 0 del Lema 1 requiere ∫₀^∞ N(f) < ∞, no supuesto.

Cada uno es un registro pre/post con certificado ausente, de gravedad baja a media; ninguno afecta
al veredicto sobre (21).

---

## 6. Sobre la reseña de zbMATH y la respuesta del autor

La reseña (Zbl 07026037) afirma que "la integral (1) diverge"; el autor responde que en sentido de
distribuciones no. En esta versión de arXiv la integral que diverge sin peso es ∫_{R³}|J(x−y,t)| dy
(fila 26 del inventario): efectivamente diverge logarítmicamente, y el texto la usa siempre con el
peso (1+|y|)^{−1}, con el que converge. No podemos decidir la disputa sin el texto de AML 2019, que
es el reseñado. Lo que el procedimiento diría, si en AML el valor de una integral divergente se toma
"en sentido de distribuciones" y luego se usa en una desigualdad de sup, es que hay un cambio de
topología τ (distribucional → uniforme) sin certificado, y ése sería el registro a auditar.

---

## 7. Qué se hace con esto

Nada hacia fuera. Registrar como control de tipo "eslabón ∃∀ declarado por el autor": el método
localiza la hipótesis que el autor aísla. Para juzgar las afirmaciones incondicionales posteriores
(AML 2019, RMP 2021) hace falta su texto.

## Archivos
- texto: `controles/fuentes/ramm-2017-arxiv-1705.07455.pdf`, `.txt`, `-raw.txt`
- informe de tramo: registros de la sesión del 27-09-2026
