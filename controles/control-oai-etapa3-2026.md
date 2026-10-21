# Control OAI-ETAPA3 (9 de octubre de 2026): dos límites de escala en probabilidad de la colección openai/math

**Qué se probó.** Etapa 3 del plan (`CANDIDATOS-openai-math.md`), adelantada sobre la etapa 2 porque los límites de escala en probabilidad son el terreno natural del procedimiento y el campo donde OpenAI tuvo que reparar el 6-10. Dos manuscritos sin Lean, sin corrección ni retiro al 7-10, sin comentario de expertos (VibeMathed no los lista): 225 (six-vertex balanceado → GFF, 0 < c ≤ 2) y 226 (double-dimer del semiplano → CLE₄). Cuatro lectores ciegos; agente de literatura (`informes/oai-etapa3-literatura.md`); integrador con cotejo de siete referencias en PDF (`informes/oai-etapa1ter-cotejo-integrador.md` §C–F).

| Caso | Manuscrito (fecha, líneas) | Tramos / registros | Veredicto | Cotejo del integrador |
|---|---|---|---|---|
| OAI-225 | *The Gaussian free field limit of the balanced six-vertex model with variance multiplier 1/arcsin(c/2)* (23-09, 7234) | 3 / 259 (79+86+94) | **Sin objeción**; "merece revisión": existencia de P_c para c ≥ 1 (externo), LT Thm 13.16 "of the 2020 preprint", inducción de desplazamiento de raíces no escrita, símbolo de Toeplitz afirmado, construcción de nails en c = 2 tomada del interior de una prueba ajena; ~8 observaciones de redacción | DKLM Thms 2.2, 4.3, 4.4, 4.5 y ec. (6) **enunciados para c ∈ [1,2]** (resuelve la duda de rango); (30) es suma sobre emparejamientos ✓; LT Thm 13.16 ✓ con la condición c² ≥ max(1,1) escrita tal cual; DCKKMO Def 3.8 = biyección de bucles con palabras reducidas, probada en §3.6 antes de la Prop 3.9 ✓ (enunciado intermedio, no solo "métodos"). Sin cotejar: estabilidad de los nails dentro de la prueba; símbolo de Toeplitz |
| OAI-226 | *The curve scaling limit of half-plane double dimers* (23-09, 2300) | 1 / 85 | **Sin objeción**; 3 perímetros "verificar enunciado" (BI §2, BI Thm 4.2(2), BC p. 2788); 4 observaciones de redacción | BI §2 ✓ (unicidad delegada a Dubédat §5.4); BI Thm 4.2(2) (4.17) ✓ exacto, con cadena BI → Bai–Wan Cor 1.7; BC ✓ (finitud macroscópica del ensamble anidado) |

Registros de la etapa: 344. Acumulado de negativos sin objeción (sin contar reparaciones): 1165 + 344 = 1509 en 12 pruebas; con las cuatro reparaciones de la etapa 1 ter: ~1717.

## 1. Lo que los lectores señalaron y cómo se resolvió

- **225, rango de c.** Los tres lectores dudaron de que los teoremas de DKLM usados en 1 ≤ c < 2 valieran fuera de √3 ≤ c ≤ 2. Cotejo: DKLM enuncia 2.2, 4.3, 4.4, 4.5 y Cor 4.6 para c ∈ [1, 2]; solo su teorema GFF principal (y la invariancia rotacional Thm 4.1, "en preparación" en la versión citada) se restringe a Δ ∈ [−1, −1/2]. El manuscrito usa exactamente lo que vale en [1, 2] y suministra su propia invariancia rotacional en c = 2.
- **225, c = 2.** El Lema A.4 reutiliza un enunciado intermedio de DCKKMO §3.6 (similitud homotópica con biyección de bucles, Def 3.8). Es más fuerte que "se sigue de sus métodos" y más débil que un teorema numerado; queda como perímetro de confianza del que depende el Teorema 1.1 en c = 2.
- **225, lo propio.** Según la literatura, el GFF en el plano con esta constante para c ∈ [√3, 2] es de DKLM (03-2026) y el manuscrito lo cita; lo nuevo es 0 < c < √3, sobre todo 0 < c < 1 (sin FKG), por Bethe ansatz. La normalización propia vale solo en c < 1; en 1 ≤ c < 2 el valor se importa de DKLM tras la convergencia (declarado).
- **226, perímetro.** Todo el contenido continuo entra por dos entradas humanas (ley del semiplano; convergencia de laminaciones reducidas). Lo que el manuscrito añade es la tirantez de curvas sin RSW y la identificación por acoplamiento con una copia canónica. Según Basok–Izyurov (01-2025) ese era exactamente el paso abierto.

## 2. Paso 6: lo que las pruebas sacrifican (calibrado)

- 225: ninguna constante uniforme en c (declarado); nada cuantitativo cerca de c = 0 o c = 2; la masa espectral en f = 1 (vacío) se pierde en el límite de dilatación (inocuo); los momentos uniformes en malla viven en §7 y no en la representación angular.
- 226: bucles de diámetro ≤ ε invisibles para la métrica; sin tasas; solo semiplano Temperleyano con esta raíz; el borde se controla por la ley límite; orientación y parametrización perdidas; convergencia en ley, no acoplada.

## 3. Lo que este control dice del procedimiento

1. **Columna "enunciado atribuido".** Siete cotejos en PDF a partir de las frases exactas que registraron los lectores; todos coincidieron. Es el mismo patrón de la etapa 1 (13/14) y de la etapa 1 ter: los manuscritos de openai/math citan con precisión de número de ecuación y página, y los enunciados existen.
2. **Perímetros de dos niveles.** Varias citas delegan a su vez (BI → Dubédat / Bai–Wan; DKLM tras (6) → Sheffield; GL App. A → GM21). Conviene anotar en la ficha la profundidad de la cadena.
3. **Ciego real.** Los lectores no sabían que DKLM ya cubría [√3, 2]; su lectura de que el texto "importa el valor tras la convergencia" coincide con lo que la literatura confirma, lo que sugiere que la calibración de "qué es propio" se puede leer del texto sin contexto externo.

## Archivos
- fichas: `controles/FICHA-oai-225.md`, `FICHA-oai-226.md`
- informes: `informes/oai-225-tramo1/2/3.md`, `oai-226-lector.md`, `oai-etapa3-literatura.md`, `oai-etapa1ter-cotejo-integrador.md`
- referencias: `fuentes/refs/arxiv-{2603.06268v1,2012.11672v2,2004.15025v1,2501.01574v1,1809.00690v2}.{pdf,txt}`
