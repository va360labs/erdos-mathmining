# Registro de investigación del problema 161

30 de diciembre de 2026. [Demostración](PRUEBA.md), [apéndice de descomposición](ALTERNATIVA.md), [comprobación de perfiles](verificar.py) y [control de la construcción por producto](control_producto.py).

## Pregunta y alcance

Para $0\le\alpha<1/2$, el umbral $F^{(t)}(n,\alpha)$ es el menor $m$ para el cual alguna coloración de los $t$-conjuntos de $[n]$ hace que todo $X$ de tamaño al menos $m$ contenga como mínimo $\alpha\binom{|X|}t$ aristas de cada color. Se exige además presencia de ambos colores incluso en cero. Se pregunta cómo cambia el orden de crecimiento del umbral cuando varía $\alpha$ y si hay un solo salto. La comparación asintótica es hasta factores constantes cuando crece $n$ y se fija $t$.

La [ficha de Erdős Problem a Day](https://erdosproblemaday.com/problem/161) registra 500 dólares y destaca el caso pendiente de las ternas en cero. Se contrastaron la [base de Tao](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L3092), la [formulación en Lean](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/161.lean) y la [página del problema](https://www.erdosproblems.com/161).

**Propuesta parcial.** Para $n$ suficientemente grande y $1\le k=n-t\le\sqrt{\log n}/10$ obtenemos una fórmula exacta para todos los tamaños de subconjuntos, todas las clases de residuos y todos los valores de $\alpha$. Para cada $(n,t)$ una misma coloración alcanza a la vez los óptimos de cada tamaño. No se afirma que la fórmula dé los umbrales de las ternas cuando $n$ crece ni que el tamaño a partir del cual se aplica sea pequeño.

## Antecedentes

- El [informe de julio](https://erdosproblemaday.com/report/161) da la fórmula para $k=2$. [Beltran](https://erdosproblemaday.com/submission/b8jt4u) estudia $k=3$ y [Ameztoy](https://erdosproblemaday.com/submission/ve1cfm) cubre el caso de $k=4$ con $t$ múltiplo de cuatro. Estos trabajos incluyen tamaños que el argumento asintótico no controla. La [tabla de Balsa](https://erdosproblemaday.com/submission/cuyh1o) estudia ternas en tamaños concretos.
- [Michel y Wang](https://arxiv.org/abs/1807.10008) estudian diseños con dos índices consecutivos en un nivel. El [teorema 1.2 de Keevash](https://arxiv.org/pdf/1802.05900#page=3) sobre particiones en diseños da mitades exactas bajo las divisibilidades adecuadas para parámetros fijos. En §5 de la nota distinguimos tres clases de residuos que se deducen de ese resultado.
- El [lema 4.9 de Keevash en la primera versión](https://arxiv.org/pdf/1401.3665v1#page=17) permite la descomposición usada para dimensión fija. El [lema 5.6 y la prueba de 5.2 en la cuarta versión](https://arxiv.org/pdf/1401.3665v4#page=24) explican la extensión por un conjunto común. Para la dimensión creciente se da un argumento independiente que cuantifica la carga. No encontramos la misma fórmula simultánea en la bibliografía y entregas consultadas. Eso no garantiza prioridad.

## Cómo cambió el argumento

1. Intentamos obtener todos los casos por eliminación de vértices en una mitad exacta. Tres eliminaciones ya dejan sumas de tres signos en el nivel inmediatamente anterior al último. La suma puede valer tres en módulo cuando la cota buscada es uno.
2. Ajustar los grados en orden ascendente preserva los niveles previos, pero permite concentrar demasiados cambios sobre una cara. La primera prueba evita ese problema con umbrales de saturación decrecientes. Los exponentes implícitos de un lema para dimensión fija no bastan para asegurar uniformidad al crecer $k$.
3. En una elección inicial de bits independientes una extensión de un octaedro tiene probabilidad $2^{-2^r}$ de permitir todos los cambios. La bipartición y la sustitución de pares del mismo signo reducen la exigencia a una condición sobre el producto de signos. Contar extensiones con sus factoriales y controlar el proceso detenido evita multiplicar pérdidas innecesarias al pasar de un nivel a otro.
4. La prueba cuantitativa del apéndice usa una media sobre inyecciones, redondea simultáneamente los coeficientes firmados y las cargas y descompone el residuo entero. La nulidad permite controlar la deriva durante la eliminación aleatoria de vértices.

## Comprobaciones reproducibles

Desde esta carpeta con Python 3.10 o posterior, sin dependencias externas, ejecutar

~~~text
python -B -X utf8 -O verificar.py
python -B -X utf8 -O control_producto.py
~~~

El primer programa cubre los 40 pares con $1\le k\le5$ y $k+2\le n\le12$. Para 37 hay testigos simultáneos. Comprueba 7237 caras por dos recuentos, realiza 30 búsquedas binarias exactas y contrasta 1217 movimientos en 1 604 732 grados. Las máscaras del archivo bastan para comprobar los testigos independientemente del método usado para encontrarlos.

Para entender las otras tres parejas, sean $B$ y $A$ las sumas de cuadrados de los grados firmados de las caras de tamaño $k-1$ y, en los complementos, de tamaño $t-1$. Se cumple

$$
 B-A=(k-t)\binom nk.
$$

Al desarrollar, dos bloques distintos contribuyen solo si difieren en un intercambio, condición que se conserva al complementar. Los términos diagonales aportan $k$ y $t$. El perfil propuesto exige $B\le\binom{n}{k-1}D_{k-1}^2$. En $(n,k)=(6,4),(7,5)$ la identidad exige como mínimo 30 y 63 frente a topes de 20 y 35. En $(9,5)$ obliga a $B=126$ y $A=0$. En el dual de bloques de tamaño cuatro todos los grados firmados de las ternas serían cero. Sumando sobre las ternas que contienen un par fijo, dos veces el grado de ese par sería cero, aunque lo contienen 21 bloques. El programa usa una consecuencia equivalente en este caso por inclusión y exclusión. Las excepciones impiden extender sin condición de tamaño la afirmación de simultaneidad. No calculamos todos los óptimos alternativos en ellas.

El segundo programa verifica 25 020 grados de la elección inicial en 75 pares de parámetros, 448 expansiones de octaedros, 4960 orientaciones y 50 244 inyecciones para 18 vectores nulos. Incluye controles negativos. Los programas verifican ejemplos e identidades finitas. La existencia conjunta para tamaños grandes depende de la demostración.

## Revisión y siguiente paso

Agentes de IA separados examinaron la corrección por niveles, las divisibilidades, el recuento de caras saturadas, las esperanzas condicionadas y las excepciones. Se aclaró la existencia sin afirmar unicidad, se hizo explícita la cota de error al aplicar (1) y se separó la partición elemental del nivel cero de los diseños de nivel positivo. La revisión interna no equivale a una revisión humana ni a una formalización en Lean.

El paso que limita esta estrategia es la multiplicación de las cotas de carga a través de $k$ niveles. Para avanzar, habría que controlar las contribuciones firmadas que se cancelan al extender las transversales, en lugar de sumar todos sus usos absolutos. Para $t=3$ fijo la diferencia es $n-3$, fuera de este método. El salto en cero sigue abierto en esta investigación.
