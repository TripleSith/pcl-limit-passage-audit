# Principio de persistencia de estructura distinguida bajo límites (formalización)

Autor: Dario Giménez. Asistencia: Claude Fable 5.1 (Anthropic). Versión 22-09-2026.

## 1. Enunciado intuitivo (original)
En cualquier formación topológica con origen cierto, como una semirrecta con origen, el promedio de
puntos conectados por punto es 1,999... y tiende a 2, pero no puede asumirse igual a 2: el primer punto
tendrá siempre una sola conexión por ser el inicio. Lo mismo para cualquier propiedad física con un
punto cuantizable de origen: su tendencia al infinito no lo rompe ni lo anula. Hacerlo equivaldría a
convertir la semirrecta en un círculo, cómodo para el cálculo pero no real.

## 2. Lema modelo (grafos)
Sea P_n el camino con vértices {0,1,...,n} y raíz o = 0.

(a) Grado medio: d̄(P_n) = 2n/(n+1) = 2 − 2/(n+1) → 2.
(b) Grado de la raíz: deg_{P_n}(0) = 1 para todo n.
(c) Límite enraizado (Gromov–Hausdorff puntuado, raíz fija en 0): la semirrecta N, con deg(0)=1.
(d) Límite de Benjamini–Schramm (raíz uniforme al azar): el camino biinfinito Z, con deg = 2 c.s.

Los dos límites existen y son distintos. No hay contradicción con "1,999... = 2": el número 2 es el
límite del funcional (a); el funcional (b) tiene límite 1. Son funcionales distintos sobre la misma
sucesión, y la elección de la topología de convergencia decide cuál sobrevive.

Forma general:
    lim_n F(X_n) ≠ F(lim_n X_n)
cuando F depende de una estructura distinguida (origen, borde, defecto, condición inicial) que la
noción de convergencia empleada no conserva.

## 3. Versión analítica (la que se aplica a EDP)
Sea {u_τ}_{τ→0} una familia de campos y S_τ ⊂ R^3 un conjunto distinguido con |S_τ| → 0
(ejemplo: el núcleo B(c√τ)). Sea P una propiedad que u_τ cumple sobre S_τ para todo τ.

Hecho 1 (ceguera de los observables integrales). Si un funcional I es continuo respecto de una
topología en la que S_τ tiene peso nulo (L^p, C^m sobre compactos que evitan el origen, promedios),
entonces I no distingue entre campos que cumplen P sobre S_τ y campos que no.

Hecho 2 (persistencia sólo por rigidez). P sobrevive al límite τ→0 sobre un conjunto fijo únicamente
si existe un mecanismo de rigidez que propaga P desde S_τ hasta un conjunto de medida positiva
independiente de τ. Ejemplos de mecanismo: teorema de identidad para funciones analíticas,
continuación única, ley de conservación exacta, monotonía.

Hecho 3 (la brecha C^∞ / analítica es exactamente esta pérdida). Las estimaciones del tipo
    ∀ m ∃ C_m : |∂^m f| ≤ C_m
bastan para C^∞ pero no controlan la familia completa de órdenes. La analiticidad exige
    ∃ M, a ∀ α : |∂^α f| ≤ M a^{-|α|} |α|!
Una construcción orden por orden, con constantes y entornos que dependen del orden, produce lo
primero y en general destruye lo segundo. Ese es el mecanismo de rigidez que se pierde.

## 4. Instancias verificadas en el caso Navier–Stokes (OpenAI 2026 / CIV 2026)
| Estructura distinguida | Propiedad P sobre S_τ | Observable ciego | Mecanismo de rigidez ausente | Fuente |
|---|---|---|---|---|
| Núcleo B(c√τ) | Axisimetría exacta | Normas en bola fija | Analiticidad + teorema de identidad (CIV §2.2, §2.3) | CIV Thm 1.1 |
| Punto (0,1) | Fuerza plana: ∂^α F_j(0)=0 | Datos de Taylor finitos | Analiticidad ⇒ f≡0 cerca ⇒ regular | OpenAI (10.6); CIV Cor. 2.3 |
| Eje r=0 | u_z(0,t) = j_0 τ^{-1/2-h} ≠ 0 con u_z≡0 en exterior de puro giro | Cualquier promedio | Analiticidad propagaría el cero exterior al eje | CIV Rem. 2.6, nota 9 |
| Orden de derivación m | Cota |∂^m R| ≤ C_{m,N} q^N | C^∞ | Uniformidad ∃C ∀m | OpenAI Lemma 5.4, p. 59 y p. 61 |

## 5. Criterio de auditoría (para cada pasaje del manuscrito)
Para cada operación de límite, suma infinita, promedio, extensión por cero o integral renormalizada:
1. ¿Cuál es la estructura distinguida involucrada (eje, origen, t=1, q=0, borde de soporte, radio de empalme)?
2. ¿Qué propiedad se afirma preservada y en qué topología?
3. ¿La uniformidad es "∀ orden ∃ C" o "∃ C ∀ orden"?
4. ¿Hay un mecanismo de rigidez que justifique que la propiedad pase al límite sobre un conjunto fijo?
5. ¿Alguna propiedad NECESARIA para la conclusión (blow-up, f ∈ C^∞_c, energía, unicidad) queda en el
   caso "sí a orden finito, no en el límite"?
Sólo un "sí" en 5 constituye una objeción. Un "sí" en 3 (∀∃) sin 5 es una limitación del alcance, no
un error; CIV es el ejemplo.
