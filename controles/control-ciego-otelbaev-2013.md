# Auditoría ciega OTELBAEV-2013: M. Otelbaev, "Существование сильного решения уравнения Навье-Стокса", Математический журнал (Almaty) 13, № 4 (50), 2013, 5–104; sección 6 (teorema abstracto)

Estado: **objeción en el registro más dudoso del lector = la desigualdad (6.34), p. 56, que el
autor reconoció como incorrecta**. Tercera coincidencia exacta entre auditoría ciega y refutación
publicada con paso identificado (tras Djitte 2025 y Li 2008), esta vez en un texto en ruso leído
como imágenes y fuera de las EDP (análisis funcional abstracto). Fecha: 27 de septiembre de 2026.
Un lector (agente) en ciego sobre las páginas 48–101 renderizadas (el PDF no permite extraer
texto); integrador con cotejo de las páginas 54 y 56.

Lo que sabía el integrador y no el lector: nota de Otelbaev a Montgomery-Smith (14-02-2014):
"To my shame, on the page 56 the inequality (6.34) is incorrect therefore the proposition 6.3
(p. 54) isn't proved"; y el contraejemplo de Montgomery-Smith (dxdy.ru, 21-01-2014; PDF de
Warwick) al Teorema 6.1: en ℓ₂, A e_i = e_i (i < 50), A e_i = i e_i (i ≥ 50), L(e_{2n}, e_{2n+1}) =
(e_{2n} + e_{2n+1})/n para n ≥ 25 y cero en el resto; u_n = −n(e_{2n} + e_{2n+1}) tiene ‖u_n‖ → ∞,
norma negativa constante y f_n = u_n + L(u_n, u_n) = 0. Otelbaev aceptó el contraejemplo
(24-01-2014) proponiendo una hipótesis adicional con proyectores, que no lo salva en dimensión
finita.

---

## 1. La prueba auditada

**Teorema 6.1 (reconstruido por el lector a partir de las citas; el enunciado está antes de la
p. 48, fuera de las imágenes).** En un espacio de Hilbert Ĥ con A autoadjunto positivo y L
bilineal que cumplen (У.1)–(У.4), si ‖A^θ u⁰‖ ≤ C_θ entonces ‖u⁰‖ ≤ C₁(1 + ‖f⁰‖ + ‖f⁰‖^l), con
f⁰ = u⁰ + L(u⁰, u⁰) y C₁, l **independientes de dim Ĥ** (p. 62). Es una estimación a priori
∃C₁ ∀u⁰ sobre una familia infinita (todos los N de la aproximación por proyectores P_N). De ella
se deduce en la sección 7 la estimación fuerte para Navier–Stokes.

**Estructura de la prueba.** Un proceso iterativo que aumenta ‖S(u)‖ (Lema 6.10, con las
Утверждения 6.1–6.3 como pasos internos) hasta alcanzar una de las alternativas (6.3)–(6.6)
(Следствие 6.1), estimaciones (6.51)–(6.54) con una constante Ĉ del lema 6.6, paso a la
dimensión infinita por proyectores P_N (pp. 68–71), y eliminación de (У.4) para el Teorema 6.2.

## 2. Resultado del inventario (37 registros)

- Registros de constante universal (∃C ∀u, ∀N): 16. Registros de continuación en el parámetro ξ:
  6. Compacidad y límites: 5. Proyectores: 2.
- Doce registros "depende de" apuntan a objetos fuera de las imágenes (lema 6.6, (У.2), (У.3),
  lemas 6.1, 6.4, 6.7–6.9, definición de S): perímetro de confianza.
- **Tres "merece revisión"**: #12 (6.34), #14 (dirección de una desigualdad en p. 57), #18
  (paréntesis de p. 59). Uno moderado: #29 (límite en el caso (ii), p. 67).

## 3. El registro crítico, cotejado por el integrador (p. 56, imagen `otelbaev-p52.png`)

(6.33) acota |⟨P_{u₁}M_{u₁}S(u₁), z⟩| por tres términos:

  C₀‖z‖ · ‖[L_{u₁} + L*_{u₁} + L*_{u₁}L_{u₁}]S(u₁) + L*_{S(u₁)}f(u₁)‖
  + |⟨μ̃(u₁)z + K(u₁)(A^{2θ} − μ(u₁))z, P_{u₁}e⟩| · ‖S(u₁)‖
  + |⟨e, P_{u₁}z⟩| · K̃(u₁)‖S(u₁)‖ r.

(6.34) afirma: |⟨P_{u₁}M_{u₁}S(u₁), z⟩| ≤ (1/5) K̃(u₁) ‖S(u₁)‖ ‖z‖², "usando ‖A^{2θ}z‖ ≤ λ₂^{2θ}‖z‖,
‖M̂(u₁)‖ ≤ 1/(2Ĉ), P_{u₁}e = (1 − 1/(5Ĉ))e + M̂(u₁) y las desigualdades del lema 6.6".

Con esas cotas, los tres términos son **lineales** en ‖z‖: el primero por C₀‖z‖ y una cota del
lema 6.6 que no depende de z; el segundo porque (A^{2θ} − μ)z ⊥ e reduce el producto a ⟨·, M̂⟩ con
‖M̂‖ ≤ 1/(2Ĉ) uniforme; el tercero porque ⟨e, P_{u₁}z⟩ = ⟨M̂, z⟩ con la misma cota uniforme. Ninguno
da ‖z‖². Bajo r² ≥ 0,5, ‖z‖ puede ser arbitrariamente pequeño, así que "‖z‖ ≤ 1" no permite pasar
de ‖z‖ a ‖z‖². **La potencia 2 de (6.34) no se sigue de lo citado**, y es exactamente la que
necesita la contradicción final: con (6.32) ⟨PMS, e⟩ ≥ ‖S‖K̃/4, el cociente (6.35) ≤ (4/5)‖z‖²
se compara con ‖z‖²/r ≥ ‖z‖² y fuerza z = 0, contra la Утверждение 6.1. Si (6.34) fuera lineal,
solo saldría ‖z‖ ≤ 4c|r|, sin contradicción. Cotejado por el integrador en la imagen: los tres
términos de (6.33) y la potencia 2 de (6.34) son los que el lector transcribe.

**Cadena posterior** (del lector, verificada en la estructura): (6.34) → (6.35) → z = 0 →
Утверждение 6.3 (ρ ≠ 0, p. 54) → elección de e₁ en (6.28) → (6.23)–(6.24) → Lema 6.10 →
Следствие 6.1 → proceso iterativo (6.50)–(6.52) → Teorema 6.1 en dimensión finita → proyectores
→ Teorema 6.1 en Ĥ → Teorema 6.2 → sección 7 → Navier–Stokes.

**Certificado ausente.** Una cota proporcional a ‖z‖ para M̂(u₁) o para el término con L, que no
se afirma en ningún lugar visible. Y no puede haberlo: el contraejemplo de Montgomery-Smith
muestra que el Teorema 6.1 es falso tal como está, así que ninguna reparación local de (6.34)
puede cerrar la prueba sin hipótesis nuevas.

## 4. Veredicto (con los cuatro datos)

1. **Registro**: (6.34), p. 56 (fila 12 del lector).
2. **Propiedad**: cota cuadrática en ‖z‖ del término cruzado, uniforme en u₁ (∃ constante 1/5 ∀u₁).
3. **Paso posterior que la invoca**: (6.35) → Утверждение 6.3 → Lema 6.10 → … → Teorema 6.1.
4. **Certificado ausente**: las cotas citadas solo dan orden ‖z‖.

**Clasificación**: objeción, del tipo "constante universal afirmada para una familia infinita
sin certificado" (operación 13), en un texto donde el objeto límite es la dimensión infinita
alcanzada por proyectores. La refutación conocida (contraejemplo en ℓ₂ con ‖u_n‖ → ∞ y f_n = 0)
es la versión "modelo de entrada y salida" de la misma falla: para cada N la estimación puede
valer con una constante, no hay constante para todos.

**Coincidencia con el veredicto conocido**: **exacta**. El lector, sin conocer la nota del autor,
señaló (6.34) en p. 56 como el registro más dudoso, y la cadena que da pasa por la Утверждение
6.3 en p. 54, que es lo que el autor dijo que quedaba sin probar. Los otros dos "merece revisión"
(#14, #18) son erratas de dirección y de paréntesis que el lector mismo repara.

**Valor.** Nulo como matemática (error conocido y aceptado desde 2014); alto como control: (i) el
texto está en ruso y se leyó como imágenes, (ii) es análisis funcional abstracto, no EDP, (iii) el
lector localizó el paso con la razón correcta (potencia de ‖z‖) entre 37 registros y 54 páginas,
y (iv) la ficha previa lo había clasificado como "especificidad: desigualdad abstracta falsa, el
procedimiento podría no encontrarlo". Lo encontró, porque la desigualdad es una uniformidad ∃∀ y
el catálogo la registra.

## 5. Limitaciones de este control

- Las imágenes empiezan en p. 48, en mitad de la prueba de la Утверждение 6.1: el enunciado del
  Teorema 6.1, las condiciones (У.1)–(У.4) y los lemas 6.1–6.9 no se leyeron. Habría que renderizar
  las páginas anteriores (la sección 6 empieza antes de la 48; el informe de Gemini decía 48–101 y
  se equivocaba en el inicio y en el final, que es la p. 73).
- Otelbaev nunca publicó la versión corregida en inglés que anunció; la traducción de GitHub cubre
  solo la introducción y el Teorema 1.

## Archivos
- fuentes: `controles/fuentes/otelbaev-2013-ru.pdf` (Wayback; idéntico a `otelbaev-2013-ru-github.pdf`),
  imágenes `controles/fuentes/otelbaev-p/otelbaev-p044…p097.png` (pp. 48–101 de la revista),
  `otelbaev-counterexample-montgomery-smith.pdf` (Warwick), `otelbaev-translation-github-article-0.1.pdf`
- informe íntegro del lector (37 filas, transcripciones de (6.27)–(6.35)): `controles/informes/otelbaev-2013-seccion6-lector.md`
