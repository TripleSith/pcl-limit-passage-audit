# Auditoría de límites — Sección 6 (Otelbaev 2013, Мат. журнал 13, №4), imágenes otelbaev-p044…p097

## Aviso previo sobre la cobertura de las imágenes

- Las imágenes p044–p097 corresponden a las páginas **48–101** de la revista. La **sección 6 termina en la p. 73** (p069); las pp. 74–101 son las secciones 7 y 8 y la bibliografía (leídas, no pertenecen a la sección auditada; sólo las cito cuando iluminan hipótesis de la sección 6).
- La p. 48 empieza **en medio de la demostración de la Утверждение 6.1**. Por tanto **NO están en las imágenes**: el enunciado de la Теорема 6.1, las condiciones (У.1)–(У.4), las fórmulas (6.1)–(6.18), los enunciados de los lemas 6.1–6.10 (del 6.10 sólo se ve el final de la demostración, pp. 48–60), la definición de S(u), R(u), K(u), K̃(u), μ(u), μ̃(u), L_u, L*_u, D*_u y el lema 6.6. Lo que reproduzco de ellos es **reconstrucción a partir de las citas** visibles en pp. 48–73, marcada como tal.
- El archivo local `otelbaev-2013-ru.txt` es binario ilegible (no contiene texto), así que no pude suplir el faltante con él.
- Fórmulas de lectura insegura: ninguna ilegible; anoto abajo tres erratas tipográficas visibles que afectan la lectura (p. 54 determinante ρ, p. 56 primera línea de (6.33), p. 59 paréntesis de la expansión).

---

## (a) Transcripciones

### Teorema 6.1 e hipótesis (reconstrucción; enunciado no visible)

Por las citas de pp. 62, 66, 68, 70, 73 y (6.60):

> **Teorema 6.1** (reconstruido). Sean A y L(·,·) en Ĥ que cumplen (У.1)–(У.4). Si para u⁰ ∈ Ĥ vale la "estimación débil" ‖A^θ u⁰‖ ≤ C_θ, entonces vale la "estimación fuerte"
> $$\|u^0\| \le C_1\big(1+\|f^0\|+\|f^0\|^{\,l}\big),\qquad f^0 = u^0 + L(u^0,u^0), \tag{6.1}$$
> donde C₁ y l dependen sólo de C_β, β (de (У.1)), θ y C_θ, **y no de dim Ĥ** (p. 62: "постоянные C₁ и l не зависят от размерности пространства").

Condiciones, según lo verificado en pp. 69–72 (única fuente visible):
- **(У.1)**: ⟨Au,u⟩ ≥ ‖u‖² y ‖L(g,u)‖ ≤ C_β ‖A^β g‖ ‖A^β u‖ (p. 69, p. 72).
- **(У.2)**: no visible; en p. 72 se dice que para L̃ "является простым следствием перестановочности операторов P и A" (algo relativo a la conmutación con proyectores espectrales de A).
- **(У.3)**: no visible; "касается только оператора A"; se usa para poder elegir ẽ ∈ G_{λ₁} = {x : Ax = x} unitario y ortogonal a 4–5 vectores dados (p. 50 "в силу условия (У.3) (см. лемма 6.1)"; p. 58 "в силу леммы 6.1"). En p. 69 se exige dim G_{1,N} ≥ 20; en la aplicación (lema 7.15) λ₁ = 1, λ₂ ≥ 16.
- **(У.4)**: para e ∈ G_{λ₁} y cualquier u: L(e,u) = L(u,e) = 0, luego L_e u = L_u e = 0 y L_e* u = L_u* e = 0 (pp. 69, 71–72).
- **(У.5)** (sólo para el Teorema 6.2, p. 72): ‖L_P(u,u)‖ ≤ C_P(‖u+L(u,u)‖ + ‖u+L(u,u)‖ⁿ) (6.58).
- Además, de p. 73 (Teorema 6.2): θ < min(−3/4, β); y de p. 66 (α = max{7/8, 1−β/θ} ∈ (0,1)) se necesita implícitamente **θ < β < 0**.

Objetos que aparecen sin definición visible: S(u) (con ⟨S,u⟩ = ⟨S,R⟩ = 0, p. 49), R(u) = (A^{2θ} − μ(u))u (p. 53), K(u), K̃(u) = 1 + μ̃(u) + K(u)(1 − μ(u)) (6.21, p. 50), Ĉ (lema 6.6), condición (6.16): R(u) ≠ 0, K(u) > Ĉ, ‖S(u)‖ < 10⁻¹‖R(u)‖² (p. 50), condición (6.5) del lema 6.5.

### Lema 6.6 (no visible; propiedades que el texto le atribuye)
- "оценка из леммы 6.6" ⇒ K̃(u₁) ≠ 0 si K(u₁) > Ĉ (p. 48).
- "оценку K(u₂) через K̃(u₂)" (p. 53) y "утверждение леммы 6.6 о взаимной оценке K(u₁) и K̃(u₁)" (p. 56): una desigualdad mutua K ≍ K̃.
- Cotas para los términos (L_u + L_u* + L_u*L_u)S + L*_{S}f (usadas en pp. 53, 55, 56, 59) que resultan en un término ‖S‖K/100 (p. 55) o C₁K̃ con C₁ ≤ Ĉ/10 (p. 53) o C₁K con 0 < C₁ ≤ 100 (p. 59).
- La constante Ĉ es la que aparece en (6.48), (6.51)–(6.53); en p. 66 se da explícitamente:
  $$\widehat C=\lambda_2^{-4\theta}\,4000\,(1+C_\beta)^2\Big(1+\|u\|^{7/8}+\|u\|^{1-\beta/\theta}\|A^\theta u\|^{\beta/\theta}\Big)^2 .$$

### Lema 6.10 (enunciado no visible; reconstruido de pp. 57, 59–62)
Si u₁ cumple (6.16) (y K(u₁) > Ĉ, condición (6.5)), entonces z ≠ 0 en S(u₁) = ‖S(u₁)‖(re + z), e ∈ G_{λ₁}, z ⊥ G_{λ₁}, r² + ‖z‖² = 1 (Утв. 6.1), y existe û con ‖û‖ = ‖u₁‖, ‖A^θû‖ = ‖A^θu₁‖, ‖f(û)‖ ≤ ‖f(u₁)‖, ‖S(û)‖ > ‖S(u₁)‖. Las Утверждения 6.1–6.3 son pasos internos de su demostración (caso r² ≥ 0,5: pp. 48–57; caso r² < 0,5: pp. 57–59).

### Утверждение 6.3 (p. 54)
> **Утверждение 6.3.** При r² ≥ 0,5 определитель ρ ≠ 0, donde
> $$\rho=\begin{vmatrix} r & \|z\|^2\\ \alpha_1 & \beta_2\|z\|^2\end{vmatrix}$$
> (impreso "β₂"; por (6.28) debe ser α₂), con P_{u₁}M_{u₁}S(u₁) = α₁e + α₂z (caso d = 0).

Demostración (pp. 54–57), por contradicción: ρ = 0 ⇒ (6.29) P_{u₁}M_{u₁}S(u₁) = γ₁S(u₁); (6.30)–(6.31); cálculo de P_{u₁}e; (6.32)–(6.35); ⟨S,z⟩/⟨S,e⟩ = ‖z‖²/r "> √2‖z‖²"; comparación con (6.35) ⇒ z = 0, contradice Утв. 6.1.

### Operadores auxiliares (p. 48–49)
$$M_u g = g+\tilde\mu(u)g+K(u)\big(A^{2\theta}-\mu\big)g+(L_u+L_u^*+L_u^*L_u)g+L_g^*f(u),\qquad P_u\varphi=\varphi-\frac{\langle\varphi,u\rangle}{\|u\|^2}u-\frac{\langle\varphi,R\rangle}{\|R\|^2}R(u).$$
Flujo (p. 48): u_ξ = ê − ⟨ê,u⟩u/‖u‖² − ⟨ê,R⟩R(u)/‖R‖², u(ξ₁) = u₁, con ê = e₁ − ⟨e₁,u₁⟩u₁/‖u₁‖² − ⟨e₁,R(u₁)⟩R(u₁)/‖R(u₁)‖², e₁ "будет выбран в будущем".

### Desigualdades numeradas (6.27)–(6.35)

**(6.27)** (p. 53): $-2(\xi_2-\xi_1)\langle S(u_1),e_1\rangle > g\cdot\big(-2(\xi_2-\xi_1)\langle P_{u_1}M_{u_1}S(u_1),e_1\rangle\big)$, con g de (6.25), g > 0 (Утв. 6.2).

**(6.28)** (p. 54): con d = 0, e₁ = β₁e + β₂z:
$-\|S(u_1)\|\big(\beta_1 r+\beta_2\|z\|^2\big) > -g\cdot\big(\alpha_1\beta_1+\alpha_2\beta_2\|z\|^2\big).$

**(6.29)** (p. 54): $P_{u_1}M_{u_1}S(u_1)=\gamma_1 S(u_1)$ (hipótesis ρ = 0).

**(6.30)** (p. 54): u₁ = Cẽ + ũ, ẽ ∈ G_{λ₁}, ũ ∈ Ĥ ⊖ G_{λ₁}; 
$S(u_1)=C\big[\tilde e+\tilde\mu(u_1)\tilde e+K(u_1)(1-\mu(u_1))\tilde e\big]+N(u_1),\ N(u_1)\in\hat H\ominus G_{\lambda_1}.$

**(6.31)** (p. 55): $\|S(u_1)\|\,r = C\widetilde K(u_1)$, es decir $C=\|S(u_1)\|r/\widetilde K(u_1)$; y ẽ = e.

Cálculo intermedio (p. 55):
$P_{u_1}e=\Big(1-\frac{\|S\|^2r^2}{\|u_1\|^2\widetilde K^2}-\frac{\|S\|^2r^2(1-\mu)^2}{\|R(u_1)\|^2\widetilde K^2}\Big)e+\widetilde M(u_1)$, y "в силу условия (6.5) из леммы 6.5": $P_{u_1}e=\big(1-\tfrac{1}{5\widehat C}\big)e+\widehat M(u_1)$, ‖M̂(u₁)‖ ≤ 1/(2Ĉ).

**(6.32)** (pp. 55–56):
$$\langle P_{u_1}M_{u_1}S(u_1),e\rangle \ge \|S\|\widetilde K r\langle e,P_{u_1}e\rangle-\|S\|\big|\langle K(A^{2\theta}-\mu)z,P_{u_1}e\rangle\big|-\|P_{u_1}e\|\|S\|\tfrac{K}{100}\ \ge\ \|S\|\Big(\widetilde K r\big(1-\tfrac{1}{2\widehat C}\big)-K\lambda_2^{2\theta}-\tfrac{K}{100}\Big)\ \ge\ \frac{\|S(u_1)\|}{4}\widetilde K(u_1).$$
Texto: "использовано утверждение леммы 6.6 о взаимной оценке K(u₁) и K̃(u₁), а также предположения, что λ₂^{2θ} < 1/16 и r² ≥ 0,5".

**(6.33)** (p. 56):
$$|\langle P_{u_1}M_{u_1}S(u_1),z\rangle|=|\langle M_{u_1}S,P_{u_1}z\rangle|\le\big|\langle S+[L_{u_1}+L_{u_1}^*+L_{u_1}^*L_{u_1}]S+L^*_{S}f,P_{u_1}z\rangle\big|+\big|\langle\tilde\mu S+K(A^{2\theta}-\mu)S,P_{u_1}\mathbf{e}\rangle\big|$$
$$\le C_0\|z\|\,\big\|[L_{u_1}+L_{u_1}^*+L_{u_1}^*L_{u_1}]S+L^*_{S}f\big\|+\big|\langle\tilde\mu z+K(A^{2\theta}-\mu)z,P_{u_1}e\rangle\big|\,\|S\|+|\langle e,P_{u_1}z\rangle|\,\widetilde K\|S\|r.$$
(La "P_{u₁}e" de la primera línea es, por el contexto, P_{u₁}z.)

**(6.34)** (p. 56): usando ‖A^{2θ}z‖ ≤ λ₂^{2θ}‖z‖, ‖M̂(u₁)‖ ≤ 1/(2Ĉ), P_{u₁}e = (1−1/(5Ĉ))e + M̂ y "неравенства леммы 6.6":
$$|\langle P_{u_1}M_{u_1}S(u_1),z\rangle|\le\tfrac15\,\widetilde K(u_1)\,\|S(u_1)\|\,\|z\|^2 .$$

**(6.35)** (p. 56):
$$\frac{|\langle P_{u_1}M_{u_1}S(u_1),z\rangle|}{|\langle P_{u_1}M_{u_1}S(u_1),e\rangle|}\le\frac{\tfrac15\widetilde K\|S\|\|z\|^2}{\tfrac{\|S\|}{4}\widetilde K}\le\frac45\|z\|^2 .$$

Cierre (p. 57): ⟨S,e⟩ = ‖S‖r, ⟨S,z⟩ = ‖S‖‖z‖² ⇒ ⟨S,z⟩/⟨S,e⟩ = ‖z‖²/r "> √2‖z‖²"; con (6.29): √2‖z‖² < ‖z‖²/r = |⟨PMS,z⟩|/|⟨PMS,e⟩| ≤ (4/5)‖z‖² ⇒ z = 0, "противоречит Утверждению 6.1".

---

## (b) Inventario de pasajes (tabla)

Página = página de la revista. Tipo: UC = constante universal para familia infinita; LIM = paso al límite; COMP = compacidad; PROJ = proyectores/subespacios finitos; ξ = continuación en el parámetro ξ; UNIF = uniformidad explícita.

| # | Pág. | Tipo | Propiedad afirmada | Cita (ru) | Cuantif. | Pre/Post | Certificado en el texto | Veredicto |
|---|---|---|---|---|---|---|---|---|
| 1 | 48 | UC | K̃(u₁) ≠ 0 si K(u₁) > Ĉ | «используя оценку из леммы 6.6, имеем K̃(u₁) ≠ 0» | ∀u₁ (K>Ĉ) | pre | lema 6.6 (no visible) | depende de lema 6.6 |
| 2 | 48 | ξ | Existencia del flujo u(ξ), ξ ≥ ξ₁, con u_ξ = ê − … | «определим при ξ ≥ ξ₁ вектор-функцию u(ξ), как решение задачи» | ∃ solución | pre | ninguno (EDO en dim finita; requiere R(u(ξ)) ≠ 0) | sólido en dim finita para ξ cerca de ξ₁ (sólo se usa localmente) |
| 3 | 49 | ξ / UNIF | ‖u(ξ)‖, ‖A^θu(ξ)‖ constantes; ‖f‖², ‖S‖² con resto (ξ−ξ₁)²O(1) | «Из этих равенств после интегрирования выводим» | ∀ξ cercano | post (se usa en 50, 57) | derivadas exactas = 0; O(1) sin certificado (acotación de 2.ª derivada) | sólido (dim finita, flujo suave) |
| 4 | 50 | ξ | Elección de ξ₂ > ξ₁ tal que u₂ = u(ξ₂) cumple (6.16) | «Выберем ξ₂ так, чтобы разность ξ₂−ξ₁ была настолько мала» | ∃ξ₂ | pre | ninguno (necesita continuidad de K(u), S(u), R(u) en ξ) | depende de continuidad de K, S (no discutida) |
| 5 | 50 | UC (dimensión) | Existe ẽ ∈ G_{λ₁}, ‖ẽ‖=1, ⊥ u₂, R(u₂), S(u₂), con μ̃_ξ = K_ξ = 0 en ξ₂ | «Такой выбор ẽ возможен в силу условия (У.3) (см. лемма 6.1)» | ∃ẽ | pre | (У.3), lema 6.1 (no visibles) | depende de (У.3) |
| 6 | 51–52 | ξ | Expansiones (6.22) con (ξ₃−ξ₂)³O(1); elección de ξ₂, ξ₃ pequeños para (6.23)–(6.24) | «беря ε > 0 достаточно малым, можно удовлетворить второе неравенство (6.23)» | ∃ξ₂,ξ₃ | post (û = u(ξ₃)) | ninguno explícito; O(1) uniforme en un entorno | sólido si O(1) es uniforme (dim finita) |
| 7 | 53 | UC | \|⟨S,S_ηη⟩\|_{ξ₂}\| ≤ C₀K‖S‖(1/‖u₂‖+1/‖R(u₂)‖), C₀ de C_β | «где C₀ зависит от константы C_β из условия (У.1)» | ∃C₀ ∀u₂ | pre | (У.1), lema 6.6 | depende de lema 6.6 |
| 8 | 53 | UC | ⟨S,S_ηη⟩ ≤ C₁K̃(u₂), C₁ ≤ Ĉ/10 | «C₁ ≤ (1/10)Ĉ … есть следствие выбора Ĉ в лемме 6.6» | ∃C₁ ∀u₂ | post (g > 0) | lema 6.6 + (6.5) de lema 6.5 | depende de (6.5) y lema 6.6: el paso de ‖S‖(1/‖u‖+1/‖R‖) a K̃/K no es visible |
| 9 | 53–54 | — | (6.27) satisfacible eligiendo e₁ (casos d ≠ 0, d = 0 con ρ ≠ 0) | «которое очевидно выполняется в силу положительности g» | ∃e₁ | pre | álgebra lineal visible | sólido (ver (c)) |
| 10 | 55 | UC | P_{u₁}e = (1 − 1/(5Ĉ))e + M̂, ‖M̂‖ ≤ 1/(2Ĉ) | «в силу условия (6.5) из леммы 6.5 получаем» | ∀u₁ con K>Ĉ | post (6.32),(6.34) | (6.5), K > Ĉ, ‖u₁‖ ≥ ‖R(u₁)‖ | depende de (6.5); el "=" debería ser "coeficiente ≥ 1−1/(5Ĉ)"; requiere C²/‖u₁‖² + C²(1−μ)²/‖R‖² ≤ 1/(5Ĉ), no visible |
| 11 | 55–56 | UC | (6.32): ⟨PMS,e⟩ ≥ ‖S‖K̃/4 | «использовано утверждение леммы 6.6 о взаимной оценке K и K̃, … λ₂^{2θ} < 1/16 и r² ≥ 0,5» | ∀u₁ | post | lema 6.6; hipótesis numéricas | depende de lema 6.6 (necesita K̃ ≥ cK con c ≈ 0,16–0,7 según Ĉ; y absorber μ‖z‖/(2Ĉ) en Kλ₂^{2θ}); ver (c) |
| 12 | 56 | UC | (6.34): \|⟨PMS,z⟩\| ≤ (1/5)K̃‖S‖‖z‖² | «а также неравенства леммы 6.6, тогда из (6.33) выводим» | ∀u₁ | post (6.35) | ‖A^{2θ}z‖ ≤ λ₂^{2θ}‖z‖, ‖M̂‖ ≤ 1/(2Ĉ), lema 6.6 | **merece revisión**: los tres términos de (6.33) sólo dan orden ‖z‖¹ con lo citado; la potencia ‖z‖² no se deduce (ver (c)) |
| 13 | 56 | — | (6.35) ratio ≤ (4/5)‖z‖² | «Из (6.32) и (6.34) находим соотношение» | — | post | aritmética | sólido dado (6.32),(6.34) |
| 14 | 57 | — | ‖z‖²/r > √2‖z‖² | «⟨S,z⟩/⟨S,e⟩ = ‖z‖²/r > √2‖z‖²» | — | post | r² ≥ 0,5 | **errata de dirección**: r² ≥ 0,5 da ‖z‖²/\|r\| ≤ √2‖z‖²; la contradicción se salva con 1/\|r\| ≥ 1 > 4/5 (pero exige (6.34) con ‖z‖²) |
| 15 | 57 | ξ | Elección de ξ₃, û = u(ξ₃): ‖f(û)‖ ≤ ‖f(u₁)‖, ‖S(û)‖ > ‖S(u₁)‖ | «уменьшив при необходимости ξ₂−ξ₁ и положив û = u(ξ₃)» | ∃ξ₃ | post (lema 6.10 → Следствие 6.1) | (6.19), (6.22), (6.23) | sólido dado #6 y #9 |
| 16 | 57–58 | UC (dim.) | Caso r² < 0,5: ẽ con 5 condiciones (6.37) | «Это возможно в силу леммы 6.1» | ∃ẽ | pre | lema 6.1 (no visible) | depende de (У.3)/lema 6.1 |
| 17 | 59 | UC | ⟨S,S_ηη⟩\|_{ξ₁} ≥ −K̃(1+μ̃+K/16) − C₁K, 0 < C₁ ≤ 100 | «имеем с использованием оценок леммы 6.6» | ∀u₁ | post | lema 6.6, λ₂^{2θ} < 1/16, ‖z‖ ≤ 1 | depende de lema 6.6; **nótese C₁ ≤ 100 aquí vs C₁ ≤ Ĉ/10 en p. 53** (dos constantes con el mismo nombre) |
| 18 | 59 | UC | ‖S(u(ξ))‖² ≥ ‖S(u₁)‖² + ¼(ξ−ξ₁)²K̃² + (ξ−ξ₁)³O(1) | «учитывая выбор Ĉ (см. лемму 6.6) и K(u₁) > Ĉ» | ∀ξ cercano | post (‖S‖ crece estrictamente) | lema 6.6, K > Ĉ | **merece revisión (errata)**: el paréntesis impreso es (K̃² − K̃(1+μ̃+K)), que es ≤ 0 si μ ≥ 0 (pues K̃ = 1+μ̃+K(1−μ)); con la línea anterior debería ser K̃² − K̃(1+μ̃+K/16) − C₁K, y la cota ≥ ¼K̃² exige (3/4)K̃ ≥ 1+μ̃+K/16 + C₁K/K̃, no verificable sin lema 6.6 |
| 19 | 60 | COMP | Lema 6.11 a): sup de ‖S(u)‖ bajo (6.41) se alcanza | «Так как пространство Ĥ конечномерно… имеет предельный элемент» | ∃û | post (Следствие 6.1) | dim finita; «непрерывность f(·) и ограниченность A^θ» | depende de la continuidad de S(·) (no citada; sólo f y A^θ) |
| 20 | 60 | LIM | Lema 6.11 b): r(u₁) = +∞ ⇒ R(û) = 0 | «это может реализоваться только в случае ‖R(uₙ)‖ → 0» | — | post | «как легко видеть из определения вектора S» (definición no visible) | depende de la definición de S/K (no visible) |
| 21 | 61–62 | UC / ∀ε | Следствие 6.1: ∀ε>0 ∃u_ε con ‖f(u_ε)‖² ≤ ‖f(u₁)‖² + ε y (R=0 ∨ (6.3) ∨ (6.4) ∨ (6.6)) | «для любого ε>0 можно построить u_ε ∈ Ĥ» | ∀ε ∃u_ε | post (proceso iterativo) | lemas 6.9, 6.10, 6.11 | depende de lemas 6.9–6.11 |
| 22 | 62 | UNIF | C₁, l no dependen de dim Ĥ | «Ценность нашей теоремы состоит именно в том, что постоянные C₁ и l не зависят от размерности» | ∃C₁ ∀N ∀u | post (p. 70) | seguimiento de constantes (visible sólo en pp. 65–66) | depende de que Ĉ (lema 6.6) y φ (lemas 6.7–6.8) no dependan de N; la fórmula de Ĉ (p. 66) es libre de N |
| 23 | 62–63 | — | Casos triviales (6.43)–(6.45) | «то неравенство (6.1) справедливо при выборе C₁ = 1 и l = 0» | — | — | inmediato | sólido |
| 24 | 63–64 | ξ / UC | Cada paso construye u^{n+1} = u(ξ₂) con (6.48)/(6.49); d(Δ_{n,1}) ≥ φ(rₙ), d(Δ_{n,2}) ≥ φ(‖S(uⁿ)‖), φ estrictamente monótona, φ(0)=0 | «для длины d(Δ_{n,1}) которого справедлива оценка снизу d(Δ_{n,1}) ≥ φ(rₙ)» | ∀n ∃Δ | post (6.51), caso (ii) | lemas 6.7, 6.8 (no visibles) | depende de lemas 6.7–6.8; no se dice si φ depende de N (no importa para (ii), sí para uniformidad de Ĉ) |
| 25 | 65 | — | Segmentos Δ_{j,i} disjuntos | «Очевидно, что можно считать отрезки Δ_{j,i} непересекающимися» | — | — | ninguno | sólido (cosmético: (6.51) es un telescopado) |
| 26 | 65 | UC | (6.51)–(6.52): ‖f(u^{n+1})‖² ≤ ‖f(u⁰)‖² + 4Ĉ‖A^θu⁰‖² + 2ε con el mismo Ĉ en todos los pasos | «где Ĉ - число, выбранное в лемме 6.6» | ∃Ĉ ∀n | post | (6.48)–(6.50), εₙ = 2⁻ⁿε | sólido si Ĉ(u) es monótona en ‖u‖, ‖A^θu‖ (la fórmula de p. 66 lo es); nótese que (6.51) omite el factor 2 de (6.48) (inocuo) |
| 27 | 66 | UC | (6.53)–(6.54), α = max{7/8, 1−β/θ}, «Очевидно, что 0<α<1»; C₁ sólo de C_β, θ, β, C_θ | «Очевидно, что 0 < α < 1» | ∃C₁ ∀u⁰ | post (6.1) | ‖u⁰‖ ≥ 1 (6.46), ‖A^θu⁰‖ ≤ C_θ | depende de **θ < β < 0** (no enunciado como hipótesis visible; si β ≥ 0, α ≥ 1 y la absorción falla); errata λ₂ → λ₁ en la línea siguiente |
| 28 | 67 | LIM | Serie Σφ(r_{0j})δ_j² convergente ⇒ δ_j → 0 ⇒ (6.55) lim‖R(u(ξ_j))‖ = 0 | «из этой оценки следует сходимость бесконечного ряда справа. Поэтому, очевидно, δ_j → 0» | ∃ξ_j | post | ‖A^θu⁰‖² ≥ Σ…; φ monótona, φ(t) ≠ 0 para t ≠ 0 | sólido |
| 29 | 67 | LIM | ‖u⁰‖² = lim‖uⁿ‖² ≤ lim‖f(uⁿ)‖² | «Следовательно, из леммы 6.4 получаем» | — | post (6.1 en caso (ii)) | lema 6.4 (no visible) | **merece revisión (moderada)**: R → 0 se tiene para u(ξ_j) (puntos intermedios del flujo), no para uⁿ; el lím de ‖f(uⁿ)‖ no se justifica (sólo sup); reparable en dim finita vía subsucesión convergente + continuidad de R, f + lema 6.3 y (6.52) a lo largo del flujo |
| 30 | 68 | — | Caso (ii.2) «полностью совпадает» con (ii.1) | «Далее ход получения оценки полностью совпадает с рассуждениями случая (ii.1)» | — | post | analogía | sólido dado #29 (ahora con Δ_{j,2} y φ(‖S(uⁿ)‖)) |
| 31 | 68 | PROJ | P_N ortogonales, conmutan con A, P_N x → x ∀x | «P_N при N → ∞ сильно сходится к единичному оператору» | ∀x | pre | teoría espectral (A⁻¹ compacto, cf. p. 74) | sólido |
| 32 | 69 | PROJ / UC | dim G_{1,N} ≥ 20; (У.1)–(У.4) valen en H^{(N)} «с теми же константами» | «константы в этих условиях не зависят от N» | ∀N | post (aplicación del teorema finito-dim) | (У.4) y (У.1) verificadas; (У.2),(У.3) «очевидно» | (У.1),(У.4): sólido; (У.2),(У.3): depende (no visibles); el "20" nunca se explica |
| 33 | 70 | LIM / ∀ε∃N | (6.56)–(6.57): ∀ε ∃N_ε ∀N>N_ε | «для любого ε > 0 существует достаточно большое N_ε» | ∀ε∃N∀N>N_ε | pre | convergencia fuerte | sólido; errata (1−ε) por (1+ε) y "≤ C_θ" requiere holgura |
| 34 | 70 | UNIF | ‖P_Nu⁰‖ ≤ C₁(1+‖P_Nf(P_Nu⁰)‖+…^l), C₁, l independientes de N | «где константы C₁ и l не зависят от N» | ∃C₁ ∀N | post | Teorema 6.1 finito-dim (#22) | depende de #22 |
| 35 | 70 | LIM | Paso al límite N → ∞ «в силу непрерывности f(·)» | «Переходя к пределу в этом неравенстве, в силу непрерывности f(·)» | — | post: **(6.1) en Ĥ** | continuidad de f en norma de Ĥ | depende de β ≤ 0 en (У.1) (A^β acotado ⇒ L continuo en Ĥ); no se enuncia; consistente con #27 |
| 36 | 71–72 | — | Eliminación de (У.4): L̃ = (E−P)L((E−P)·,(E−P)·) cumple (У.1),(У.2),(У.4) | «Покажем, что для L̃(·,·) выполняется условие (У.4)» | ∀e,u,g | post (Teorema 6.2) | cálculo visible; conmutación de P con A | sólido; **errata**: L_P debe llevar −L(Pu,Pv) (no +) para que f = u + L̃ + L_P |
| 37 | 72–73 | UC | Teorema 6.2 / (6.59)–(6.60) | «C₂ и m зависят только от C_β и β … от C_P и n, а также от C_θ и θ» | ∃C₂ ∀u⁰ | post (sección 7) | Teorema 6.1 + (У.5) | sólido dado el Teorema 6.1 y (У.5) |

---

## (c) Análisis de (6.27)–(6.35)

**(6.27)** (p. 53). Es la comparación de los lados de las dos desigualdades de (6.24)–(6.23), obtenida sustituyendo (ξ₃−ξ₂)² tomado de la igualdad −2(ξ₂−ξ₁)⟨S(u₁),e₁⟩ = (ξ₃−ξ₂)²[K̃²(u₂)+ε] (p. 52). Requiere g > 0 (Утв. 6.2, que a su vez requiere #7–#8). No hay constante nueva. **Sólido relativo a Утв. 6.2.**

**(6.28)** (p. 54). Sustitución e₁ = β₁e + β₂z en (6.27) con ⟨S,e⟩ = ‖S‖r, ⟨S,z⟩ = ‖S‖‖z‖², ⟨PMS,e₁⟩ = α₁β₁ + α₂β₂‖z‖² (usa ‖e‖ = 1, z ⊥ e; nótese que ⟨α₂z, β₂z⟩ = α₂β₂‖z‖², correcto). Caso d ≠ 0 (e₁ = d/‖d‖): LHS = 0 pues d ⊥ e, z; RHS = −2g(ξ₂−ξ₁)‖d‖ < 0. Correcto. Caso d = 0: se necesita β₁r + β₂‖z‖² < 0 y α₁β₁ + α₂β₂‖z‖² = 0, sistema resoluble sii ρ ≠ 0. **Sólido.** (Errata: en ρ la entrada inferior derecha debe ser α₂‖z‖², no β₂‖z‖².) Observación: ρ = ‖z‖²(rα₂ − α₁), así que ρ ≠ 0 exige z ≠ 0 (Утв. 6.1) además de rα₂ ≠ α₁.

**(6.29)** (p. 54). ρ = 0 y z ≠ 0 ⇒ (α₁,α₂) ∥ (r,1) ⇒ PMS ∥ S. **Sólido dado z ≠ 0.**

**(6.30)–(6.31)** (pp. 54–55). Descomposición de S(u₁) según G_{λ₁} ⊕ G_{λ₁}^⊥: la componente en G_{λ₁} es C K̃ ẽ. Esto necesita que (L_u + L_u* + L_u*L_u)u + L_u*f no tengan componente en G_{λ₁} — es exactamente (У.4) (verificada en p. 69 en la forma L_e u = L_u e = L_e* u = L_u* e = 0) — y A^{2θ}ẽ = ẽ (λ₁ = 1). El texto cita "(6.19) и (6.20)", que son otra cosa; el certificado real es (У.4) + la definición de S (no visible). Luego ẽ = e y ‖S‖r = CK̃. **Sólido salvo la definición de S (no visible).** Nota: el signo de r no se discute; si r < 0 entonces C < 0 (K̃ > 0) y (6.32) tendría el término principal negativo; se arregla cambiando e por −e.

**Cálculo de P_{u₁}e** (p. 55). La fórmula con coeficiente 1 − ‖S‖²r²/(‖u₁‖²K̃²) − ‖S‖²r²(1−μ)²/(‖R‖²K̃²) = 1 − C²/‖u₁‖² − C²(1−μ)²/‖R(u₁)‖² es correcta (⟨e,u₁⟩ = C, ⟨e,R(u₁)⟩ = C(1−μ)). La reducción a "= (1 − 1/(5Ĉ))e + M̂, ‖M̂‖ ≤ 1/(2Ĉ)" exige C²/‖u₁‖² + C²(1−μ)²/‖R‖² ≤ 1/(5Ĉ), es decir que la componente de u₁ en G_{λ₁} sea pequeña respecto de ‖u₁‖ y ‖R(u₁)‖ en factor 1/√(5Ĉ). El texto lo atribuye a (6.5) y a K > Ĉ, ‖u₁‖ ≥ ‖R(u₁)‖. **No verificable con lo visible**; además el "=" con la constante exacta 1/(5Ĉ) debe leerse como "coeficiente entre 1−1/(5Ĉ) y 1". Es la fuente de los factores (1 − 1/(2Ĉ)) y ⟨e,P_{u₁}z⟩ = ⟨M̂,z⟩ usados en (6.32)–(6.34).

**(6.32)** (pp. 55–56). Primera desigualdad: ⟨M S, P e⟩ con S = ‖S‖(re + z): la parte en e da (1+μ̃+K(1−μ))‖S‖r⟨e,Pe⟩ = K̃‖S‖r⟨e,Pe⟩ (usa A^{2θ}e = e); la parte en z de (1+μ̃)S y de K(A^{2θ}−μ)S y los términos con L se acotan por ‖S‖|⟨K(A^{2θ}−μ)z,Pe⟩| + ‖Pe‖‖S‖K/100. Aquí se absorben, sin mostrarlo: (1+μ̃)‖S‖⟨z,Pe⟩ = (1+μ̃)‖S‖⟨z,M̂⟩ y ‖(L+L*+L*L)S + L*_S f‖ — ambos deberían venir del lema 6.6 (no visible) con la cota K/100. Segunda desigualdad: ⟨e,Pe⟩ = 1 − 1/(5Ĉ) ≥ 1 − 1/(2Ĉ) (correcto, M̂ ⊥ e); |⟨(A^{2θ}−μ)z,Pe⟩| = |⟨(A^{2θ}−μ)z,M̂⟩| ≤ (λ₂^{2θ}+μ)‖z‖/(2Ĉ), que el texto reemplaza por λ₂^{2θ}: correcto sólo si (λ₂^{2θ}+μ)/(2Ĉ) ≤ λ₂^{2θ}, lo cual **requiere una cota de μ(u₁) no visible** (p.ej. μ ≤ (2Ĉ−1)λ₂^{2θ}). Tercera desigualdad: K̃r(1−1/(2Ĉ)) − Kλ₂^{2θ} − K/100 ≥ K̃/4. Con r ≥ 1/√2 y λ₂^{2θ} < 1/16: se necesita K̃·(0,707(1−1/(2Ĉ)) − 0,25) ≥ 0,0725·K, i.e. **K̃ ≥ cK con c ∈ [0,16; 0,70]** según Ĉ (c → 0,16 cuando Ĉ → ∞; c = 0,70 si Ĉ = 1). Como K̃ = 1 + μ̃ + K(1−μ), esto equivale a una cota superior de μ (y de −μ̃) que sólo puede venir del lema 6.6 ("взаимная оценка"). **Las hipótesis citadas (λ₂^{2θ} < 1/16, r² ≥ 0,5) no bastan por sí solas; la constante 1/4 depende del contenido cuantitativo del lema 6.6.** Aritméticamente compatible si el lema 6.6 da K̃ ≥ K/5 y Ĉ ≥ 5.

**(6.33)** (p. 56). Descomposición de |⟨MS,Pz⟩|. Errata: "P_{u₁}e" en la primera línea debe ser "P_{u₁}z". El término ‖S‖⟨z,Pz⟩ (que vale ‖S‖(‖z‖² − ⟨z,ũ⟩²/‖u₁‖² − ⟨z,R⟩²/‖R‖²), de orden ‖z‖²) no aparece en la segunda línea; es el único término genuinamente cuadrático y su omisión (o absorción) no se explica. Los tres términos que sí aparecen son: (i) C₀‖z‖·‖[L+L*+L*L]S + L*_S f‖ (C₀ sin certificado aquí; usa ‖Pz‖ ≤ ‖z‖ y (У.1)); (ii) |⟨μ̃z + K(A^{2θ}−μ)z, Pe⟩|‖S‖ = |⟨…, M̂⟩|‖S‖ (pues (A^{2θ}−μ)z ⊥ e); (iii) |⟨e,Pz⟩|K̃‖S‖r = |⟨M̂,z⟩|K̃‖S‖r. **Como desigualdad es correcta módulo el término omitido.**

**(6.34)** (p. 56). Con lo citado —‖A^{2θ}z‖ ≤ λ₂^{2θ}‖z‖, ‖M̂‖ ≤ 1/(2Ĉ), Pe = (1−1/(5Ĉ))e + M̂, "cotas del lema 6.6"— los tres términos de (6.33) se acotan así: (i) ≤ C₀(K/100)‖S‖‖z‖ (si lema 6.6 da ‖[L]S + L*_S f‖ ≤ (K/100)‖S‖, como en (6.32)); (ii) ≤ (|μ̃| + K(λ₂^{2θ}+μ))‖S‖‖z‖/(2Ĉ); (iii) ≤ K̃‖S‖r‖z‖/(2Ĉ). **Todos son de orden ‖z‖¹, no ‖z‖².** Sólo el término omitido ‖S‖⟨z,Pz⟩ ≤ ‖S‖‖z‖² es cuadrático (y su coeficiente 1 ≤ K̃/5 si K̃ ≥ 5). Para obtener ‖z‖² haría falta ‖M̂(u₁)‖ ≲ ‖z‖ y ‖[L]S + L*_S f‖ ≲ ‖z‖·K̃‖S‖, que **no se afirman en ningún lugar visible** (el texto da ‖M̂‖ ≤ 1/(2Ĉ), cota uniforme, no proporcional a ‖z‖). Bajo r² ≥ 0,5, ‖z‖ puede ser arbitrariamente pequeño, así que ‖z‖ ≤ 1 no permite pasar de ‖z‖ a ‖z‖². **La potencia 2 en (6.34) no se sigue de lo citado; y es exactamente la potencia que necesita la contradicción final.** Constante 1/5: sin justificación numérica visible.

**(6.35)** (p. 56). Cociente de (6.34) y (6.32): (1/5)/(1/4) = 4/5. **Aritmética correcta**, condicionada a (6.32) y (6.34); requiere ⟨PMS,e⟩ > 0, garantizado por (6.32) si K̃ > 0 y S ≠ 0.

**Cierre** (p. 57). ⟨S,z⟩/⟨S,e⟩ = ‖z‖²/r. Con r² ≥ 0,5 se tiene 1/|r| ≤ √2, luego ‖z‖²/|r| **≤** √2‖z‖²: la desigualdad impresa "> √2‖z‖²" tiene la dirección invertida (vale para r² < 0,5, que no es el caso). No obstante, como r² ≤ 1, 1/|r| ≥ 1 y por tanto ‖z‖²/|r| ≥ ‖z‖² > (4/5)‖z‖² si z ≠ 0; así la contradicción con (6.35) subsiste **siempre que (6.34) tenga la potencia ‖z‖²**. Si (6.34) sólo diera c·K̃‖S‖‖z‖, la conclusión sería ‖z‖ ≤ 4c|r|, sin contradicción. Además, (6.29) con γ₁ permite pasar de los cocientes con valor absoluto a ‖z‖²/|r| (el texto omite los valores absolutos en el lado ⟨S,z⟩/⟨S,e⟩; irrelevante si r > 0).

Resumen de constantes no justificadas por lo citado: (6.32) el "1/4" (depende de K̃ ≥ cK y de una cota de μ, no visibles); P_{u₁}e el "1/(5Ĉ)" y "1/(2Ĉ)" (dependen de (6.5)); (6.34) el "1/5" y sobre todo el exponente "2" de ‖z‖; p. 59 el "1/4" (paréntesis impreso incompatible: K̃² − K̃(1+μ̃+K) ≤ 0 si μ ≥ 0).

---

## (d) Párrafo final

Los registros que más merecen revisión son **#12 (6.34)**, **#14 (√2)** y **#18 (p. 59)**, seguidos de **#11 (6.32)**, **#10 (P_{u₁}e)** y **#29 (lím en el caso (ii))**. El más dudoso es (6.34): con las cotas citadas (‖M̂‖ ≤ 1/(2Ĉ), ‖A^{2θ}z‖ ≤ λ₂^{2θ}‖z‖, lema 6.6) los tres términos de (6.33) son lineales en ‖z‖, y la potencia ‖z‖² no aparece justificada; la desigualdad "‖z‖²/r > √2‖z‖²" de la p. 57 está invertida bajo r² ≥ 0,5, aunque 1/|r| ≥ 1 la repara sólo si (6.34) es cuadrática. Cadena de dependencia: (6.33)→(6.34)→(6.35)→contradicción z = 0 → **Утверждение 6.3** (ρ ≠ 0) → elección de e₁ en (6.28)/(6.27) → (6.23)–(6.24) satisfacibles → **Lema 6.10** (‖S‖ crece estrictamente, caso r² ≥ 0,5) → **Следствие 6.1** (p. 61–62, "по лемме 6.10 … можно строго увеличить норму S") → paso (6.5) del proceso iterativo (pp. 63–64, (6.50)) → (6.51)–(6.52) → casos (i)/(ii) → **Teorema 6.1 en dimensión finita** (p. 68) → proyectores P_N + (6.56)–(6.57) + continuidad de f → **Teorema 6.1** en Ĥ (p. 71) → Teorema 6.2 → sección 7. Todo lo anterior queda además condicionado al lema 6.6 y a (У.1)–(У.4), (6.1)–(6.18), que no están en las imágenes suministradas.
