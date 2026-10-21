# Auditoría en profundidad: Lemma 9.8 (uniformidad entre etapas de las pérdidas de derivadas)

## Qué se necesitaba
Lemma 5.4 exige que cada incremento Z_j cumpla |Z_j|_m ≤ C_{j,m} q^{g_j − λ_m} con λ_m
INDEPENDIENTE de j (hipótesis (5.30), forma separable). Es una afirmación "∃λ_m ∀j" sobre la familia
infinita de etapas, usada precisamente para tomar el límite. Lemma 9.8, ecuación (9.17), la proporciona:

    |Z_j|_m + |u_j|_m ≤ C_{j,m} q^{g_j − θ_m} (1 + |log q|)^{P_{j,m}},   g_j = h j/10,

con θ_m independiente de j. Constantes C_{j,m} y potencias de log P_{j,m} sí dependen de j.

## Problema aparente
Las clases de coeficientes de la Sección 6.4 acotan cada derivada de coeficiente por
C_{j,I} ε^ν S^{b_{j,I}} σ^{-d_{j,I}}, con b_{j,I} dependiente conjuntamente de etapa y orden. Si S fuera
una potencia de 1/Q (por ejemplo S = 2^ℓ con Q = 2^{-ℓ}), entonces S^{b_{j,I}} = Q^{-b_{j,I}} sería una
pérdida en q dependiente de j, y (9.17) sería falsa tal como está enunciada.

## Resolución: S = ℓ², logarítmico al cuadrado
La extracción de texto pierde el glifo ℓ. La definición (6.1) se lee "S = 2." y era ambigua. La fórmula
de planitud de la página 87 (Sección 7.4) la fija sin ambigüedad. En modo crudo se lee:

    q^{-N} Q^{-M} S^C e^{-cS} ≤ C_N exp(−c·2 + (M+N) log 2 + 2C log ·) → 0

que con el glifo restituido es exp(−cℓ² + (M+N) ℓ log 2 + 2C log ℓ). Los tres términos cuadran
exactamente con S = ℓ²: e^{-cS} = e^{-cℓ²}; q^{-N}Q^{-M} ≈ 2^{(M+N)ℓ}; S^C = ℓ^{2C} = e^{2C log ℓ}.
Verificación cruzada independiente: la condición S²(ε + ε² + k^{-1}) ≪ 1 de la Sección 7.1 (página 74)
exige S subpolinomial en 1/Q, y con S = ℓ² se cumple (ℓ⁴ 2^{-hℓ/2} → 0); con S = 2^ℓ fallaría.

Consecuencia: S^{b_{j,I}} = ℓ^{2b} ≍ (log(1/q))^{2b} = el factor (1+|log q|)^{P_{j,m}} de (9.17).
Las potencias de S no son pérdidas en q; son logaritmos, que Lemma 5.4 absorbe con una potencia
extra de q ("the finitely many coefficient logarithms are absorbed into this fixed power of q^{-1}").

## De dónde salen entonces las pérdidas θ_m, y por qué no dependen de j
Tabla (9.19) de la prueba: cada derivada física cuesta una potencia fija de Q, vía la regla de la
cadena (6.6) y la fase e^{ikφ} con k ≍ 2Q^{-h/2}:
  - ∂_r: 1/2 + hs   (Q^{-1/2} por reescalado, ε^{-s} por el coeficiente M_i ≍ ε^{-s} S^{-γ})
  - ∂_z: D = 1/2 − h
  - ∂_t: 1 + h
  - derivada del marco cilíndrico: 1/2
  - fase: s_x = 1/2 + h/2 por derivada espacial, s_t = 1 + 3h/2 por derivada temporal
Elección común suficiente: θ_m = 2A + (m+1)(1 + 3h/2). Ninguno de estos costos involucra j.

## Por qué la separabilidad es estructural
Las clases M^ν, W^ν se DEFINEN con el mismo exponente ε^ν para todo multi-índice I de derivadas de
coeficiente. Las derivadas de amplitud no tocan ε; solo generan potencias de S (logs) y de σ^{-1}
(absorbidas por el peso plano ϖ de (6.23): ϖ σ^{-N} → 0 en los bordes del anillo). El único operador
que cuesta ε es D_r (mapa C^ν → C^{ν−s} en (6.32), s = 10^{-5}); entra finitas veces por ciclo y la
contabilidad del ciclo (Prop. 9.6, ganancia 1/10 ≫ s por ciclo) lo incluye.
La frase corrupta de la página 114 se reconstruye como: "The factors ϖ σ^{-M} are bounded on the
closed shell for every fixed M and cause no additional power loss." Verdadera por (6.23).

## Veredicto
Lemma 9.8 es sólido. La uniformidad "∃θ_m ∀j" que la cadena necesita está justificada porque (a) las
pérdidas en q vienen solo de la regla de la cadena y de la fase, fijas por derivada; (b) toda la
dependencia conjunta en (j, I) va a parar a logaritmos, no a potencias de q; (c) la separabilidad
exponente/orden está incorporada en la definición de las clases y preservada por cada operación
(Prop. 6.6, 7.2, Lemma 8.2, 8.6, Prop. 9.1, 9.6), cada una probada "at every fixed derivative order".
Esto es un "∃ν ∀I" genuino sobre una familia infinita, del tipo que el principio señala, y aquí se
sostiene por construcción: los coeficientes son ε^ν por una función suave independiente de ε.

## Lo que esta auditoría NO cubre
La verificación de que cada operación individual respeta las clases (Prop. 7.2, Lemma 8.2, 8.6) fue
revisada a nivel de enunciado en las auditorías por tramo, no rehecha cálculo por cálculo.
