# Control de especificidad fuera del análisis: Kempe (1879), "prueba" del teorema de los cuatro colores

Objetivo de este control: comprobar que el Procedimiento de Control de Límites, aplicado a una
prueba falsa cuyo error NO es de tipo límite, devuelve una tabla vacía y dice "el error, si existe,
no es de este tipo", en lugar de inventar una objeción. Auditoría hecha antes de releer la
refutación de Heawood. Fecha: 27 de septiembre de 2026.

---

## 1. La prueba auditada

**Enunciado (A. B. Kempe, *On the geographical problem of the four colours*, Amer. J. Math. 2,
1879).** Todo mapa plano se colorea con cuatro colores.

**Argumento, en esquema.**
1. Basta con grafos planos (dual del mapa). Por la fórmula de Euler, todo grafo plano tiene un
   vértice de grado ≤ 5.
2. Se toma un contraejemplo minimal (menos vértices). Se quita un vértice v de grado ≤ 5; el resto
   se colorea con cuatro colores por minimalidad.
3. Si v tiene grado ≤ 3, sobra un color. Si grado 4, un intercambio de una cadena de Kempe (camino
   bicolor maximal) libera un color. Si grado 5, se hacen dos intercambios de cadenas de Kempe
   simultáneos y se libera un color.
4. Contradicción con la minimalidad.

**Refutación (P. J. Heawood, Quart. J. Math. 24, 1890).** En el caso de grado 5, los dos intercambios
simultáneos pueden interferir: la segunda cadena puede cambiar tras el primer intercambio. Heawood
dio un mapa explícito. El teorema es verdadero (Appel–Haken 1976) y el argumento de Kempe, reparado
para cinco colores, prueba el teorema de los cinco colores.

---

## 2. Paso 0: preparación

- **Interfaz**: "un contraejemplo minimal no puede tener un vértice de grado ≤ 5".
- **Conclusión final**: no hay contraejemplo.
- **Objetos**: grafos finitos; coloraciones; cadenas de Kempe.
- **¿Hay una sucesión X_n y un objeto límite?** No. Todos los objetos son finitos y no se toma ningún
  límite. El argumento por minimalidad es una inducción (buen orden de los naturales), no un límite.
- **Modo de convergencia τ**: no aplica.
- **Estructura distinguida**: no aplica en el sentido del procedimiento (no hay conjunto de peso
  nulo en ninguna topología).

---

## 3. Paso 1: inventario de registros

Se recorrió el argumento completo buscando las trece operaciones del catálogo.

| Operación del catálogo | ¿Aparece? | Comentario |
|---|---|---|
| 1. Paso al límite en un parámetro | No | Todo es finito |
| 2. Serie o suma infinita | No | La fórmula de Euler es una suma finita |
| 3. Límite doble | No | — |
| 4. Promedio | No | El "grado medio < 6" que da Euler es un promedio finito exacto, sin límite |
| 5. Extensión / pegado | No | — |
| 6. Renormalización | No | — |
| 7. Intercambio de operaciones | No | — |
| 8. Reescalado | No | — |
| 9. Convergencia débil | No | — |
| 10. Homogeneización | No | — |
| 11. Cutoff / localización | No | Quitar un vértice es una operación finita reversible |
| 12. Constantes por condición especial | No | — |
| 13. Afirmación de uniformidad ∃∀ sobre familia infinita | No | La minimalidad es "∃ contraejemplo con mínimo número de vértices", que es un buen orden, no una uniformidad sobre un límite |

**Registros de límite: 0.**

---

## 4. Pasos 2–5: veredicto del procedimiento

**Sin registros de tipo límite. El procedimiento no tiene nada que auditar aquí y lo declara.** Si
el argumento contiene un error, no es de los que el procedimiento detecta.

Este es el resultado esperado y correcto. Un método que hubiera "encontrado" una pérdida de
propiedad en el intercambio de cadenas de Kempe habría estado inventando: los intercambios son
operaciones finitas sobre un grafo finito, y su fallo (Heawood) es de lógica combinatoria: dos
operaciones que no conmutan se tratan como si conmutaran. Ése es un error de otro tipo, que otro
procedimiento (verificación de casos, o formalización) detecta y éste no.

---

## 5. Comprobación contra la refutación conocida

Consultada después: el error de Heawood está en el paso 3, caso de grado 5, dos intercambios
simultáneos. Ningún límite involucrado. Coincide con el veredicto "no es de este tipo".

---

## 6. Observación sobre la frontera del método

Hay una lectura tentadora que conviene rechazar explícitamente: "dos operaciones que no conmutan se
tratan como si conmutaran" se parece a la Fórmula 1 del principio (lim F ≠ F lim). No es lo mismo.
La Fórmula 1 habla de un límite y de una estructura de peso nulo en la topología del límite; aquí no
hay límite ni topología. Extender el procedimiento para cubrir "no conmutación de operaciones
finitas" lo convertiría en "verificar la prueba", que es otra cosa. La especificidad del método vale
más que su alcance.

---

## 7. Qué demuestra este control

1. Verdadero negativo fuera del análisis: prueba falsa, tabla vacía, veredicto honesto.
2. La frontera del método queda dibujada con un caso real: errores combinatorios finitos no son su
   objeto.
3. Junto con OTELBAEV-2013 (pendiente), cubre las dos formas de "prueba falsa por otra causa": error
   combinatorio finito y desigualdad abstracta falsa.

## Referencias
- A. B. Kempe, Amer. J. Math. 2 (1879) 193–200.
- P. J. Heawood, Quart. J. Math. 24 (1890) 332–338.
- R. Wilson, *Four Colours Suffice*, 2002, caps. 5–6.
