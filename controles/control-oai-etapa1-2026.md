# Control OAI-ETAPA1 (8–9 de octubre de 2026): tres manuscritos de EDP sin Lean de la colección openai/math

Estado: **sin objeción en los tres** (0 registros post sin certificado en 444 registros). Seis lectores
ciegos sobre fuente LaTeX (sin corrupción de extracción), un agente de literatura (paso 8 bis) e
integrador con cotejo de las citas externas marcadas "verificar enunciado" contra los PDF de las
referencias. Versiones auditadas: las de la carpeta (fecha en el nombre); `history.md` del 7-10 no
las modifica.

| Caso | Manuscrito (fecha, pp.) | Tramos / registros | Veredicto | Cotejo del integrador |
|---|---|---|---|---|
| OAI-366 | *Interior regularity of planar Mumford–Shah minimizers* (24-09, 20) | 1 / 47 | Sin objeción; 3 observaciones de redacción; perímetro de confianza = 9 enunciados de De Lellis–Focardi (arXiv:2308.14660v2) | Los 9 enunciados cotejados en el PDF de DF: Thm 2.2.3, Def 2.2.2/2.2.4, Thm 2.1.3, Thm 1.4.1 (ε-regularidad para generalizados), Thm 1.5.2 ("absolute or generalized"), Thm 1.4.6, Thm 4.4.1, Cor 4.4.3, Thm 1.3.3 (con (vi) 120°), B.3.1(c) (densidad hasta ∂U fuera de un Σ H¹-nulo; aquí Σ = ∅). **Todos coinciden** con lo atribuido |
| OAI-377 | *Uniform interior C^{1,α} estimates for infinity-harmonic functions* (4-10, 46) | 2 / 138 (93+45) | Sin objeción; 3+3 observaciones de redacción; 5 eslabones ∃∀ cerrados; perímetro = CIL Thm 3.2, Doob, ruina del jugador, Portmanteau | Sin cita externa dudosa. Observación de alcance: ningún paso del texto usa d ≥ 3 |
| OAI-375 | *A positive resolution of De Giorgi's conjecture in dimension eight* (26-09, 97) | 3 / 259 (101+74+84) | Sin objeción; 1 eslabón declarado (M_∞ < ∞ en Thm 1.3); 2+1+2 observaciones de redacción; perímetro = FSS (arXiv:2509.02739v1), Wang 2017, Wang–Wei 2019, Simons, DPKW | FSS Thms 3.2/3.4, Props 3.6, 3.9, 3.10 enunciados para n ≤ 7 ✓; Prop 5.2 (p. 23) + Lema 5.1 dan R^{3−n}\|B₁(Z)∩B_{3R/4}(z)\| → 0 uniforme en z ∈ Z ✓; Wang 2017 Thm 11.1 ✓ (sin minimalidad). **Única sobreatribución**: "mean curvature O(r^{−2})" de Wang–Wei, cuyo Thm 1.1 da Cε(log\|log ε\|)²; inocua porque solo se usa C_ι r^{−2+ι} |

## 1. Lo que los lectores señalaron y cómo se resolvió

1. **366, "boundary density theorem" sin cita (L332).** Es DF Thm B.3.1(c): densidad inferior en
   x ∈ S̄_u ∖ Σ con Σ cerrado H¹-nulo de ∂U; con dato w ∈ C¹_c, Σ = ∅. Cita imprecisa, no gap.
2. **366, "square integrability up to H" (Prop. 3.1(1)).** DF Thm 2.2.3: v ∈ W^{1,2}(U'∖K) para
   todo U' ⋐ U. ✓.
3. **366, teoría de regularidad "para minimizantes generalizados".** DF Thm 1.4.1 y Thm 1.5.2 lo
   enuncian así. ✓.
4. **375, eslabón dimensional.** La restricción n ≤ 7 de la Parte II vive en FSS (Thms 3.2, 3.4,
   Props 3.6–3.10, §5), tal como el manuscrito declara. ✓. En la Parte IV la dimensión entra solo en
   la comparación de coeficientes de §10 (m(m−2) = 24, 3.34 < 3.44).
5. **375, "Proposition 5.2" de FSS.** Existe (p. 23, "Tangential stability and bad ball count"). ✓.
6. **375, Lema 7.5 (7.11): "every occurrence of Cε has a bounded multiplier".** Contabilidad de
   exponentes no escrita término a término. Merece verificación de cálculo; fuera del objeto del PCL.
7. **377, Lema 4.2 y Prop. 5.4.** Las seis dependencias del tramo 2 están certificadas en el tramo 1
   (filas 37–39, 49, 85, 90–93 del informe).

## 2. Paso 6: lo que las pruebas sacrifican (calibrado)

- **375.** El margen numérico de §10 es específico de m = 6: con las identidades del texto y
  h = ρ^{−p}, la comparación de términos constantes cierra si y solo si m < 6.17 (cálculo del lector
  del tramo 3, pendiente de modelo propio). Coherente con Pacard–Wei en dimensión 8. Candidato a
  nota: "dónde sabe la dimensión la prueba". Nada se afirma del conjunto singular de v.
- **377.** El exponente α_d sale de dos contradicciones por compacidad: ninguna prueba de esta
  forma puede dar el endpoint 1/3. El argumento no usa d ≥ 3: daría también d = 2 con exponente no
  explícito (no afirmado por el texto). El límite del zoom no es ∞-armónico (ecuación anisótropa).
- **366.** Prop. 5.1 es un Liouville para el campo exterior de E₀ con hipótesis mínimas (complemento
  conexo, energía O(R), un subarco C¹). La exclusión de ∂Ω es declarada; no se sabe si es esencial.

## 3. Lo que este control dice del procedimiento

- Tres manuscritos de un modelo, sin revisión humana, 163 páginas, 444 registros, 0 objeciones.
  Acumulado: 0 objeciones en 1165 registros de 10 pruebas sin refutación conocida.
- La columna nueva "cita externa: enunciado atribuido" funcionó: produjo 14 cotejos concretos, 13
  exactos y una sobreatribución inocua. En manuscritos escritos por IA, esa columna es donde está el
  riesgo (el modelo puede citar un enunciado más fuerte que el publicado).
- Antecedente de método: la auditoría humana de la tanda de agosto (arXiv:2608.14673) encontró el
  mismo patrón (sin error sustantivo confirmado; reservas en argumentos comprimidos).
- Límite honesto: el PCL no audita cálculos internos (el (7.11) de 375, el álgebra de (7.25)) ni
  reproduce las referencias; "sin objeción" significa "sin paso al límite sin certificado", no
  "correcto".

## Archivos
- fuentes: `fuentes/openai-math/src/{366,377,375}/ALL.tex`, `pdf/`; referencias cotejadas en
  `fuentes/refs/` (DF 2308.14660v2, FSS 2509.02739v1, Wang 1401.6480, Wang–Wei 1810.09599)
- informes: `controles/informes/oai-366-lector.md`, `oai-377-tramo{1,2}.md`, `oai-375-tramo{1,2,3}.md`,
  `oai-etapa1-literatura.md`
- fichas: `FICHA-oai-366.md`, `FICHA-oai-377.md`, `FICHA-oai-375.md`
