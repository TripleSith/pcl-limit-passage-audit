# Control positivo histórico 4: Whitehead (1934), "toda 3-variedad abierta contráctil es R³"

Aplicación del Procedimiento de Control de Límites a un enunciado falso de topología, con error
conocido y contraejemplo del propio autor. Auditoría hecha sobre la estructura del argumento;
la refutación se consulta después. Fecha: 27 de septiembre de 2026.

---

## 1. La prueba auditada

**Enunciado (J. H. C. Whitehead, *Certain theorems about three-dimensional manifolds (I)*, Quart.
J. Math. Oxford 5, 1934).** Toda 3-variedad abierta contráctil es homeomorfa a R³. Consecuencia
buscada: la conjetura de Poincaré (una 3-variedad cerrada simplemente conexa menos un punto es
contráctil, luego sería R³, luego la variedad sería S³).

**Argumento, en esquema.** Una 3-variedad abierta M se agota por una sucesión creciente de
subvariedades compactas con borde, M₁ ⊂ M₂ ⊂ …, M = ∪ M_n. Si M es contráctil, cada inclusión
M_n ⊂ M_{n+1} puede tomarse homotópicamente trivial (M_n es contráctil dentro de M_{n+1}), y las M_n
pueden tomerse "cubos con asas". De la trivialidad homotópica de cada inclusión se concluye que la
unión es R³.

**Refutación (Whitehead, *A certain open manifold whose group is unity*, Quart. J. Math. Oxford 6,
1935).** La variedad de Whitehead W = ∪ T_n, con T_n toros sólidos anidados según el enlace de
Whitehead (T_n se enrolla en T_{n+1} como la componente de un enlace de Whitehead, homotópicamente
trivial pero no geométricamente trivial), es contráctil y no es homeomorfa a R³: no es simplemente
conexa en el infinito. Todas las etapas finitas cumplen lo que el argumento pide; el límite no.

---

## 2. Paso 0: preparación

- **Interfaz**: "si cada M_n es contráctil en M_{n+1}, entonces ∪ M_n ≅ R³".
- **Conclusión final**: M ≅ R³ (y de ahí Poincaré).
- **Objetos finitos X_n**: las subvariedades compactas M_n del agotamiento.
- **Objeto límite**: M = ∪ M_n (unión creciente, límite directo).
- **Modo de convergencia τ**: límite directo de espacios topológicos por inclusiones.
- **Estructura distinguida S_n**: el "infinito" de M, es decir, los complementos M ∖ M_n y los lazos
  que viven en ellos. Pesa cero en τ: el límite directo solo registra lo que ocurre dentro de algún
  M_n; nada de lo que se afirma sobre M_n ve el complemento.

---

## 3. Paso 1: inventario de registros

| # | Pasaje | Operación | Modo τ | Estructura | Propiedad P | Justificación | Uniformidad | pre / post | Certificado | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | "M se agota por compactos M_n" | 11 (localización) | — | — | existencia de agotamiento | M es σ-compacta | ∀n | pre | topología general | sólido |
| 2 | "cada M_n es contráctil en M_{n+1}" | ninguna (a etapa finita) | — | M_n | inclusión homotópicamente trivial | M contráctil + compacidad de M_n | ∀n ∃ homotopía en M_{n+1} (tras reindexar) | pre | contractibilidad de M | sólido |
| 3 | "M_n está contenido en una 3-bola de M_{n+1}" (o equivalente: la inclusión es geométricamente trivial) | 13 (uniformidad implícita) | — | M_n y su complemento en M_{n+1} | trivialidad geométrica de la inclusión | se deduce de 2 (no se justifica) | necesita: ∀n ∃ bola B con M_n ⊂ B ⊂ M_{n+1} | pre (a cada etapa) pero es la propiedad que el registro 4 propaga | **ninguno**: homotopía ≠ isotopía en dimensión 3 | **objeción** (véase §4) |
| 4 | "luego ∪ M_n ≅ R³" | 1 (límite directo) | límite directo | el infinito de M | simple conexión en el infinito: ∃K compacto ∀L ⊃ K compacto, todo lazo en M∖L es trivial en M∖K | de 3, por un argumento de bolas anidadas | ∃K ∀L (sobre la familia infinita de compactos) | **post** | Brown 1961 (unión creciente de bolas es R³) exige el registro 3 | rota si 3 falla |

---

## 4. Pasos 2–4: etiquetado, certificados, eslabón

La propiedad en juego tiene dos versiones que el argumento no distingue:

- **P_homotópica**: la inclusión M_n → M_{n+1} es nula-homotópica. Vale a cada etapa (registro 2).
  Es una propiedad de mapas, insensible a cómo M_n se sitúa dentro de M_{n+1}.
- **P_geométrica**: M_n está contenido en una 3-bola de M_{n+1}, o equivalentemente los lazos del
  complemento M_{n+1} ∖ M_n que "enlazan" a M_n son triviales en el complemento. Es la que hace falta
  para que la unión sea R³: la unión de una sucesión creciente de bolas es R³ (Brown), y la simple
  conexión en el infinito es la propiedad post que R³ tiene y que se transmite solo por P_geométrica.

El registro 3 pasa de P_homotópica a P_geométrica sin certificado. En dimensión 3 la diferencia es
exactamente el enlace de Whitehead: un toro sólido T_n dentro de T_{n+1} cuyo núcleo es
homotópicamente trivial en T_{n+1} pero no está contenido en ninguna bola de T_{n+1}, porque el
meridiano de T_{n+1} no es trivial en T_{n+1} ∖ T_n.

**Eslabón crítico (registro 4)**: la simple conexión en el infinito es una afirmación ∃K ∀L sobre la
familia infinita de compactos. Se afirma para el límite a partir de una propiedad de cada etapa que
no la implica. En el vocabulario del principio: el infinito de M es la estructura distinguida, pesa
cero en el límite directo, y solo un certificado geométrico (isotopía, bola anidada) la lleva al
límite.

**Certificado que faltaría**: que cada M_n esté contenido en una 3-bola de M_{n+1}. Con ese
certificado el teorema es verdadero y elemental (Brown). El teorema verdadero que sobrevive es
precisamente ése: una 3-variedad abierta es R³ si y solo si admite un agotamiento por 3-bolas.

---

## 5. Paso 5: veredicto

**Objeción**, con los cuatro datos:
1. **Registro**: #3, el paso de trivialidad homotópica a trivialidad geométrica de la inclusión.
2. **Propiedad**: contención en una bola / simple conexión en el infinito.
3. **Paso posterior que la invoca**: #4, la identificación de la unión con R³, y toda la conjetura de
   Poincaré que dependía de ella.
4. **Certificado ausente**: nada impide que M_n se enlace consigo mismo dentro de M_{n+1} de forma
   homotópicamente invisible.

Clasificación: **pérdida puntuada** con invariante discreto. El invariante es booleano (simplemente
conexo en el infinito o no) y por tanto no puede "perderse un poco": cada etapa lo tiene, el límite
no.

---

## 6. Comprobación contra la refutación conocida

Consultada después: la variedad de Whitehead es exactamente la unión creciente de toros sólidos con
inclusiones homotópicamente triviales y geométricamente no triviales; es contráctil (por la
trivialidad homotópica de cada inclusión, que sí pasa al límite directo) y no es simplemente conexa
en el infinito (por la no trivialidad geométrica, que el límite directo no ve). Coincide con el
registro 3 como origen y con el 4 como consecuencia. Literatura: Whitehead 1935; Kirby, *The
topology of 4-manifolds*, cap. XIII; Rolfsen, *Knots and Links*, §3.

---

## 7. Modelo de entrada y salida (estructural)

| | Entrada A (con certificado) | Entrada B (sin certificado) |
|---|---|---|
| Construcción | T_n toros sólidos anidados con el núcleo de T_n dentro de una bola de T_{n+1} (enlace trivial) | T_n anidados según el enlace de Whitehead |
| Propiedad a cada etapa | inclusión nula-homotópica: sí | inclusión nula-homotópica: sí |
| Certificado (bola anidada) | sí | no |
| Contráctil el límite | sí | sí |
| Simplemente conexo en el infinito | sí | **no** |
| Unión | R³ | variedad de Whitehead, no ≅ R³ |

Las dos entradas coinciden en todo lo que el argumento de 1934 verifica etapa a etapa, y difieren
solo en el certificado. El límite las separa en el invariante discreto. Nota para el documento de
física: ninguna lectura física directa; sí una lección metodológica: un invariante entero de "cómo
se ve el infinito" no se decide con datos finitos sin un certificado geométrico.

---

## 8. Qué demuestra este control

1. El test funciona en topología pura, sin ninguna desigualdad: la señal es un cuantificador ∃K ∀L
   sobre una familia de compactos, y una propiedad homotópica usada como si fuera geométrica.
2. El certificado que pide (bolas anidadas) es el teorema verdadero.
3. Un invariante discreto es el caso más limpio de "pérdida puntuada": sin gradación posible.

## Referencias
- J. H. C. Whitehead, Quart. J. Math. Oxford 5 (1934) 308–320; 6 (1935) 268–279.
- M. Brown, *The monotone union of open n-cells is an open n-cell*, Proc. AMS 12 (1961).
- R. Kirby, *The topology of 4-manifolds*, LNM 1374, 1989, cap. XIII.
- D. Rolfsen, *Knots and Links*, 1976, §3.
