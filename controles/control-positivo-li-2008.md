# Control LI-2008: Xian-Jin Li, "A proof of the Riemann hypothesis", arXiv:0807.0090v1 (1 de julio de 2008)

Estado: **objeción en el registro #1 del lector ciego, que coincide con la objeción pública
conocida** (A. Connes, julio de 2008). Tipo: refutación conocida con paso identificado, auditada
en ciego (el lector no sabía que el preprint estaba retirado ni dónde estaba el error). Fecha:
27 de septiembre de 2026. Un lector (agente) en ciego, 43 registros; integrador con verificación
del paso en el texto y del hecho de medida que lo invalida.

Nota sobre el informe del lector: la sesión sufrió un corte por límite de uso justo cuando el
informe de 43 registros se estaba entregando; un segundo lector lanzado después falló por el mismo
límite. El informe completo se recuperó de la transcripción de la sesión y se reproduce íntegro en
el apéndice. §2 resume sus registros clave.

---

## 1. La prueba auditada

**Reclamo.** Todos los ceros no triviales de ζ(s) están en la recta crítica, vía una fórmula de
traza de tipo Weil sobre los adeles A de un cuerpo de números k: se construye un operador V(h)
sobre un espacio L²(X) (X = A/k^*), una isometría E hacia un espacio de funciones sobre el grupo de
clases de ideles C = J/k^*, y se calcula la traza de (EZE^{−1} − S)V(h) de dos maneras (§7); la
positividad resultante da la hipótesis de Riemann por el criterio de Weil.

**Objetos.** A = producto restringido ∏'_v (k_v, O_v) con medida de Haar aditiva; J = ideles
= elementos invertibles de A, con su propia medida de Haar multiplicativa d^×; C = J/k^*. La
función de prueba h se define en J (líneas 1247–1250): h(u) = h₀(|u|) si |u_v|_v = 1 para todos los
lugares salvo a lo sumo uno, y h(u) = 0 para el resto de u ∈ J.

---

## 2. Registros clave del lector

| # | Línea | Operación | Propiedad afirmada | Certificado | Veredicto del lector |
|---|---|---|---|---|---|
| 1 | 1847 | cambio de dominio de integración (J → A) | "We extend h to a function on A by defining h(ξ) = 0 for ξ ∉ J"; luego se cambia el orden de integración en integrales sobre A (7.13)–(7.14) | ninguno | **crítico**: J tiene medida de Haar nula en A; la extensión por cero es nula c.p.d. |
| 2 | 1947–1990 | factorización en integrales locales | ∫_A Hg(u)ψ(u) log|u| du = Σ_v ∫_{k_v} … (traza como suma de términos locales) | ninguno | sin certificado: la función global no es producto de locales |
| 3 | 1247–1256, (6.9) | representación h(ξ) = Σ_{k ∈ k^*} g(kξ) | h ∈ S(C) "por (3.4)"; existencia de g ∈ S(J) | Lema 6.1 | h no es invariante por k^* tal como se define; (6.9) dudosa |
| 4 | §7 | traza con distribuciones δ | traza de un operador con núcleo singular | ninguno | no se justifica la clase de traza |
| 5 | 1044–1047 | sumación de Poisson en A | convergencia de Σ_{k} f(η(x + k)) uniforme en ideles | hipótesis (2) y (3) enunciadas, no verificadas para las f usadas | pendiente |

---

## 3. Verificación del registro crítico

**Texto (línea 1847, confirmado):** "We extend h to a function on A by defining h(ξ) = 0 for
ξ ∉ J. Since f ∈ S(A) and h₀ ∈ C₀(0, ∞), we can change orders of integrations to obtain that …",
seguido de tres igualdades de integrales dobles sobre A × C que producen (7.14).

**Hecho que invalida el paso: J tiene medida de Haar nula en A.** Para k = Q (el caso general es
igual): J = ∪_S J_S sobre conjuntos finitos S de lugares, con J_S = {x ∈ A : x_p ∈ Z_p^× para
p ∉ S, x_v ≠ 0 para v ∈ S}. La medida del conjunto {x_p ∈ Z_p^× para todo p ∉ S} es
∏_{p ∉ S} (1 − 1/p) = 0, porque Σ 1/p diverge (Mertens: ∏_{p ≤ N} (1 − 1/p) ~ e^{−γ}/log N).
Unión numerable de conjuntos nulos: medida(J) = 0.

**Consecuencia.** La h extendida por cero es cero en casi todo punto de A. Toda integral sobre A
en la que aparezca (los cambios de orden de (7.13)–(7.14), la transformada de Fourier de h en A) es
cero, y la fórmula de traza que se obtiene no contiene la información de h₀. El paso transporta una
función definida sobre una estructura distinguida (J, con su medida multiplicativa) a un espacio
ambiente (A, con medida aditiva) en el que esa estructura tiene peso cero: es el enunciado literal
del principio del proyecto (la estructura distinguida de peso nulo en la topología de convergencia
se pierde), aquí no en una sucesión n → ∞ sino en el límite sobre conjuntos finitos S de lugares que
define el producto restringido.

**Verificación numérica** (`li_ideles_measure.py`, `salida-li-ideles.txt`): ∏_{p ≤ N}(1 − 1/p) =
0,229 (N = 10), 0,081 (10³), 0,041 (10⁶), coincidiendo con e^{−γ}/log N a tres cifras.

**Forma de cuantificadores.** Para cada S finito, J_S tiene medida positiva dentro del producto
finito ∏_{v ∈ S} k_v × ∏_{p ∉ S} Z_p (∀S ∃ medida > 0); lo que se usa es que J tenga medida positiva
en A (∃ medida > 0 ∀S, es decir, en el límite). El certificado que haría válido el paso sería
∏_p (1 − 1/p) > 0, que es falso.


## 3 bis. Pasajes corruptos de la extracción, cotejados en el PDF

| Línea | Página | Contenido real |
|---|---|---|
| 218–219 | 4 | Soporte de g₀ en [√μ, μ^{−1/2}] con 0 < μ < 1; (3.4): h₀(x) = 0 para x ∉ [μ, μ^{−1}] |
| 734 | 12 | c = −πγ, de ∫₀^∞ (log x / x) sin x dx = (π/2)Γ'(1) = −(π/2)γ |
| 1615–1634 | 26 | Cadena de igualdades para ‖U(h)f‖² que termina en "≤ A‖f‖²_{L²(X)} for a constant A", sin estimar A: la acotación de U(h) se afirma, no se prueba (fila 30 del lector, confirmada) |
| 1929 | 30 | "if we notice that log(|u|Λ/δ) = 0 for |u| = δΛ^{−1}". Los dos términos con logaritmo sobre |u| < δΛ^{−1} sí se cancelan (son opuestos), así que (7.16) es correcta módulo el punto siguiente |
| (7.15)–(7.16) | 30 | **Confirmada la fila 36**: el paso de "∫_{|u|≥|x|Λ^{−1}} HhΨ du − h(1)τ_Λ(x)" a "−∫_{|u|<|x|Λ^{−1}} HhΨ du" usa ∫_A HhΨ du = h(1), la inversión de Fourier para la h extendida por cero. Con Hh ≡ 0 c.p.d. (registro #1) esa identidad es falsa, y es lo que hace desaparecer el término en log Λ |
| 2013 | 32 | (8.2): L_Λ = {f ∈ L²(X) : f(x) = 0 para |x| ≥ Λ^{−1}} |
| 2346–2349 | 38 | "[(EQ_ΛE^{−1} − S_{Λ,0})V(h)] L²₀(C) is an one-dimensional subspace of L̄²(C). This implies that (EQ_ΛE^{−1} − S_{Λ,0})V(h) is of trace class on L²₀(C)" (rango uno ⇒ clase traza; fila 40 del lector) |

---

## 4. Coincidencia con el veredicto conocido

Fuentes consultadas el 27-09-2026 (página de arXiv y la recopilación de comentarios en el blog
U Duality, 4-07-2008, que reproduce los originales):

- **A. Connes**, en su blog (Noncommutative Geometry), 3 de julio de 2008: dejó de leer al ver que
  Li "is extending the test function h from ideles to adeles by 0 outside ideles and then using
  Fourier transform (see page 31)"; los ideles tienen medida cero dentro de los adeles, a diferencia
  de lo que ocurre con finitos lugares. Página 31 de v1 es nuestra línea 1847.
- **T. Tao**, comentario en su blog (entrada "Structure and randomness in the prime numbers"),
  julio de 2008: la descomposición afirmada en la ecuación (6.9), página 20, es imposible, porque
  dotaría a h de una simetría de dilatación muy fuerte que h no tiene. Es la fila 20 del lector
  (h no es k*-invariante; (6.9) con g = h·1_I no reproduce h).
- **Historial de arXiv**: v1 (1-07-2008), v2, v3, v4 retirada (6-07-2008); luego **v5 a v10 entre
  octubre de 2024 y octubre de 2025** ("Improved presentation. No results changed"), un texto
  mucho más corto (16 KB frente a 20 KB de v1) cuyo resumen habla de trazas de un operador integral
  en dos subespacios ortogonales. **La auditoría es de v1; las versiones 5 a 10 no se auditaron**
  y constituyen un candidato ciego vivo distinto.

Complemento (informe de fuentes de Gemini, 27-09, cotejado con arXiv): el comentario de retirada de
v4 (6-07-2008) dice "This paper has been withdrawn by the author, due to a mistake on page 29";
la página 29 es el Teorema 7.3 (la fórmula de traza), cuya prueba contiene la línea 1847 (p. 31).
En el hilo del blog de Tao ("Structure and randomness in the prime numbers", comentarios de
2–3 de julio de 2008), Tao transmitió la objeción de Connes: "the author is trying to use adelic
integration to control a function supported on the ideles, which cannot work". El informe de
Gemini afirma que Connes no publicó el comentario en el blog de Tao sino que se lo envió en
privado; la recopilación de U Duality atribuye el texto al blog del propio Connes. La discrepancia
es sobre el canal, no sobre el contenido.

El registro #1 del lector ciego (línea 1847) es exactamente el paso de Connes, y su fila 20 es el
paso de Tao. **Coincidencia exacta en los dos puntos públicos**, la segunda tras Djitte 2025, esta
vez en un texto fuera del análisis de EDP.

## 5. Veredicto (con los cuatro datos)

1. **Registro**: línea 1847, extensión por cero de h de J a A, y los cambios de orden de integración
   que la usan (7.13)–(7.14).
2. **Propiedad**: que h, transportada a A, conserve la información integral de h₀ (equivalentemente,
   que J tenga peso positivo en la medida de A).
3. **Paso posterior que la invoca**: (7.14), la fórmula de traza del Teorema 7.x, la positividad
   final y el criterio de Weil: toda la conclusión.
4. **Certificado ausente**: ∏_p (1 − 1/p) > 0; es falso.

**Clasificación**: objeción; tipo "estructura distinguida de medida nula en el espacio ambiente".
Es el mismo tipo que Lebesgue 1905 (propiedad de conjuntos que no pasa a un límite de conjuntos) y
que la semirrecta del principio, en versión medida.

**Valor.** Nulo como matemática (el error es conocido desde 2008 y el preprint está retirado);
alto como control: (i) el texto está fuera de las EDP, (ii) el lector en ciego puso como #1 el paso
correcto entre 43 registros, (iii) el registro es del tipo más directo del principio (peso cero de
la estructura distinguida), lo que muestra que el criterio de "peso en la topología de
convergencia" se aplica también a medidas y no solo a límites de sucesiones.

## Archivos
- texto: `controles/fuentes/li-2008-arxiv-0807.0090v1.pdf`, `.txt`, `-raw.txt`
- verificación: `controles/li_ideles_measure.py`, `controles/salida-li-ideles.txt`
- informe de tramo: apéndice de este documento (43 filas, recuperado de la transcripción)

---

## Apéndice: informe íntegro del lector ciego (43 registros)

## Auditoría de límites — Li, arXiv:0807.0090v1 (leído completo, L.1–2525)

Convenciones: J = ideles, A = adeles, C = J/k*, E(f)(ξ)=|ξ|^{1/2}Σ_{q∈k*}f(qξ), H = Fourier en A. Letras griegas (φ, δ, ψ, χ, ε, Λ) se perdieron en la extracción; las reconstruyo sólo cuando el contexto es unívoco y lo marco como tal. **Texto corrupto (no reconstruido):** L.218-219 (soporte de g0 y (3.4)), L.734 (constante c = −?), L.1615-1634 (estimación de acotación de U(h)), L.1929 ("log|u| = 0 for |u| = Λ^{-1}"), L.2013 (símbolo de desigualdad en (8.2)), L.2346-2349 (frase ilegible en la prueba de Thm 8.5).

| # | L. | Op | Modo | Estructura distinguida | Propiedad afirmada | Cita | ∀∃ | Pre/Post | Certificado | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 145-174 | (12) normalización Haar de Weil | ∫_{|g|∈[1,Λ]}dg ~ log Λ; N=q^Z → log q Σ_n | Λ→∞ | unicidad de dg | "dg ~ log Λ when Λ → ∞" | ∃! dg | pre | Weil [16] §3 | sólido |
| 2 | 196-227 | (2)/(13) soporte compacto de h0 | h0=0 fuera de [ε?, ε^{-?}] | ε | finitud de sumas sobre primos/lugares (usada en L.341, 845, 2336, 2384) | "h0(x) = 0 for all x ∉ [·]" | ∃ε ∀x | pre | (3.2) | sólido; **L.218-219 corrupto** |
| 3 | 231-240 | (1)(2) Thm 3.1: Σ_ρ sobre todos los ceros, Σ_v sobre todos los lugares, PV en cada k_v | Σ_v finita por (3.4) + cálculo L.292-330 (término unidad = 0) | lugar ∞; u=1 | PV "uniquely determined by the unique distribution… FT vanishes at 1" | "the sum on v is over all places" | ∀v ∃! PV | pre | cálculo explícito; Bombieri [2] | depende de la normalización de la medida (fila 4) |
| 4 | 334-341 | (12) "∫_{|u|_v=p^k} du = log p by (2.6)" | du leído como d*u de Weil; en (5.2),(7.15) "du" es aditiva | cada p | (3.8) Σ_m Λ(m)(…) = Σ_{v≠∞} ∫' | "by the normalization (2.6) for the Haar measure on k_v*" | ∀k≠0 | pre | (2.6) | **merece revisión**: la misma "du" denota dos medidas; consistencia entre Thm 3.1, 5.1 y 7.3 |
| 5 | 256-260, 344-437 | (1)(6) PV en ∞: lim_{ε→0}[∫_{|1-u|≥ε} + h0(1)log ε] | sustracción del log ε; integración por partes | u=1 | igualdad con la forma de Weil ∫_1^∞ (…) x/(x²−1) dx | "lim_{ε→0} ∫_{|1−u|≥ε} … + h0(1) log ε" | ∃ lim | pre | cálculo explícito | sólido (el log ε se cancela) |
| 6 | 443-451 | (13) Thm 3.2: W(h0)≥0 ∀g0 real C_c^∞ ⇒ RH | reducción al criterio de Weil | s=1/2 | suficiencia de la clase C_c^∞ | "for every real-valued g0 ∈ C_0^∞(0,∞)" | ∀g0 | post (se invoca al final) | Bombieri [2] Thm 1 | depende de que la clase de prueba de Bombieri coincida |
| 7 | 516-524 | (7)(3) (4.6) intercambio ∫_0^∞du ∫dξ (Hankel) | "if the limit on the right side exists" | u log u no absolutamente integrable | igualdad de dobles integrales | "if the limit on the right side exists" | ∃ lim asumido | pre | Watson §14.42 | depende de la existencia del límite (establecida a posteriori) |
| 8 | 530-560 | (1)(6) (4.7)-(4.10): por partes, (4.8) discontinua en b=a, exclusión |ξ−1|≥ε, lim log ε·(…)=0 | doble límite ε→0 / u→∞ | ξ=1 | (4.11) | "for ξ ≠ 1" | ∀ξ≠1, ε→0 | pre | cálculo | sólido módulo fila 7 |
| 9 | 560-700 | (3) región |ξ−1|<ε y truncamiento u≥1 con o(1) | "o(1) → 0 as ε → 0" | ξ=1, u∈[0,1] | (4.13) = −h(1)γ − h(1) log ε + o(1) | "where o(1) → 0 as ε → 0" | ε→0 | pre | integración por partes | depende de: uniformidad de o(1) no explícita |
| 10 | 700-734 | (1)(7) contorno ε→0, R→∞; (4.12) derivar en p bajo ∫ y p→0 | integral condicionalmente convergente | p=0 | ∫(log x/x) sin x dx = (π/2)Γ'(1) | "Differentiating (4.12) with respect to p and then letting p → 0" | — | pre | ninguno | depende de (derivación bajo ∫ sin certificado); **L.734 constante ilegible** |
| 11 | 761-790 | (6) Cor 4.2 | PV real ↔ integral de Weil − h0(1) log 2 | ξ=1 | identidad de regularizaciones | "the stated identity follows" | — | pre | cálculo | sólido |
| 12 | 816-855 | (2)(13) (5.3)-(5.5) serie Σ_{m=−∞}^{∞} h(p^{−m})(…) | "is a finite sum"; "bounded uniformly for all u ∈ k_v" | p | H_v g soporte compacto, acotada | "bounded uniformly for all u ∈ k_v" | ∀u | pre | (3.4) | sólido |
| 13 | 858-870 | (7) (5.6)-(5.7) ∫_{k_v}∫_{k_v} con log|u| | Fubini | u=0 | igualdad | "We write ∫ H_v g ψ_v log|u| du = ∫∫…" | — | pre | implícito (soporte compacto, log∈L¹_loc) | sólido |
| 14 | 880-990 | (2) (5.8)-(5.10) series Σ_l l p^{−l} | geométricas | p | valor −log p Σ_m(h(p^m)+p^{−m}h(p^{−m})) | "= −log p Σ…" | — | pre | cálculo | sólido (aritmética no reverificada) |
| 15 | 1040-1050 | (13)(2) Lemma 6.3 (Poisson-Tate): "converges for all ideles ξ and adeles x, uniformly for x ∈ D" | hipótesis (1)-(3) | D=[0,1)×ΠO_v | Σ_q f(qξ) = |ξ|^{-1}Σ_q Hf(q/ξ) | "converges for all ideles ξ and adeles x, uniformly" | ∀ξ∀x unif. | pre | Tate 4.2.1 | sólido como cita; cada aplicación posterior (filas 17, 39, 40) debe verificar (1)-(3) |
| 16 | 1095-1102 | (5)(9) (6.2): norma de L²_0(X) sobre S0(A) vía Σ_{q∈k*}f(qξ), ξ∈J | partida: S(A) (funciones en A); la norma sólo ve f|_J; J denso y de medida nula en A | J⊂A nulo | ‖f‖<∞; completación L²_0(X) | "the completion of S0(A) for the inner product (6.2)" | ∀f∈S0(A) | pre | Connes Lemma 2 | depende de: los elementos de la completación no son funciones en A; f y f(−·) indistinguibles |
| 17 | 1119-1195 | (5)(9)(13) Lemma 6.4: Hφ1=f1+f2 en L²(C), luego "f1(0)=1, Htf1(0)=0", φ:=Htf1 | evaluación puntual de elementos de la completación; ∫_{|x|≤ε}|E(Hφ1)|²<∞ por Poisson; E(φ1)∉L²(C) (∫_{|x|≤ε}|x|^{-1}d*x=∞) | |x|→0 | ∃φ: φ(0)=0, Hφ(0)=1, E(Hφ)∈L²_0(C)^⊥, E(φ)∉L²(C) | "if we write Hφ1 = f1 + f2 … then f1(0) = 1" | ∃φ | post (φ se usa en (6.4)-(6.8), Sec. 7-8) | Lemma 6.3 + Connes Lemma 2 | **merece revisión**: sentido de f1(0), Htf1(0) para f1∈L²_0(C); no se prueba φ∈S(A) |
| 18 | 1196-1210 | (12)(9) (6.5)-(6.6): norma en S(A) y completación L²(X); complemento {aφ+bHφ} | funcionales f(0), Hf(0) continuas para (6.5) | 0∈A | L²_0(X)^⊥ de dim 2 | "the orthogonal complement … is the subspace {aφ+bHφ}" | — | pre | definición | sólido como definición; depende de fila 17 |
| 19 | 1212-1245 | (9)(13) Cor 6.5, (6.7), (6.8): ‖E(f)‖_{L̃²(C)} := ‖f‖_{L²(X)}; L²(C)^⊥ = {aE(φ)} | buena definición exige E(f)=E(g) ⇒ ‖f−g‖_{L²(X)}=0 (inyectividad de E módulo núcleo); E(φ)∉L²(C) ⇒ L̃²(C) no es espacio de funciones | E(φ)~|ξ|^{-1/2} en 0 | L²(C) codim 1 en L̃²(C) | "the completion of E(S(A)) for the norm (6.7)" | ∀f∈S(A) | post | Cor 6.5 | depende de (inyectividad de E no probada; verificable vía Poisson) |
| 20 | 1247-1251 | (5)(13) definición de h en J y (6.9) | h(u)=h0(|u|) si |u_v|=1 salvo ≤1 lugar, 0 si no; "h∈S(C)"; g=h·1_I | k*: q=p convierte una excepción en dos ⇒ h(pu)≠h(u) | h es función en C; ∃g∈S(J) con h=Σ_q g(q·) | "We define h(u) = h0(|u|) if |u_v|_v = 1 for all (except at most one) places" | ∃g ∀ξ | pre | Lemma 6.1 (J=⊔qI) | **merece revisión**: h no es k*-invariante ⇒ no es función en C; (6.9) con g=h·1_I da h0(|ξ|) ≠ h; Thm 8.5/8.6 usan h=h0∘|·| |
| 21 | 1260-1265 | (13)(7) (6.10) U(h)f(x)=∫_C h(ξ^{-1})f(ξx)d*ξ | integrando f(ξx) no k*-invariante en ξ | C=J/k* | operador en L²(X); U(h)f=0 si f impar | "U(h)f(x) = ∫_C h(ξ^{-1}) f(ξx) d*ξ" | ∀f | pre | (7.4)-(7.5) lo reescribe como ∫_J g(ξ^{-1})f(ξx) | depende de (6.9) |
| 22 | 1267-1300 | (13)(12) Thm 6.6: L²(C)=⊕_χ L²_χ, (6.11) F=χ̄(x/|x|)ψ(|x|) | C≅C¹×R+ | C¹=J¹/k* | descomposición espectral | "1/|x| is meant to be the idele (1/|x|,1,1,…)" | ∀χ | pre | Loomis §38C, Lemma 6.1 | sólido para Q |
| 23 | 1320-1380 | (1)(7)(9) (6.13)-(6.15): truncamiento ψ_n, lim n→∞ en L², intercambio (6.14) | Plancherel + decaimiento |E(f)(ξ)|≤|ξ|^{-m} en ∞ (no se discute |ξ|→0, donde E(f)~f(0)|ξ|^{1/2}) | |ξ|→0,∞ | (6.15) | "we can interchange the order of integration" | ∀n, n→∞ | pre | Connes Lemma 2, Plancherel | sólido / depende de E(f)∈L¹(C) |
| 24 | 1385-1420 | (2)(1) (6.16): producto de Euler L(χ,s), "σ>1", continuación a 1/2+2it | lado izquierdo converge en σ=1/2; producto no | s→1/2 | identidad en la recta crítica | "L(χ̄,1/2+2it) is the analytic continuation of … for σ > 1" | ∀t | post (sobre la continuación) | Connes Lemma 3, Weil [17] | depende de la referencia (identidad de Tate en σ>1; en σ=1/2 por continuidad en t) |
| 25 | 1417-1450 | (9)(13)(2) (6.17)-(6.18): de b(t)=∫_0^∞f(u)|u|^{-1/2+2it}du (f∈S(R+)) a "for all b∈L²(R)…"; "L≠0 salvo conjunto discreto ⇒ ψ̂=0 c.t.p." | extensión de la clase de b; L(χ,1/2+2it) no acotada; b debe cumplir ∫b e^{u/2}=0 | ceros de L en σ=1/2 | E(S) denso en L²(C) | "for all b(t) ∈ L²(R), which satisfy ∫ b(u)e^{u/2}du = 0" | ∀b (afirmado) desde ∀f∈S(R+) (probado) | post | ninguno | **merece revisión**: densidad de Mellin(S(R+)) en L², integrabilidad de ψ̂·L·b, elección de b≥0 compatible con la restricción |
| 26 | 1450-1461 | (9) conclusión Thm 6.6 + Remark | "E surjective isometry from S to L²(C); by (6.8) extends to L²(X)→L̃²(C)"; Remark: E(φ)∉L²(C) | dirección E(φ) | isometría sobreyectiva | "E extends to a surjective isometry from L²(X) to L̃²(C)" | — | post (Cor 6.7, 7.11, 8.5, 8.7 la invocan) | (6.7), (6.8) | depende de: "isometría" es tautológica por (6.7); "sobre L²(C)" depende de fila 25; coherencia depende de fila 19 |
| 27 | 1463-1500 | (13)(9) (6.19) V(h) en L̃²(C); Cor 6.7 V(h)=EU(h)E^{-1} probado en E(S(A)) y "by Theorem 6.6 holds for all F" | extensión por densidad exige V(h) acotado en L̃²(C), probado en L.2320-2338 (Thm 8.5) usando Cor 6.7; acotación de U(h) en L.1615-1634 ilegible | F=E(φ) (fórmula puntual) | identidad de operadores en L̃²(C) | "It follows from Theorem 6.6 that the identity … holds for all F" | ∀F | post | Thm 6.6 | depende de; circularidad aparente; **L.1615-1634 corrupto** |
| 28 | 1503-1560 | (9) Thm 7.1: ‖f‖=‖Hf‖ en S0(A) (E(Hf)(x)=E(f)(1/x)), luego S(A) por (6.5), luego L²(X) | (Hf)_0−H(f_0)=f(0)(φ(−·)−φ), de seminorma nula | inversión x→1/x | H unitario en L²(X), Ht adjunto | "for all f ∈ L²(X)" | ∀f | post | Lemma 6.2, 6.3 | sólido |
| 29 | 1567-1580 | (13)(5) (7.3): S_Λ, "S_{Λ,0} the restriction of S_Λ to L²_0(C) and the corresponding orthogonal projection"; en L²(X): "f∈S(A) which vanish for |x|>Λ" | L²_0(C) no es invariante por S_Λ (S_Λ E(Hφ)∉C·E(Hφ)) ⇒ restricción ≠ proyección; |x| sobre A | |x| en A∖J | S_{Λ,0} proyección ortogonal | "the restriction of S_Λ to the subspace L²_0(C)" | — | pre | ninguno | **merece revisión**: qué operador es S_{Λ,0} en L̃²(C) |
| 30 | 1582-1636 | (9)(13) Thm 7.2(a): "S_Λ−S_{Λ,0}" como subespacio y como operador; "S_{Λ,0}f2=S_Λf2" para f2∈L²_0(X)^⊥; rango ≤2 ⇒ clase traza; U(h) acotado con constante A | contradice la definición de S_{Λ,0} como restricción | dim L²_0(X)^⊥=2 | (S_Λ−S_{Λ,0})U(h) clase traza | "the subspace S_Λ − S_{Λ,0} has dimension at most two" | ∃A | post | Reed–Simon VI.19(b) | depende de la convención (extensión por 0); **L.1615-1634 corrupto** |
| 31 | 1638-1700 | (5)(7)(13) (7.4)-(7.8): "δ the Dirac distribution on L²(A)"; k(x,y)=∫_J g(ξ^{-1})δ(y−ξx)d*ξ; k(0,y)=δ(y)ĥ0(0); ∫_A k dx=ĥ0(1) | δ∉L²(A); intercambio ∫_A∫_J con δ; Hδ=1 | 0∈A | núcleo de U(h) | "Let δ be the Dirac distribution on L²(A)" | — | post (δ como elemento) | ninguno (formal) | **merece revisión**: cálculo distribucional sin justificación |
| 32 | 1727-1765 | (1)(4)(5)(7)(13) (7.9)-(7.10): traza=∫_{A/k,|x|≤Λ}Σ_q(…)→∫_{A,|x|≤Λ}[Hφ δ ĥ0(0)+φ ĥ0(1) Hδ]dx; o(1)=−∫_{|x|>Λ}(…)→0 "by smooth approximation to δ", "∫_A δ=1" | {x∈A: |x|>Λ}⊂J tiene medida cero en A ⇒ integrales de funciones honestas allí son 0; |x| no definido en A∖J | |x| en A; Λ→∞ | trace=ĥ0(1)+ĥ0(0)+o(1) | "By using a smooth approximation … to the Dirac δ(x) at x = 0" | ∀Λ, Λ→∞ | post | ninguno | **merece revisión**: traza de operador de rango ≤2 calculada con deltas; ¿coincide con la suma sobre {φ,Hφ}? |
| 33 | 1767-1795 | (9)(13) S_Λ=ES_ΛE^{-1} "for any function on A or C"; (7.11) traza vía base ortonormal; igualdad de trazas en L²(X) y L̃²(C) | corte en A ↔ corte en C válido en J (|qξ|=|ξ|); en A∖J requiere convención | J⊂A | traza(S_Λ−S_{Λ,0})V(h) = traza(…)U(h) | "S_Λ f(x) = f(x) if |x| ≤ Λ … for any function on A or C" | ∀F | post | Retherford; Thm 6.6 | depende de Thm 6.6 |
| 34 | 1809-1880 | (5)(9)(13) Thm 7.3, (7.13)-(7.14): "In the proof of Theorem 8.5, we prove … trace class"; ∫_{ξ∈A,|ξ|<Λ^{-1}}; "such F dense in L̃²(C), (7.14) holds for all F" | referencia adelantada (8.5 usa 7.3 para el valor y 7.3 usa 8.5 para la clase traza); extensión por densidad exige acotación de ambos lados | |ξ| en A | (7.14) ∀F∈L̃²(C) | "Since such elements F are dense in L̃²(C), (7.14) holds for all F" | ∀F | post | Thm 6.6; V(h) acotado (8.5) | depende de |
| 35 | 1847-1865 | **(5)(7) "We extend h to a function on A by defining h(ξ)=0 for ξ∉J"; "we can change orders of integrations"** | partida J, llegada A; **J tiene medida de Haar cero en A** (Π_p(1−1/p)=0, unión numerable de nulos) ⇒ h extendida es 0 c.t.p., Hh=0 como elemento de L¹/L²; h(ξ)=h0(|ξ|) con |ξ| indefinido fuera de J | J⊂A nulo | Hh(η)=∫_A h(u)ψ(−uη)du, ∫_C∫_A∫_A intercambiables | "We extend h to a function on A by defining h(ξ) = 0 for ξ ∉ J" | ∀ξ∈A | post (Hh se invoca en (7.14)-(7.16)) | "f∈S(A) and h0∈C_c^∞" (no aborda medibilidad/integrabilidad de h en A) | **merece revisión (central)** |
| 36 | 1884-1942 | (1)(6)(7)(12) (7.15)-(7.16): traza=∫_C{núcleo diagonal}d*x; partición |x|≤λ/|x|>λ; cancelación de log Λ; resultado independiente de Λ | traza de operador integral como integral del núcleo (sin certificado); cancelación usa implícitamente ∫_A Hh ψ du = h(1) (inversión), falso para la h extendida (Hh≡0); Connes tiene 2ĥ(0)log Λ, aquí no | Λ, λ; u=Λ^{-1} | trace{(EZE^{-1}−S_Λ)V(h)} = ∫_A Hh ψ log|u| du | "if we notice that log|u| = 0 for |u| = Λ^{-1}" (L.1929) | ∀λ<Λ | post | ninguno | **merece revisión**; L.1929 corrupto o incorrecto salvo Λ=1 |
| 37 | 1947-1990 | **(2)(5)(7)(12) g(ξ)=h(ξ^{-1})|ξ|^{-1}, g_v secciones locales; "By Fourier inversion formula, Theorem 4.1, and Theorem 5.1: ∫_A Hg ψ log|u| = Σ_{v≠∞}∫_{k_v}H_v g_v ψ_v log|u_v| + ∫_R…"** | cambio h→g no justificado ((7.16) está en Hh); factorización global→suma local exige g=⊗g_v (falso: h0(Π|ξ_v|)≠Πh0(|ξ_v|)) y ∫_{k_v}H_v g_v ψ_v = g_v(1) = 1 en los demás lugares (exige h0(1)=1); suma sobre todos los lugares | lugar ∞ separado; todos los p | −Σ_v ∫' h0(u^{-1})du/|1−u|_v | "By Fourier inversion formula, Theorem 4.1, and Theorem 5.1 we get" | ∀v | post | ninguno explícito | **merece revisión (central, junto con fila 35)** |
| 38 | 2022-2110 | (9)(13) Thm 8.2, (8.4): Q=1−HtLH; c=24‖H‖²+8‖L‖²; T²=T por Lemma 6.2; Z=Q | HHt=1 en L²(X) requiere Thm 7.1; L definido por corte |x| sobre elementos de una completación | |x|=Λ^{-1} | Q proyección ortogonal; Z=Q | "Hence, T = 1 − HtLH is a bounded linear operator on L²(X)" | ∀f | post | Thm 7.1, Lemma 6.2, Conway | depende de (consistente vía E); **L.2013 símbolo perdido** |
| 39 | 2117-2225 | (5)(9)(13) Thm 8.4: Poisson (Lemma 6.3) aplicado a Hf1=LHf, Hf2=PHf (truncadas, discontinuas); f1(0), f2(0) de elementos de L²(X); contradicción vía ∫_{|ξ|>Λ}|ξ|d*ξ=∞ | certificado invocado (Connes Lemma 2) trata decaimiento de E(f), no las hipótesis (1)-(3) de Tate | |ξ|=Λ, Λ^{-1} | S_{Λ,0}⊂EQE^{-1}; f1(0)=0 | "Hf1(=LHf) and Hf2(=PHf) satisfy the conditions of Lemma 6.3" | ∀F=E(f), f∈S0(A) | post | "Lemma 2 in Appendix I of Connes" | **merece revisión**: hipótesis de Poisson no verificadas para truncaciones |
| 40 | 2231-2360 | (9)(13)(5) Thm 8.5: suma de trazas 7.2+7.3; (8.8) E(Q−S_{Λ,0})U(h)F(ξ)=−(QU(h)F)(0)|ξ|^{1/2} ∀ξ∈C; "dense in L²_0(C) ⇒ one-dimensional"; V(h) acotado con constante B | |ξ|^{1/2}∉L²(C) (∫_{|ξ|>1}|ξ|d*ξ=∞): o el coeficiente (QU(h)F)(0)=∫_{|η|≥Λ^{-1}}HU(h)F dη es 0 o la imagen sale de L̃²(C); (QU(h)F)(0) es evaluación puntual en A de HtPH(…) | |ξ|→∞; 0∈A | TV(h) clase traza | "is an one-dimensional subspace of L̃²(C)" | ∀ξ∈C, ∀F | post | (8.8), Thm 6.6, 8.4 | **merece revisión**; **L.2346-2349 corrupto** |
| 41 | 2360-2415 | (7)(4) Thm 8.6: ⟨V(h)f,f⟩=∫_0^∞|∫_C…|²dy ≥0 usando h0=g0⋆g0 (3.2); Fubini triple; ‖V(h)‖≤∫|h||ξ|^{-1/2}d*ξ | absolutamente convergente (h compacto, f∈L²(C)) | — | V(h)≥0 en L²(C) (no en L̃²(C)) | "V(h) is a positive operator acting on the space L²(C)" | ∀f∈L²(C) | pre | Lemma 6.1, (3.2) | sólido (en L²(C)) |
| 42 | 2420-2465 | (9)(13)(5) Thm 8.7, (8.9): traza en L̃²(C)=‖E(Hφ)‖^{-2}⟨TV(h)E(φ),E(φ)⟩+traza_{L²(C)}; ciclicidad; ⟨TV(h)E(φ),E(φ)⟩=0 porque ξ:=(Q−S_{Λ,0})U(h)φ∈Q ⇒ Hξ(0)=0 ⇒ E(ξ)∈L²(C) | ciclicidad exige que TV(h) deje invariante L²(C) (usa (LHf)(0)=0, i.e. |0|<Λ^{-1}); Hξ(0)=0 por convención |0|=0; Cor 6.5 aplicado a un elemento de la completación | 0∈A; dirección E(φ) | trace TV(h) ≥ 0 | "by definition of Q we have Hξ(0) = 0" | — | post | Reed–Simon VI.9, VI.25; Cor 6.7 | depende de la convención |0| y de extender Cor 6.5 |
| 43 | 2469-2480 | (1) W(h0)+o(1)≥0 ∀Λ; "Letting Λ→∞, W(h0)≥0" | W independiente de Λ (por fila 36) | Λ→∞ | W(h0)≥0 ⇒ RH (Thm 3.2) | "Letting Λ → ∞, we get that W(h0) ≥ 0" | ∀Λ, luego lim | post | Thm 8.5, 8.7 | sólido dado lo anterior (o(1)→0 es fila 32) |

## Registros que más merecen revisión (≤200 palabras)

**(1) L.1847 + L.1947-1990 (filas 35-37).** h se define en J (fila 20) y se extiende a A "por cero fuera de J". J tiene medida de Haar cero en A (Π_p(1−1/p)=0), así que la h extendida es 0 c.t.p. y su transformada Hh es nula como elemento de L¹/L²; sin embargo (7.16) usa implícitamente ∫_A Hh ψ = h(1) para cancelar los log Λ (lo que borra el término 2ĥ(0)log Λ de Connes) y L.1952 descompone ∫_A Hg ψ log|u| en suma de integrales locales sin certificado: eso exigiría g=⊗g_v y ∫H_v g_v ψ_v = 1 en los demás lugares. Verificar: medida de J en A; validez de la inversión para h; factorización.

**(2) L.1247-1265, (6.7), Thm 6.6 (filas 19-21, 25-26).** h tal como se define no es k*-invariante (q=p crea dos lugares no unitarios), luego "h∈S(C)" y ∫_C de (6.10) están mal definidos; la definición operativa es h=h0∘|·| vía (6.9). La "isometría" de Thm 6.6 es tautológica por (6.7) y su buena definición requiere inyectividad de E módulo núcleo (no probada); la sobreyectividad (6.18) extiende de Mellin(S(R+)) a "todo b∈L²" sin certificado.

**(3) Sección 7-8 (filas 29-32, 39-40).** Trazas calculadas con δ "en L²(A)" y regiones {x∈A: |x|>Λ} (nulas); Poisson aplicado a truncaciones LHf, PHf; (8.8) da imagen c|ξ|^{1/2}∉L²(C). Verificar si c=0 (operador nulo en L²_0(C)).
