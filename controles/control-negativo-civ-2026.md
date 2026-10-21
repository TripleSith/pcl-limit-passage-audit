# Control CIV-2026 (negativo moderno + paso 6): P. Constantin, M. Ignatova, V. Vicol, "Regularity of asymptotically axisymmetric solutions to the 3D Navier–Stokes equations with analytic forcing", arXiv:2609.20803 (17-09-2026)

Estado: **sin objeción** (0 registros post sin certificado en 99 registros; 3 con certificado por
argumento propio o "estándar" sin referencia). **Producto del paso 6**: un corolario que responde a
la Remark 2.5 del artículo (analiticidad sustituible por invariancia rotacional de curl f vía
continuación única de Fabre–Lebeau), en revisión adversarial; y un complemento (anulación de orden
infinito en lugar de anulación exacta, bajo analiticidad). Fecha: 27 de septiembre de 2026. Dos
lectores por tramos (1–1250: 50 registros; 1200–2430: 49 registros), lectura propia de la sección
2 y del apéndice A.6, y cotejo del certificado externo (Fabre 1996) en el PDF original.

Propósito: primer negativo elegido por su valor de paso 6 y no solo por su corrección. Es el
artículo que fija qué hipótesis no cumple la construcción de OpenAI; auditar qué usa exactamente
cada paso al límite es la manera de saber qué más se puede decir de esa construcción.

---

## 1. La prueba auditada

**Teorema 1.1.** (u, π) solución débil adecuada en Q = B(1) × (−1, 0), suave en compactos; fuerza
con cota C² uniforme hasta el tiempo de explosión (1.5) y real analítica en espacio, localmente
uniforme en cilindros compactos de Q (1.6); (i) cotas anisótropas de tipo II sobre la media angular
v = Pu en la bola fija, derivadas hasta orden 2 (1.7), 0 < h < 1/2; (ii) axisimetría exacta en un
núcleo B(ρ(t)), ρ(t) > 0 sin tasa (1.8). Entonces u = v y (0, 0) es regular.
**Teorema 1.3.** Versión axisimétrica con fuerza C²: (1.5) + (1.11) ⇒ regular. Prueba por zoom
anisótropo (escalas (−t)^{1/2} radial, (−t)^{1/2−h} axial), límites antiguos de la vorticidad
potencial o azimutal, principio de comparación (Lema 3.3) en lugar de características, y criterio
LPS local (sección 5).
**Corolario 2.3 y A.6.** En un punto singular la fuerza no puede ser analítica ni anularse en un
cilindro; para OpenAI, condicionalmente a la explosión (A.13) y a las propiedades del apéndice A.

## 2. Resultado del inventario

| Zona | Registros | Veredicto |
|---|---|---|
| §2, Kahane con fuerza no conservativa (líneas 529–542) | 1 | Certificado por esbozo de tres puntos + [32, p. 387]: es el único paso de la reducción sin referencia completa; **perímetro de confianza**, no objeción |
| §2, teorema de identidad (571–578) | 1 | Único uso de la analiticidad y de (ii); sólido |
| §3, Lema 3.2 (regularidad parcial en la frontera superior, nota 10) | 1 | Certificado propio; sólido |
| §4, compacidad (1164–1168) | 1 | Interpolación C⁰ ≤ ηC^{0,1} + C_η W^{−2,p} "estándar" sin cita; sólido |
| §4, límites antiguos, Lema 3.3, contradicción (dos casos) | ~30 | Sólidos; el límite del zoom **no es solución de NS** (solo un escalar de vorticidad con deriva débil-* W^{1,∞}) |
| §5, LPS local | ~15 | Sólidos; el Lema 5.1 pide "fuerza axisimétrica", justificado por el promedio angular de §1.4 |
| Apéndice A | ~20 | Propiedades de OpenAI tomadas como declaradas (tabla del lector 2); (A.13) explícitamente no verificada; Claim A.1 (anulación de w en todo {X < X_a}) es deducción de soportes, no afirmación de [43]; margen (0.9 − as)h > 0 estrecho en (A.11) |

Erratas y corrupción: ninguna errata detectada; ~60 pasajes con símbolos perdidos, reconstruidos
con el texto raw.

## 3. Mapa de hipótesis (lo que el paso 6 necesita)

- **Analiticidad (1.6)**: se usa exclusivamente para (A) que u(·, t) esté, a cada t fijo, en una
  clase con continuación única desde un abierto (identidad), y (B) la propagación f → u (Kahane). No
  se usa analiticidad en tiempo ni uniformidad del radio hasta t = 0. En §§3–5 no aparece.
- **C² (1.5)**: entra en (3.6) (g = (curl f)_θ/r acotado, orden 2), en ∇²u del Lema 3.2, en la
  desaparición de la fuerza bajo el zoom (G_n, H_n → 0: la fuerza acotada es subcrítica) y en el
  principio del máximo del remolino. No se explora C¹.
- **(i)**: debe valer en **toda** la bola fija con una sola constante y hasta orden 2; alimenta el
  decaimiento (3.13) en el pasado remoto y la acotación global del campo límite, que sustituye a
  Liouville. La cota de u_θ es prescindible (Remark 5.2).
- **(ii)**: único uso directo en el teorema de identidad; después, axisimetría global.

## 4. Productos del paso 6

1. **Corolario (respuesta a Remark 2.5)**: (1.6) puede sustituirse por (H1) curl f invariante por
   rotaciones y (H2) radio del núcleo localmente acotado inferiormente, usando el Teorema 1.4 de
   Fabre (ESAIM COCV 1996; Fabre–Lebeau) para la diferencia F_θ = u − R_θu. Consecuencia para
   OpenAI (con ρ = c√(−t)): curl f no puede ser axisimétrico en ningún cilindro alrededor de la
   singularidad. Texto: `teorema/corolario-civ-remark-2-5.md`. **En revisión adversarial.**
2. **Complemento**: bajo (1.6), (1.8) puede debilitarse a anulación de orden infinito de w en el
   origen a cada tiempo (identidad para funciones analíticas). Observación del lector del tramo 1.
3. Dos limitaciones de alcance registradas y no explotadas: el resultado no cubre cotas (i)
   válidas solo en el núcleo colapsante ni de primer orden; y todo lo dicho sobre OpenAI depende de
   (A.13) y de unas veinte propiedades citadas.

## 5. Lo que este control dice del procedimiento

- Tercer negativo moderno: 0 objeciones en 99 registros (acumulado: 0 en 263 registros de pruebas
  correctas).
- El lector del tramo 1, sin conocer el borrador del integrador, señaló la misma limitación de
  alcance (identidad → continuación única) y añadió otra (orden infinito): el paso 6 es reproducible
  por lectores distintos.
- Diferencia con OpenAI: allí el paso 6 dio un teorema sobre lo que la prueba sacrifica (la
  regularidad de la fuerza); aquí da un teorema sobre lo que la prueba usa de más (analiticidad
  donde basta continuación única). Son los dos sentidos del mismo paso.

## Archivos
- texto: `fuentes/civ-2026-arxiv-2609.20803.pdf`, `.txt`, `-raw.txt`
- informes íntegros: `controles/informes/civ-2026-tramo1.md`, `civ-2026-tramo2.md`
- certificado externo: `fuentes/fabre-1996-cocv.pdf`, `.txt` (Teorema 1.4, p. 269); `fuentes/boulakia-stokes-ucp.pdf`
- producto: `teorema/corolario-civ-remark-2-5.md`
