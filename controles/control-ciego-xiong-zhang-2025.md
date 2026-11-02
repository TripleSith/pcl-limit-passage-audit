# Auditoría ciega XIONG-ZHANG-2025: S. Xiong, L. Zhang, "On the Regularity of Navier-Stokes Equations in Critical Space", arXiv:2507.03881v1 (5 de julio de 2025)

Estado: **objeción verificada en el caso p₁ = ∞** (el caso que el texto presenta como aportación).
Tres registros post sin certificado con una sola raíz: la norma con exponente ∞ en la variable x₃
no es absolutamente continua ni decae. El preprint fue retirado por los autores el 3 de marzo de
2026 ("contains errors, pending major revision") sin indicar el paso. El lector (agente) no recibió
esa información. Fecha: 27 de septiembre de 2026. Un lector en ciego (27 registros) y verificación
propia del integrador con el texto y un modelo de una variable.

---

## 1. La prueba auditada

**Reclamo (Teorema 1.5).** Si (v, p) es una solución débil adecuada en Q_T = R³ × (−T, 0), suave en
R³ × (−T, 0), y

  ‖v‖_{L^∞_t L^{p₁}_{x₃} L^{p₂}_{x_h}(Q_T)} = M < ∞,   1/p₁ + 2/p₂ = 1,   ∞ ≥ p₁ ≥ 2,

entonces no se forma singularidad en t = 0. El caso p₁ = p₂ = 3 es el teorema de
Escauriaza–Seregin–Šverák (ESS 2003) en L^∞_t L³_x. El caso destacado (resumen, Remark 1.7 y 1.8)
es p₁ = ∞, p₂ = 2: v ∈ L^∞_t L^∞_{x₃} L²_{x_h}, que "carece de decaimiento en la dirección x₃"; el
texto propone resolverlo con unicidad hacia atrás del calor en regiones cónicas.

**Esquema (calcado de ESS).** Se supone una singularidad en (x₀, 0). Por ε-regularidad (Lema 1.9)
hay r_k → 0 con sup_t r_k^{−3/2} ∫_{B(x₀, r_k)} |v|^{3/2} ≥ ε₁. Se reescala v^{(k)}(y, τ) =
r_k v(x₀ + r_k y, r_k² τ); la norma anisótropa es invariante (= M). Cotas de energía local
uniformes en k, Aubin–Lions, límite (u, q) con ‖u‖ ≤ M por semicontinuidad (2.36). Decaimiento de u
lejos del eje y₃ (Lema 2.2 y Remark 2.3) ⇒ regularidad en una región cónica Ω³ (2.50)–(2.51). Luego
(2.55): u(·, 0) = 0, haciendo k → ∞ en una cota por la norma de v(·, 0) sobre B(x₀ + r_k y₀, r_k).
Unicidad hacia atrás para la vorticidad en el cono (Lema 1.11) ⇒ ω = 0 en el cono; continuación
única (Lema 1.12) ⇒ ω = 0 en todo R³ × [−T₀ + 1, 0]; Liouville ⇒ u = 0; contradicción con la cota
inferior ε₁ transportada por (2.32).

---

## 2. Los registros críticos

### 2.1 Registro (2.55), líneas 874–888: "Let k → ∞, for ∀ y₀ ∈ R³, ∫_{B(y₀,1)} |u(y, 0)|^{3/2} dy = 0"

La desigualdad anterior (líneas 846–876) acota ‖u(·, 0)‖_{L^{3/2}(B(y₀,1))} por

  ‖v^{(k)} − u‖_{C([−T₀+1,0]; L^{3/2}(B(y₀,1)))} + c₆ ‖v(·, 0)‖_{L^{p₁}_{x₃} L^{p₂}_{x_h}(B(x₀ + r_k y₀, r_k))}.

El primer término tiende a 0 por (2.32). El segundo es la norma anisótropa de la traza v(·, 0)
sobre una bola de radio r_k → 0. Que tienda a 0 es la **continuidad absoluta de la norma sobre
conjuntos que se contraen**. No hay ninguna justificación en el texto.

- Para p₁ < ∞ (y entonces p₂ < ∞): la norma es una integral y el certificado es la convergencia
  dominada. Existe, aunque el texto no lo diga.
- Para p₁ = ∞: la norma es un supremo en x₃ y **la propiedad es falsa**. Perfil de contraejemplo:

    v(x_h, x₃) = f(x_h / |x₃|) / |x₃|  para |x₃| < 1,  f ∈ L²(R²).

  Cambio de variable z = x_h/|x₃|: ‖v(·, x₃)‖_{L²(R²)} = ‖f‖_{L²} para todo x₃ ≠ 0, luego
  v ∈ L^∞_{x₃} L²_{x_h} y v ∈ L²(R³) (integrando en |x₃| < 1). Sobre el cilindro D_r × (−r, r):

    sup_{|x₃|<r} ‖v(·, x₃)‖_{L²(D_r)} ≥ ‖f‖_{L²(D₁)} > 0   para todo r > 0,

  porque en |x₃| ≤ r el disco D_r contiene la imagen del disco unidad. La norma sobre cilindros que
  se contraen no tiende a cero. Verificado numéricamente en `xiong_zhang_trace_check.py`: con
  f = 1_{D₁} la norma vale √π ≈ 1,7725 para r = 1, 10⁻¹, …, 10⁻⁴. El mismo perfil, para p₁ < ∞,
  **no pertenece** al espacio (‖v(·, x₃)‖_{p₂} = c |x₃|^{−1/p₁}, no integrable con exponente p₁),
  lo que confirma que la diferencia está en el exponente infinito y no en la escala.

Es exactamente el fenómeno L³ frente a L^{3,∞}: en ESS la continuidad absoluta de la norma L³ es lo
que da u(·, 0) = 0, y su ausencia en L^{3,∞} es la razón de que el caso débil siga abierto salvo
con norma pequeña. El perfil anterior, con f acotada de soporte compacto, está en L^{3,∞}(R³)
(|{|v| > λ}| ~ λ^{−3}). El espacio L^∞_{x₃} L²_{x_h} contiene por tanto perfiles invariantes de
escala de tipo L³ débil, y el método de ESS no puede tratarlos sin un ingrediente nuevo que el texto
no aporta.

### 2.2 Registro Remark 2.3, líneas 804–811: "By (2.36), lim_{R→∞} ‖ψ_R u(·, −T₀)‖²_{L²,unif} = 0"

Este límite alimenta el Lema 2.2 (2.49) y con él la regularidad (2.50)–(2.51) en la región cónica,
sin la cual no hay unicidad hacia atrás. (2.36) solo dice ‖u‖_{L^∞_τ L^{p₁}_{y₃} L^{p₂}_{y_h}} ≤ M.
Para p₁ = ∞ eso no da ningún decaimiento en y₃, ni siquiera lejos del eje: el perfil
u(y_h, y₃) = g(y_h − y₃ e₁) con g ∈ L²(R²) tiene ‖u(·, y₃)‖_{L²} = ‖g‖ para todo y₃, vive en la región
|y_h| ~ |y₃| (dentro de la zona donde ψ_R = 1 si la apertura del cono es grande) y cumple
‖ψ_R u‖_{L²,unif} ≥ ‖g‖_{L²(D₁)} para todo R. El propio texto reconoce que el caso p₂ ≠ 2 "sigue
directamente de (2.36)" (allí sí hay convergencia dominada) y que el caso p₂ = 2 es el difícil, pero
lo despacha con la misma cita. Registro post sin certificado, misma raíz que 2.1.

### 2.3 Registro línea 898: "v suave en R³ × (−T, 0) ⇒ u, q suaves en R³ × (−T₀, 0)"

u es límite débil de los reescalados v^{(k)}, todos suaves. La suavidad no pasa al límite sin cotas
uniformes, que solo se tienen en la región cónica (2.51). La continuación única (Lema 1.12) necesita
esa regularidad en todo R³ × (−T₀, 0). En ESS este punto se resuelve con existencia local de
soluciones mild en L³ y unicidad débil–fuerte, herramientas de las que el espacio anisótropo con
p₁ = ∞ no dispone de forma evidente. Registro post sin certificado.

### 2.4 Secundarios (del informe del lector)

- Líneas 756–775: definición de las regiones Ω¹, Ω², Ω³. **Cotejado en el PDF (p. 12)**:
  Ω¹ = {y₃² ≤ k²|y_h|², |y| > 1}, Ω² = {y₃² ≤ (k−1)²|y_h|², |y| > 2}, Ω²_R = {…(k−1)², |y| > 2R},
  Ω³_R = {y₃² ≤ (k−2)²|y_h|², |y| > 3R}. Las pendientes decrecen (k, k−1, k−2), así que Ω³_R ⊂ Ω²_R
  con margen lineal en |y_h|, y las bolas unidad centradas en Ω³_R caen dentro de Ω²_R para R grande.
  La duda del lector (pendiente k+2) venía de la extracción: **registro cerrado, sin objeción**.
- Líneas 738–748, (2.43): cotejado en el PDF (p. 12): la desigualdad de energía local del límite se
  enuncia "for all τ ∈ (−T, 0)" con integrales desde −T₀ y sin término inicial en −T₀, pero la
  convergencia fuerte solo se tiene en [−T₀ + δ, 0] y el Lema 2.2 usa u(·, −T₀). Inconsistencia menor
  de redacción; no afecta a la objeción.
- Línea 318, Lema 1.11: enunciado con hipótesis L² globales en el cono; solo se verifica acotación
  puntual (2.53)–(2.54).
- Colisión de notación: k es el índice de la sucesión r_k y también la apertura del cono (k ≥ 100).

---

## 3. Veredicto (con los cuatro datos)

1. **Registro**: (2.55), líneas 874–888 (y su gemelo Remark 2.3, líneas 804–811).
2. **Propiedad**: continuidad absoluta de la norma L^{p₁}_{x₃} L^{p₂}_{x_h} sobre conjuntos que se
   contraen (y decaimiento sobre conjuntos que se alejan).
3. **Paso posterior que la invoca**: u(·, 0) = 0 → unicidad hacia atrás → continuación única →
   Liouville → contradicción. Sin ella no hay contradicción.
4. **Certificado ausente**: para p₁ < ∞ existe (convergencia dominada) aunque no se enuncie; para
   p₁ = ∞ no existe y el perfil f(x_h/|x₃|)/|x₃| es contraejemplo a la propiedad.

**Clasificación**: objeción, limitada al caso p₁ = ∞, que es el que el texto presenta como nuevo
(Remark 1.7, Remark 1.8, resumen). Tipo: "pérdida de continuidad absoluta al pasar de exponente
finito a infinito", la misma familia que la pérdida L³ → L^{3,∞}. No es un error de cálculo (como
Chae) ni de conteo (como Ri): es un paso de ESS copiado a un espacio donde ya no vale. El caso
p₁ < ∞ no se evaluó en cuanto a novedad.

**Coincidencia con el veredicto conocido**: compatible con la retirada ("contains errors"); los
autores no publicaron el paso, así que no es comprobable una coincidencia exacta.

**Valor.** Medio. El mecanismo (ausencia de continuidad absoluta en el exponente ∞) es conocido por
los especialistas, pero el hallazgo concreto es que el espacio del teorema contiene perfiles
invariantes de escala de tipo L^{3,∞} y que el paso (2.55) es donde la prueba los ignora. Es el
tercer control ciego moderno (tras Ri y Chae) en que la objeción se localiza en un paso y se verifica
con un modelo explícito.

---

## 4. Qué se hace con esto

Registrar como control ciego con objeción verificada. El preprint ya está retirado, así que no hay
nada que comunicar; si los autores publican una revisión, el registro a comprobar es cómo tratan
(2.55) y Remark 2.3 con p₁ = ∞.

## Apéndice: tabla de registros del lector (27 filas)

| # | Línea | Op. | Objeto / modo | Propiedad afirmada | ∀∃ | Pre/post | Certificado | Veredicto del lector |
|---|---|---|---|---|---|---|---|---|
| 1 | 196–208 | 13 | norma crítica finita; v suave en R³×(−T,0) | ‖v‖ = M | ∃M ∀t<0 | pre | hipótesis | sólido |
| 2 | 349–357 | contradicción | r_k → 0 | sup_t r_k^{−3/2}∫|v|^{3/2} ≥ ε₁ | ∃ε₁ ∃(r_k) ∀k | pre | Lema 1.9 | sólido |
| 3 | 359–368 | 8 | reescalado λ = r_k | norma invariante = M (2.4) | ∀k | post | cálculo de escala | sólido |
| 4 | 370–375 | 5 | p = −|v|²/3 + K∗(v⊗v) | fórmula "bien conocida" | — | pre | ninguno | aceptable |
| 5 | 441–455 | 6/11 | descomposición local de presión | sup|p²| ≤ c(‖v‖²_{L²,unif}+1) | ∀y₀ | post | estándar [12] | sólido |
| 6 | 476–490 | (2.17) | desigualdad multiplicativa | γ ≤ c(∫α³)^{1/4}(α+∫β)^{3/4} | ∀τ,k | post | ninguno | texto corrupto; plausible |
| 7 | 518–528 | 7 | energía local (2.21) | igualdad con p_{y₀} | ∀y₀ ∀τ<0 | pre | suavidad | sólido |
| 8 | 530–540 | 13 | (2.22)–(2.23) | ∫φ|v^{(k)}(−T₀)|² ≤ c(M) | ∀k ∀τ | post | Hölder | sólido |
| 9 | 542–566 | absorción (2.24) | ∫∫|v|³|∇φ| ≤ β/10 + c₂(M) | — | ∀τ | post | Young + fila 8 | sólido |
| 10 | 568–606 | absorción + Grönwall | sup α + β + γ ≤ c₀(M) | independiente de k | ∀k | post | (2.11),(2.12) | sólido |
| 11 | 610–638 | 5 | Stokes interior (2.27) | cotas uniformes en k | ∀a ∀δ ∃c | post | [14] | sólido |
| 12 | 640–652 | 9 | Aubin–Lions (2.28)–(2.31) | compacidad | ∃ subsucesión | post | [28] | flechas perdidas; estándar |
| 13 | 654–658 | interpolación (2.32) | C([−T₀+δ,0]; L^{3/2}(B(a))) | incluye τ = 0 | ∀a | post | L^{p₁}L^{p₂} ⊂ L² | sólido |
| 14 | 660–682 | 9 | (2.33)–(2.36) | ‖u‖ ≤ M por s.c.i. | — | post | s.c.i. débil-* | sólido |
| 15 | 738–748 | 7/5 | energía local del límite (2.43) | "for all τ ∈ (−T,0)" | ∀φ ∀τ | post | "following [12]" | depende: sin convergencia fuerte en τ = −T₀ |
| 16 | 756–775 | 11 | cutoffs cónicos Ω¹,Ω²,Ω³ | Ω³ cubierto por bolas centradas en Ω² | ∃k ∀R | pre | ninguno | merece revisión; símbolos perdidos |
| 17 | 796–803 | Grönwall con peso (2.49) | pequeñez de energía lejos del eje | ∀R | post | ninguno (prueba omitida) | depende de 15 y 18 |
| 18 | 805–812 | 1/13 | Remark 2.3, R → ∞ | ‖ψ_R u(−T₀)‖_{L²,unif} → 0 "por (2.36)" | ∀ε ∃R ∀y₀ | post | solo (2.36) | **crítico**: falso para p₁ = ∞ |
| 19 | 816–827 | 12 | elección de R₀, ε₀ → (2.50)–(2.51) | cotas Cⁿ en Ω³ | ∃R₀ ∀y₀ | post | filas 17–18 | depende |
| 20 | 829–838 | 13 | desigualdad diferencial de ω | hipótesis de Lema 1.11 | ∀(y,τ) | post | (2.51) | depende: Lema 1.11 pide L² global |
| 21 | 840–873 | 6+8 | sustracción y cambio de variable | cota por la norma de v(·,0) en bola de radio r_k | ∀y₀ ∀k | post | Hölder + escala | sólido como desigualdad |
| 22 | 874–882 | 1 | k → ∞ | ∫_{B(y₀,1)}|u(y,0)|^{3/2} = 0 | ∀y₀ ∀ε ∃K | post | ninguno | **crítico**: falso para p₁ = ∞ (perfil invariante de escala) |
| 23 | 884–893 | 12 | cono para Lema 1.11 | 2 arctan 100 ≈ 179° | ∃cono | post | aritmética | sólido si Ω³ correcto |
| 24 | 895–900 | 5 | v suave ⇒ u suave | u suave para Lema 1.12 | — | post | ninguno | **merece revisión**: la suavidad no pasa a límites débiles |
| 25 | 902–904 | 13 | Liouville (2.58) | armónica en L^∞L² es nula | — | post | valor medio | sólido |
| 26 | 906–926 | 1+8 | cota inferior (2.59)–(2.61) | contradicción con u ≡ 0 | ∀k → límite | post | fila 13 | sólido |
| 27 | 494–499, 796 | 13 | "independent of k" | c₀(M), c₃(M) | ∀k | post | filas 8–10 | sólido (c₃ depende de la apertura) |

## Archivos
- texto: `controles/fuentes/xiong-zhang-2025-arxiv-2507.03881v1.pdf`, `.txt`, `-raw.txt`
- verificación: `controles/xiong_zhang_trace_check.py`, `controles/salida-xiong-zhang.txt`
- informe de tramo: apéndice de este documento (27 filas)
