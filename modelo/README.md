# Modelo mínimo del Lemma 5.4: entrada separable vs no separable

Script: `lemma54_toy.py` (mpmath, 1200 dígitos). Salida: `salida.txt`.

## Qué se modela
Correcciones Z_j(q) = 2^{-j} q^{j} cos(q^{-μ_j}). La fase rápida hace que cada derivada cueste
q^{-(μ_j+1)}. Suma con cutoffs χ(a_j q), a_j = 2^j, evaluada en q_k = 2^{-k}, donde están activas
exactamente las etapas 1..k−1 (el límite diagonal q → 0, J(q) → ∞ del manuscrito).

- **Entrada A** (cumple la hipótesis (5.30)): μ_j = 1. Pérdida por derivada λ_m = 2m, independiente de j.
- **Entrada B** (no la cumple): μ_j = j²/100. Pérdida λ_{j,m} = m(j²/100 + 1), crece con la etapa.

Todo lo demás es idéntico: mismas constantes c_j, mismos exponentes de decaimiento g_j = j, mismos
cutoffs.

## Salida: la cola más allá de la etapa J = 10, ecuación (5.35)
| m | Entrada A | Entrada B |
|---|---|---|
| 0 | → 0 (10^{-237} en k=70) | → 0 |
| 1 | → 0 | → 0 hasta k=70 (fallaría a partir de j ≈ 99) |
| 2 | → 0 (10^{-153} en k=70) | **diverge** desde k = 50: 10^{3}, 10^{91}, 10^{213}, 10^{574} |

En B el objeto sumado es C^1 pero no C^2 en q = 0. Para cada m fijo la pérdida aparece cuando
j − m(j²/100 + 1) < 0, es decir a partir de la etapa j ≈ 100/m. El límite existe, es continuo, y ha
perdido una propiedad (la segunda derivada acotada) que cada suma parcial finita tenía.

## Por qué los cutoffs no lo rescatan
Los cutoffs valen 1 cerca de q = 0 por diseño (cada corrección debe actuar en la singularidad para
cancelar el residuo). Solo pueden decidir DESDE QUÉ q actúa una etapa, no domar su comportamiento
cuando q → 0. Una etapa con exponente negativo diverge sola, con cualquier constante c_j y cualquier
a_j. Por eso el manuscrito necesita λ_m independiente de j (Lemma 9.8) y no puede sustituirlo por
constantes más pequeñas.

## Traducción al principio
El origen q = 0 "recuerda" todas las etapas: en cualquier q > 0 hay finitas etapas activas y todo es
suave; en el límite se activan todas. Si el costo por etapa es uniforme (A), la estructura del origen
sobrevive. Si crece con la etapa (B), el promedio "todo es suave para q > 0" es cierto y el objeto
límite no es C^2 en el punto distinguido. Es la semirrecta: el grado medio tiende a 2 y el origen tiene
grado 1.
