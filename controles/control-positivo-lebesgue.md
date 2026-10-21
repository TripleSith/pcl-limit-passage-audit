# Control positivo histórico 2: Lebesgue (1905), "las proyecciones de conjuntos borelianos son borelianas"

Aplicación del Procedimiento de Control de Límites a un enunciado falso con error conocido de tipo
"intercambio de una operación con un límite de conjuntos". Auditoría hecha sobre la estructura del
argumento de Lebesgue antes de consultar la refutación de Suslin; la refutación se usa después solo
para comprobar la coincidencia. Fecha: 26 de septiembre de 2026.

---

## 1. La prueba auditada

**Enunciado (Lebesgue, *Sur les fonctions représentables analytiquement*, J. Math. Pures Appl. 1905).**
La proyección sobre la recta de un conjunto boreliano del plano es un conjunto boreliano.

**Argumento, en esquema.** Los borelianos del plano se generan a partir de los abiertos por uniones
numerables e intersecciones numerables, iteradas transfinitamente. Se procede por inducción sobre
esa jerarquía:
- La proyección de un abierto es un abierto (verdadero).
- La proyección conmuta con uniones numerables: π(∪ A_n) = ∪ π(A_n) (verdadero).
- La proyección conmuta con intersecciones numerables decrecientes: π(∩ A_n) = ∩ π(A_n) (afirmado).
- Luego la clase de conjuntos cuya proyección es boreliana contiene a los abiertos y es cerrada por
  las dos operaciones, y por tanto contiene a todos los borelianos.

**Refutación (Suslin, 1916–1917).** Existen borelianos del plano cuya proyección no es boreliana.
Esas proyecciones son los conjuntos analíticos, y su estudio fundó la teoría descriptiva de
conjuntos. Lebesgue reconoció el error en el prefacio al libro de Lusin (1930): "una demostración
simple, corta, pero falsa; un error fecundo".

---

## 2. Paso 0: preparación

- **Interfaz**: la afirmación de que la clase C = {A : π(A) es boreliano} es cerrada por uniones e
  intersecciones numerables.
- **Conclusión final**: todo boreliano está en C.
- **Objetos finitos X_N**: las intersecciones finitas ∩_{n≤N} A_n de una sucesión decreciente de
  conjuntos de C.
- **Objeto límite**: ∩_{n} A_n.
- **Modo de convergencia τ**: límite de conjuntos decrecientes (intersección numerable).
- **Estructura distinguida S_n**: para cada x de la recta, la fibra vertical {y : (x,y) ∈ A_n} y su
  "testigo" y_n(x). El testigo es lo que la proyección olvida: π solo registra si la fibra es no vacía.

---

## 3. Paso 1: inventario de registros

| # | Pasaje | Operación (tabla de 13) | Modo τ | Estructura | Propiedad P | Justificación textual | Uniformidad | pre / post | Certificado | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | "π(abierto) es abierto" | ninguna | — | — | apertura | π es abierta | no aplica | pre | topología elemental | sólido |
| 2 | "π(∪ A_n) = ∪ π(A_n)" | 7 (intercambio con unión numerable) | unión creciente | fibras | x ∈ π(∪A_n) ⟺ ∃n: x ∈ π(A_n) | existencial conmuta con unión | ∃n ∃y ⟺ ∃y ∃n: dos existenciales conmutan | pre | lógica: ∃∃ conmuta | sólido |
| 3 | "π(∩ A_n) = ∩ π(A_n)" para A_n decreciente | 7 (intercambio con intersección numerable) | intersección decreciente | fibras y sus testigos y_n(x) | x ∈ ∩π(A_n) ⟹ x ∈ π(∩A_n), es decir: si para cada n hay un testigo y_n con (x,y_n) ∈ A_n, entonces hay un testigo común y con (x,y) ∈ A_n para todo n | "por inducción" (no se justifica) | **∀n ∃y_n** (disponible) frente a **∃y ∀n** (necesario) | **post** | **ninguno** | **objeción** |
| 4 | "luego C contiene a todos los borelianos" | inducción transfinita | — | — | cierre de C | registros 2 y 3 | depende de 3 | post | depende de 3 | rota si 3 falla |

---

## 4. Pasos 2 y 3: etiquetado y certificados

La propiedad en juego en el registro 3 es "x tiene un testigo en la fibra". Tiene dos formas que la
proyección no distingue:

- **P_n**: para cada n existe un testigo y_n con (x, y_n) ∈ A_n. Forma lógica **∀n ∃y**. Es lo que da
  x ∈ ∩ π(A_n). Vale para los objetos finitos: **pre**.
- **P_∞**: existe un testigo y común a todos los n. Forma lógica **∃y ∀n**. Es lo que exige
  x ∈ π(∩ A_n). Se invoca sobre el objeto límite: **post**.

El argumento pasa de ∀n ∃y a ∃y ∀n sin certificado. Es la Fórmula 4 del procedimiento (la brecha de
cuantificadores) en su forma más desnuda: no aparece ninguna constante ni ninguna derivada, solo el
orden de dos cuantificadores.

Contraste con el registro 2, que sí es sólido: para la unión, x ∈ π(∪A_n) ⟺ ∃n ∃y, y dos
existenciales conmutan siempre. Para la intersección se necesita conmutar ∀n con ∃y, y eso no es
gratis. El procedimiento distingue los dos casos por la forma de los cuantificadores, sin necesidad
de conocer ningún contraejemplo.

---

## 5. Paso 4: el eslabón crítico

Registro 3 es un eslabón crítico: afirma "existe un testigo válido para toda la familia infinita
{A_n}". Auditado aparte: la única hipótesis es que cada A_n está en C y que la sucesión es
decreciente. Ninguna de las dos impide que los testigos y_n(x) "escapen" cuando n crece (por ejemplo
a infinito, o a un punto que ya no está en la fibra). Sin una hipótesis que los confine, no hay
testigo común.

**Certificado que faltaría**: compacidad de las fibras (o de los A_n). Si las fibras {y : (x,y) ∈ A_n}
son compactas y decrecientes, y ninguna es vacía, su intersección es no vacía (propiedad de la
intersección finita), y entonces sí ∃y ∀n. Éste es exactamente el teorema verdadero que sobrevive:
la proyección de una intersección decreciente de compactos es la intersección de las proyecciones.

---

## 6. Paso 5: veredicto

**Objeción**, con los cuatro datos:

1. **Registro**: #3, la conmutación π(∩A_n) = ∩π(A_n).
2. **Propiedad**: existencia de un testigo común en la fibra (∃y ∀n).
3. **Paso posterior que la invoca**: el cierre de C bajo intersecciones numerables, y con él toda la
   inducción del registro 4.
4. **Certificado ausente**: nada confina los testigos; falta compacidad de las fibras.

Clasificación: **pérdida puntuada**. El testigo y_n(x) es la estructura que la proyección no ve (peso
nulo en τ: la proyección solo registra "fibra no vacía"), y ningún mecanismo lo lleva al límite.

---

## 7. Comprobación contra la refutación conocida

Consultada después de la auditoría: la literatura describe el error de Lebesgue exactamente como
"la suposición errónea de que la proyección conmuta con el límite de una sucesión decreciente de
conjuntos" (Encyclopedia of Mathematics, "Suslin theorem"; Kechris, *Classical Descriptive Set
Theory*, §14 y notas históricas). Coincide con el registro 3. El teorema verdadero que sobrevive
(proyecciones de intersecciones decrecientes de compactos, o más generalmente el teorema de Suslin
de que los borelianos son exactamente los analíticos con complemento analítico) es el que el
certificado de compacidad señala.

Contraejemplo mínimo, para el registro 3 solo: A_n = {(x,y) : 0 ≤ x ≤ 1, y ≥ n x}. Es decreciente,
cada A_n es cerrado, π(A_n) = [0,1] para todo n, luego ∩π(A_n) = [0,1]; pero ∩A_n = {(0,y) : y ≥ 0} y
π(∩A_n) = {0}. Los testigos y_n = n x escapan a infinito para todo x > 0; solo x = 0 tiene un testigo
que no escapa. (Este contraejemplo refuta la conmutación, no la conclusión sobre borelianos; para
eso hace falta Suslin.)

---

## 8. Paso 7: modelo de entrada y salida

Script: `lebesgue_suslin.py`. Salida: `salida-lebesgue.txt`.

**Entrada A, con certificado**: A_n = {0 ≤ x ≤ 1, n x ≤ y ≤ M}, fibras compactas.
π(∩_{n≤N} A_n) = [0, M/N] y ∩_{n≤N} π(A_n) = [0, M/N] para todo N; en el límite ambos son {0}. Iguales.

**Entrada B, sin certificado**: A_n = {0 ≤ x ≤ 1, y ≥ n x}, fibras no acotadas.
Para todo N finito, π(∩_{n≤N} A_n) = [0,1] y ∩_{n≤N} π(A_n) = [0,1]: medidas 1 y 1. En el límite,
π(∩A_n) = {0} (medida 0) y ∩π(A_n) = [0,1] (medida 1).

| | Entrada A (fibras compactas) | Entrada B (fibras no acotadas) |
|---|---|---|
| A cada N finito | iguales | iguales |
| En el límite | iguales ({0} y {0}) | distintos ({0} y [0,1]) |
| Medida de la discrepancia | 0 | 1 |

Las dos entradas coinciden en todo lo finito y difieren exactamente en el paso al límite, y la
diferencia es la máxima posible (medida 1 contra 0). El origen x = 0 es el único punto cuyo testigo
no escapa: es la semirrecta otra vez, con la proyección haciendo de promedio.

---

## 9. Qué demuestra este control

1. El procedimiento marca la fila correcta (registro 3) y absuelve la fila vecina (registro 2), que
   tiene la misma forma superficial pero cuantificadores conmutables. La discriminación sale del
   test de cuantificadores, no del contraejemplo.
2. El certificado que pide, compacidad de las fibras, es exactamente la hipótesis del teorema
   verdadero.
3. Extiende el catálogo: la operación 7 (intercambio con un límite) cubre también límites de
   conjuntos, y la "estructura distinguida" puede ser un testigo existencial, no solo un punto.
4. Es el error de tipo límite más corto que existe: dos cuantificadores en el orden equivocado.
   Sirve como ejemplo canónico junto a Cauchy 1821.

---

## Referencias
- H. Lebesgue, *Sur les fonctions représentables analytiquement*, J. Math. Pures Appl. (6) 1 (1905)
  139–216.
- M. Suslin, *Sur une définition des ensembles mesurables B sans nombres transfinis*, C. R. Acad. Sci.
  Paris 164 (1917) 88–91.
- N. Lusin, *Leçons sur les ensembles analytiques et leurs applications*, Gauthier-Villars, 1930
  (prefacio de Lebesgue).
- A. S. Kechris, *Classical Descriptive Set Theory*, Springer, 1995, §14 y notas.
- Encyclopedia of Mathematics, "Suslin theorem"; "Analytic set".
