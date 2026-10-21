# ABC-2026, notas del integrador (1-10-2026)

## Tramo 2 (`abc-2026-tramo2.md`, 53 registros)

- 0 objeciones; 0 registros post sin certificado.
- Dependencias cruzadas con el tramo 1: filas 21 y 46, finitud de la envolvente a priori (56)
  ("Local uniformity of the estimates makes these suprema finite", L1148). A cerrar con el informe
  del tramo 1.
- Dos observaciones de redacción menores (fila 33, j+2m = n en el Lema 6.3; fila 39, E^pert_q = 0
  en [0,T] sin cita, cerrable con (140)).
- Cuantificadores de "uniformly space-time smooth": ∀(m,k) ∃C_{m,k} con supremo en [0,1]×T²
  (uniformidad en t hasta t = 1 inclusive, orden por orden). No se afirma ∃C ∀(m,k). Coincide con
  la Fórmula 4 del PCL: C^∞ y nada más.
- Paso 6, candidatos (calibrados):
  1. F es independiente de t en [0, s₁] (capa base estacionaria, G_i = 0 en [0, s_{i−1}]). Si F no
     es estacionaria en [0,1], t ↦ F(t,x) está fuera de toda clase cuasianalítica en [0,1]
     (Fórmula 5 en una variable). **Elemental**: cualquier función C^∞ constante en un intervalo y
     no constante después tiene esa propiedad. Vale como limitación de alcance declarable ("esta
     construcción no produce fuerza analítica en tiempo"), no como teorema propio. La no
     estacionariedad no está probada en el texto.
  2. ρ̄ = ρ(1) ∈ ∩_{α<1} C^α; el texto no afirma ρ̄ ∉ C¹ ni ρ̄ ∈ C^{0,1}. Pregunta abierta derivada,
     sin avance.
  3. F ∈ C^∞ por series de Weierstrass orden por orden; ninguna clase de Denjoy–Carleman se sigue.
- Cálculos no verificables por corrupción de ambas extracciones: (148)–(149), Cor. 5.11, Lema 6.1,
  A.4. Fuera del objeto del PCL; el preprint declara formalización en Lean (comentario de arXiv),
  no cotejada aquí.

## Tramo 1 (`abc-2026-tramo1.md`, 74 registros)

- 0 objeciones; 0 registros post sin certificado.
- Fila 45 ((56), p. 17-18): el lector cierra la dependencia que dejo abierta el tramo 2: en la
  iteracion el exponente padre b toma solo los valores {alpha, 2 alpha} (regla retener-o-dividir,
  (172)-(174)), de modo que el supremo de (56) es un maximo sobre dos valores y su finitud es
  trivial. "Local uniformity" es redaccion; observacion de redaccion, no objecion.
- Fila 30 (Lema 3.2, pp. 11-12, cotejado en PDF `controles/fuentes/abc-p/p11.png`, `p12.png`):
  Y_l = l (X - A x), nu_l = lambda l |A|, con 1 <= l <= 2^{M+1}, M = ceil(beta^{-2}). Las constantes
  "independent of lambda and l" lo son porque l recorre un conjunto finito que depende solo de
  beta, y el texto declara que las constantes dependen de beta. (28) es independiente de l por
  construccion (nu_l^{-1} d_t^p nu_l = |A|^{-1} d_t^p |A|). Resuelto; sin pendiente.
- Observaciones de redaccion: fila 34 (derivadas en t del resto singular "term by term" por
  analogia con la prueba de (21)); fila 72 (condicion adicional sobre Lambda_flow en A.2
  L3472-3474 no enunciada en el Lema 4.5). Recomputacion de constantes con pi perdido (filas 53,
  62, 64, 65): comprobacion parcial del lector coherente; fuera del objeto del PCL.
- Eslabon exists-forall "umbral independiente del orden J" (filas 52, 59, 72): certificado propio
  ((84) y A.2); ademas no es necesario para F en C^infty (solo lo seria para una cota uniforme
  entre ordenes, que el texto no afirma).

## Totales ABC-2026

127 registros (74 + 53), 0 objeciones, 0 post sin certificado, 5 observaciones de redaccion,
1 eslabon exists-forall certificado, perimetro de confianza interno (Lemas B.1-B.3, en el propio
articulo). La formalizacion en Lean declarada en arXiv no se cotejo.
