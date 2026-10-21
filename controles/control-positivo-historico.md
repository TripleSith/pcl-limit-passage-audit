# Control positivo histórico: el "teorema" de Cauchy de 1821 y el contraejemplo de Abel

Aplicación del Procedimiento de Control de Límites (PCL) a un enunciado con error conocido de tipo
límite. Objetivo: comprobar que el procedimiento marca el error, dice dónde está y qué certificado
falta, sin conocer de antemano la respuesta. Fecha: 26 de septiembre de 2026.

---

## 1. La prueba auditada

**Enunciado (Cauchy, *Cours d'analyse*, 1821, capítulo VI, teorema I).** Si los términos de una serie
son funciones continuas de una variable x en un entorno de un valor, y la serie converge allí, su
suma es una función continua de x en ese entorno.

**Argumento de Cauchy, en esquema.** Sea S_N(x) la suma parcial y R_N(x) = S(x) − S_N(x) el resto.
S_N es continua por ser suma finita de continuas. Para x' cercano a x,
S(x') − S(x) = [S_N(x') − S_N(x)] + [R_N(x') − R_N(x)]. El primer corchete es pequeño por continuidad
de S_N; el segundo es pequeño porque la serie converge y el resto es "tan pequeño como se quiera"
tomando N grande. Luego S es continua.

**Contraejemplo (Abel, 1826, nota al pie en su trabajo sobre la serie binomial).**
    f(x) = Σ_{n≥1} (−1)^{n+1} sin(nx)/n = x/2  para −π < x < π,
extendida periódicamente. Cada término es continuo, la serie converge en todo x, y la suma salta en
x = π de +π/2 a −π/2 (y vale 0 en el punto). El enunciado es falso.

---

## 2. Paso 0: preparación

- **Interfaz**: la identidad S(x') − S(x) = [S_N(x') − S_N(x)] + [R_N(x') − R_N(x)].
- **Conclusión final**: S continua en x.
- **Objetos finitos X_N**: las sumas parciales S_N.
- **Objeto límite**: la suma S.
- **Modo de convergencia τ**: convergencia en cada punto (la única hipótesis del enunciado).
- **Estructura distinguida S_N**: el punto x donde se evalúa la continuidad, y el entorno |x' − x| < δ.

---

## 3. Paso 1: inventario de registros

| # | Pasaje | Operación (tabla de 13) | Modo τ | Estructura | Propiedad P | Justificación textual | Uniformidad | pre / post | Certificado | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | "S_N es continua" | ninguna (suma finita) | — | punto x | continuidad de S_N | suma finita de continuas | no aplica | pre | trivial | sólido |
| 2 | "R_N(x) es tan pequeño como se quiera para N grande" | 1 (límite en N) | puntual | punto x | \|R_N(x)\| < ε | la serie converge en x | ∀x ∀ε ∃N(x,ε) | pre | definición de convergencia | sólido |
| 3 | "R_N(x') es tan pequeño como se quiera, para el mismo N, para todo x' cercano a x" | 1 + 3 (límite en N y en x' a la vez) | puntual | entorno de x | \|R_N(x')\| < ε para todo x' con \|x'−x\| < δ | "porque la serie converge" | necesita ∀ε ∃N ∀x' | **post** | **ninguno** | **objeción** |
| 4 | "luego S es continua" | conclusión | — | punto x | continuidad de S | los dos corchetes son pequeños | depende de 3 | post | depende de 3 | rota si 3 falla |

---

## 4. Pasos 2 y 3: etiquetado y certificados

La propiedad en juego es "el resto es pequeño". Tiene dos versiones que el texto de Cauchy no
distingue:

- **P_puntual**: para cada x' fijo, R_N(x') → 0. Forma lógica: **∀x' ∀ε ∃N**. Es la hipótesis del
  enunciado (convergencia en cada punto). Vale, y se usa sobre los objetos finitos: **pre**.
- **P_uniforme**: existe un N que hace pequeño el resto en todo el entorno a la vez. Forma lógica:
  **∀ε ∃N ∀x'**. Es lo que el registro 3 necesita, porque el N se elige antes de mover x'. Se invoca
  sobre el comportamiento del límite en todo un entorno: **post**.

El argumento pasa de P_puntual a P_uniforme sin certificado. Es exactamente la brecha de
cuantificadores de la Fórmula 4 del procedimiento: se tiene "para cada punto existe N" y se usa
"existe N para todos los puntos".

---

## 5. Paso 4: el eslabón crítico

Registro 3 es un eslabón crítico por definición: afirma "existe N válido para toda la familia
infinita de puntos x' del entorno". Auditado aparte: no hay ningún lema que lo sostenga; la única
hipótesis disponible es la convergencia puntual, que no lo implica. El contraejemplo de Abel lo
confirma: para su serie, dado ε < π/2, no existe N que haga |R_N(x')| < ε para todo x' cercano a π,
porque S_N(π) = 0 para todo N mientras que f(x') → π/2 cuando x' → π⁻.

---

## 6. Paso 5: veredicto

**Objeción**, con los cuatro datos obligatorios:

1. **Registro**: #3, el paso "R_N(x') es pequeño para el mismo N en todo el entorno".
2. **Propiedad**: pequeñez uniforme del resto en un entorno (∀ε ∃N ∀x').
3. **Paso posterior que la invoca**: la conclusión #4, continuidad de S, que necesita acotar
   R_N(x') − R_N(x) con un N fijo mientras x' varía.
4. **Certificado ausente**: ninguna hipótesis del enunciado da uniformidad; la convergencia puntual
   no la implica.

Clasificación en el vocabulario del procedimiento: **pérdida puntuada**. La propiedad "el resto es
pequeño" vale en cada punto (estructura de peso nulo en la topología puntual), y ningún certificado la
lleva a un entorno fijo.

---

## 7. La corrección histórica es exactamente el certificado que falta

- **Seidel (1847)** y **Stokes (1847)**, independientemente, aislaron el fenómeno: cerca del punto de
  discontinuidad la convergencia es "arbitrariamente lenta", es decir, el N necesario depende del
  punto y no está acotado.
- **Weierstrass** (lecciones de 1841, difundidas desde 1861) definió la **convergencia uniforme**:
  ∀ε ∃N ∀x'. Con ella, el registro 3 tiene certificado y el teorema es verdadero: el límite uniforme de
  funciones continuas es continuo.
- **El propio Cauchy (1853)**, en una nota en los *Comptes Rendus*, corrigió su enunciado añadiendo
  una condición equivalente a la convergencia uniforme.

El certificado que el procedimiento pide es, palabra por palabra, la noción que la historia tuvo que
inventar para arreglar el teorema. El criterio M de Weierstrass (|términos| ≤ M_n con Σ M_n < ∞) es la
forma más usada de obtenerlo.

---

## 8. Paso 7: modelo de entrada y salida

Script: `cauchy_abel.py`. Salida: `salida-cauchy-abel.txt`. Se miden tres cosas en la estructura
distinguida x = π: la convergencia en un punto fijo (lo que Cauchy usaba), el supremo del error (lo
que el certificado exige) y la trayectoria diagonal x_N = π − π/N (el punto "recuerda" a N).

**Entrada A, con certificado**: g(x) = Σ sin(nx)/n². Criterio M con M_n = 1/n². Límite continuo.

| N | S_N(π − 0,1) | sup \|S_N − g\| | S_N(π − π/N) |
|---|---|---|---|
| 10 | 0,06535 | 0,05494 | 0,21724 |
| 200 | 0,06926 | 0,00128 | 0,01089 |
| 5000 | 0,06927 | 0,00000 | 0,00044 |

El supremo tiende a cero; la diagonal tiende a g(π) = 0. Continuidad conservada.

**Entrada B, sin certificado**: la serie de Abel. Converge en cada punto y no uniformemente.

| N | S_N(π − 0,1) | sup \|S_N − f\| | S_N(π − π/N) | S_N(π) |
|---|---|---|---|---|
| 10 | 0,93791 | 1,56667 | 1,69224 | 0 |
| 200 | 1,50054 | 1,56686 | 1,84408 | 0 |
| 5000 | 1,52252 | 1,56687 | 1,85162 | 0 |

Lectura:
- **Punto fijo**: S_N(π − 0,1) → f(π − 0,1) = 1,52080. La convergencia puntual es real. Es lo único
  que Cauchy tenía, y es verdad.
- **Supremo**: no tiende a cero; se queda en π/2 = 1,57080. Porque S_N(π) = 0 para todo N, f(π⁻) = π/2
  y S_N es continua: siempre hay un punto junto al salto donde el error es casi π/2. Éste es el
  certificado que falta, medido.
- **Diagonal**: S_N(π − π/N) → Si(π) = 1,85194, que es MAYOR que el valor límite π/2. Es el fenómeno
  de Gibbs: el sobrepaso de 0,28114 no desaparece, solo se estrecha. Es la versión de la semirrecta
  en este problema: en cada punto fijo el origen "pesa cero" y todo converge; en la trayectoria que
  sigue al salto, el punto recuerda a N y el límite es otro.
- **El punto mismo**: S_N(π) = 0 para todo N, mientras que los vecinos tienden a ±π/2. Grado del
  origen = 1, grado medio → 2.

Las dos entradas son idénticas en todo (términos continuos, convergencia en cada punto) salvo en el
certificado. La salida difiere exactamente en lo que el procedimiento predice: la propiedad post
(continuidad del límite) sobrevive en A y se pierde en B.

---

## 9. Qué demuestra este control

1. El procedimiento marca el error de Cauchy en la fila correcta, con los cuatro datos, sin usar el
   contraejemplo: la objeción sale del test de cuantificadores aplicado al registro 3. El
   contraejemplo solo confirma.
2. El certificado que pide coincide con la noción (convergencia uniforme) que la matemática tardó
   26 años en formular.
3. El modelo de entrada y salida discrimina: misma construcción, con y sin certificado, salida
   distinta en la magnitud que el certificado controla.

Junto con el control negativo (la prueba de OpenAI, sin objeciones), esto da las dos mitades de la
evidencia que un lector escéptico pide: el procedimiento no dice "todo bien" siempre, y cuando dice
"objeción" señala una que la historia ya validó.

---

## Referencias
- A.-L. Cauchy, *Cours d'analyse de l'École Royale Polytechnique*, 1821, cap. VI, §1, teorema I.
- N. H. Abel, *Untersuchungen über die Reihe 1 + (m/1)x + …*, J. reine angew. Math. 1 (1826), nota
  al pie con el contraejemplo Σ (−1)^{n+1} sin(nx)/n.
- P. L. Seidel, *Note über eine Eigenschaft der Reihen, welche discontinuirliche Functionen
  darstellen*, Abh. Bayer. Akad. Wiss. (1847).
- G. G. Stokes, *On the critical values of the sums of periodic series*, Trans. Cambridge Philos. Soc.
  8 (1847).
- A.-L. Cauchy, *Note sur les séries convergentes dont les divers termes sont des fonctions continues
  d'une variable réelle ou imaginaire, entre des limites données*, C. R. Acad. Sci. Paris 36 (1853).
- K. Weierstrass, lecciones de 1841 (publicadas en *Mathematische Werke*, I, 1894); difusión de la
  convergencia uniforme en sus cursos desde 1861.
- Fenómeno de Gibbs: H. Wilbraham (1848), J. W. Gibbs (1899); Si(π) ≈ 1,851937.
