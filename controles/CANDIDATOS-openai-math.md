# Candidatos de auditoría en la colección openai/math (8 de octubre de 2026)

## 1. Situación

- **Qué es.** El 6-10-2026 OpenAI publicó en GitHub (`openai/math`, Apache 2.0) 719 manuscritos en
  372 familias de resultados sobre problemas abiertos, en 17 campos, producidos por un modelo interno
  no publicado ("unos 4.000 problemas planteados, tres horas de cómputo ChatGPT Pro por resultado en
  promedio"). Hay un catálogo (`CONTENTS.md`, `overview.pdf`), fuentes LaTeX por manuscrito, un
  catálogo de formalizaciones Lean (`lean/formalization.yaml`, 173 artículos) y "comparator
  challenges". OpenAI declara ~42% de los resultados principales formalizados (300/719) y avisa:
  "Some of the unformalized results could have issues."
- **Ya hubo correcciones (history.md, 7-10):** tres manuscritos retirados por un error de signo
  (Weil classes en abelianas octuples y dos dependientes) y 14 revisados con "proof repairs"
  (Lipschitz heights y Ashkin–Teller, 4; MMP Kähler, 6; taming/hypersymplectic, 2; box transport
  NS; BSD). Es decir: los no formalizados fallan, y fallan en argumentos de convergencia y cruce.
- **Contexto de recepción.** Advisory Group (IAS; Tao entre sus miembros) solo recomendó prácticas
  de publicación; no hay rastreador público de errores; un repositorio comunitario hace sondeos
  numéricos de 7 familias. La auditoría humana de la tanda de agosto (arXiv:2608.14673) registra
  exactamente nuestra lección: un "error de polaridad" que era una barra perdida en la extracción.
- **Qué aporta el PCL aquí.** Los manuscritos no formalizados en análisis, EDP, probabilidad y
  física matemática son pruebas largas, densas en pasos al límite, sin revisión humana, con fuente
  LaTeX disponible (sin corrupción de extracción). Es el escenario para el que se calibró el
  procedimiento (0 objeciones en 721 registros de pruebas sin refutación; 7/7 errores localizados).

## 2. Campos y familias relevantes (sin formalización del resultado principal, salvo indicación)

| Campo | Familias | Candidatas sin Lean (páginas) |
|---|---|---|
| EDP | 16 | 366 Mumford–Shah planar (20), 377 ∞-armónicas C^{1,α} d≥3 (46), 375 De Giorgi dim 8 (97), 368 Ball–Evans 3D (62+130), 364 límite de Boltzmann–Grad (69+54). Con Lean: 371 NLS defocusing blowup, 369 hot spots, 363 Boltzmann no unicidad, 362 Vlasov–Maxwell, 370 Lane–Emden |
| Análisis real y complejo | 16 | 080 Schrödinger endpoint (83+96), 079 local smoothing 3D (165), 078 Bochner–Riesz 3D (114), 086 trilinear Hilbert (93), 074 Kakeya 3D/4D (97+175), 077 restricción (103+25) |
| Probabilidad y mecánica estadística | 29 | 225 six-vertex GFF (93), 226 double-dimer CLE₄ (33), 216 XY/BKT (6 papers, 43–169), 217 SK fluctuaciones (126+80), 223 random-cluster SLE (6), 224 Voronoi (3), 232/233 Lipschitz heights (ya reparados por OpenAI), 239 matrices de signos |
| Física matemática | 25 | 268 Haldane gap (30+28), 264 censura cósmica cerca de Kerr (59+68+151), 265 area laws 2D, 270 BFSS, 278 Kohn–Sham, 282 escala→conforme (112) |
| Sistemas dinámicos | 12 | 154 promedios ergódicos múltiples puntuales (25+36+43+61), 153 convoluciones de Bernoulli (36), 147 Birkhoff cerca del borde (27+146) |

## 3. Criterio de selección

1. Sin formalización Lean del resultado principal (donde "could have issues").
2. Prueba densa en pasos al límite del catálogo del PCL (reescalado hacia un punto, límites de
   blow-up/blow-down, compacidad, series con cortes, límites termodinámicos, promedios).
3. Cercanía a nuestra experiencia (EDP elípticas y de evolución, análisis armónico) antes que
   probabilidad y física.
4. Relación páginas/importancia: una resolución de conjetura famosa en 20 páginas es la señal de
   mayor rendimiento esperado.
5. Antecedentes: problemas con literatura madura donde el paso que suele fallar es conocido
   (clasificación de soluciones estables, límites de blow-down, cotas uniformes en el índice).

## 4. Plan por etapas

**Etapa 1 (ahora): EDP elíptica, tres artículos, cinco lectores.**
- 366 *Interior regularity of planar Mumford–Shah minimizers* (20 pp.): la conjetura de regularidad
  interior de Mumford–Shah (David, Bonnet). Operaciones esperadas: blow-up en un punto del
  conjunto de discontinuidad, monotonía, compacidad de minimizantes, clasificación de minimizantes
  globales. 1 lector.
- 377 *Uniform interior C^{1,α} estimates for infinity-harmonic functions* (46 pp.): abierto desde
  Evans–Savin (2D, 2008); Evans–Smart (diferenciabilidad, 2011). Operaciones: blow-up de
  diferenciabilidad, comparación con conos, cotas uniformes en escalas. 2 lectores.
- 375 *A positive resolution of De Giorgi's conjecture in dimension eight* (97 pp.): el caso
  frontera (Savin 2009 con hipótesis de límite; contraejemplos de del Pino–Kowalczyk–Wei en d≥9;
  Figalli–Serra d=4). Operaciones: blow-down a conos mínimos estables, estabilidad bajo límites,
  convergencia de energía. 2 lectores.

**Etapa 2: análisis armónico** (080 Schrödinger endpoint; 079 local smoothing; 078 Bochner–Riesz;
086 trilinear Hilbert). **Etapa 3: límites de escala en probabilidad** (225, 226, 216, 217).
**Etapa 4: física matemática y dinámica** (268, 154, 153, 264).

## 5. Reglas específicas para esta colección

- Usar la **fuente LaTeX** del manuscrito como texto primario (sin pérdida de glifos); el PDF solo
  para cotejo de numeración.
- Registrar la **versión** (fecha en el nombre de carpeta) y revisar `history.md` antes y después:
  si OpenAI corrige el manuscrito durante la auditoría, se anota.
- Paso 8 bis desde el inicio: buscar si la comunidad ya señaló algo (issues del repositorio,
  MathOverflow, blogs) antes de cualquier comunicación.
- Comunicación de hallazgos: por issue en el repositorio (público, con cuatro datos) y, si procede,
  nota en el corpus. Sin correos: no hay autor humano.
- Paso 6 también aquí: lo que la prueba sacrifica puede ser más interesante que lo que prueba.

Archivos: `fuentes/openai-math/` (catálogo, families.json, candidatos-campos.txt, pdf/, src/).

## 5. Bitácora de etapas (actualizada 9-10-2026)

- **Etapa 1 (EDP sin Lean): cerrada 9-10.** 366, 377, 375: 0 objeciones en 444 registros; 13/14 citas externas cotejadas exactas. `control-oai-etapa1-2026.md`.
- **Etapa 1 bis (controles positivos, ediciones previas reparadas el 6-10): cerrada 9-10.** 233, 232a, 232b, 376 (ediciones del 25/27-09): 9/9 ubicaciones reparadas señaladas por los lectores ciegos en 631 registros, siempre como certificado externo no reproducido o constante no exhibida. `control-positivo-oai-prev-2026.md`.
- **Etapa 1 ter (texto nuevo de las reparaciones, ediciones del 6-10): cerrada 9-10** (~208 registros, 0 objeciones; `control-oai-etapa1ter-2026.md`). Negativos sobre el texto que OpenAI escribió para reparar: 232a cur 09-annulus.tex + auxiliares (L5498–6820); 233 cur 08-local-kernel.tex (L5573–6729); 232b cur 02-spin + 03-cuts (L384–1177); 376 cur analysis.tex (L235–519) + clocks.tex (L5756–5896). Motivo: texto reciente, sin Lean, escrito bajo presión de corrección; es donde más probable es un paso al límite nuevo sin certificado. Informes: `informes/oai-232acur-annulus.md`, `oai-233cur-kernel.md`, `oai-232bcur-cuts.md`, `oai-376cur-projection.md`.
- **Etapa 3 (probabilidad), adelantada sobre la etapa 2: cerrada 9-10** (344 registros, 0 objeciones; `control-oai-etapa3-2026.md`, `FICHA-oai-225.md`, `FICHA-oai-226.md`). 226 double-dimer → CLE₄ (2300 líneas, 1 lector: `oai-226-lector.md`); 225 six-vertex GFF con extremo c = 2 (7234 líneas, 3 tramos: `oai-225-tramo1/2/3.md`). Motivo del adelanto: límites de escala en probabilidad es el campo natural del procedimiento y el campo donde OpenAI tuvo que reparar; análisis armónico (etapa 2) tiene menos pasos al límite por página.
- **Etapa 4 (parcial): cerrada 15-10.** 268 (2 manuscritos, 136 reg.), 154 (4 manuscritos, 443 reg.), 376-11 (42 reg.): 0 objeciones; `control-oai-etapa4-2026.md`. Integridad de descargas auditada con el árbol del repo (`scratchpad/audit_tree.py`): una colisión de nombres (154-1 `square.tex`), corregida.
- **Controles positivos ronda 2: 15-10.** Taming prev (acierto de la columna de citas) y Weil retirado (especificidad); `control-positivo-oai-prev2-2026.md`.
- **Etapa 2 (parcial): 086 cerrada 15-10.** 327 registros, 0 objeciones; LSS cotejado; 13 atribuciones de 154 verificadas; contraste con OSVerify: 0/3 ítems no-límite señalados (frontera medida). `control-oai-etapa2-2026.md`, `FICHA-oai-086.md`.
- **Etapa 2 (segunda ronda): 079 y 078 cerradas 15-10.** 079 local smoothing crítico 3D: 6 lectores, 446 registros, 0 objeciones; GWZ, Ren–Wang (dual) y BHS cotejados; implica Bochner–Riesz estricto y Kakeya maximal en ℝ³ (Wolff 1999 / Tao 1999 no cotejados). 078 Bochner–Riesz 3D: 5 lectores, 365 registros, 0 objeciones; principio de selección (t1) probado en t2; Ren–Wang discreto cotejado. `FICHA-oai-079.md`, `FICHA-oai-078.md`, `informes/oai-079-078-notas-integrador.md`. Acumulado 3268 en 22 pruebas.
- **Etapa 2 (tercera ronda): 080 cerrada 18-10.** Dos manuscritos (planar H^{1/3}, n ≥ 3), 7 lectores, 525 registros, 0 objeciones; eslabón ∃C ∀N sin pérdida verificado; 11 insumos externos cotejados; lemas 080_2 → 080_1 cotejados; 1 observación verificada (fecha vs cita) y tres observaciones de lectores rebajadas el 10-11 tras verificación. `FICHA-oai-080.md`, `informes/oai-080-notas-integrador.md`. Acumulado 3793 en 24 pruebas. **Etapa 2 completa** (086, 079, 078, 080).
- Pendientes: 153, 264, 216 XY/BKT, 217 SK; 074 Kakeya 3D/4D (reclama el mismo enunciado maximal que §11.2 de 079, sin citarse mutuamente: candidato a cotejo cruzado); paso 7 candidato: Lema 9.1 de 086 (masa dispersa, 1/2080) como enunciado finito aislable.
