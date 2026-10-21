# Auditoría ciega CHAE-2007: D. Chae, "Global regularity for the 3D Navier–Stokes and the 3D Euler equations", arXiv:0711.2453v1 (15-11-2007), retirado el 16-11-2007

Estado: **objeción localizada y verificada.** El preprint fue retirado por su autor al día siguiente
"due to a serious error in the proof", sin indicar dónde. La auditoría se hizo en ciego (el lector
no sabía que el texto estaba retirado ni dónde podía estar el error) y la verificación la hizo el
integrador desde el texto. Fecha: 27 de septiembre de 2026.

---

## 1. La prueba auditada

**Teorema 1.1.** Para v₀ ∈ H³(R³) con div v₀ = 0 existe solución clásica global única de
Navier–Stokes (todo ν ≥ 0, incluido Euler). Nueve páginas.

**Estrategia.** Criterio de Beale–Kato–Majda: basta acotar ∫₀^{T*}‖ω‖_∞. Cambio de variables
dependiente de la solución: con A(t) = α∫₀ᵗ‖D³v‖^{5/6} dτ se define un reescalado (v,p) ↦ (V,P) con
nuevo tiempo s (ds = e^{A}dt) y nueva variable espacial y = e^{2A/5}x. En las variables nuevas la
estimación Ḣ³ produce la desigualdad diferencial

    d/ds ‖D³V‖ ≤ −(6α/5 − C₀‖v₀‖^{1/6}) ‖D³V‖^{11/6},    κ := 6α/5 − C₀‖v₀‖^{1/6} > 0,     (1.9)–(1.12)

de la que se deduce una cota (1.11) para ‖D³V(s)‖, se vuelve a v, se obtiene una desigualdad
diferencial para y(t) := 1 + κ‖D³v₀‖^{5/6}∫₀ᵗ exp(α∫₀^τ‖D³v‖^{5/6}) dτ de la forma y' ≤ c·y^{K} con
K := α/κ (1.15)–(1.16), se fija α con C₀‖v₀‖^{1/6} < α/5 para tener K < 1 (1.17), Grönwall cierra
(1.18)–(1.19), y BKM da la regularidad global.

---

## 2. Paso 0: preparación

- **Interfaz**: (1.19), la cota ∫₀ᵗ‖D³v‖^{5/6} ≤ ‖D³v₀‖^{5/6} t para todo t < T*.
- **Conclusiones finales**: BKM ⇒ T* = ∞.
- **Objetos**: la solución en [0,T*) y su reescalado; la EDO de comparación.
- **Modos de convergencia**: t → T*; la desigualdad diferencial y su integración.
- **Estructura distinguida**: el tiempo maximal T*, y el parámetro α que entra en cada paso y
  desaparece de la cota final.

---

## 3. Inventario (21 registros; tabla completa en el informe de tramo)

| Zona | Veredicto agregado |
|---|---|
| BKM, reescalado, invariancia de ∫‖D³v‖^{5/6}, estimación Ḣ³ (1.9), Gagliardo–Nirenberg (1.10) | Sólidos: exponentes verificados (17/6 = 5/6 + 2; escala de GN correcta) |
| Integración de la EDO de comparación, (1.11) | **Objeción** (§4) |
| Retransformación (1.13)–(1.14), bootstrap (1.15)–(1.16) | Correctos dado (1.11); heredan el error |
| Condición (1.17), K < 1 | **Consecuencia de la objeción**: inalcanzable con la constante correcta |
| Grönwall (1.18), (1.19), cierre BKM | Sólidos condicionados a K < 1 |
| Extensión a disipación fraccionaria y SQG | Sin certificado propio; irrelevante |

Observación estructural del lector (verificable): como X(s) = e^{−6A/5}Y(t) y ds = e^{A}dt, la
desigualdad dX/ds ≤ −κX^{11/6} es idénticamente equivalente a dY/dt ≤ C₀‖v₀‖^{1/6}Y^{11/6} en las
variables originales: el término −(6α/5)X^{17/6} que aporta el reescalado se cancela exactamente al
volver a v. Un cambio de variables no puede crear información; toda la ganancia aparente está en la
constante de (1.11).

---

## 4. El registro crítico

**Ubicación**: (1.11), página 4, líneas 237–262 del texto extraído.

**Lo que dice el texto.** De d/ds X ≤ −κ X^{11/6} "se resuelve" X(s) ≤ X₀ / (1 + κ X₀^{5/6} s)^{6/5}.

**Verificación.** Con u = X^{−5/6}, u' = −(5/6)X^{−11/6}X' ≥ (5/6)κ, luego u(s) ≥ u₀ + (5/6)κ s y

    X(s) ≤ X₀ / (1 + (5/6)·κ·X₀^{5/6} s)^{6/5}.

El texto omite el factor 5/6. Comprobación numérica (`chae_ode_check.py`): para κ = 1,3, X₀ = 2, la
solución exacta de la EDO en s = 1 vale 0,5505; la fórmula del texto da 0,4745 (por debajo: como cota
superior es falsa); la fórmula con 5/6 da 0,5505 (coincide a 8 cifras).

**Propagación.** El bootstrap (1.14)–(1.16) usa 1/κ como constante y define K := α/κ. Con la constante
correcta κ' = (5/6)κ = α − (5/6)C₀‖v₀‖^{1/6}, se tiene K' = α/κ' = α/(α − c) > 1 para todo α > 0. La
condición (1.17), C₀‖v₀‖^{1/6} < α/5, garantiza K < 1 solo con la κ errónea: con la correcta ningún α
la cumple (tabla: K' = 1,16, 1,09, 1,008, 1,00008 para α = 6, 10, 100, 10⁴). Con K > 1 la desigualdad
y' ≤ c y^{K} es de tipo Bernoulli y su comparación explota en tiempo finito
1/((K'−1) c y₀^{K'−1}), que resulta independiente de α: es el tiempo de existencia local estándar.
La prueba, corregida, demuestra exactamente lo que ya se sabía.

**Forma de cuantificadores.** La cota (1.19) afirma ∃C ∀t < T* (uniforme hasta el tiempo maximal,
independiente de α). El certificado era K < 1, que descansa en la constante de (1.11). Sin el 5/6 la
uniformidad no existe: se recupera la forma "∀T < T_local ∃C", que no cierra BKM.

**Certificado ausente**: ninguno sustituye al factor. El registro complementario (cancelación exacta
del reescalado) explica por qué no puede haberlo: en las variables originales la desigualdad es la
estándar y solo da existencia local.

---

## 5. Paso 2: ¿la propiedad perdida se usa después?

Sí: (1.11) → (1.13) → (1.14) → (1.15)–(1.16) → K < 1 en (1.17) → Grönwall (1.18) → (1.19) → BKM →
Teorema 1.1. Etiqueta post: la cota uniforme hasta T* se invoca sobre el objeto límite (la solución
en todo su intervalo maximal). Veredicto: **objeción**.

---

## 6. Veredicto (con los cuatro datos)

1. **Registro**: (1.11), integración de la EDO de comparación.
2. **Propiedad**: la cota X(s) ≤ X₀/(1 + κX₀^{5/6}s)^{6/5}, más fuerte que la demostrable en el factor 5/6.
3. **Paso posterior que la invoca**: K := α/κ < 1 en (1.17), y con él Grönwall y BKM.
4. **Certificado ausente**: con la constante correcta K > 1 siempre; el reescalado no aporta
   información (equivalencia exacta con la desigualdad estándar).

**Tipo de error.** No es una pérdida de propiedad en un límite en el sentido puro de la Fórmula 1: es
una constante mal calculada en el certificado de un paso ∃C ∀t. El procedimiento lo encontró porque
el paso 4 exige auditar aparte toda desigualdad de Grönwall o bootstrap con su constante y su
dependencia, y porque la observación estructural "un cambio de variables no puede crear información"
(que sí es de la Fórmula 1) señalaba que la ganancia tenía que estar en una constante. Conviene decirlo
así en la ficha: hallazgo por el paso 4 del procedimiento, no por el paso 3.

**Coincidencia con la retirada.** El autor retiró el preprint al día siguiente por "un error serio"
sin identificarlo. Que el error esté en la única constante que sostiene K < 1, y que al corregirla
el argumento se reduzca a la existencia local conocida, es consistente con esa retirada inmediata. No
podemos afirmar que sea el error que el autor vio; sí que es un error que invalida la prueba tal como
está escrita.

---

## 7. Qué se hace con esto

Nada hacia fuera: el preprint lleva 19 años retirado y su autor lo reconoció públicamente. Sirve como
control: "refutación conocida sin paso identificado, localizado en ciego". Es el tipo de fila que
faltaba en la tabla de validación.

---

## Archivos
- texto: `controles/fuentes/chae-2007-arxiv-0711.2453v1.pdf`, `.txt`, `-raw.txt`
- verificación: `controles/chae_ode_check.py`, `controles/salida-chae-ode.txt`
- informe de tramo: registros de la sesión del 27-09-2026
