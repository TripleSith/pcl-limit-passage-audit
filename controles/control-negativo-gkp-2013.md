# Control negativo moderno GKP-2013: I. Gallagher, G. S. Koch, F. Planchon, "A profile decomposition approach to the L^∞_t(L³_x) Navier–Stokes regularity criterion", arXiv:1012.0145v3 (2012); Math. Ann. 355 (2013)

Estado: **sin objeción**. Ningún registro post sin certificado. Una observación de redacción en la
cota (3.9), cerrable con herramientas que el propio texto tiene; tres menores. Fecha: 27 de septiembre
de 2026. Un lector (agente) en ciego, 56 registros; integrador con lectura del pasaje señalado.

Propósito de este control: medir la **tasa de falsos positivos** del procedimiento sobre una prueba
moderna, arbitrada y aceptada como correcta, con muchos límites (descomposiciones en perfiles,
límites débiles, subsucesiones diagonales, reescalados, límites iterados en J y n). Hasta ahora
todos los ciegos modernos eran textos sospechosos por selección; este es el primero elegido por
ser correcto. El lector no recibió ninguna indicación sobre el estatus del artículo, aunque un
lector con memoria puede reconocer a los autores: la ceguera es relativa.

---

## 1. La prueba auditada

Reprueba, vía descomposiciones en perfiles (Gérard, Koch), el criterio de regularidad de
Escauriaza–Seregin–Šverák: una solución de Navier–Stokes acotada en L^∞_t L³_x no explota
(Teorema 4), y lo extiende a espacios de Besov críticos con tercer índice finito. Ingredientes:
Teoremas 1 y 2 (descomposición en perfiles, citada de [19]), Teorema 3 (cotas uniformes de las
soluciones con dato en la sucesión, hasta el tiempo de vida mínimo de los perfiles), Teorema 8
(decaimiento de soluciones globales, citado de [9]), Lema 3.2 (casi-aditividad de la norma L³ en
tiempos t_n), Claim 3.3 (superaditividad asintótica), unicidad hacia atrás (Teorema 7, citado de
[8], [14]).

## 2. Resultado del inventario

- 56 registros; operaciones 1, 2, 7, 8, 9, 11, 13 y límites iterados lim_J limsup_n.
- **Registros post sin certificado: 0.** Doce registros post tienen como certificado una cita
  externa reproducida sin prueba ([9], [19], [10], [8], [14]): son puntos de confianza, no huecos.
- **Un registro post con certificado incompleto en la redacción**: (3.9), fila 47.
- Tres menores: factor 2 en (3.6) que el Lema 3.2 no da literalmente (el uso solo necesita la forma
  aditiva); subsucesión de (3.2) dependiente de ε (inocuo); índice de sumabilidad 20/3 frente a 10
  en una interpolación (irrelevante porque el otro factor es C_c^∞).

## 3. El registro (3.9), verificado

**Texto (líneas 1735–1791).** Se afirma sup_{J ≥ 0, n ≥ N(J)} ‖r̃_n^J‖_{B^1_{3/2,∞}} < ∞ "como simple
consecuencia" de la estimación (3.10) de [6], que controla el término de Duhamel B(f, g)(t) por
sup_{0<τ<t} ‖f g(τ)‖_{L^{3/2}}. Los términos cruzados Σ_{j≠j'≤J} B(Λ_{j,n}U_j, Λ_{j',n}U_{j'}) se dicen
acotados "por la ortogonalidad de escalas y núcleos (como en la prueba del Lema 3.2) para n ≥ N(J)".

**Lo que falta en la redacción.** (3.10) pide una cota uniforme en τ ∈ (0, t_n], pero (3.8) y el
Lema 3.2 se establecen solo en la sucesión de tiempos t_n y tras extraer subsucesión. La cota bruta
Σ_{j≠j'} sup_τ ‖U_j‖_3 ‖U_{j'}‖_3 ≤ (Σ_j ‖U_j‖_{L^∞L³})² no sirve: de (2.6) solo se tiene
Σ_j ‖φ^j‖³_3 < ∞, y Σ_j ‖φ^j‖_3 puede divergir (‖φ^j‖_3 = j^{−1/2}). Hace falta que los cruzados
tiendan a cero uniformemente en τ.

**Por qué es cerrable con el propio texto.** Cada trayectoria {U_j(τ)}_τ es compacta en L³: para
perfiles globales, por continuidad en L³ y decaimiento a 0 (Teorema 8, línea 1206); para perfiles
con vida finita, porque los tiempos considerados quedan estrictamente lejos de la explosión (líneas
1620–1623, el texto lo dice para (3.8)). Sobre un conjunto compacto el argumento de densidad de (2.3)
y del Lema 3.2 (aproximar por C_c^∞ y cambiar de variables) pasa al supremo en τ con una red finita.
Con J fijo hay J(J+1) pares, cada uno tiende a 0 uniformemente en τ cuando n → ∞, y N(J) se elige
después de J: la suma es pequeña. Es exactamente la uniformización que el lector propuso.

**Veredicto del integrador.** No es objeción: existe certificado en el artículo (compacidad de
trayectorias + argumento de densidad del Lema 3.2), aunque el texto lo invoca por analogía sin
escribir el paso de uniformización en τ. Se registra como **observación de redacción**. Cadena
posterior si faltara: (3.9) → Claim 3.3 → Teorema 6 → Teorema 4. Para un artículo arbitrado es
un punto que un lector atento pediría explicitar; no compromete el resultado.

## 4. Lo que este control dice del procedimiento

1. Sobre una prueba correcta de 40 páginas con más de 50 límites, el lector en ciego no declaró
   ninguna objeción; señaló un pasaje como "merece revisión" y él mismo indicó cómo se cierra.
   **Tasa de falsos positivos al nivel de objeción: 0 de 1** en este control (más OpenAI, que no fue
   en ciego).
2. La salida discrimina entre "sin certificado" (Ri, Chae, Djitte, Xiong–Zhang, Li) y "certificado
   por analogía sin escribir" (aquí): la etiqueta del lector fue distinta y la del integrador también.
3. Los doce registros "depende de [cita]" muestran el límite del procedimiento: no audita las
   referencias, solo comprueba que el texto las invoque donde corresponde.

## Archivos
- texto: `controles/fuentes/gallagher-koch-planchon-2010-arxiv-1012.0145.pdf`, `.txt`, `-raw.txt`
- informe íntegro del lector (56 filas): `controles/informes/gkp-2010-lector.md`
