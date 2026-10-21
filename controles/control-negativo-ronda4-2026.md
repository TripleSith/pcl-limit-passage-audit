# Ronda 4 de negativos modernos en ciego (1 de octubre de 2026): CMZ-2024, PALASEK-2026, ABC-2026

Estado: **sin objeción en los tres casos** (0 registros post sin certificado en 273 registros).
Propósito: ampliar la medida de falsos positivos del procedimiento con tres textos de la misma
familia que el manuscrito de OpenAI ("explosión en tiempo finito con fuerza suave"), uno de ellos
con formalización en Lean declarada. Cinco lectores (agentes) en ciego por tramos; integrador con
cotejo en PDF de cada registro "merece revisión" y un modelo numérico (paso 7). Los lectores no
recibieron información sobre el estatus de los artículos; los autores son reconocibles.

| Caso | Texto | Tramos / registros | Veredicto | Cotejo del integrador |
|---|---|---|---|---|
| CMZ-2024 | Córdoba–Martínez-Zoroa, arXiv:2410.22920v3, 54 pp. | 2 / 90 | Sin objeción; 1 errata de signo verificada (C₀, p. 13), 4 observaciones de redacción, 2 afirmaciones introductorias sin prueba ni uso | pp. 1–2, 12–14, 21, 33, 49, 51–52; `cmz_c0_sign_check.py` (C₀-límite = π) |
| PALASEK-2026 | Palasek, arXiv:2605.13827v1, 20 pp. | 1 / 56 | Sin objeción; 3 observaciones de redacción; perímetro de confianza (teoría local) | Lectura del informe |
| ABC-2026 | Alpöge–Buckmaster–Coiculescu, arXiv:2609.16470v1, 57 pp. (Lean) | 2 / 127 | Sin objeción; 5 observaciones de redacción; 1 eslabón ∃∀ cerrado dentro del texto | pp. 11–12, 17–18 |

## 1. Lo que los lectores señalaron y cómo se resolvió

1. **CMZ, signo de C₀ (tramo 1, fila 24).** El lector aplicó Frullani a la fórmula impresa y obtuvo
   signo opuesto al afirmado. En el PDF: la integración por partes de la p. 13 está impresa con
   signo y función equivocados ("+2 … sin" por "−2 … cos"), y la positividad de C_{K₁,K₂} se aplica
   con los índices en el orden contrario a su hipótesis. Los dos deslices se compensan. Modelo del
   paso 7: en polares el límite es (2π/√2)∫J₁(√2R)dR = π. **Errata verificada, conclusión correcta.**
2. **CMZ, uniformidad en p del umbral del Lema 3.22 (tramo 2, fila 44).** El lector leyó "depending
   only on p, …" y marcó un eslabón ∃∀ no escrito usado en §4. En el PDF (pp. 49, 33, 21) dice
   "depending only on β_p, β_{p+1}, k_{p+1}, f": la β se pierde en la extracción. **Eslabón declarado**
   en el enunciado; sin pendiente. Lección incorporada al paso 1 del procedimiento.
3. **ABC, finitud de la envolvente (56) (tramo 2, filas 21 y 46; tramo 1, fila 45).** El tramo 2 la
   dejó como dependencia; el tramo 1 la cerró: en la iteración el exponente padre toma dos valores,
   el supremo es un máximo. **Observación de redacción.**
4. **ABC, uniformidad en el índice armónico ℓ (tramo 1, fila 30).** Cotejado en pp. 11–12: ℓ ≤ 2^{M+1}
   con M = ⌈β⁻²⌉, conjunto finito que depende solo de β. **Resuelto.**
5. **Palasek, identificación con la teoría local (fila 43) y extensión por cero (fila 50).** Certificados
   por piezas en el texto (cota (22) para la continuidad en C^σ; decaimiento (12) para la extensión);
   la teoría local no se cita. **Observación de redacción + perímetro de confianza.**

## 2. Cuantificadores en los enunciados (lo que el paso 6 registra)

- CMZ: F ∈ L^∞_t C^∞_x con ∀m ∃C_m; saltos temporales de la fuerza acumulándose en t = 1
  (Remark 1 de los autores); la solución en t = 1 no se construye.
- ABC: "uniformly space-time smooth" = ∀(m,k) ∃C_{m,k} con supremo en [0,1]×T², uniforme en t hasta
  t = 1 inclusive, orden por orden; no ∃C ∀(m,k). F independiente de t en [0,s₁]: si no es
  estacionaria, t ↦ F(x,t) está fuera de toda clase cuasianalítica (elemental).
- Palasek: enuncia C^∞ = ∩C^s pero prueba decaimiento exp(−cN_k^θ), ∃C ∀k: más regularidad de la
  reclamada.
En los tres, la Fórmula 4 del PCL describe exactamente lo que se afirma: C^∞ y nada más, por series
con cortes de escala creciente. Ninguna clase de Denjoy–Carleman se sigue ni se reclama.

## 3. Lo que esta ronda dice del procedimiento

- Acumulado: **0 objeciones en 721 registros de 7 pruebas sin refutación conocida** (OpenAI 185,
  GKP 56, Tao 108, CIV 99, CMZ 90, Palasek 56, ABC 127), dos de ellas con formalización en Lean
  declarada (OpenAI, ABC). Sigue siendo una medida, no una estimación.
- Dos sospechas de los lectores (signo de C₀; dependencia en p) resultaron erratas o fantasmas de
  extracción. El procedimiento las clasificó como "merece revisión" y no como objeción, y el cotejo
  en PDF las cerró: la regla de los cuatro datos cumplió su función.
- Costo: cinco lectores en paralelo (~1,2 M tokens de agentes), cotejo e integración en una sesión.

## Archivos
- fichas: `FICHA-cmz-2024.md`, `FICHA-palasek-2026.md`, `FICHA-abc-2026.md`
- informes íntegros: `informes/cmz-2024-tramo1.md`, `cmz-2024-tramo2.md`, `cmz-2024-integrador.md`,
  `palasek-2026-lector.md`, `abc-2026-tramo1.md`, `abc-2026-tramo2.md`, `abc-2026-integrador.md`
- modelo: `cmz_c0_sign_check.py`, `salida-cmz-c0-sign.txt`
- textos: `fuentes/arxiv-2410.22920.*`, `arxiv-2605.13827.*`, `arxiv-2609.16470.*`; páginas en
  `controles/fuentes/cmz-p/`, `abc-p/`
