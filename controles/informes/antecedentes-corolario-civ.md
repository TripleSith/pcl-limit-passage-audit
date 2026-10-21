# Búsqueda de antecedentes (paso 8 bis) para el corolario de la Remark 2.5 de CIV — 3-10-2026

Objeto: la nota *Rotation invariance of curl f replaces analyticity in Theorem 1.1 of
Constantin–Ignatova–Vicol* (Zenodo doi:10.5281/zenodo.23021281, 28-09-2026). Pregunta: ¿alguien
respondió ya a la Remark 2.5 de arXiv:2609.20803, o CIV la cerraron en una versión posterior?

## 1. Versiones del propio artículo de CIV

- arXiv:2609.20803 tiene **v2 del 29-09-2026** (un día después de nuestra carta del 28-09).
  Descargada a `fuentes/civ-2026-arxiv-2609.20803v2.pdf` (+ `.txt`, `-raw.txt`).
- Diferencia v1 → v2 por palabras (difflib sobre tokens alfabéticos): **solo cambios bibliográficos y
  tipográficos**: acentos restaurados (Šverák, Córdoba, Martínez-Zoroa, Grujić, Lemarié-Rieusset,
  Ožański, Nečas–Růžička, Szekelyhidi); nueva referencia [65] Zhang, "On partial Type I solutions to
  the axially symmetric Navier–Stokes equations", citada en la lista de resultados Type I y con una
  frase nueva ("Zhang [65] recently proved regularity under the one-component one-sided Type I
  assumption"); [14] pasa de "In preparation" a arXiv:2609.20762; un párrafo de la introducción
  reordenado; diferencias de extracción en fórmulas.
- **La Remark 2.5 está idéntica** en v2 ("It would be interesting to decide whether in Theorem 1.1
  assumption (1.6) may be replaced by the rotation invariance (2.8) of curl f"). No aparece
  "unique continuation" (salvo el título de la referencia [41] Masuda, ya presente en v1 y citada
  solo en el pasaje de analiticidad de Kahane), ni Fabre, ni Saut–Temam, ni Baire. Agradecimientos
  sin cambios (Armstrong y Kuusi). **Sin mención de nuestra nota.**

## 2. Artículos que citan a CIV

- Semantic Scholar (API, 3-10-2026): lista de citas **vacía** para arXiv:2609.20803 (índice con
  retraso; no concluyente).
- arXiv API: búsqueda "asymptotically axisymmetric" + Navier: solo el propio CIV. Búsqueda
  "unique continuation" + Navier + force/forcing (2026): nada relacionado. Búsqueda
  "quasianalytic" + Navier: nada.
- Búsqueda web (extendida): ninguna respuesta a la Remark 2.5 ni discusión en MathOverflow o blogs;
  solo difusión del resultado principal de CIV (Scott Armstrong en X; Mathstodon).

## 3. Preprints nuevos relacionados, revisados

- **Lei–Ren, arXiv:2609.35406 (28-09-2026, 245 pp.)**, "Finite-Time Blowup for Navier–Stokes with
  Smooth Forcing, Part I: Construction of Self-Similar Solutions with Admissible Stress and Flat
  Remainder". Exposición de la parte de perfiles de OpenAI; cita a CIV [9] solo como trabajo
  relacionado. Sin "quasianalytic", "Denjoy", "Carleman", "Gevrey", sin simetría de curl f, sin
  continuación única. **No es antecedente** ni del corolario ni del Teorema A. Observación útil para
  el Teorema A: insisten en que la planitud del residuo es en τ sobre sectores fijos y "a bound by
  every power of τ does not imply vanishing at that point of t = 1" (p. 233); nuestra nota usa la
  planitud en el punto singular tal como OpenAI la enuncia en (10.6), condicionalmente. Part II
  (pulsos oscilatorios) aún no está en arXiv.
- **CIV, arXiv:2609.20762** ("Regularity for axisymmetric Navier–Stokes with an Euler length",
  v2 29-09): el artículo compañero [14]; no toca la Remark 2.5.
- arXiv:2609.17642 (soluciones exactas GD1998 en variables de similitud de OpenAI) y 2609.10269
  (fuerzas singulares, umbrales de Sobolev): tangenciales.

## 4. Conclusión y límites

Al 3-10-2026 **no se encontró ningún antecedente** del corolario: la pregunta de la Remark 2.5 sigue
abierta en v2 del propio artículo y ningún texto indexado la responde. Límites de la búsqueda: Google
Scholar no consultado (bloqueo de automatización); Semantic Scholar con retraso de indexación;
MathOverflow solo vía buscador web. Repetir la búsqueda antes de cualquier difusión pública y, en
particular, cuando aparezca Part II de Lei–Ren o una v3 de CIV.

Archivos: `fuentes/civ-2026-arxiv-2609.20803v2.*`, `fuentes/lei-ren-2026-arxiv-2609.35406.*`.
