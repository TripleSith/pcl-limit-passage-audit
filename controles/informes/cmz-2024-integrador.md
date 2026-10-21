# CMZ-2024, cotejo del integrador sobre el tramo 1 (1-10-2026)

Tres registros del lector del tramo 1 (`cmz-2024-tramo1.md`) se cotejaron en el PDF renderizado
(`controles/fuentes/cmz-p/p1.png`, `p2.png`, `p12.png`–`p14.png`).

## Fila 24: signo de C_0 (pp. 12–14) — errata intermedia verificada, conclusión correcta

- p. 12, Lema 2.6: c^s_{0,0} = 0, c^c_{0,0} = b·C_0 con C_0 > 0; reducción a a = b = 1/√2 y
  reescalado: basta lim_N ∫ h₁/|h|² sin(h₁+h₂) g(N^{ε−1}|h|) dh > 0.
- p. 13, segunda línea de la integración por partes: el texto imprime
  "= lim ( ∫ 2h₁h₂/|h|⁴ **sin**(h₁+h₂) g − ∫ h₁/|h|² sin(h₁+h₂) ∂_{h₂}g )".
  Con sin(h₁+h₂) = −∂_{h₂}cos(h₁+h₂) la integración por partes da
  ∫ h₁/|h|² sin(h₁+h₂) g = **−2** ∫ h₁h₂/|h|⁴ **cos**(h₁+h₂) g + ∫ h₁/|h|² cos(h₁+h₂) ∂_{h₂}g.
  Dos erratas en la misma línea: signo y sin por cos. El resto de la página trabaja ya con
  cos(h₁+h₂), de modo que la segunda errata es solo tipográfica; la primera (signo) no se corrige
  en el texto.
- p. 13–14: la positividad de C_{K₁,K₂} se prueba para K₂ ≥ K₁ > 0, pero se aplica con
  K₁ = sin A + cos A ≥ K₂ = sin A − cos A (y K₂ ≤ 0 para A ≤ π/4): tal como está impreso, el
  argumento de signo no es literalmente válido. Con Frullani, C_{K₁,K₂} = ln(|K₂|/|K₁|) < 0 en
  (0, π/2), de modo que ∫ h₁h₂/|h|⁴ cos(h₁+h₂) g → 2∫₀^{π/2} sinA cosA ln(|sinA−cosA|/(sinA+cosA)) dA
  = −π/2 < 0.
- **Valor exacto** (modelo del paso 7, `controles/cmz_c0_sign_check.py`, salida
  `salida-cmz-c0-sign.txt`): en polares, ∫₀^{2π} cos A sin(√2 R sin(A+π/4)) dA = (2π/√2) J₁(√2 R),
  luego lim_N ∫ h₁/|h|² sin(h₁+h₂) g(|h|/N) dh = (2π/√2) ∫₀^∞ J₁(√2R) dR = **π > 0**.
  Comprobado numéricamente: L_N = 3.141593 para N ≥ 80; la integral "on the other hand" vale
  −π/2, y −2·(−π/2) = π, consistente con el signo correcto de la integración por partes.
- Veredicto: **observación de redacción con errata verificada**, no objeción. El signo final que
  usa toda la §3 (C_0 > 0) es correcto; el argumento impreso lo obtiene con dos erratas que se
  compensan (signo de la integración por partes; positividad de C_{K₁,K₂} aplicada fuera de su
  hipótesis). Fuera del objeto del PCL (cálculo, no límite); el intercambio límite/integral por
  convergencia dominada es sólido.

## Fila 3: Remark 2 (p. 1)

El PDF dice lim_{t→1} |∇u(x,t)|_{L∞} = ∞ (gradiente, no u). Se sigue de (32)–(35) como anota el
propio lector. Sin pendiente.

## Fila 5: ρ(·,1) ∈ C^∞(R²∖{0}) ∩ C^α (p. 2)

Afirmación "as a consequence of the construction", sin prueba en §4 y sin uso posterior. No es
objeción (falta el tercer dato). Certificado plausible: soportes decrecientes (56) ⇒ suma localmente
finita fuera de 0; cotas ‖ρ_l‖_{C⁰} ~ N_l^{−1+ε_l}, ‖ρ_l‖_{C¹} ~ N_l^{ε_l} ⇒ interpolación C^α.
Queda como "merece aclaración" en la ficha.

# CMZ-2024, cotejo del integrador sobre el tramo 2 (1-10-2026)

## Fila 44 (seccion 4, pp. 51-52): uniformidad en p del umbral del Lema 3.22 -- RESUELTA por el PDF

El lector leyo en la extraccion "if N_p is big enough (depending only on p, eps_{p+1}, k_{p+1} and
the choice of f(x))" y clasifico el uso de la seccion 4 ("option 2 is always a real option") como
eslabon exists-forall no escrito. En el PDF (p. 49) el enunciado dice:

  "if N_p is big enough (depending only on beta_p, beta_{p+1}, k_{p+1} and the choice of f(x))"

La letra beta se pierde en la extraccion y "beta_p" queda como "p": la dependencia en el indice de
capa era un fantasma de la extraccion. Lo mismo en los Lemas 3.9 (p. 21), 3.17 (p. 33: "depending
only on beta_p and beta_{p+1}") y 3.20-3.21. El umbral depende solo de los exponentes y del orden
pedido, no de p: la uniformidad que la seccion 4 usa esta DECLARADA en el enunciado del lema
(eslabon declarado, veredicto del PCL), y el lector del tramo 2 no encontro en la prueba ninguna
suma sobre l <= p sin cota uniforme (las cotas de Def. 3.8 son 2 N_p^j, sin factor que crezca con
p). Veredicto: eslabon declarado con certificado en el propio texto; no objecion; sin pendiente.

Leccion para el procedimiento: cuando una extraccion muestra "depending only on p", comprobar en
el PDF si "p" es un subindice huerfano de una letra griega perdida. Anadir al paso 1 (instrucciones
al lector): "toda dependencia en el indice de iteracion se coteja en el PDF antes de clasificarla".

## Fila 42 (rho_0, p. 51): "We will choose N_0 big enough so that rho_0 with beta_0 = 1/8, k_0,
K_0 >= 2 is a 0-layered solution": afirmado sin calculo. Merece aclaracion; no objecion (rho_0
explicita, independiente de t; Cor. 2.6.1 da (32)-(35)).

## Fila 48 (p. 52): lo probado es la divergencia a lo largo de t_p = 1 - C N_p^{-3 beta_p/4} -> 1
(lim sup), suficiente para la no continuacion clasica; el enunciado escribe lim. Observacion de
redaccion. El PDF tambien muestra que Theorem 4.1 escribe F in C_c^infty mientras el enunciado
de la p. 1 y la Remark 1 dicen L^infty_t C^infty_x (la rampa (52) es Lipschitz en t): discrepancia
de enunciado, inocua para la cadena.

## Totales CMZ-2024
90 registros (41 + 49), 0 objeciones, 0 post sin certificado. Erratas verificadas: signo y sin/cos
en la integracion por partes de p. 13 (conclusion C_0 > 0 correcta, valor exacto pi); positividad
de C_{K1,K2} aplicada fuera de su hipotesis (p. 13-14). Observaciones de redaccion: transversalidad
del tiempo de choque en Remark 9; enunciado vs prueba del Lema 3.15 (N^j vs N^{j-i}); lim vs lim
sup; C_c^infty vs L^infty_t C^infty_x. Afirmaciones de la introduccion sin prueba y sin uso:
rho(.,1) in C^infty(R^2 \ 0) cap C^alpha; Remark 2 (gradiente de u). Perimetro de confianza:
unicidad ([10],[12]).
