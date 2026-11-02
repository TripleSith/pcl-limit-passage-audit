# RI-2026: guía para la segunda verificación (humana)

Objetivo: que una persona con el PDF a la vista confirme, sin depender de los scripts, que el paso
(3.12) del preprint de M.-H. Ri (arXiv:2601.15685, p. 13) acota mal la suma. Tiempo estimado: 30 a
45 minutos. Material: el PDF (`controles/fuentes/ri-2026-arxiv-2601.15685.pdf`) y las páginas
renderizadas `controles/fuentes/ri-2026-p5.png`, `-p10.png`, `-p11.png`, `-p13.png`, `-p14.png`.

Estado previo: dos lectores en ciego (26-09) señalaron el paso; el integrador lo verificó con un
script agrupado (`ri_averaging_check.py`) y, el 27-09, con un segundo script por enumeración
directa (`ri_check_v2.py`) y con las imágenes del PDF. Lo que falta es tu lectura.

---

## Comprobación 1. Las definiciones (p. 5, p. 10, p. 11)

Lee y anota si coincide con lo siguiente:

- (2.2), p. 5: a(j) = log₂ j si j = i + 2^{2^k} con k ∈ ℕ, −k ≤ i ≤ k; a(j) = 1 en otro caso.
  Ventanas de a: [3, 5] (k = 1), [14, 18] (k = 2), [253, 259] (k = 3).
- (3.1), p. 8: b(j) = 2^{−j−1} Σ_{i=1}^{j} 2^i a(i). Valores: b(1) = 1/2, b(2) = 3/4,
  b(3) = (3 + 4 log₂ 3)/8 ≈ 1,1675.
- (3.5), p. 10: S(n) = {l ≤ n : −k + 2^{2^k} ≤ l ≤ 2^{2^k} + 2k para algún k}. Ventanas ampliadas:
  [3, 6], [14, 20], [253, 262].
- Lema 3.2, p. 10: |S(n)| ≤ (3 log₂log₂ n + 5) log₂log₂ n / 2. Es una cota del **número de índices
  diádicos** l en ventanas. Correcta.
- (3.8), p. 11: j₀(k) = ⌈log₂ k⌉ + 1 (techo). En p. 13 se repite: j₀(2k) = ⌈log₂ k⌉ + 2.

**Qué mirar:** que j₀ lleva techo y que S cuenta índices l, no valores de k.

## Comprobación 2. Sobre qué se suma en (3.11) (p. 13, primera mitad)

La cadena (3.11) termina en

    ‖∇u^{1/2}‖² + Σ_{n∈ℕ} (3n)^s ‖∇u_{n,n+1}‖² · Σ_{k=1}^{n} ( b(j₀(2k)) + b(j₀(2k+1)) ).

**Qué mirar:** la suma interior es sobre los **enteros** k = 1, …, n. No es una suma sobre índices
diádicos. Esto es lo que decide todo.

## Comprobación 3. El paso (3.12) (p. 13, segunda mitad)

El texto parte Σ_{k≤n} b(j₀(2k)) en dos: los k con j₀(2k) ∉ S(⌈log₂ n⌉ + 2) y los k con
j₀(2k) ∈ S(⌈log₂ n⌉ + 2). La primera parte se acota por 2n usando b ≤ 2 (Lema 3.1): correcto.
La segunda se acota por

    |S(⌈log₂ n⌉ + 2)| · max b(j₀(2k))  ≤  |S(⌈log₂ n⌉ + 2)| · log₂(⌈log₂ n⌉ + 2)  ≤ … ≤ n  (n ≥ n₀).

**Qué mirar:** el primer "≤" sustituye "suma sobre los k con j₀(2k) ∈ S" por "número de elementos
de S × máximo". Eso solo vale si **a cada l ∈ S le corresponde un único k**. Pero j₀(2k) = l para
todos los k con 2^{l−3} < k ≤ 2^{l−2}, es decir, 2^{l−3} valores de k por cada l. El número de
sumandos no es |S|, es Σ_{l∈S} 2^{l−3}, que para l ≈ log₂ n es una fracción fija de n.

## Comprobación 4. A mano, con n = 16

n = 16, ⌈log₂ n⌉ + 2 = 6, y 6 ∈ S (ventana ampliada [3, 6] de k = 1). Tabla de los 16 sumandos con
j₀(2k) = ⌈log₂ k⌉ + 2:

| k | j₀(2k) | b(j₀(2k)) | ¿j₀ ∈ S(6)? |
|---|---|---|---|
| 1 | 2 | 0,7500 | no |
| 2 | 3 | 1,1675 | sí |
| 3, 4 | 4 | 1,5837 | sí |
| 5, 6, 7, 8 | 5 | 1,9528 | sí |
| 9 … 16 | 6 | 1,4764 | sí |

Suma = 0,75 + 1,1675 + 2·1,5837 + 4·1,9528 + 8·1,4764 = 24,71; A(16) = 1,54.
La parte "dentro de S" tiene **15 sumandos**, no |S(6)| = 4. La cota del texto para esa parte sería
|S(6)| · max b = 4 · 1,9528 = 7,81, mientras la parte real vale 23,96. Con n = 16 la suma total aún
cabe en 3n = 48; el punto es que el número de sumandos crece como n, no como |S|.

## Comprobación 5. Por qué crece sin cota

Cuando ⌈log₂ n⌉ + 2 cae en una ventana ampliada [2^{2^m} − m, 2^{2^m} + 2m], los índices l cercanos
a log₂ n tienen b(l) ≈ log₂ l ≈ log₂log₂ n (Lema 3.1, (3.3)–(3.4)), y entre todos reúnen una
fracción fija de los n valores de k. Luego A(n) = (1/n) Σ_{k≤n} b(j₀(2k)) ≈ c · log₂log₂ n sobre
esos n, que existen para todo m (n ≈ 2^{2^{2^m}}). Valores exactos (lectura con techo):

| n | A(n) | ⌈log₂ n⌉ + 2 en ventana |
|---|---|---|
| 2^14 | 3,006 | sí (m = 2) |
| 2^16 | 3,710 | sí |
| 2^20 | 1,545 | no |
| 2^100 | 1,000 | no |
| 2^255 | 7,232 | sí (m = 3) |
| 2^257 | 7,761 | sí |
| 2^300 | 1,000 | no |

Con la lectura con parte entera los valores se desplazan una posición en p y el máximo es el mismo.
Las dos implementaciones (agrupada y por enumeración) coinciden a cuatro cifras en p ≤ 18.

## Comprobación 6. Que el paso se usa después (p. 14)

- (3.14): la suma sobre n ≥ n₀ lleva el factor 2·3^{s+1}, que viene de (3.12)–(3.13); c(n₀, s)
  "depende solo de n₀ y s".
- (3.15): todo se absorbe en C₂, "que depende solo de s y d".
- (3.29)–(3.30): la absorción en ν/2 usa que C₃ no depende de la frecuencia.

**Qué mirar:** si (3.12) no vale con constante universal, C₂ arrastra log₂log₂ n en los bloques de
las ventanas y la absorción de (3.29) no es uniforme; (3.30) no se cierra y con ella T = ∞.

## Comprobación 7. La prueba a mano de que ningún n₀ sirve

Toma J = 2^{2^m} y n = 2^{J−2}. Los k con 2^{J−3} < k ≤ 2^{J−2} son la mitad de los k ≤ n, y para
todos ellos j₀(2k) = ⌈log₂ k⌉ + 2 = J. Como todos los sumandos de (3.1) son positivos,
b(J) ≥ 2^{−J−1} · 2^J · a(J) = a(J)/2, y a(J) = log₂ J = 2^m porque J es el centro de su ventana.
Luego el promedio es ≥ ½ b(J) ≥ 2^{m−2}: 1, 2, 4 para m = 2, 3, 4. Los valores exactos son 3,006;
6,682; 14,359. Es la comprobación decisiva: (3.12) no falla "por un n₀ mal elegido", falla para
infinitos n con cota inferior que crece.

---

## Cómo reproducir los números

```bash
python controles/ri_check_v2.py
```

Imprime la tabla de n = 16 fila a fila, la enumeración directa hasta n = 2^18 con la descomposición
del texto (parte fuera de S, parte dentro de S y la cota |S|·max b que usa el texto), las lecturas
alternativas de j₀, el cálculo agrupado exacto para n hasta 2^397 y la familia n_m hasta m = 4.
(Versión del 27-09: corregido el término k = 1 en la función agrupada, señalado en una revisión externa.)

## Lo que la verificación NO establece

- No dice que el Teorema 1.1 sea falso: es el problema abierto.
- No dice que ningún peso a(j) haga funcionar el método; dice que con este peso y esta cuenta,
  (3.12) es falsa para infinitos n.
- No sustituye a la respuesta del autor: puede haber una lectura de (3.11)–(3.12) que no vemos.

## Si confirmas

La regla acordada: nota breve y neutral al autor, en forma de pregunta, con el cálculo adjunto.
Borrador en `nota/correo-ri.md`. No se publica nada en foros ni se comenta en público.
