# Lema de propagación de simetría y corolario: en el Teorema 1.1 de CIV la analiticidad de la fuerza (1.6) puede sustituirse por la invariancia rotacional de curl f (2.8). Respuesta a la Remark 2.5 de arXiv:2609.20803

Versión 3, 27 de septiembre de 2026, tras dos rondas de revisión (adversarial propia; segunda
opinión externa con el modelo de OpenAI, favorable). Cambios de v3: el término de orden cero se
escribe como divergencia usando div F = 0 (sin primitiva auxiliar); el reescalado del Corolario B
se precisa; la observación sobre continuación única fuerte se acota; se elimina la especulación
sobre por qué los autores no usaron este argumento; y la propagación de simetría se separa como
lema, porque solo usa la ecuación y la suavidad local, no las cotas anisótropas ni la cota C².
Estado: **listo para nota breve y carta a CIV**.

## 0. De dónde sale

CIV, §2.3: "The analyticity of the force enters the proof of Theorem 1.1 at exactly one point, the
passage from symmetry on the shrinking core (1.8) to the symmetry (2.5) on the fixed ball; for a
merely smooth force we do not know how to make that passage." Remark 2.5: "It would be interesting
to decide whether in Theorem 1.1 assumption (1.6) may be replaced by the rotation invariance (2.8)
of curl f."

En el registro del procedimiento: la propiedad "u = R_θu" se tiene en el núcleo y se necesita en la
bola; el certificado de CIV es el teorema de identidad a tiempo fijo. El catálogo ofrece otro
mecanismo de rigidez para "anulación en un abierto ⇒ anulación en el dominio": continuación única
parabólica, que acopla tiempos. El espesor temporal que necesita se obtiene de (1.8) por Baire.

## 1. Enunciados

Notación de CIV: Q = B(1) × (−1, 0); (R_θu)(x, t) = Q_θ u(Q_θ^{−1}x, t), Q_θ rotación de ángulo θ
alrededor del eje z; v = Pu la media angular, w = u − v; (1.5) cota C² de f uniforme en t; (1.7)
cotas anisótropas de tipo II sobre v, derivadas hasta orden 2, 0 < h < 1/2; (1.8) w(·, t) = 0 en
B(ρ(t)) con ρ(t) > 0 para cada t ∈ (−1, 0), sin regularidad ni cota de ρ; (2.8) R_θ(curl f) = curl f
en Q para todo θ.

**Lema 1 (propagación de simetría).** Sea (u, π) una solución de (1.2) en Q, suave en compactos de
Q, con fuerza f (suave en compactos de Q) que cumple (2.8). Si u cumple (1.8), entonces u = Pu en
Q. No se usan (1.5), (1.7) ni ninguna analiticidad.

**Teorema 2.** Sea (u, π) solución débil adecuada de (1.2) en Q, suave en compactos, con (1.5),
(1.7) para algún 0 < h < 1/2, (1.8) y (2.8). Entonces u = v en Q y (0, 0) es un punto regular.

Es el Teorema 1.1 de CIV con (1.6) sustituida por (2.8). Como CIV deducen (2.8) de (1.6) + (1.8)
(Remark 2.5, vía Kahane y el teorema de identidad), el Teorema 2 contiene al Teorema 1.1 de CIV.

**Corolario 3 (la fuerza en un punto singular).** Bajo (1.5), (1.7) y (1.8), si (0, 0) es singular,
entonces curl f no es invariante por rotaciones en ningún cilindro B(R) × (−δ, 0), 0 < R ≤ 1,
0 < δ ≤ 1. En particular f no es axisimétrica, ni axisimétrica módulo gradientes, en ningún
entorno espacio-temporal del punto singular.

**Corolario 4 (construcción de OpenAI).** Con las propiedades registradas en el Apéndice A de CIV
(Claims A.1 y A.2 dan (1.8) y (1.7); §A.6 da (1.5) y la clase de solución), y condicionalmente a la
explosión (A.13), el rotacional de la fuerza de OpenAI no es invariante por rotaciones en ningún
cilindro alrededor de (0, 0). Se añade a las dos obstrucciones de CIV §A.6 (la fuerza no se anula
idénticamente y no es analítica) y al Teorema A (no es cuasianalítica). No da una cota cuantitativa
de esa asimetría.

## 2. El certificado citado

**Teorema (continuación única para sistemas de Stokes linealizados; Saut–Temam, Fabre–Lebeau,
Fabre).** Sea Ω ⊂ Rⁿ abierto, acotado, conexo y regular, n ≥ 2, T > 0, y a^j_{kl}, b^j_{kl} ∈
L^∞_loc(Ω × (−T, T)). Sea (u, π) ∈ L²_loc(−T, T; H¹_loc(Ω))ⁿ × L²_loc(Ω × (−T, T)) solución de

    ∂_t u_j − Δu_j + a^j_{kl} ∂_k u_l + ∂_k(b^j_{kl} u_l) = ∂_j π,   div u = 0   en Ω × (−T, T).

Si u se anula en un abierto no vacío O ⊂ Ω × (−T, T), entonces u se anula en la componente
horizontal C(O) = {(x, t) ∈ Ω × (−T, T) : ∃x₀, (x₀, t) ∈ O}.

Fuente: C. Fabre, ESAIM: COCV 1 (1996) 267–302, Teorema 1.4, p. 269 (cotejado en el PDF de numdam,
`fuentes/fabre-1996-cocv.pdf`). Historia según la misma página: Saut y Temam con a ∈ C¹, b ∈ C²;
Fabre y Lebeau (Comm. PDE 21, 1996, 573–596) con a ∈ L^∞, b = 0; Fabre 1996 con b ∈ L^∞. Aquí los
coeficientes son C^∞ en compactos, así que basta la versión de Saut–Temam. Sin condiciones de
contorno ni regularidad temporal de los coeficientes; (−1, 0) → (−T, T) con t ↦ t + 1/2, T = 1/2;
Ω = B(1).

## 3. Prueba del Lema 1

**Paso 1: equivarianza.** Fijemos θ. Q_θ es una rotación propia que preserva B(1) y los compactos
de Q. Con G := R_θu y π_θ := π∘Q_θ^{−1}: ∂_kG_j = Q_{jm}Q_{kn}(∂_n u_m)∘Q_θ^{−1}, de donde
(G·∇)G = R_θ[(u·∇)u], ΔG = R_θ(Δu), ∇π_θ = R_θ(∇π), div G = 0. Luego (G, π_θ) resuelve (1.2) en Q
con fuerza R_θf y es suave en compactos de Q.

**Paso 2: la ecuación de la diferencia.** Como curl conmuta con rotaciones propias,
curl(f − R_θf) = 0 por (2.8). B(1) es estrellada: φ_θ(x, t) := ∫₀¹ x · (f − R_θf)(sx, t) ds es C^∞
en compactos de Q y ∇φ_θ = f − R_θf. Sea F := u − G. Restando las dos ecuaciones y usando
(u·∇)u − (G·∇)G = (u·∇)F + (F·∇)G,

    ∂_t F − ΔF + (u·∇)F + (F·∇)G = ∇Π,   div F = 0,   Π := φ_θ − π + π_θ,

con Π suave en compactos de Q. Como div F = 0, (F·∇)G_j = Σ_k ∂_k(G_j F_k), así que F resuelve el
sistema del certificado con

    a^j_{kl} = u_k δ_{jl},   b^j_{kl} = G_j δ_{kl},

coeficientes C^∞ en compactos de Q, y (F, Π) ∈ L²_loc H¹_loc × L²_loc con holgura.

**Paso 3: espesor temporal del núcleo (Baire).** w = u − Pu es continua en Q (u suave en compactos,
P promedia sobre un compacto). Para r > 0 sea S_r := {t ∈ (−1, 0) : w(·, t) ≡ 0 en B(r)}; es cerrado
en (−1, 0) por continuidad de w. Por (1.8), (−1, 0) = ∪_m S_{1/m}. Sea J ⊂ (−1, 0) un intervalo
compacto no degenerado. Por Baire en J, algún S_{1/m} ∩ J tiene interior no vacío en J: existe un
intervalo abierto I ⊂ J con w = 0 en B(1/m) × I. En B(ρ(t)) se tiene u = v, v es invariante por R_θ y
Q_θ preserva la bola, así que F = v − R_θv = 0 en O := B(1/m) × I, abierto no vacío.

**Paso 4: continuación única.** El teorema de §2 en Ω = B(1) da F = 0 en C(O) = B(1) × I. Haciendo
esto para todo J, la unión D de los intervalos I es densa en (−1, 0) y F = 0 en B(1) × D. Como F es
continua en Q, F ≡ 0 en Q: R_θu = u para todo θ. Promediando en θ, u = Pu. ∎

## 4. Prueba del Teorema 2 y de los corolarios

Por el Lema 1, u = v en Q: es (2.5) de CIV. A partir de ahí la prueba es la de CIV §2.2 palabra por
palabra: se promedia (1.2) sobre las rotaciones, lo que deja invariantes los términos de velocidad
y sustituye π y f por sus medias angulares; (u, π̄, f̄) es una solución débil adecuada axisimétrica
con ‖f̄‖_{C²} ≤ CM_f; (1.7) sobre v es (1.11) sobre u; el Teorema 1.3 de CIV, que solo usa (1.5) y
(1.11) (Remark 1.2(a)), hace regular a (0, 0). ∎

**Corolario 3.** Contrapositivo. Dado un cilindro B(R) × (−δ, 0) en el que valen (2.8), (1.5),
(1.7), (1.8), elegimos 0 < r < min{R, √δ} y restringimos a B(r) × (−r², 0), donde todas las hipótesis
se heredan por restricción. El reescalado de la nota 3 de CIV, u ↦ ru(r·, r²·), f ↦ r³f(r·, r²·),
lleva ese cilindro a Q; curl f_r = r⁴(curl f)(r·, r²·) y la rotación alrededor de z conmuta con la
dilatación, así que (2.8) se preserva; (1.8) se preserva con ρ̃(s) = min{ρ(r²s)/r, 1/2} > 0; (1.5) y
(1.7) con constantes cambiadas por potencias fijas de r. El Teorema 2 haría regular a (0, 0). ∎

**Corolario 4.** §A.6 de CIV establece la clase de solución y (1.5), y los Claims A.1–A.2 dan (1.8)
(con ρ(t) = c√(−t)) y (1.7), en B(R₀) × (−τ₀(c), 0); se aplica el Corolario 3. ∎

## 5. Observaciones

1. **Qué se cambia exactamente.** CIV usan (1.6) solo para obtener u(·, t) analítica (Kahane) y
   aplicar el teorema de identidad a F a tiempo fijo. Aquí el certificado acopla tiempos, y el
   espesor temporal necesario sale de (1.8) tal cual por Baire, sin regularidad de ρ. No hay
   hipótesis nuevas; (2.8) sustituye a (1.6). El Lema 1 aísla la aportación: solo usa la ecuación,
   la suavidad local, (1.8) y (2.8).
2. **(2.8) no es gratis.** En CIV es consecuencia de (1.6) + (1.8); aquí es hipótesis. Para OpenAI,
   el Corolario 4 dice que (2.8) falla cerca de la singularidad, condicionalmente a (A.13): una
   propiedad necesaria de la fuerza, comprobable contra la construcción (la fuerza es el residuo
   de un ansatz con pulsos no axisimétricos; no se ha verificado en el texto de OpenAI).
3. **Relación con el Teorema A.** Dos sacrificios de la misma prueba: el Teorema A dice qué
   regularidad de f está excluida en un punto singular (ninguna clase cuasianalítica, dado el Cor.
   2.3 de CIV); el Corolario 3 dice qué simetría de f está excluida. Ambos salen del mismo registro
   con dos certificados distintos del catálogo.
4. **Lo que no hace.** No sustituye la anulación exacta en el núcleo por pequeñez (Remark 2.4 de
   CIV): el certificado exige anulación en un abierto. Una versión con anulación de orden infinito
   en un punto y fuerza meramente suave necesitaría continuación única fuerte para el sistema
   linealizado; el resultado de Ignatova–Kukavica (J. Dyn. Diff. Eq. 25, 2013) para Navier–Stokes
   con fuerza no analítica requiere hipótesis de tipo Gevrey y condiciones adicionales, y no se
   aplica sin más. Queda abierto.
5. **Complemento con analiticidad.** Bajo (1.6), F_θ(·, t) es real analítica en la bola conexa B(1)
   (Cor. 2.2 de CIV) y una función analítica en un conexo que se anula de orden infinito en un punto
   es nula; luego con (1.6) la hipótesis (1.8) puede sustituirse por w(·, t) = O(|x|^N) en x = 0 para
   todo N, a cada t. Compatible con Remark 2.4, que solo excluye tasas algebraicas. Intercambio
   independiente del Lema 1.
6. **Novedad.** CIV no mencionan continuación única parabólica ni a Saut–Temam, Fabre–Lebeau o
   Fabre; sus frases indican que pensaron el paso a tiempo fijo. No se especula sobre el motivo. El
   contenido es una combinación de resultados clásicos (equivarianza, linealización, continuación
   única, Baire): un comentario breve que cierra una pregunta explícita de los autores, generaliza
   estrictamente su teorema principal y añade una obstrucción comprobable sobre la fuerza de
   OpenAI. La novedad bibliográfica no está comprobada más allá del texto de CIV.

## 6. Historial de revisión

- Ronda 1 (adversarial, propia): correcto; signo de Π; fórmula de φ_θ; atribución; (H2) superflua
  por Baire. Informe: `controles/informes/civ-corolario-revision-adversarial-1.md`.
- Ronda 2 (modelo de OpenAI, 27-09): favorable; simplificar el paso 2 con div F = 0; precisar el
  reescalado del Corolario 3; acotar la observación sobre Ignatova–Kukavica; no especular sobre
  los autores; separar el lema. Todo incorporado en v3.

## 7. Qué se hace con esto

Nota breve en LaTeX (`nota/nota-curl-invariancia.tex`) con el Lema 1, el Teorema 2, los Corolarios
3 y 4 y la observación 5; carta a CIV como respuesta a su Remark 2.5 (`nota/correo-CIV-2.md`).
Crédito a Claude Fable 5.1 (Anthropic); mención de las dos revisiones. Actualizar en la nota
cuasianalítica y en la web el punto "reemplazar cuasianaliticidad por invariancia rotacional de
curl f" de "abierto" a "resuelto, sujeto a revisión especializada".

## Adenda del 7-12-2026: prueba independiente

El 18-10-2026 Ingimarson, Kukavica y Xu publicaron arXiv:2610.25531, que prueba el mismo teorema por el
mismo camino (diferencia u − R_φ u, [Fabre, Teorema 1.4], Baire) y añade dos observaciones que esta nota
no tiene (basta una rotación de ángulo irracional; la analiticidad de CIV puede localizarse a una cáscara).
No citan esta nota, registrada en Zenodo el 28-09-2026; se lee como trabajo independiente. Cotejo en
`controles/informes/antecedentes-corolario-civ.md`.
