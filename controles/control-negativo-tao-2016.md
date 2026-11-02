# Control negativo moderno TAO-2016: T. Tao, "Finite time blowup for an averaged three-dimensional Navier–Stokes equation", arXiv:1402.0290v3 (2015); J. Amer. Math. Soc. 29 (2016)

Estado: **sin objeción**. Cero registros post sin certificado en las operaciones de límite. Tres
observaciones de redacción en la maquinaria inductiva de EDO de la sección 6, una de ellas una
inconsistencia de constantes verificada en el PDF ((6.108) frente a (6.117)), cerrable con el
propio texto. Fecha: 27 de septiembre de 2026. Dos lectores (agentes) en ciego por tramos
(1–2400: 50 registros; 2300–4642: 58 registros); integrador con cotejo en el PDF del registro
principal.

Propósito: segundo negativo moderno para la tasa de falsos positivos, elegido por ser una prueba
larga (72 páginas), arbitrada, con muchos límites, y de tema adyacente al manuscrito de OpenAI
(explosión en tiempo finito para una ecuación de Navier–Stokes promediada). Los lectores no
recibieron información sobre el estatus del artículo; el autor es reconocible, la ceguera es
relativa. Se auditó la versión 3 de arXiv; la versión publicada en JAMS no se cotejó.

---

## 1. La prueba auditada

Teorema 1.5: existe un operador bilineal B̃, promedio de B (el operador de Navier–Stokes), que
conserva la energía y cumple las mismas estimaciones, tal que la ecuación promediada explota en
tiempo finito. Estructura: §3 (B̃ como promedio de B con símbolo no degenerado, Teorema 3.2),
§4 (reducción a un sistema infinito de EDO por Lema 4.1, Teorema 4.2), §5 (circuitos: bomba,
amplificador, rotor; Teorema 5.3), §6 (cadena infinita de circuitos, reescalado, inducción en N
con jerarquía 1 ≪ ε₀⁻¹ ≪ K ≪ ε⁻¹ ≪ n₀; Proposiciones 6.3–6.17).

## 2. Resultado del inventario

**Tramo 1 (50 registros).** Ningún hueco. Dos notas de redacción: (#29) la localización de los
símbolos m_{j,ω} a bolas de radio O(ε₀³) es correcta solo en la variable rotada y bajo (3.13);
(#43) la sumabilidad de Σ_{n<n₀} E_{i,n} hacia n → −∞ no sale de (4.7), que da solo acotación,
sino de la ortogonalidad Σ E_{i,n} = ½‖u‖²_{L²} ya establecida. Certificados que cierran la
cadena: el cálculo explícito de no degeneración (3.24) (los ocho valores −1, −1 ± √2 son no nulos,
recomputado por el lector), Plancherel + C⁰_t H¹⁰ para (4.6)–(4.7), Grönwall para (4.13). Una
errata: "|S| = 7m³" (línea 1802) con |S| = 4.

**Tramo 2 (58 registros).** Las operaciones de límite (serie geométrica de tiempos, envío N → ∞,
reducción de infinitas condiciones a finitas por (6.44), uniformidad en N de las constantes
reescaladas, límite distribucional η → 0) están certificadas. Tres registros "merece revisión,
cerrable" en la inducción:

| # | Ubicación | Qué se afirma | Qué falta en la redacción | Cierre propuesto por el lector | Estado |
|---|---|---|---|---|---|
| 35 | (6.108) vs (6.117), pp. 63–65 | La hipótesis inductiva (6.108) |c₁(τ₁)| ≤ 10⁻⁵ exp(−K¹⁰) ε² μ₁ se obtiene de la Prop. 6.13 | La Prop. 6.13 da (6.117) |c₁| ≲ K^{−1/4} exp(−K¹⁰/2) ε², y (6.123) da ε² exp(−3K¹⁰/4)/(1+t²): ninguna implica exp(−K¹⁰) para ningún K | Relajar exp(−K¹⁰) a exp(−K¹⁰/2) en (6.17), (6.37), (6.56), (6.71), (6.108); el único uso posterior, (6.148), ya está escrito con exponente −1/4 | **Verificado en el PDF** (ver §3) |
| 51 | Prop. 6.17, líneas 4340–4346 | Grönwall con coeficiente a₀ de signo oscilante controla E* | Solo se acota el término homogéneo; el término fuente necesita ∫_s^t a₀ ≥ −O(K⁻⁹) también para tc ≤ s ≤ t | Integración por partes con (6.132), (6.166), (6.181) | Señalado por el lector; no verificado de forma independiente |
| 39 | Prop. 6.13, cotas para t ≤ 0 (6.123) | Cotas puntuales uniformes en N hacia el pasado profundo | El término disipativo decae solo como (1+|t|)^{−1/2}; la cota puntual no es uniforme en N | Partir el pasado en |t| ≤ T_ε (ecuación) y |t| > T_ε (energía (6.66) + (6.51), serie geométrica) | Señalado por el lector; no verificado de forma independiente |

Menores: constante O(K⁻⁹⁰) que debería ser O(K⁻⁹) en la derivación de (5.34) integrada; K⁻²⁰
frente a K⁻¹⁵ en (6.119); "if K is small enough" por "large" (línea 3895); un tope t ≤ 2 que
falta en el enunciado (5.21). Afirmaciones sin certificado y sin uso: versión exógena del teorema,
Remark 5.2, "it is option (6.102) which actually occurs".

## 3. El registro principal, cotejado en el PDF (páginas 63, 64, 65, 68)

- Página 63, Proposición 6.12, (6.108): |c₁(τ₁)| ≤ 10⁻⁵ exp(−K¹⁰) ε² μ₁. Confirmado.
- Página 64, Proposición 6.13, (6.117): |c₁(t)| ≲ K^{−1/4} exp(−K¹⁰/2) ε². Confirmado.
- Página 65: "(6.116), (6.117), (6.118) now follow from (6.123), (6.124), (6.125)", con (6.123)
  |c₁(t)| ≲ ε² exp(−3K^{−10}/4)/(1 + |t|²), donde el exponente lleva K^{−10} (errata evidente por
  K¹⁰). Confirmado.
- Página 67, línea 3992: "Proposition 6.12 follows from Proposition 6.15 and Proposition 6.13 once
  we set μ₁ := a₁(τ₁)". La Proposición 6.15 no vuelve a acotar c₁: (6.108) debe salir de (6.117).
- Comparación: K^{−1/4} exp(−K¹⁰/2) > 10⁻⁵ exp(−K¹⁰) para todo K ≥ 1 (el cociente es
  10⁵ K^{−1/4} exp(K¹⁰/2) → ∞). Las otras dos, (6.107) desde (6.116) y (6.109) desde (6.118), sí
  cierran con K y n₀ grandes.
- Página 68, (6.148): |c₀(t)| ≲ ε² exp(K¹⁰(−1/4 + 10⁻⁵ t + t²/2 + O(K⁻¹))). Es el único uso
  posterior de (6.56) y está escrito con un exponente inicial −1/4, más débil que el −1 que daría
  (6.56) tal cual: la cadena posterior no necesita exp(−K¹⁰).

**Veredicto del integrador.** Inconsistencia de constantes en el texto impreso: el paso inductivo
entrega exp(−K¹⁰/2) y la hipótesis pide exp(−K¹⁰). No es objeción: el certificado existe en el
propio texto (la cadena solo usa el exponente −1/4 de (6.148)), y el cierre es sustituir la
constante en la hipótesis. Es una **observación de redacción con errata verificada**, del mismo
tipo que el factor 5/6 de Chae 2007 en cuanto a mecánica, pero de consecuencia opuesta: aquí la
holgura existe y allí no. Cadena posterior si no se corrigiera: (6.108) → Prop. 6.12 → Prop. 6.5 →
Prop. 6.4 → Prop. 6.3 → Teorema 6.2 → Teorema 4.2 → Teorema 3.3 → Teorema 1.5.


## 3 bis. Rastreo completo de la constante exp(-K^10) (2-10-2026)

Para pasar de "as far as I can see" a una afirmacion cerrada, se listaron las 31 apariciones de
exp(-K^10) en el texto extraido y las referencias a (6.17), (6.37), (6.56), (6.71), (6.108), (6.117),
(6.123), a la Proposicion 6.5 y a c_0(0). Clasificacion:
- 20 apariciones son el coeficiente de acoplamiento eps^2 exp(-K^10) en las ecuaciones de
  movimiento ((5.13), (5.15), (5.25), matriz de la p. 49, (6.4)-(6.5), (6.130)-(6.132), (6.136), pp.
  67-70): estructura del sistema, no cotas. Irrelevantes.
- 5 son cotas superiores con exponente POSITIVO, c <= exp(+K^10) eps^2 mu ((6.24), (6.38), (6.64),
  (6.79), (6.114)): otra cantidad. Irrelevantes.
- 5 son la familia de hipotesis con constante 10^-5 exp(-K^10): (6.17) p. 52, (6.37) p. 54,
  (6.56) p. 56, (6.71) p. 57, (6.108) p. 63.
- 1 es la cota de Gronwall de la p. 65 que produce (6.123).
Transferencia entre pasos: p. 59, "(6.54)-(6.63) follow from rescaling (6.15)-(6.24)" y "it is then
routine to verify that the conclusions of Proposition 6.4 are satisfied": las constantes pasan
textualmente de (6.17)/(6.37) a (6.56) y de (6.71)/(6.108) a la (6.37) del paso siguiente. Relajar
todas a exp(-K^10/2) conserva la transferencia.
Usos de la hipotesis (6.56) dentro de la prueba de la Prop. 6.5: solo dos, ambos en la p. 68:
L4034-4036, (b_0(0)^2+c_0(0)^2)^{1/2} <= (10^-5 + O(K^-1)) eps, que usa solo la escala 10^-5 eps; y
L4045, Gronwall que da (6.148) con exponente -1/4, mas debil que el -1/2 que da exp(-K^10/2). No hay
otra mencion de c_0(0) en el texto (L3407, L3409, L4015, L4036). (6.17) se cita ademas en la p. 55
solo en una frase descriptiva ("small amounts of energy at nearby modes").
Cierre de (6.108) con la constante relajada: C K^{-1/4} exp(-K^10/2) eps^2 <= 10^-5 exp(-K^10/2)
eps^2 mu_1 para K grande, con mu_1 en [(1+e0)^{-1/100},(1+e0)^{1/100}] por (6.105).
**Conclusion: la inconsistencia es inocua con certeza dentro del texto de arXiv v3; la unica
incognita que queda es si la version de JAMS ya la corrige.** Costo del rastreo: tres consultas
al texto extraido y lectura de las pp. 55, 58-60, 63-65, 67-68 (imagenes en controles/fuentes/tao-p/).


## 3 ter. Antecedente público y correcciones a 3 bis (3-10-2026)

- **Antecedente verificado en el navegador**: comentario de itaibn del 31-03-2017 (5:45 am) en la
  entrada del blog de Tao del 4-02-2014: señala que (6.71)/(6.108) no se siguen de (6.117) de la
  Prop. 6.13 (exp(−K¹⁰/2) frente a exp(−K¹⁰)) y propone reemplazar en (6.17), (6.32), (6.71),
  (6.108). Respuesta de Tao intercalada: "[Thanks for this, this will be corrected in the next
  version of the ms. -T]". arXiv v3 (04-2015) sigue siendo la última versión; JAMS (2016) no cotejado.
  La afirmación del 1-10 "el blog no lo menciona" era FALSA: la herramienta de lectura web devolvió
  solo los comentarios hasta 2015. Lección: los antecedentes en blogs se comprueban en navegador
  con búsqueda de texto, no con un resumen automático de la página.
- **Corrección de numeración**: la cota exponencial de la p. 54 es (6.32), no (6.37) (etiqueta
  desplazada en la extracción; cotejado en imagen p54). Lista correcta: (6.17), (6.32), (6.56),
  (6.71), (6.108). itaibn omite (6.56), que es el reescalado de (6.17)/(6.32) (p. 59).
- **Corrección al rastreo "exhaustivo"**: buscar la cadena "(6.56)" no capta las referencias
  agrupadas "(6.54)–(6.58)" de la p. 61 (Lema 6.8) y de la p. 67 (energía inicial antes de
  (6.146), con (6.66)). Ambas usan solo que c₀(0)² es pequeño y toleran exp(−K¹⁰/2). La
  conclusión de inocuidad se mantiene; la afirmación "solo en la p. 68" no. Lección al paso 4:
  incluir rangos (a)–(b) en el rastreo y cotejar etiquetas en el PDF.
- **Clasificación**: op. 13 (uniformidad/cierre de inducción), no un paso al límite defectuoso.
  Valor para el proyecto: redescubierta con reparación coincidente con la aceptada por el autor;
  no excluye que los lectores conocieran el comentario de 2017. Las dos erratas de la p. 65 no
  aparecen en los comentarios consultados.
- Revisión externa (modelo de OpenAI, 3-10-2026) aportó el antecedente y las tres correcciones;
  todas verificadas aquí contra el PDF y el blog.

## 4. Lo que este control dice del procedimiento

1. En 108 registros de una prueba correcta de 72 páginas, dos lectores en ciego no declararon
   ninguna objeción. Con GKP-2013: **0 objeciones en 164 registros de pruebas correctas**.
2. El procedimiento sí encontró algo: una inconsistencia de constantes real, verificada en el
   PDF, y la clasificó como cerrable, no como objeción. Esa es la discriminación que se quería medir.
3. Los registros #51 y #39 quedan como "señalado, no verificado": el integrador no reprodujo los
   cálculos. Un lector escéptico puede tomarlos como pendientes; no cambian el veredicto porque
   el propio lector indica el cierre y ninguno es un registro post sin certificado.
4. Contraste con OpenAI: el mismo tipo de prueba (blowup por construcción, jerarquía de
   parámetros, inducción sobre escalas) produce en Tao cero registros de pérdida de estructura y
   en OpenAI una limitación de alcance (la clase de la fuerza). La diferencia está en que Tao no
   reclama regularidad de la fuerza más allá de lo que construye.

## Archivos
- texto: `controles/fuentes/tao-2014-arxiv-1402.0290.pdf`, `.txt`, `-raw.txt`
- informes íntegros de los lectores: `controles/informes/tao-2014-tramo1.md`, `tao-2014-tramo2.md`
