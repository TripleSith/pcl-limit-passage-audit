# Auditoría ciega MISHRA-2025: R. Mishra, "Global Well-Posedness of the 3D Navier–Stokes Equations in the Limiting Case: Infinitely Nested Logarithmic Improvements", arXiv:2504.10494 (abril 2025)

Estado: **objeción verificada: la hipótesis del teorema principal es vacía** (solo la cumple el dato
nulo), más una cadena de errores secundarios. Preprint vivo, sin refutación pública. Fecha: 27 de
septiembre de 2026. Dos lectores por tramos (1–2050, 2000–4021) y verificación propia del integrador.

---

## 1. La prueba auditada

**Reclamo.** El "caso límite de infinitas mejoras logarítmicas anidadas" cierra la brecha entre
regularidad subcrítica y crítica (s = 1/2) y da buena posición global (Teorema 4) para datos que
cumplen una condición de pequeñez (12). Además: análisis del exponente crítico como límite del nivel
de anidamiento (Teorema 2), estimaciones de conmutador con productos infinitos (Teorema 3), una "EDO
límite" (Sección 8) y una cota de dimensión de Hausdorff del conjunto singular (Teorema 5).

**Definiciones exactas (líneas 201–207, 1132–1160, 272–282).**
- L₁(x) = log(e + x), L₂(x) = log(e + log(e + x)), …, L_j = log(e + L_{j−1}).
- Φ(r) = ∏_{j=1}^∞ (1 + L_j(r))^{−δ_j}, con δ_j > 0 y **Σ_j δ_j / j! = ∞** (Def. 17, Teoremas 1, 2, 4).
- Espacio crítico: H^{1/2,q,{δ}} = {f ∈ H^{1/2} : ‖(−Δ)^{1/4} f‖_{L^q} ≤ C Φ(‖f‖_{H^{1/2}})}.
- Condición (12) del Teorema 4: ‖(−Δ)^{1/4} u₀‖_{L^q} ≤ C₀ / ∏_j (1 + L_j(‖u₀‖_{H^{1/2}}))^{δ_j}.

---

## 2. El registro crítico: el producto infinito

**Hechos elementales.**
(a) L_j(x) ≥ 1 para todo j ≥ 1 y x ≥ 0, porque log(e + y) ≥ log e = 1 si y ≥ 0.
(b) L_j(x) → x* ≈ 1,4204 (punto fijo de x = log(e + x)) para todo x cuando j → ∞: los niveles altos
    no dependen de x. Verificado: L₁₀(0) = 1,420369, L₁₀(10⁶) = 1,420383.
(c) Por (a), 1 + L_j ≥ 2, luego ∏_{j≤N} (1 + L_j(r))^{δ_j} ≥ 2^{Σ_{j≤N} δ_j}.
(d) Σ δ_j / j! = ∞ implica Σ δ_j = ∞, porque δ_j ≥ δ_j / j!.

**Consecuencia.** Bajo la hipótesis del paper, ∏_j (1 + L_j(r))^{δ_j} = ∞ para todo r ≥ 0, luego
Φ ≡ 0. Entonces:
- el espacio de la Definición 17 es {f : ‖(−Δ)^{1/4} f‖_{L^q} ≤ 0} = {0};
- el lado derecho de (12) es C₀/∞ = 0, y (12) fuerza (−Δ)^{1/4} u₀ = 0, es decir u₀ = 0;
- el Teorema 4 ("buena posición global en el umbral crítico") es vacío: solo cubre la solución nula.

**Verificación** (`mishra_product_check.py`, `salida-mishra.txt`): con δ_j = j! (que cumple la
hipótesis, Σ 1 = ∞) el logaritmo decimal del producto truncado vale 58 en N = 5, 17 747 en N = 8 y
2·10⁸ en N = 12, para todo r entre 0 y 10⁶. El propio paper lo sabe a medias: la Proposición 12 y la
Observación 13 dicen que el funcional es infinito cuando Σ δ_j = ∞, y luego la Definición 17 exige
una condición que lo implica.

**Forma de cuantificadores.** La construcción necesita "existe una constante para toda la familia
infinita de niveles" (que el producto converja a algo positivo). Con la hipótesis escrita, no existe.
Con la hipótesis contraria (Σ δ_j < ∞), el producto converge pero el Teorema 31(1) afirma "inf δ_j > 0
⇒ Σ δ_j / j! = ∞", que es falso (δ_j ≡ 1 da e − 1), y los Teoremas 40/44/47/48 exigen Σ δ_j < ∞
mientras 4/53 exigen Σ δ_j / j! = ∞: el texto usa las dos condiciones incompatibles según le convenga.

---

## 3. Registros secundarios (ambos tramos; tablas completas en los informes)

| Zona | Hallazgo |
|---|---|
| Prop. 28 y Prop. 30 | Los límites iterados lim_n lim_{s→1/2} y lim_{s→1/2} lim_n del umbral Ψ se afirman con valores incompatibles (0 y C₀ > 0); la no conmutación se resuelve por decreto ("more precise analysis shows"). Es la Fórmula 1 del principio, sin certificado |
| Prop. 39, Thm 48, Thm 60 | Se afirma F₁(Z) → 0 y H(r) → 0 cuando Z, r → ∞. Falso: F₁(Z) ≥ log(e+Z)/(1+L₂(Z))^{Σδ_j} → ∞, y el Lema 58 del propio texto muestra H(r) ~ (log r)²/∏ → ∞ |
| Sección 8, "EDO límite" dZ/dt = C(1+Z^K)H(Z), K > 2 | Con lado derecho positivo y H ≥ H_min > 0, la solución explota en tiempo finito T* ≤ Z₀^{1−K}/(C H_min (K−1)) por separación de variables. El texto concluye lo contrario ("uniformemente acotada") mediante el non sequitur "dZ/dt < ε_n ⇒ acotada" |
| Interpolaciones (2572–2629) | Exponentes θ y γ fallan el chequeo de escala (correctos: 3q/(5q−6) y 3(1/2 − 1/q)) |
| Absorciones (2700–2750) | "(η/2)‖Δu‖² ≤ (η/4)‖Δu‖² + C" y "‖Δu‖⁴ ≤ ‖Δu‖² + C": falsas para valores grandes |
| Unicidad y vorticidad (2926, 3101) | Usan la desigualdad de Ladyzhenskaya bidimensional ‖w‖₄² ≤ C‖w‖₂‖∇w‖₂ en R³ |
| Y = ‖(−Δ)^{1/2}u‖² | Es la norma Ḣ¹ (enstrofía), etiquetada como H^{1/2}; Y(0) ≤ C‖u₀‖²_{H^{1/2}} es falso |
| Secciones 6–8 | La condición de pequeñez (12) no se usa nunca: la prueba, si valiera, daría regularidad global para todo dato en H¹ |
| Prop. 15(2), Prop. 18(2) | Desigualdades de Sobolev usadas en sentido contrario; "‖g‖_{L²} ≤ C‖g‖_{L^p}" por Hölder en R³ |
| Prop. 26 | Optimización de Lagrange con objetivo y restricción lineales: el óptimo está en un vértice, no en δ_j ∝ j! |

---

## 4. Veredicto (con los cuatro datos)

1. **Registro**: Definición 17 y condición (12) del Teorema 4, el producto ∏(1 + L_j)^{δ_j} con
   Σ δ_j / j! = ∞.
2. **Propiedad**: que el producto infinito converja a un valor positivo (el espacio crítico no
   trivial, la condición de pequeñez satisfacible).
3. **Paso posterior que la invoca**: todo el Teorema 4 y sus consecuencias (Teoremas 5, 53, 55).
4. **Certificado ausente**: L_j ≥ 1 y Σ δ_j = ∞ dan producto infinito; ningún argumento del texto
   lo evita, y el propio texto (Prop. 12) reconoce el mecanismo.

**Clasificación**: objeción, del tipo "eslabón ∃∀ falso". Distinta de Ri (donde el eslabón es un
conteo sutil) y de Chae (una constante): aquí el eslabón es elemental y el texto se contradice a sí
mismo. El resto de la prueba tiene errores independientes en casi cada sección.

**Valor.** Bajo para la matemática (el preprint no resiste una lectura cuidadosa) y medio como
control: muestra que el procedimiento, aplicado en ciego a un texto largo y con apariencia técnica,
llega en el primer tramo al punto que lo vacía, y que dos lectores independientes coinciden. La
observación (b), que los niveles altos de logaritmos anidados convergen al mismo punto fijo para
todo argumento, es el hecho que desactiva toda la idea de "infinitas mejoras": infinitos niveles
solo aportan una constante frente a finitos niveles.

---

## 5. Qué se hace con esto

Registrar como control ciego con objeción verificada. No hay urgencia ni valor en comunicarlo:
el preprint lleva 17 meses sin citas relevantes ni respuesta, y el error es de los que cualquier
revisor detecta. Si en algún momento se comunica, el formato es el mismo que para Ri: una nota neutral
al autor con el hecho (a) y la consecuencia sobre (12), como pregunta.

## Archivos
- texto: `controles/fuentes/mishra-2025-arxiv-2504.10494.pdf`, `mishra-2025.txt`, `-raw.txt`
- verificación: `controles/mishra_product_check.py`, `controles/salida-mishra.txt`
- informes de tramo: registros de la sesión del 27-09-2026
