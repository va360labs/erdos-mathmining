# Erdős 32 · Complementos aditivos de los primos

## Enunciado y estado

El [problema 32](https://erdosproblemaday.com/problem/32) pregunta si existe un conjunto de naturales $B$ con $B(X)=|B\cap[1,X]|=o((\log X)^2)$ tal que cada entero suficientemente grande sea suma de un primo y un elemento de $B$. El [catálogo de teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L606-L622) y la ficha registran abierta la pregunta al consultar el 30 de diciembre de 2026. Permitir el cero es equivalente para la existencia, por traslación.

**Resultado parcial.** El problema general queda abierto. Estudiamos cuántos enteros quedan sin cubrir a distintas escalas de tamaño del conjunto de desplazamientos. La letra $c$ mide cosas distintas en las dos notas.

## Resultados propuestos

* [Huecos para desplazamientos arbitrarios](HUECOS.md). Si $0<c<1/2$ y se toman a lo sumo $c\log H\log\log H$ desplazamientos, quedan al menos $H\exp(-(\log H)^{2c+\varepsilon})$ enteros sin cubrir en cada intervalo de longitud entera $H$ suficientemente grande en el rango de la nota. La condición de tamaño exige que los valores de las formas estén acotados en valor absoluto por $H^A$, con $A$ fijo. Esto da una cota inferior de $\rho/2$ para el límite inferior de $B(X)/(\log X\log\log X)$ si hasta $X$ se permiten a lo sumo $X\exp(-(\log X)^\rho)$ excepciones para todo $X$ grande, $0<\rho\le1$.
* [Construcción y barrera probabilística](construccion.md). Para cualquier función dada $1\le g(n)=o(\log n)$, la nota propone una construcción con $B(X)\sim(36/35)\log^2 X$ y al menos $g(n)$ representaciones de cada entero suficientemente grande. Bajo Lindelöf se obtiene la constante $1$. El conjunto puede depender de $g$.
* La misma nota, secciones 5 y 6, trata las selecciones independientes con probabilidades deterministas $q_b\le D(\log b)/b$ para $b$ grande. Si el límite inferior de $\sum_{b\le X}q_b/\log^2 X$ vale $c<1$, casi seguramente hay al menos $X^{1-c-\varepsilon}$ huecos en $[X,2X)$ para infinitos $X$, para todo $\varepsilon>0$. Si la suma es $o(\log^2 X)$ la probabilidad de al menos $X^{1-\varepsilon}$ huecos tiende a uno por todas las escalas enteras. Esta obstrucción permite realizaciones excepcionales y deja fuera otras leyes y las selecciones dependientes.

## Antecedentes y decisiones

1. [Erdős 1954, teorema 1](https://erdosproblems.ai/wiki/library/additive_bases/erdos_1954_results_additive_number_theory/theorem_1) obtuvo el orden superior $\log^2 X$. El método de elegir independientemente cada $b$ con probabilidad proporcional a $(\log b)/b$ ya figura en [Erdős 1956, sección 4, página 133](https://users.renyi.hu/~p_erdos/1956-17.pdf#page=7). [Aquila, teorema 4.1](https://hexagonmath.org/pdf/2612.00864v1#page=5) trata constantes para conjuntos con aproximación a una función lisa. El uso de un único exponente de intervalos cortos con [Guth y Maynard](https://arxiv.org/abs/2405.20552) daría aquí $900/611$. Para $36/35$ estratificamos los inicios excepcionales mediante [Gafni y Tao](https://arxiv.org/pdf/2505.24017) y las tablas de [densidad](https://teorth.github.io/expdb/blueprint/zero-density-chapter.html) y [energía de ceros](https://teorth.github.io/expdb/blueprint/zero-density-energy-chapter.html).
2. [Radomskii, sección 3](https://arxiv.org/pdf/2610.14127) es el origen de la cancelación en las formas sin divisor y de la cota inferior de orden $\log X\log\log X$. [Ding, Li y Zhang](https://arxiv.org/abs/2612.11137) y [Aquila](https://hexagonmath.org/pdf/2612.00379v2) estudian la densidad uno con un múltiplo fijo de $\log X$ desplazamientos. Véanse también los [refinamientos por clases residuales](https://github.com/eliottcassidy2000/math/blob/main/05-knowledge/results/riemann_erdos32_many_crt_refinements_and_local_span_holes_20261211.md).
3. El [tablón de Left to Solve](https://lefttosolve.com/api/desk/board?problem=Erdos32.erdos_32&since=0) incluía las notas de GhwaeJuh 3201417, 3202329, 3202336 y 3202977 del 26 de diciembre. Ya apuntaban al umbral de constante $1/2$ y a muchos huecos. Para $c=1/2-\delta$, la nota 3202329 menciona una pérdida con exponente $1-\delta/2$. Proponemos la prueba con exponente $1-2\delta+\varepsilon$. La nota 3201417 menciona además partes aleatorias de tamaño subcuadrático. La consulta solo mostró las últimas 30 notas y no permitió reconstruir todas sus hipótesis.
4. El [informe de julio](https://erdosproblemaday.com/report/32) y el [registro de intentos](https://wiki.lefttosolve.com/api/failures?target=Erdos32.erdos_32) estudian barreras para coberturas aleatorias. Una esperanza grande de huecos por sí sola permite que todos ocurran en muestras muy infrecuentes. Para la afirmación casi segura con $0<c<1$ controlamos un momento exponencial del solapamiento entre objetivos y ponderamos los indicadores de fallo por la inversa de su probabilidad condicional. Las [coberturas finitas recientes](https://erdosproblemaday.com/submission/gy6sas) tienen un alcance distinto.

No encontramos una prueba anterior de todas las afirmaciones cuantitativas propuestas. La prioridad y la validez matemática quedan sujetas a revisión externa.

## Comprobaciones reproducibles

Desde este directorio, con Python 3.9 o posterior y su biblioteca estándar, sin desactivar las aserciones, ejecutar

~~~text
python -I -B construccion.py
python -I -B comprobar.py
~~~

[construccion.py](construccion.py) verifica el certificado de signos con aritmética racional. Las once listas de coeficientes son no negativas y la razón en $(7/8,5/12)$ vale exactamente $36/35$.

[comprobar.py](comprobar.py) comprueba las matrices de Gram por primo, la anulación de una coordenada y 17280 igualdades de sustitución en un período de 30030 enteros con tres formas. El segundo momento del ejemplo es $585582411/141944320$. Se usan pesos racionales de ejemplo y cortes pequeños para probar las identidades. El programa comprueba además la fórmula de probabilidad conjunta de 120 parejas mediante las 64 muestras posibles. Los controles finitos no prueban las estimaciones asintóticas. Las demostraciones escritas se sometieron a lecturas adversariales independientes por agentes de IA. No hubo arbitraje humano ni formalización en Lean.

## Bloqueo y paso siguiente

La criba inicial por un único sistema de congruencias dejaba demasiadas formas o desperdiciaba la mayoría de los posibles huecos. En el modelo de coordenadas independientes la anulación exacta por forma tiene coste aditivo en logaritmo del módulo. En la prueba final se normaliza según las formas que sobreviven y se aproxima la criba intermedia solo en las coordenadas activas. La comparación del segundo momento todavía necesita que el cuadrado del nivel de corte sea pequeño frente a la longitud del intervalo.

La barrera probabilística solo trata muestras independientes bajo una envolvente. Una vía para acercar ambos resultados es estudiar cuántos desplazamientos elegidos después de observar la muestra hacen falta para reparar todos los fallos. Habría que controlar uniformemente la concentración de los huecos en los trasladados de los primos. Contar los huecos sin controlar esa concentración no basta.
