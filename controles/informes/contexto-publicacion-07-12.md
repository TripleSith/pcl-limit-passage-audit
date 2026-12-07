# Contexto externo al 7-12-2026 y ajuste antes de publicar (versión 1.3)

Revisión hecha el 7-12-2026. Continúa `contexto-publicacion-21-10.md`. Regla: se distingue lo leído en
fuente primaria de lo que viene de prensa o de Wikipedia.

## 1. Lo que pasó entre el 21-10 y el 7-12

| Fecha | Hecho | Fuente y cómo se leyó |
|---|---|---|
| 18-10 | **Ingimarson, Kukavica y Xu**, arXiv:2610.25531, *Regularity of asymptotically axisymmetric Navier–Stokes flows with rotationally invariant curl of the force*: responden la Observación 2.5 de CIV. Mismo teorema que nuestra nota G2 y mismo camino: ecuación para d = u − R_φ u, la parte gradiente de f − R_φ f absorbida en la presión, [Fabre, Teorema 1.4] con a = u_k δ_{jl}, b = U_j δ_{kl}, y Baire para el espesor temporal del núcleo. Añaden dos observaciones que G2 no tiene (basta una rotación de ángulo irracional; la analiticidad de CIV se puede localizar a una cáscara). No citan G2. Agradecimientos: «We used ChatGPT for help with writing and some arguments». | arXiv, página de resumen y versión HTML, leídas enteras el 7-12. No la habíamos visto el 21-10 (la búsqueda de antecedentes es del 3-10). |
| 26-10 | openai/math añade *Local smoothing for the Euclidean wave equation* (toda dimensión ≥ 2; implica Kakeya maximal y restricción en el interior del rango) y *The Exponential Time Hypothesis is False*. | `history.md` del repositorio, leído entero el 7-12 |
| 26-10 a 11-11 | OpenAI anuncia la existencia de Yang–Mills pura en dimensión cuatro (sin el salto de masa); un comité nombrado por OpenAI y encabezado por David Gross afirma la verificación en Lean y declara que todavía no entiende la prueba. | Scientific American 11-11 y Wikipedia (secundarias, leídas por un agente; la declaración del comité no se abrió). No se usa en el artículo. |
| 13-11 | Se abre **MathHelm** (mathhelm.org), foro para comentar manuscrito por manuscrito la colección openai/math; comité científico: Yuan, Ni, Sun, Xiao, Yuan, R. Zhang, F. Zheng. Nombres reales; se pueden subir notas en PDF. | Entrada invitada en el blog de Tao, leída entera |
| 20-11 | **Alpöge y Buckmaster**, *Finite-time blow-up for the Navier–Stokes equations* (79 páginas y formalización Lean): explosión en tiempo finito **sin fuerza** desde datos suaves de soporte compacto en ℝ³ y datos suaves en el toro; afirman refutar (A) y (B) de Fefferman. La prueba descansa en un certificado numérico (perfil discretamente autosimilar aproximado) que **todavía no está publicado**: el artículo da su hash; la aritmética de intervalos no está formalizada. Declaración de IA: modelos de Anthropic. No cita el resultado forzado de OpenAI ni a CIV. | PDF del repositorio de los autores, texto extraído y leído (resumen, §1.1, §1.2, §1.6) y README |
| 20-11 | Alpöge anuncia una prueba de la hipótesis de Riemann generalizada publicada **solo como código Lean**. Tao ordena los tres resultados del día «in decreasing order of how "digested"» y pone este último. | Entrada de Tao del 20-11, leída entera |
| 23/24-11 y 4-12 | openai/math añade VP ≠ VNP, programación lineal fuertemente polinomial, exponente de multiplicación de matrices, cuatro-esferas exóticas (conjetura de Poincaré suave en dimensión 4). | `history.md` |
| 1-12 | Testimonio de Tao ante el Congreso de EE. UU.: la comprensión va por detrás de la resolución; pide financiar la interpretación. | Solo por resúmenes secundarios y por su página de opiniones; el PDF no se abrió. No se usa en el artículo. |
| 4-12 | Tao anuncia el concurso **SAIR «Understanding challenge»**: explicar la idea clave de un resultado conocido y plantear una pregunta nueva; video de hasta 15 minutos en voz propia y hasta 10 páginas; cualquiera puede participar; inscripción desde el 10-12, lista de problemas el 10-1-2027, entrega el 5-3-2027. | Entrada del blog y reglas del repositorio, leídas por un agente |

Comprobado el 7-12 en fuentes primarias:
- `history.md` de openai/math: después del 7-10 no hay reparaciones de pruebas ni retiros; solo resultados
  nuevos, formalizaciones y archivos auxiliares. Ninguno de los manuscritos de esa colección que auditamos
  aparece corregido.
- arXiv:2601.15685 (Ri) sigue en la versión 1, sin retiro. arXiv:2609.20803 (CIV) sigue en la versión 2.
  arXiv:2504.10494 (Mishra) sigue en la versión 1.
- OSVerify sigue informando 11 manuscritos de OpenAI arbitrados (5 ítems mayores, 13 menores).
- No encontré ningún texto público que discuta el preprint de Ri ni la clase de regularidad de la fuerza
  de OpenAI (la nota G1 sigue sin antecedente ni confirmación).
- Fechas de registro de nuestras notas en DataCite: G1, 23-09-2026 21:59 UTC; G2, 28-09-2026 20:29 UTC.

## 2. Qué significa para lo que hicimos

1. **La nota G2 tiene una prueba independiente hecha por especialistas.** Es el hecho más importante de
   esta revisión. El enunciado y el camino de G2 coinciden con los de Ingimarson–Kukavica–Xu, publicados
   veinte días después del depósito en Zenodo. Lo que eso sostiene: el paso 6 del procedimiento produjo un
   enunciado verdadero y de interés suficiente para que un grupo profesional lo publicara. Lo que no
   sostiene: que nuestro texto esté bien escrito ni revisado (nadie lo revisó), ni que ellos lo conocieran
   (no hay ningún indicio). Se lee como trabajo independiente y así se dice en el artículo.
2. **Navier–Stokes sin fuerza cambia el lugar de las dos notas.** Si el resultado de Alpöge–Buckmaster se
   sostiene, las restricciones sobre la fuerza (CIV, G1, G2, IKX) dejan de hablar del problema del milenio
   y pasan a hablar de una clase de construcciones. Las notas siguen siendo verdaderas o falsas por sí
   mismas; pierden peso como noticia. El artículo lo dice en §6.1.
3. **El resultado sin fuerza es incompatible con el teorema de Ri.** Ri afirma regularidad global de las
   soluciones de Leray–Hopf sin fuerza; Alpöge–Buckmaster afirman una solución suave de energía finita que
   explota. Si lo segundo se sostiene, el teorema de Ri es falso. Eso no dice dónde falla su argumento:
   nuestra objeción señala una estimación concreta y no depende de esto. Añadido a la nota de Ri.
4. **Una prueba que solo existe en Lean queda fuera del alcance del procedimiento.** El PCL lee texto en
   lenguaje natural. Límite declarado en §6.1.
5. **Lo que no cambia.** Ningún caso del corpus cambia de clase. Los 24 textos sin refutación conocida
   siguen sin ella al 7-12. La objeción a Ri sigue sin respuesta y sin confirmación de un especialista.
6. **Lugares nuevos donde esto podría servir.** MathHelm es el sitio natural para los informes por
   manuscrito; exige correo institucional o una solicitud de acceso que revisan los moderadores. El
   concurso de SAIR pide exactamente comprensión de un resultado conocido, pero exige explicarlo en voz
   propia ante jueces expertos: no encaja con un autor que no se presenta como especialista.
7. **Aviso sobre MathHelm.** Su política prohíbe que herramientas de IA recuperen o reproduzcan su
   contenido. El 7-12 se abrieron tres páginas del sitio antes de leer esa política; no se usó nada de los
   hilos y no se volvió a entrar. Lo que el paquete dice de MathHelm sale de la entrada del blog de Tao.

## 3. Cambios aplicados el 7-12 (versión 1.3)

- Artículo: cabecera y resumen; §1 (resultado sin fuerza); §4.3 Ri (carta sin respuesta al 7-12, lectura
  propia del autor como no especialista, incompatibilidad con el resultado sin fuerza); §4.4 (registro de
  cambios de openai/math al 7-12); §5 (párrafo sobre IKX y fechas); §6 y §6.1 (límites y contexto
  noviembre-diciembre; el autor no se presenta como especialista); agradecimientos; referencias [IKX],
  [AB], [Tao-Nov], [MathHelm]; título de [G2] corregido para que coincida con el registro de Zenodo.
- README, informe de evaluación (carta a Mishra enviada; una errata «642/642» corregida a «631»), nota de
  Ri, `.zenodo.json`, `CITATION.cff`, licencia: versión 1.3 y fechas.

## Fuentes

- Ingimarson, Kukavica, Xu: https://arxiv.org/abs/2610.25531
- Alpöge, Buckmaster: https://github.com/tristanbuckmaster/navier-stokes/
- Tao, 20-11-2026: https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/
- MathHelm (entrada invitada, 13-11-2026): https://terrytao.wordpress.com/2026/11/13/introducing-mathhelm-a-place-to-discuss-ai-generated-papers/
- SAIR Understanding challenge (4-12-2026): https://terrytao.wordpress.com/2026/12/04/new-sair-competition-the-understanding-challenge/
- openai/math, registro de cambios: https://github.com/openai/math/blob/main/history.md
- OSVerify: https://osverify.github.io/
- DataCite, registros de los DOI 10.5281/zenodo.22925482 y 10.5281/zenodo.23021281
- Secundarias (no usadas en el artículo): Scientific American 11-11-2026 sobre Yang–Mills,
  https://www.scientificamerican.com/article/openais-shepherds-affirm-blockbuster-physics-result/ ;
  lista de Wikipedia, https://en.wikipedia.org/wiki/List_of_mathematical_discoveries_made_with_artificial_intelligence
