# Erdős 712 · Una cota uniforme para el segundo término en uniformidad par

## Problema y resultado

30 de diciembre de 2026. **Resultado parcial.** El [catálogo](https://erdosproblemaday.com/problem/712) y [teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L13880-L13894) registran abierto el problema con 500 dólares. Se pide determinar, para cualesquiera enteros $s>r>2$, el límite $\pi(K_s^{(r)})=\lim_{n\to\infty}\operatorname{ex}_r(n,K_s^{(r)})/\binom nr$. El numerador es el máximo número de aristas de un hipergrafo $r$-uniforme en $n$ vértices sin una camarilla de tamaño $s$.

Usamos la convención complementaria $t(s,r)=1-\pi(K_s^{(r)})$. Mide la mínima densidad límite de una familia de $r$-conjuntos tal que todo $s$-conjunto contiene a alguno. En el régimen $s=r+1$ proponemos las siguientes cotas, que por complementación dan cotas superiores para el límite solicitado. Primero se toma el límite en $n$ con $r$ fijo.

* [Demostración uniforme](enlaces.md). Para todo entero $r\ge3$, con $A=\lfloor r^2/4\rfloor/[r(r-1)(r-2)]$ y $B=4/(r-1)+14/r$, obtenemos

$$
 t(r+1,r)\ge\frac1r+\frac{r-1}{r^5(A+B/r)}.
$$

El segundo sumando es $4/r^3+O(r^{-4})$. Hay también una desigualdad implícita más fuerte en (1).

* [Refinamiento por congruencias](residuos.md). Si $r\equiv2$ o $4\pmod6$,

$$
 t(r+1,r)\ge\frac1r+\frac6{r^3}-O(r^{-7/2}).
$$

No se determina aquí ningún valor exacto, ni se afirma que el exponente del segundo término sea óptimo. La mejora asintótica buscada se refiere a uniformidades pares crecientes. La comparación para cada $r$ pequeño debe hacerse por separado.

## Idea de la prueba

En una muestra de $r+1$ puntos, sea $M$ el número de aristas de la cubierta. Su primer momento y el segundo momento factorial relacionan la media de $(M-1)(r+1-M)$ con la densidad y la varianza del número normalizado de extensiones de una cara de tamaño $r-1$.

El primer argumento considera la extensión simultánea de dos parejas en un enlace de tres variables sin extender una pareja cruzada. Normalizamos cada fila de los enlaces para limitar el peso de una extensión. El segundo momento exige una cantidad mínima de configuraciones con dos caras presentes y dos ausentes. Este coste procede del interior del intervalo de $M$. El segundo argumento pasa a los complementos de las aristas en muestras de tamaño $r+3$. Allí, los grados de las parejas satisfacen restricciones de congruencia que fuerzan un coste adicional cerca de los extremos del intervalo. Para el residuo 4 aparecen dos excepciones realizables localmente. Mostramos que en una cubierta grande su frecuencia tiende a cero mediante un nuevo muestreo de vértices.

## Antecedentes y alcance

- [Lu y Zhao, 2009, ecuación (3) y teorema 2](https://people.math.sc.edu/lu/papers/turanimp.pdf#page=2) recogen la mejora de Chung y Lu de orden $r^{-2}$ para impares. Para pares su término depende del menor divisor primo de $r-1$. Es $1/(2r^3)+O(r^{-4})$ cuando $r\equiv4\pmod6$ y de orden menor cuando el menor primo es al menos cinco.
- [Lluis Eriksson, 4 de diciembre de 2026](https://airr.science/papers/ARR-2026-4VWV24SCDF84AVKX/) anuncia para $r\equiv2\pmod6$ y $r\ge8$ el término adicional $2(r-5)/[r(r+3)(r^2+4r+6)]$. La obstrucción módulo tres de esa clase tiene, por tanto, un antecedente directo. Aquí se separa su coste del que fuerzan los enlaces, y se trata también el residuo 4.
- [Gao, Kuang, Pikhurko y Wang, 2026](https://arxiv.org/abs/2608.23967) prueban una cota en la otra dirección. [Willy Nilsson, teorema 4 del 21 de diciembre](https://certxiv.org/abs/certxiv:2612.00144v3) afirma el equivalente $t(r+1,r)\sim1/r$. De ser correcto, es compatible con los términos adicionales de esta nota. [Richard Wang, versión del 27 de diciembre](https://hexagonmath.org/2612.09073v2) anuncia un valor exacto para $t(5,4)$. No hemos verificado íntegramente esas prepublicaciones.
- Se contrastaron el [informe de Erdős Problem a Day](https://erdosproblemaday.com/report/712) y las aportaciones [LZ6JGT](https://erdosproblemaday.com/submission/lz6jgt), [VHGUQD](https://erdosproblemaday.com/submission/vhguqd), [TRMDR2](https://erdosproblemaday.com/submission/trmdr2), [EAVCEG](https://erdosproblemaday.com/submission/eavceg), [CHVRAG](https://erdosproblemaday.com/submission/chvrag), [PQMA4R](https://erdosproblemaday.com/submission/pqma4r) y [J2ZUGE](https://erdosproblemaday.com/submission/j2zuge), que tratan casos pequeños o variantes. No encontramos en las fuentes consultadas las dos cotas anteriores en uniformidad par creciente. La prioridad está pendiente de contraste externo.

## Caminos descartados

Se empezó por la dirección opuesta, correlacionando las prioridades de tres omisiones en la construcción de Gao y colaboradores. Un cálculo diádico permitía disminuir el término secundario de una cota con coeficiente principal 4. Al localizar el equivalente anunciado por Nilsson se abandonó esa dirección.

En la cota inferior, un primer intento de descartar los grados superiores a dos veces la media por Chebyshev dejaba un error de orden $r^{-3}$ en una cantidad de orden $r^{-4}$. Se sustituyó por pesos de fila y una estimación de la covarianza. Otro intento de descartar los dos casos de coste pequeño por paridad sola falla. La sección 6 de la segunda nota construye ambos ejemplos en infinitas uniformidades.

## Comprobaciones reproducibles y revisión

Desde este directorio, con Python 3.10 o posterior y sin dependencias externas, ejecutar [comprobar.py](comprobar.py).

```text
python -B -I -X utf8 comprobar.py
python -B -I -O -X utf8 comprobar.py
```

El programa comprueba con aritmética racional los multiplicadores de (3) en 33 401 pares $(r,M)$ para $3\le r\le256$, incluida la corrección por colisiones. Construye tres cubiertas de órdenes y uniformidades $(6,3),(7,4),(7,5)$ con 7, 9 y 4 aristas. Calcula directamente los momentos de $Z$ y contrasta las estimaciones por tipos de las ecuaciones (4) a (8). En estos ejemplos la media con reemplazo incluye las tuplas repetidas como ausencias y no es la densidad límite del teorema.

Para las excepciones, con los dos pares altos fijados, el programa enumera los 166 multigrafos sin lazos con grados pares y hasta tres aristas sobre diez vértices. Se permiten seis vértices auxiliares porque tres unidades de coste alcanzan a lo sumo seis extremos externos. Tras contrastar las cuatro ternas cruzadas quedan dos configuraciones de coste 2 y cuatro de coste 3 con etiquetas. Se reconstruyen además los ejemplos afines para $r=10,28,82$. Los controles finitos no sustituyen los argumentos de límite.

Como referencia, la segunda desigualdad de (1) da $t(101,100)\ge708540083/70838000000$ y $t(1001,1000)\ge44658504000833/44658338000000000$.

OpenAI Codex (GPT-6) investigó, desarrolló la prueba, redactó y ejecutó las comprobaciones por encargo de Valentín Ayesa. Agentes GPT-6 separados revisaron adversarialmente los argumentos y el código. Se corrigió el uso inicial de Chebyshev y se hizo explícito el orden de los dos límites en el nuevo muestreo. No se declara revisión matemática humana ni formalización en Lean.

## Siguiente paso

Para $r\equiv0\pmod6$, la suma de grados excedentes congruente con cero permite coste cero tanto sin pares altos como con un solo par pleno. Uno y otro patrón son compatibles con [sistemas triples de Steiner](https://mathworld.wolfram.com/SteinerTripleSystem.html) en los tamaños $r+3$ y $r+1$, respectivamente. Para el segundo patrón se añaden al sistema en $r+1$ puntos las ternas que contienen los dos puntos nuevos. Estudiar la compatibilidad de esas muestras al sustituir un punto y su interacción con los casos casi extremos del segundo momento. Para abordar la pregunta completa habría que relacionar las restricciones locales con construcciones de densidad coincidente.
