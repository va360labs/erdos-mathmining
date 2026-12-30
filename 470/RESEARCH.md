# Erdős 470(i) · Búsqueda de un número extraño impar

Selección del 30 de diciembre de 2026. La [ficha de Erdős Problem a Day](https://erdosproblemaday.com/problem/470) y la [base comunitaria](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L9151-L9169) recogen la pregunta con premio de 10 dólares. Se pide decidir si existe un entero positivo impar $n$ con $\sigma(n)>2n$ que no pueda escribirse como suma de divisores propios distintos. La parte sobre infinitud de números extraños primitivos tiene [una solución propuesta por Reda](https://hexagonmath.org/pdf/2612.10786v1) que usa números pares. Se deja aparte esa cuestión y las listas finitas de números pares [ya evaluadas](https://erdosproblemaday.com/submission/gwfmx2). La [entrega jxes3n](https://erdosproblemaday.com/submission/jxes3n) da restricciones cuando crece el menor primo. Su argumento es un antecedente directo del apéndice.

## Primera reducción para intentar la pregunta completa

El menor ejemplo impar, si existe, tiene todos los divisores propios deficientes. En efecto, un divisor perfecto o semiperfecto propaga su representación al multiplicarla por el cociente, y un divisor abundante sin representación sería un ejemplo menor.

Separemos una potencia prima exacta $q^a$ y escribamos $n=mq^a$. Pongamos $\delta=2m-\sigma(m)>0$. El exceso es

$$
 \Delta=\sigma(n)-2n=\sigma(m)(1+q+\cdots+q^{a-1})-\delta q^a.
$$

Basta que $\Delta$ sea suma de divisores propios distintos para que su complemento sume $n$. Para $a=1$, si $\delta q$ es suma de divisores de $m$ incluyendo la opción $m$, su complemento dentro de esos divisores suma $\Delta$. En particular, si $q\mid\sigma(m)$ no hay que suponer sin prueba que todo múltiplo de $q$ hasta $\sigma(m)$ esté disponible. La reducción a una pregunta de sumas de subconjuntos solo es suficiente en este sentido.

En la dirección constructiva, $\Delta=2$ sería un certificado inmediato por imparidad de los divisores y unicidad del divisor 1. Para $a=1$ exigiría $q=(\sigma(m)-2)/\delta$ primo, con $\delta\mid 2(m-1)$. Más generalmente $2\le\Delta<p_{\min}(m q)$ bastaría. Para todo $m$ candidato y $q>p_{\min}(m)$ se puede acotar el intervalo de $q$ necesario sin recorrer primos mayores. La búsqueda finita que se detalla a continuación sirvió para comprobar la reducción. No se encontró un ejemplo.

## Antecedentes y cambio de estrategia

[Fang](https://arxiv.org/abs/2207.12906) excluye impares extraños menores que $10^{21}$ y amplía hasta $10^{28}$ con exceso inferior a $10^{14}$. [Li, Ma y Zhang](https://publi.math.unideb.hu/paper/1759/download/10_5486_PMD_2013_5125.pdf#page=2) estudian el exceso dos. [Regnier, Run 267](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/run267.md) ya obtiene restricciones más fuertes para el caso libre de cuadrados que las de nuestra primera criba de parejas incompatibles $p\mid q+1$. No se propone esa criba como novedad. Las comprobaciones de su [registro hasta la ronda 274](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/RESULTS.md) no se han repetido aquí. La [reclamación depositada por Ziko](https://zenodo.org/records/18518571) no fue verificable con el material públicamente accesible. No se presupone prioridad sobre textos inaccesibles.

Al no cerrar la construcción, pasamos a acotar el exceso en relación con el número y a estudiar los primos que fuerzan exponentes repetidos. En [Run 245](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/run245.md), Regnier ya obtiene el coeficiente 1 para exponentes arbitrarios y estimaciones especiales para cuadrados y exponentes impares. Sus argumentos permiten elegir un subproducto que puede no ser un prefijo. La [nota del prefijo](PREFIJO.md) conserva todos los primos intermedios mediante el emparejamiento de capas y da una pérdida uniforme subpolinómica en el tamaño del prefijo. La [prueba principal](PRUEBA.md) aplica una criba local de los desplazamientos $q+1$ y optimiza el coste de los exponentes para obtener el coeficiente $2^{1736/3375}$. Incluye la adaptación del resultado anterior para la franja de exponentes impares y separa las contribuciones de Regnier.

El [apéndice](intervalos.md) parte de [Lopez](https://github.com/Javilop/erdos-470-odd-weird/blob/cbc1afb9608b1bd7f67865b848ea62905922f050/paper.tex). La elevación individual pierde un factor igual al hueco máximo cuando se acota la masa de los primos pendientes. Se dan dos criterios de incorporación simultánea, uno de ellos para todos los primos pendientes de tamaño admisible, y se adelanta el propio divisor base. El resultado propuesto para $k\le P^\theta$, $\theta<4$ fijo, es $G\le(1/4+o(1))k\log k$ para el factor común allí definido.

## Reproducción

Ejecutar desde esta carpeta con Python 3.8 o posterior y sin dependencias externas.

~~~text
python cierre.py
python capas.py
python verificar.py
~~~

* El primer programa prueba $3^a\prod_{5\le p\le31}p^{e_p}$ con producto sobre primos, $1\le a\le6$ y $0\le e_p\le2$. De 15 516 bases deficientes, 4356 dejan un cociente entero redondeado hacia abajo mayor que 31. En ninguna de estas 4356 la división para exceso dos es exacta. La menor terna con último factor impar mayor que 31, sin exigir primalidad y con exceso al menos dos, es $(6,315,103)$. Se paga $6=1+5$. Es una comprobación acotada y no una mejora de las exclusiones publicadas.
* El segundo programa comprueba 3026 sumas distintas para 5005, el fallo individual de los 32 primos del ejemplo y 1 181 280 instancias de (3) del apéndice. Ejecutarlo con las aserciones habilitadas.
* El tercero certifica mediante enteros y fracciones el coeficiente, la densidad y el margen usado en la estimación de aristas. Comprueba además un ejemplo finito aparte con las capas de 6203 y 7193, ambas mayores en escala que la suma inicial 3059. El radio nuevo es 19 032 455 y se verifican 4096 escalas usando el hueco exacto 4. Ilustra el mecanismo sin requerir el umbral asintótico suficiente de la prueba.

Estas pruebas por ordenador no sustituyen los pasos asintóticos. La nota de prefijo, la prueba principal y el apéndice se sometieron a lecturas adversariales independientes de agentes de OpenAI Codex (GPT-6). Se precisaron la reserva de primos, la recuperación de pesos, el resto de Mertens, los antecedentes de Run 245 y las condiciones para la mejora del factor común. La revisión interna no equivale a una revisión humana ni a una formalización. Valentín Ayesa encargó y autorizó el proyecto y su presentación. La investigación, la redacción y las comprobaciones fueron realizadas con OpenAI Codex (GPT-6).

## Bloqueo y próximo paso

Una cota muy pequeña del exceso relativo permite aún excesos absolutos positivos. El control del factor común tampoco basta. El ejemplo de la sección 6 del apéndice da enteros impares abundantes con factor común 1 aun con $P$ grande y $k=P^{2+o(1)}$. Para esos exponentes pares no se dispone del factor $q+1$ de la sección 3 de la prueba principal. Queda estudiar si el requisito de deficiencia de todos los divisores propios de un ejemplo mínimo permite excluir esas configuraciones cuando el prefijo termina justo antes de un salto de primo. El caso de menor primo pequeño tampoco queda resuelto por la estimación asintótica.
