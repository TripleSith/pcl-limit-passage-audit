# Auditoría ciega RAMM-2020: A. G. Ramm, "Theory of hyper-singular integrals and its application to the Navier–Stokes problem", arXiv:1904.11569v2 (2021) = Contrib. Math. 2 (2020) 47–54; misma tesis que "Navier–Stokes equations paradox", Rep. Math. Phys. 88 (2021) 41–45

Estado: **objeción verificada**: la conclusión ("el problema de Navier–Stokes es contradictorio:
toda solución tiene dato inicial nulo") descansa en reinterpretar una desigualdad clásica vacía
(lado derecho +∞) como una desigualdad regularizada, sin certificado; la desigualdad regularizada
es falsa cerca de t = 0 para la propia función de Navier–Stokes. **Coincide con la reseña de zbMATH
(Zbl 07026037) sobre el artículo de AML 2019**, y la hace precisa. Fecha: 27 de septiembre de 2026.
Un lector (agente) en ciego, 36 registros; integrador con lectura del texto y modelo numérico.

Relación con RAMM-2017: aquel control (arXiv:1705.07455) auditó la versión condicional del método
y encontró un eslabón declarado. Este audita el texto donde el autor deja de condicionar y afirma
la "paradoja". El artículo de AML 2019 ("Solution of the Navier–Stokes problem", con la desigualdad
(1) que la reseña de zbMATH dice divergente) no se consiguió; el preprint auditado contiene la
misma teoría hipersingular y la misma desigualdad (60), y la réplica del autor a zbMATH ("On a
hyper-singular equation", Open J. Math. Anal. 4, 2020, 8–10; `fuentes/ramm-2020-hyper-singular-oma.pdf`)
repite el argumento de las filas 12–13.

---

## 1. La prueba auditada

Notación: Φ_λ = t_+^{λ−1}/Γ(λ), convolución en R_+; c₁ = |Γ(−1/4)| = 4Γ(3/4); b(t) = ‖|ξ| ṽ(ξ, t)‖
(∝ ‖∇v(t)‖), b₀(t) = ‖|ξ| F̃(ξ, t)‖ con F = e^{νtΔ}v₀.

Cadena: de la ecuación integral de Navier–Stokes en Fourier se obtiene por Minkowski

    (60)  b(t) ≤ b₀(t) + c ∫₀ᵗ (t − s)^{−5/4} b(s) ds,

núcleo no integrable en s = t. Se define entonces la ecuación regularizada

    (62)–(63)  ψ = b₀ + c t_+^{−5/4} ⋆ ψ = b₀ − c c₁ Φ_{−1/4} ⋆ ψ,

con la convolución hipersingular definida por transformada de Laplace (L(Φ_λ) = p^{−λ} continuado
analíticamente). Se afirma que "en la Sección 4 se probó b ≤ ψ"; se calcula ψ por Laplace (66),
se muestra ψ(0) = 0 (70), y se concluye b(0) = 0 (71): "el NSP no tiene solución en general" (Teorema 5.2).

## 2. Registros críticos (verificados en el texto)

### 2.1 Fila 28 del lector, líneas 701–735: el cambio de marco

(60) es una desigualdad entre funciones con lado derecho clásico. Para cualquier b continua con
b(t) > 0 la integral ∫₀ᵗ (t − s)^{−5/4} b(s) ds diverge (verificado: con b = 1, truncando en
s ≤ t − ε, vale 4(ε^{−1/4} − 1): 3,1; 8,7; 18,5; 36,0 para ε = 10⁻¹…10⁻⁴). Como desigualdad clásica,
(60) dice b ≤ +∞: nada. El texto la reescribe como (63) con Φ_{−1/4} ⋆ b, es decir, con la
derivada fraccionaria de Riemann–Liouville: −c c₁ Φ_{−1/4} ⋆ b = −c c₁ D^{1/4} b. Ese objeto tiene
signo y valor distintos de la integral clásica; la monotonía "núcleo mayor ⇒ integral mayor", que
justifica (60) por Minkowski, no vale para valores regularizados. **No hay certificado** para el paso
de (60) a (63) con q = b.

Más aún, la (60) regularizada es falsa donde se usa. Para b con b(0) > 0, D^{1/4} b ~ b(0) t^{−1/4}/Γ(3/4)
→ +∞ cuando t → 0⁺ (verificado numéricamente para b = 1 y b = e^{−t}: 1,45; 2,58; 4,59 en
t = 0,1; 0,01; 0,001, coincidiendo con t^{−1/4}/Γ(3/4)). Luego el lado derecho regularizado
b₀ − c c₁ D^{1/4} b tiende a −∞ mientras el izquierdo es ≥ 0. La función b de Navier–Stokes tiene
b(0) = ‖∇v₀‖ > 0 (el propio texto, línea 770): no satisface la desigualdad regularizada.

### 2.2 Filas 19–21, líneas 497–533: la Sección 4

(38) escribe q(t) ≤ b₀(t) − c c₁ Φ_{−1/4} ⋆ q sin decir qué significa "≤" con lado derecho
distribucional (fila 19). (39) aplica la positividad de Φ_{1/4}⋆ a un "f" que no se muestra en L¹
(fila 20). El Teorema 4.1 deduce q ≤ b de (I + B) z ≥ 0 "por iteraciones y Remark 3.1", pero Remark
3.1 certifica la positividad de (I − B)^{−1} = Σ B^j; la ecuación (29) es b = −B b + g, con I + B,
cuya inversa Σ(−B)^j alterna signos (fila 21). Verificado: con B una matriz de Volterra positiva,
(I + B) z = (1, 0, 0) da z = (1, −0,9, −0,09). Además (41) escribe q en el lado derecho donde
debería ir b (también en el texto raw).

### 2.3 Filas 18 y 34, líneas 487–491 y 785–789: la "paradoja" es de la ecuación fraccionaria

La solución ψ de (63) cumple ψ(0) = 0 aunque b₀(0) > 0, porque ψ ~ a t^{1/4} (verificado
numéricamente con b₀ = e^{−t}, c c₁ = 1: ψ/t^{1/4} ≈ 0,55 en t = 0,01–0,1). Es la propiedad
conocida de la derivada de Riemann–Liouville, no una propiedad de Navier–Stokes: en el marco
regularizado, "dato inicial" y "valor de la solución en 0" son cosas distintas. La conclusión
"b(0) = 0" solo se transfiere a Navier–Stokes a través de la fila 28.

### 2.4 Otros

- Fila 10 (líneas 275–296): el espacio de funciones de prueba elegido, K = C₀^∞ con soportes en
  [a, b], a > 0, no ve ningún entorno de t = 0; la conclusión final es un valor en t = 0.
- Fila 22 (líneas 527–531): con c fija, la Sección 4 solo cubre t pequeño; el supremo global del
  Teorema 5.1 no queda cerrado.
- Fila 26 (línea 698): (59) como desigualdad puntual es falsa para t − s grande; la lectura en
  norma L² es correcta.

## 3. Veredicto (con los cuatro datos)

1. **Registro**: líneas 701–735, el paso de (60) a (63) con q = b ("in Section 4 … b ≤ ψ was proved").
2. **Propiedad**: que b satisfaga la desigualdad regularizada (38) con el mismo signo y valor que la
   clásica (60).
3. **Paso posterior que la invoca**: Teorema 4.1 → b ≤ ψ → (71) b(0) = 0 → Teorema 5.2 ("el NSP es
   contradictorio") y también la tercera cota de (56) (Teorema 5.1).
4. **Certificado ausente**: ninguno; y la propiedad es falsa cerca de t = 0 para b(0) > 0.

**Clasificación**: objeción; tipo "cambio de marco de convergencia" (operación 4: de integral
clásica a valor distribucional/continuación analítica, usado después como si conservara signo y
valor puntual). Es exactamente lo que la ficha RAMM-2017 había anticipado como registro a buscar
en las versiones incondicionales: "cambio de topología distribucional → uniforme".

**Coincidencia con el veredicto conocido**: la reseña de zbMATH del artículo de AML 2019 dice que
la integral (1) diverge clásicamente y que el marco distribucional se aplica incorrectamente; el
autor replica (2020) que en sentido de distribuciones la integral existe. Ambos tienen razón en su
frase: la integral regularizada existe, y ese es el problema, porque no es la que Minkowski
produce ni satisface la desigualdad. El registro 28 es la formulación precisa de la objeción del
reseñador. Coincidencia en el mecanismo, con un texto distinto del reseñado.

**Valor.** Medio como control (tercer caso, tras Ri y Xiong–Zhang, en que la objeción se localiza
en un cambio de marco y se verifica con un modelo de una variable), y medio como matemática: el
artículo está publicado (Contrib. Math. 2020; RMP 2021) y la objeción de zbMATH nunca se hizo
explícita en esta forma. No hay urgencia de comunicar nada: la disputa es pública desde 2019.

## Archivos
- texto: `controles/fuentes/ramm-2019-arxiv-1904.11569.pdf`, `.txt`, `-raw.txt`; réplica a zbMATH:
  `controles/fuentes/ramm-2020-hyper-singular-oma.pdf`, `.txt`
- verificación: `controles/ramm_hypersingular_check.py`, `controles/salida-ramm-hypersingular.txt`
- informe íntegro del lector (36 filas): `controles/informes/ramm-2019-1904.11569-lector.md`
