# Auditoría ciega RI-2026: M.-H. Ri, "Global regularity for the Navier–Stokes equations with application to global solvability for the Euler equations", arXiv:2601.15685 (22-01-2026)

Estado: **objeción verificada por tres vías y probada analíticamente** (familia n_m con cota
inferior 2^{m−2}): dos implementaciones propias, cotejo sobre las páginas renderizadas del PDF, y
reproducción externa independiente desde las definiciones (modelo de OpenAI, 27-09). Dario revisó
la guía `RI-2026-verificacion-humana.md`; la nota al autor (`nota/correo-ri.md`) está lista para
enviar cuando él lo decida. Fecha: 26–27 de
septiembre de 2026.

Advertencia de método: la auditoría se hizo sin ninguna refutación previa (no existe ninguna
pública a esta fecha). Dos lectores por tramos, un integrador, y una verificación computacional
propia del integrador que no reutilizó los cálculos de los lectores.

---

## 1. La prueba auditada

**Teorema 1.1.** Toda solución débil de Leray–Hopf u de Navier–Stokes en R^d, d ≥ 3, con dato
u₀ ∈ H^s, s ≥ −1 + d/2, div u₀ = 0, cumple u ∈ L^∞(0,∞; H^s) ∩ L²(0,∞; H^{s+1}) con constante
dependiente solo de s e independiente de la viscosidad. Con la teoría de regularidad conocida, esto
daría solución fuerte global única: el problema de Clay en su forma A/B (caso no forzado).
**Teorema 4.2.** Por viscosidad evanescente, existencia global para Euler.

**Método declarado.** Un espacio "supercrítico" X₁ con peso logarítmico inverso a^{−1}(j) en
frecuencia, que coincide con Ḣ^{−1+d/2} salvo en ventanas dispersas de índices diádicos j alrededor
de 2^{2^k}; estimaciones de energía de las partes de alta frecuencia u_k con la norma X₁ como
factor; una "condición de promedio" que absorbe la pérdida logarítmica; y un reescalado que hace
pequeña la norma X₁ usando la dispersión de las ventanas.

Definiciones exactas (líneas 264–290, 659, 486–500, 586–600 del texto extraído):
- a(j) = log₂ j si j = i + 2^{2^k} para algún k ∈ N e i ∈ Z con −k ≤ i ≤ k; a(j) = 1 en otro caso. (2.2)
- b(j) = 2^{−j−1} Σ_{i=1}^{j} 2^i a(i). Lema 3.1: b(j) ≤ log₂ j en las ventanas ampliadas
  [2^{2^k} − k, 2^{2^k} + 2k], b(j) ≤ 2 fuera.
- j₀(k) = ⌈log₂ k⌉ + 1 (techo; (3.8), p. 11, cotejado en el PDF; en p. 13 el texto escribe j₀(2k) = ⌈log₂ k⌉ + 2).
- S(n) = {l ≤ n : −k + 2^{2^k} ≤ l ≤ 2^{2^k} + 2k para algún k}. Lema 3.2: |S(n)| ≤ (3 log₂log₂ n + 5) log₂log₂ n / 2.

---

## 2. Paso 0: preparación

- **Interfaz**: la desigualdad (3.30): ‖u(t)‖²_{Ḣ^σ} + ν∫‖∇u‖²_{Ḣ^σ} ≤ C(s)(‖u₀‖² + ‖u₀‖²_{Ḣ^σ}) para
  todo t < T con C(s) universal. De ella salen T = ∞ (Teorema 1.1) y el Teorema 4.2.
- **Conclusiones finales**: (a) acotación uniforme de la norma crítica; (b) T = ∞ por criterio de
  continuación; (c) toda solución de Leray–Hopf es la fuerte (unicidad débil–fuerte); (d) Euler global.
- **Objetos finitos**: cortes de frecuencia u^k, u_k, bloques u_{n,n+1}, y la solución suave en (0,T).
- **Modos de convergencia**: sumas sobre k ∈ N y sobre bloques; t → T; λ → ∞ (reescalado); ν → 0.
- **Estructuras distinguidas**: los índices diádicos en ventanas (donde el peso a^{−1} → 0), el tiempo
  de blow-up hipotético T, la viscosidad cero.

---

## 3. Inventario (resumen de 56 registros; tablas completas en los informes de tramo)

| Zona | Registros | Veredicto agregado |
|---|---|---|
| Definición de X₁ y Lema 2.1 (reescalado, pequeñez de ‖u_λ‖_{X₁}) | 1–19 del tramo 1 | Sólidos como enunciados; l₀ depende de la trayectoria en [0,T'] con T' < T |
| Cotas L^∞ por X₁, (3.6)–(3.7) | 24–29 del tramo 1 | Sólidos si los coeficientes son de baja frecuencia (texto corrupto en (3.6)); observación estructural: el factor b(j₀) reinserta el peso a(j) y cancela la ganancia del reescalado en la ventana |
| Estimación (3.9) y suma (3.10)–(3.11) | 1–3 del tramo 2 | Sólidos (Tonelli; constante C₁ sin ν) |
| **Condición de promedio (3.12)–(3.13)** | **4 del tramo 2; 8 del tramo 1** | **Objeción** (sección 4) |
| (3.14)–(3.18), absorción (3.29), desescalado (3.30) | 5–18 del tramo 2 | Sólidos condicionados a (3.12); (3.29) requiere que los términos absorbidos lleven ∇ (no verificable por extracción) |
| T = ∞ y unicidad débil–fuerte | 19 del tramo 2 | Depende de un criterio de continuación en d ≥ 4 apoyado en una referencia no publicada |
| Sección 4, ν → 0 | 20–27 del tramo 2 | Sólidos dado el Teorema 1.1 (Aubin–Lions, débil-*) |

Eslabón crítico único: (3.12)–(3.13), la afirmación "∃ n₀ ∀ n ≥ n₀: Σ_{k=1}^{n} b(j₀(2k)) ≤ 3n".

---

## 4. El registro crítico

**Ubicación**: página 13, ecuaciones (3.12)–(3.13), líneas 797–835 del texto extraído.

**Lo que dice el texto.** La suma Σ_{k≤n} b(j₀(2k)) se parte en dos: los k con j₀(2k) ∉ S(log₂ n + 2),
donde b ≤ 2 y la suma es ≤ 2n (correcto), y los k con j₀(2k) ∈ S(log₂ n + 2), que se acotan por

    |S(log₂ n + 2)| · max b(j₀(2k)) ≤ |S(log₂ n + 2)| · log₂(log₂ n + 2) ≤ … ≤ n   para n ≥ n₀.

**Forma de cuantificadores**: se afirma ∃ n₀ ∀ n ≥ n₀ (constante universal 3), y toda la prueba
posterior (3.14)–(3.30) la necesita en esa forma, porque el factor resultante multiplica el término
que la viscosidad tiene que absorber uniformemente en frecuencia.

**El fallo.** La cota "número de términos ≤ |S|" cuenta índices diádicos l, no valores de k. Pero
j₀(2k) = l para todos los k con 2^{l−3} < k ≤ 2^{l−2} (techo, según (3.8)): 2^{l−3} valores de k
por cada l. Cuando log₂ n + 2 cae en una ventana ampliada
[2^{2^m} − m, 2^{2^m} + 2m], los índices l cercanos a log₂ n reciben en conjunto una fracción fija de
los n valores de k, cada uno con peso b(l) ≈ log₂ l ≈ log₂ log₂ n. Por tanto

    (1/n) Σ_{k≤n} b(j₀(2k)) ≈ c · log₂ log₂ n   para infinitos n (n ≈ 2^{2^{2^m}} · 2^{i}, |i| ≤ 2m),

y no existe ningún n₀ a partir del cual la suma sea ≤ 3n.

**Verificación independiente** (`ri_averaging_check.py` con parte entera, `salida-ri-averaging.txt`;
`ri_check_v2.py` con techo y enumeración directa, `salida-ri-v2.txt`). Implementación de a, b, j₀, S
desde el texto; comprobación previa de que b reproduce los valores del Lema 3.1
(b(1) = 1/2, b(2) = 3/4, b(3) = (3 + 4 log₂ 3)/8) y no viola sus cotas en 2 ≤ j ≤ 400. Resultado,
con A(n) = (1/n) Σ_{k≤n} b(j₀(2k)):

| n | ⌈log₂ n⌉ + 2 en ventana | A(n), j₀ con techo (3.8) | A(n), j₀ con parte entera |
|---|---|---|---|
| 2^12 | sí (m = 2) | 1,711 | 1,018 |
| 2^14 | sí | 3,006 | 2,434 |
| 2^15 | sí | 3,419 | 3,006 |
| 2^16 | sí | 3,710 | 3,419 |
| 2^17 | sí | 3,106 | 3,710 |
| 2^20 | no | 1,545 | 1,902 |
| 2^100 | no | 1,000 | 1,000 |
| 2^255 | sí (m = 3) | 7,232 | 6,682 |
| 2^257 | sí | 7,761 | 7,564 |
| 2^258 | sí | 6,119 | 7,761 |
| 2^300 | no | 1,000 | 1,000 |

La afirmación "A(n) ≤ 3 para n ≥ n₀" falla ya en n = 2^14 y vuelve a fallar, con valor creciente, en
cada ventana siguiente (2^{252..260}, después 2^{65530..65550}, …). Las dos lecturas de j₀ dan el
mismo patrón desplazado una posición; las dos implementaciones coinciden a cuatro cifras en n ≤ 2^18. El crecimiento es exactamente log₂ log₂ n, que
es el factor que el método pretendía haber promediado.


**Prueba analítica (añadida el 27-09 tras una segunda opinión externa).** Sea J_m = 2^{2^m} y
n_m = 2^{J_m − 2}. Como j₀(2k) = ⌈log₂ k⌉ + 2, se tiene j₀(2k) = J_m exactamente para
2^{J_m − 3} < k ≤ 2^{J_m − 2}: la mitad de los k ≤ n_m. Y como todos los términos de (3.1) son
positivos, b(J_m) ≥ 2^{−J_m − 1} · 2^{J_m} a(J_m) = a(J_m)/2 = log₂(J_m)/2 = 2^{m−1} (J_m está en la
ventana de a con i = 0). Por tanto

    (1/n_m) Σ_{k ≤ n_m} b(j₀(2k)) ≥ ½ b(J_m) ≥ 2^{m−2} → ∞.

Ningún umbral n₀ hace válida (3.12). Verificado: A(n_m) = 1,271; 3,006; 6,682; 14,359 para
m = 1, 2, 3, 4 (`ri_check_v2.py`, cálculo agrupado exacto con pesos 2^{l−J−1}; para m = 4 no hay
enumeración posible, n_m = 2^{65534}). La objeción pasa de "contraejemplos numéricos" a "familia
infinita de contraejemplos con cota inferior explícita".

**Reproducción externa independiente (27-09).** Un modelo de OpenAI, a partir del PDF y sin
nuestro script, obtuvo 1,544227 (n = 16), 3,005959 (2^14), 3,710364 (2^16), 7,231979 (2^255),
7,760533 (2^257) y 14,359346 (n₄), coincidentes con los nuestros; señaló además que la función
agrupada de `ri_check_v2.py` omitía el término k = 1 (diferencia b(2)/n, sin efecto a tres
decimales), corregido.

**Certificado ausente.** Una cota Σ_{k≤n} k^s b(j₀(2k)) ≤ C n^{s+1} con C independiente de n. No la
proporciona ni el Lema 3.1 ni el Lema 3.2, que acotan cosas correctas (valores de b y número de
índices en ventanas) pero no la cantidad que (3.14) necesita.

---

## 5. Paso 2: ¿la propiedad perdida se usa después?

Sí, y de forma decisiva. Rastro:
1. (3.14) usa (3.12)–(3.13) para escribir Σ_k b(j₀(k)) k^s ‖∇u^{k/2}‖² ≤ c(n₀,s)‖∇u‖² + 2·3^{s+1} Σ_n n^{s+1}‖∇u_{n,n+1}‖², con c(n₀,s) "dependiente solo de n₀ y s".
2. (3.15) absorbe c(n₀,s) y 3^{s+1} en una constante C₂ "dependiente solo de s y d".
3. (3.29) absorbe C₃ ε ∫ ‖u_λ‖_{X₁}(…) en ν/2 ∫ ‖∇u_λ‖²_{Ḣ^σ}, con ε = ν/(4C₃) fijo. Esto exige que C₃ sea
   independiente de la frecuencia; si arrastra un factor log₂ log₂ n en los bloques de las ventanas,
   la absorción no es uniforme y la desigualdad (3.30) no se cierra.
4. (3.30) es la interfaz; T = ∞ y el Teorema 4.2 dependen de ella.

Etiqueta: **post**. La constante universal de (3.12) se invoca sobre el objeto límite (la suma
infinita en frecuencia y la solución en todo (0,T)). Certificado: ninguno. Veredicto: **objeción**.

Registro complementario (tramo 1, filas 14 y 27): la única ganancia de pequeñez del reescalado es el
factor a^{−1} ≈ 2^{−l} en la ventana k = l, y la cota L^∞ de u^k reinserta b(j₀) ≈ 2^l en esas mismas
frecuencias; el producto b(j₀(k))·‖u_λ‖_{X₁} está minorado por 2^{j₀(−1+d/2)}‖Δ_{j₀}u‖₂/2, una
cantidad invariante de escala. Es el mismo fenómeno visto desde el otro lado: la pérdida logarítmica
no se promedia, se reubica.

---

## 6. Veredicto (con los cuatro datos)

1. **Registro**: (3.12)–(3.13), p. 13.
2. **Propiedad**: acotación uniforme en n de (1/n) Σ_{k≤n} b(j₀(2k)) por la constante 3.
3. **Paso posterior que la invoca**: (3.14) → (3.15) → (3.29) → (3.30) → Teorema 1.1 → Teorema 4.2.
4. **Certificado ausente**: el argumento cuenta índices diádicos donde debe contar enteros k; la
   cantidad es no acotada (crece como log₂ log₂ n) sobre una subsucesión de n que cae en las ventanas
   donde precisamente vive el peso.

**Clasificación**: objeción. En el vocabulario del principio: la estructura distinguida son las
ventanas de frecuencia; la propiedad "el peso está promediado" vale para cada bloque fuera de ellas y
para los índices dentro de ellas contados una vez, y se pierde exactamente al sumar sobre los 2^{l−2}
enteros que cada índice de la ventana representa. Es la brecha ∀∃ / ∃∀ de la Fórmula 4: para cada
ventana existe una cota, no existe una cota para todas.

**Lo que este veredicto NO dice.** No dice que el Teorema 1.1 sea falso (es el problema de Clay
abierto), ni que no exista otro peso a(j) con el que el método funcione. Dice que la prueba, tal como
está escrita, tiene un paso falso en su eslabón central, y que ese paso se usa después.

**Puntos secundarios que un lector debería también verificar** (no necesarios para la objeción):
(3.6) tiene tres o cuatro términos (texto corrupto por extracción); (3.29) requiere que los términos
absorbidos lleven ∇; el criterio de continuación para d ≥ 4 se apoya en una referencia no publicada.

---

## 7. Modelo de entrada y salida

No hace falta uno separado: `ri_averaging_check.py` ya es el modelo. Entrada con certificado: fuera
de las ventanas, A(n) → 1 (el promedio funciona porque b ≤ 2). Entrada sin certificado: dentro de las
ventanas, A(n) ≈ log₂ log₂ n. La misma fórmula, con y sin la estructura distinguida activa.

---

## 8. Qué se hace con esto (regla acordada)

1. No comunicar fuera hasta la verificación humana (guía: `RI-2026-verificacion-humana.md`). El
   integrador ya cotejó en las páginas renderizadas (27-09) que la suma de (3.11) es sobre enteros k,
   que j₀ lleva techo y que (3.12) acota por |S|·max b.
2. Si se confirma, la comunicación correcta es una nota breve y neutral al autor (arXiv da su
   correo), con el cálculo adjunto, sin adjetivos: "la cota (3.12) parece contar índices diádicos en
   lugar de enteros k; con las definiciones (2.2), (3.1), (3.5) obtenemos (1/n)Σ b(j₀(2k)) ≈ log₂log₂ n
   sobre n ≈ 2^{2^{2^m}}; ¿hay una lectura de (3.12) que nos falte?". Esa formulación deja al autor la
   oportunidad de responder y es la que un revisor usaría.
3. Registrar el caso en la tabla de controles como "ciego, objeción verificada, sin refutación
   previa", que es el tipo de fila que faltaba.

---

## Archivos
- texto: `controles/fuentes/ri-2026-arxiv-2601.15685.pdf`, `ri-2026.txt`, `ri-2026-raw.txt`
- verificación: `controles/ri_averaging_check.py`, `salida-ri-averaging.txt` (agrupado, parte entera); `ri_check_v2.py`, `salida-ri-v2.txt` (enumeración directa, techo, familia n_m); `ri_check_v3_openai.py`, `salida-ri-v3-openai.txt` (script externo, modelo de OpenAI, 27-09: j₀ entero por bit_length, tres rutas con aserciones y una recurrencia A_p = (A_{p−1} + b(p+2))/2 que calcula A(2^p) en O(p); ejecutado aquí, coincide con el nuestro en todos los valores); páginas renderizadas `controles/fuentes/ri-2026-p{5,8,10,11,13,14}.png`; guía `RI-2026-verificacion-humana.md`; borrador de nota `nota/correo-ri.md`
- informes de tramo: en los registros de la sesión del 26-09-2026 (tramo 1: líneas 1–720; tramo 2: 700–1395)
