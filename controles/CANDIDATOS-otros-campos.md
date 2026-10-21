# Candidatos fuera de fluidos: topología, geometría, variaciones, relatividad, combinatoria

Fecha: 26 de septiembre de 2026. Criterio añadido: preferir casos donde la propiedad en juego es un
**invariante entero** (grado, índice, π₁, dimensión, característica de Euler, carga topológica), porque
un entero no puede perderse "un poco": o pasa al límite o salta. Para un invariante entero el
certificado es siempre del mismo tipo: convergencia en una topología en la que el invariante es
localmente constante (uniforme para el grado; Cheeger–Gromov con radio de inyectividad para el tipo
de difeomorfismo; continuidad Fredholm para el índice; identidad de energía para la carga en
fenómenos de burbujeo).

Regla de honestidad, igual que antes: auditar antes de leer la refutación; documentar aunque no
coincida. Los hallazgos salen de la tabla, no de la intención.

---

## Tabla resumen

| # | ID | Campo | Prueba / afirmación | Refutación conocida | Tipo de test | Invariante o propiedad que se pierde | Tamaño | Prioridad |
|---|---|---|---|---|---|---|---|---|
| 1 | DIRICHLET-1857 | Cálculo de variaciones / análisis | Riemann (1851, 1857), vía el "principio de Dirichlet": el mínimo de la integral de Dirichlet se alcanza | Weierstrass 1870: el ínfimo puede no alcanzarse; Hilbert 1900 lo repara (método directo) | Positivo histórico | "Pertenecer a la clase admisible" del límite de una sucesión minimizante (post, sin certificado de compacidad ni semicontinuidad) | 1 página | Alta, inmediata |
| 2 | WHITEHEAD-1934 | Topología de 3-variedades | Whitehead: toda 3-variedad abierta contráctil es homeomorfa a R³ | Whitehead 1935: la variedad de Whitehead, unión creciente de toros sólidos anidados, es contráctil y no es R³ | Positivo histórico | Simple conexión en el infinito (invariante discreto) bajo un límite de construcción anidada | 2–3 páginas | Alta |
| 3 | LIFSHITZ-KHALATNIKOV-1963 | Relatividad general | Lifshitz y Khalatnikov: las singularidades cosmológicas no son genéricas (conteo de funciones arbitrarias en una expansión asintótica) | Penrose 1965 (teorema de singularidad); Belinski–Khalatnikov–Lifshitz 1970 corrigen su propio análisis | Positivo histórico, física | Genericidad, deducida de una serie formal tratada como representación completa (operaciones 2 y 13) | 5–10 páginas relevantes | Alta: conecta con la parte de relatividad del proyecto |
| 4 | KEMPE-1879 | Combinatoria / topología de grafos | Kempe: prueba del teorema de los cuatro colores | Heawood 1890: fallo en el intercambio de cadenas de Kempe con dos cadenas simultáneas | **Especificidad fuera del análisis**: el error no es de tipo límite | Ninguna de tipo límite; el PCL debe decir "sin registros de límite; el error, si existe, es de otro tipo" | 3 páginas | Alta: es el control de "no inventar objeciones" en otro campo |
| 5 | AMPERE-1806 | Análisis | Ampère: toda función continua es derivable salvo en puntos aislados | Weierstrass 1872: función continua no derivable en ningún punto | Positivo histórico | Existencia del límite del cociente incremental, asumida al tomar el límite de una aproximación | 1–2 páginas | Media |
| 6 | BUBBLING (Sacks–Uhlenbeck 1981 / Parker 1996) | Análisis geométrico | Compacidad de aplicaciones armónicas y de instantones: la carga o energía entera se conserva en el límite si no hay pérdida en los cuellos | No es un error: es un teorema con certificado explícito (identidad de energía). Historia: la ausencia de pérdida en cuellos se probó años después de los primeros teoremas de compacidad | **Negativo con certificado no trivial**: caso donde el invariante entero SÍ pasa al límite, y el PCL debe encontrar el certificado exacto | Grado / carga topológica bajo convergencia débil con concentración | 10–20 páginas | Media |
| 7 | KAPRANOV-VOEVODSKY-1991 | Topología algebraica / categorías superiores | Kapranov y Voevodsky: los ∞-grupoides estrictos modelan todos los tipos de homotopía | Simpson 1998: contraejemplo; Voevodsky lo reconoció y citó como motivación de las fundaciones univalentes | Especificidad moderna: error de identificación de estructuras, no de límite | Ninguna de tipo límite; pérdida de estructura por identificación | Pesado | Baja: solo como comentario de alcance |

---

## Detalle por candidato

### 1. DIRICHLET-1857 (el origen del "método directo")
- **Afirmación**: dada una región y valores en el borde, existe una función que minimiza la integral de
  Dirichlet ∫|∇u|², y esa función es armónica. Riemann la usó como base de su teoría de funciones
  (teorema de la aplicación conforme, superficies de Riemann).
- **Error**: se asume que el ínfimo se alcanza porque la integral es no negativa y "por tanto tiene
  un mínimo". Weierstrass (1870) mostró un funcional del mismo tipo, ∫(x u')² en (−1,1) con
  u(±1) = ±1, cuyo ínfimo es 0 y no se alcanza: toda sucesión minimizante converge a la función signo,
  que no es admisible.
- **En el vocabulario del PCL**: objetos finitos X_n = sucesión minimizante; τ = convergencia puntual
  o en L²; estructura distinguida = el punto x = 0 donde el peso se anula (¡otra vez el origen!);
  propiedad P = "el límite está en la clase admisible y tiene la energía límite"; etiqueta post;
  certificado ausente = compacidad de la sucesión en una topología donde el funcional es
  semicontinuo inferiormente (Hilbert 1900; hoy: espacios de Sobolev, Tonelli).
- **Modelo E/S**: entrada A con certificado, ∫u'² con las mismas condiciones (coercivo, mínimo
  alcanzado por u = x); entrada B de Weierstrass. Medir energía y distancia del límite a la clase.
- **Fuentes**: Riemann, *Grundlagen* (1851) y *Theorie der Abel'schen Functionen* (1857); Weierstrass,
  *Über das sogenannte Dirichlet'sche Princip* (1870, Werke II); Hilbert, *Über das Dirichletsche
  Prinzip* (1900, 1904); Monna, *Dirichlet's principle: a mathematical comedy of errors* (1975).

### 2. WHITEHEAD-1934
- **Afirmación** (Quart. J. Math. 1934): toda 3-variedad abierta contráctil es homeomorfa a R³. Iba a
  ser un paso hacia la conjetura de Poincaré.
- **Error y contraejemplo** (Whitehead 1935, "A certain open manifold whose group is unity"): la
  variedad de Whitehead, W = ∪ T_n con T_n ⊂ T_{n+1} toros sólidos anidados según el enlace de
  Whitehead, es contráctil pero no simplemente conexa en el infinito, luego no es R³.
- **En el vocabulario del PCL**: la construcción es un límite creciente (unión numerable). La
  propiedad "ser homeomorfo a R³" o, más finamente, "simplemente conexo en el infinito", se afirmaba
  para el límite a partir de propiedades de cada etapa finita (cada T_n es un toro sólido, cada
  inclusión es nula-homotópica). Eslabón crítico: un ∃∀ sobre la familia de compactos que agotan W
  (existencia de un compacto K fuera del cual todo lazo es trivial en W). Es la operación 1/2 con
  invariante discreto.
- **Modelo E/S**: sin cálculo numérico; modelo estructural: entrada A = unión de bolas anidadas
  (límite R³); entrada B = toros de Whitehead. Mismo tipo de límite, invariante distinto.
- **Fuentes**: J. H. C. Whitehead, Quart. J. Math. Oxford 5 (1934) 308–320 y 6 (1935) 268–279;
  Kirby, *The topology of 4-manifolds*; Gompf, *An infinite set of exotic R⁴'s* (contexto).

### 3. LIFSHITZ-KHALATNIKOV-1963
- **Afirmación** (Adv. Phys. 12, 1963): la solución general de las ecuaciones de Einstein cerca de una
  singularidad tiene menos funciones arbitrarias de las que exige la generalidad, luego las
  singularidades son propias de soluciones especiales (simétricas) y no aparecen en el caso genérico.
- **Refutación**: Penrose 1965 (incompletitud geodésica bajo condiciones genéricas) y luego los
  propios autores con Belinski (1970): el análisis anterior omitía la solución oscilatoria (mixmaster)
  y el conteo era incorrecto.
- **En el vocabulario del PCL**: el argumento pasa por una expansión asintótica cerca de la
  singularidad tratada como representación de la solución general (operación 2: serie formal), y por
  un conteo de funciones arbitrarias que es una afirmación de uniformidad sobre toda la clase de
  soluciones (operación 13). La estructura distinguida es la propia hipersuperficie singular. El
  entero determinante es el número de funciones arbitrarias.
- **Por qué importa aquí**: es el caso de "singularidad de otro tipo" que pedías, con un error
  histórico documentado en física, y enlaza con `relatividad/conexiones.md` sin mezclar hipótesis
  propias.
- **Fuentes**: Lifshitz & Khalatnikov, Adv. Phys. 12 (1963) 185–249; Penrose, Phys. Rev. Lett. 14
  (1965); Belinski, Khalatnikov & Lifshitz, Adv. Phys. 19 (1970) 525–573; Hawking & Ellis, *The Large
  Scale Structure of Space-Time* (1973), cap. 8.

### 4. KEMPE-1879
- **Afirmación**: demostración del teorema de los cuatro colores por reducción de configuraciones
  inevitables usando cadenas bicolores.
- **Error** (Heawood 1890): en el caso del vértice de grado 5, dos intercambios de cadenas de Kempe
  hechos simultáneamente pueden interferir; el argumento no es válido. El teorema es verdadero
  (Appel–Haken 1976), la prueba no.
- **Por qué está aquí**: no hay ningún límite en la prueba de Kempe. Es el control de especificidad
  fuera del análisis: el PCL, aplicado con honestidad, debe producir una tabla vacía de registros
  de límite y decir "el error, si existe, no es de este tipo". Si el PCL "encontrara" una objeción,
  sería una falsa alarma y habría que documentarla como fallo del método.
- **Fuentes**: Kempe, Amer. J. Math. 2 (1879); Heawood, Quart. J. Math. 24 (1890); Wilson, *Four
  Colours Suffice* (2002).

### 5. AMPERE-1806
- **Afirmación**: toda función continua es derivable salvo en puntos aislados (creencia general del
  siglo XVIII y principios del XIX; Ampère dio una "prueba").
- **Error**: se asume que el cociente incremental tiene límite (o que oscilaciones "infinitamente
  pequeñas" desaparecen): existencia de un límite afirmada sin certificado. Weierstrass 1872
  (y Bolzano ~1830, inédito) dieron funciones continuas sin derivada en ningún punto.
- **Modelo E/S**: entrada A, función Lipschitz (derivable c.t.p., Rademacher: certificado); entrada B,
  la función de Weierstrass Σ aⁿ cos(bⁿπx), medir los cocientes incrementales a escalas h → 0.
- **Fuentes**: Ampère, J. École Polytechnique 6 (1806); Weierstrass 1872 (Werke II); Hardy, *Weierstrass's
  non-differentiable function* (1916).

### 6. BUBBLING (control negativo con certificado no trivial)
- **Enunciado**: sucesiones de aplicaciones armónicas (o instantones) con energía acotada convergen,
  salvo en finitos puntos, a una aplicación límite más "burbujas"; la energía (y la carga entera) del
  límite más las burbujas iguala la energía inicial. La parte "sin pérdida en los cuellos" (Parker
  1996 para aplicaciones armónicas) es el certificado de que el entero pasa al límite.
- **Por qué está aquí**: es el ejemplo perfecto de propiedad post (carga entera) que SÍ tiene
  certificado, y de que el certificado no es trivial: durante años se conocía la compacidad sin la
  identidad de energía. El PCL debe localizar exactamente ese paso y su certificado. También muestra
  el caso "pointed" en estado puro: reescalar alrededor del punto de concentración recupera la
  burbuja que el límite débil pierde.
- **Fuentes**: Sacks & Uhlenbeck, Ann. Math. 113 (1981); Parker, J. Diff. Geom. 44 (1996);
  Uhlenbeck, Comm. Math. Phys. 83 (1982).

### 7. KAPRANOV-VOEVODSKY-1991 (solo comentario)
- Error de identificación, no de límite. Fuera del catálogo actual; documenta el límite de alcance
  del método junto con el caso abc.

---

## Orden propuesto para esta serie
1. DIRICHLET-1857 (hoy; una tarde; modelo numérico exacto).
2. WHITEHEAD-1934 (topología, invariante discreto; modelo estructural).
3. KEMPE-1879 (especificidad fuera del análisis; tabla vacía esperada).
4. LIFSHITZ-KHALATNIKOV-1963 (física; requiere el texto de 1963, ~60 páginas, de las que importan
   ~10; buscar "Lifshitz Khalatnikov 1963 Advances in Physics 12 185 Investigations in relativistic
   cosmology").
5. BUBBLING (negativo con certificado; requiere Sacks–Uhlenbeck y Parker).
6. AMPERE-1806 si sobra tiempo.

Con esto la tabla de validación tendría controles en análisis, fluidos, variaciones, topología,
relatividad y combinatoria, con positivos, negativos y especificidad en cada familia.
