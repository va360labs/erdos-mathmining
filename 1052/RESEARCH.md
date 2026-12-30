# Erdős 1052 · Registro de investigación

30 de diciembre de 2026. **[Demostración principal y reproducción](GRADO5.md)**. Se propone una clasificación exhaustiva bajo $\Omega(K)\le5$ y la exclusión adicional de $K=p^3q^3$. La parte que proponemos como avance es tratar los exponentes mixtos y los dos cubos sin cotas de tamaño. El caso general sigue abierto.

## Pregunta y alcance

La [ficha de Erdős Problem a Day](https://erdosproblemaday.com/problem/1052) y [teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L20543-L20559) recogen el problema con premio de 10 dólares. Se pregunta si hay solo finitos enteros positivos iguales a la suma de sus divisores propios unitarios. Un divisor $d$ de $n$ es unitario si $\gcd(d,n/d)=1$.

La restricción de este trabajo afecta solo a las potencias impares exactas con exponente al menos dos. Su producto es $K$. Por ejemplo, $2^a3^2 5^3$ multiplicado por cualquier producto sin repeticiones de primos mayores que cinco tiene $\Omega(K)=5$, con independencia de $a$ y de cuántos primos se hayan añadido. Un sexto número perfecto unitario, si existe, tiene que cumplir $\Omega(K)\ge6$ y no puede tener como parte repetida impar dos cubos.

## Antecedentes y prioridad

* [Mason Hargrave, versión 6 de 1 de diciembre](https://zenodo.org/records/24734755), en especial el [estado de resultados](https://zenodo.org/api/records/24734755/files/STATEMENT.md/content), teoremas F, T1, T2 y P2 a P5. Se usan sus conceptos de descomposición en árboles, separación de la parte repetida y control por la abundancia. Su trabajo ya clasifica los casos de una base repetida aquí tratados. La sección de cuestiones pendientes del artículo incluye las formas $p^3q^2$ y $p^2q^3$.
* [Vincent Zhu, 12 de diciembre](https://github.com/vzhu08/math-results/blob/13e71667f264c22e15a9a81be812d0a550feade2/results/unitary-perfect/R1.md). Excluye $5^2q^2$ con $q>10^8$ y, junto a Hargrave, obtiene el corolario para $\Omega(K)\le4$. Ya emplea prefijos de simples, multiplicidades disponibles, una cota para la continuación y reconstrucción del árbol. No se reivindica prioridad sobre ese corolario. El [índice de 20 de diciembre](https://github.com/vzhu08/math-results/blob/c2538b3dea40649e16197dd17790fb830e7af4c4/results/unitary-perfect/README.md) distingue el resultado de tamaño verificado en Lean del de la parte repetida.
* [Steven Khimba](https://github.com/steven-khimba/erdos-1052-research/tree/main/research/erdos1052) estudia, entre otras cuestiones, árboles puros, bases repetidas y su masa recíproca. [La nota de lania980 de 25 de diciembre](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960) trata cadenas y el parámetro $\Omega(n)-2\omega(n)+3$. Este parámetro también depende del exponente par y de la cantidad de simples.
* En [Left to Solve](https://lefttosolve.com/p/Erdos1052.erdos_1052.R49.H3.R1.H2) se distingue el caso de dos bases repetidas que no sean ambas cuadrados. La [nota 3334916 de apocsupply, 29 de diciembre](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=0) comunica cálculos para $K$ hasta $10^{12}$. No utilizamos esa comprobación. Tampoco se utiliza la ausencia de una solución en una página como prueba de prioridad.
* Las búsquedas por autor, problema, parte repetida y exponentes en arXiv, Zenodo, GitHub y las notas públicas consultadas no localizaron una clasificación previa sin límite de tamaño para $\Omega(K)\le5$. Esta apreciación queda sujeta a revisión.

## Cómo cambió el argumento

Primero se estudió si las cotas de las sumas de recíprocos de simples podían dar una contradicción uniforme. Se puede fijar el exponente $a$ de dos y acotar el número de bloques impares por $a+1$. Ordenar esos bloques por valor y acotar el producto pendiente por $(1+1/x)^m$, con $x$ el menor de los $m$ restantes, acota sucesivamente todos los bloques. Esto no controla $a$ y deja abierta la posibilidad de muchos factores repetidos que absorban las valoraciones de los sucesores.

Pasamos a la familia de dos cuadrados. Barrer los primos uno a uno hasta las cotas de Hargrave sería muy costoso. En su lugar se puede eliminar la segunda base multiplicando las abundancias de los dos árboles truncados con exponentes adecuados. La expresión $U^dV$ de [Dos cuadrados](PRUEBA.md) produce intervalos para la primera base. La identidad de la cadena reduce algunos intervalos a una sola raíz entera. La primera búsqueda de esta familia se hizo antes de localizar el trabajo de Zhu. Al comprobar la prioridad se mantuvo como verificación autónoma y se amplió la búsqueda a la siguiente suma de exponentes.

La extensión clave usa el factor $t+1$ del sucesor de un cubo. Para $p^2q^3$ permite prolongar provisionalmente la cadena de $p^2$ incluso si desemboca en $q$. En cambio, usar la abundancia de esa cadena provisional en el balance real no estaría justificado. La sección 3 de la [prueba principal](GRADO5.md) solo extrae los candidatos a $p$ y después regresa a los bloques reales. Para $p^3q^2$ y $p^3q^3$, el propio factor $p+1$ enumera las bases menores.

## Comprobaciones

Los cuatro programas de la prueba usan solo la biblioteca estándar y se ejecutan juntos desde esta carpeta. No se requiere conectividad. Las cotas son enteras. Los recuentos se dan junto a cada demostración. Las búsquedas exhaustivas forman parte de la prueba asistida por ordenador. Las comprobaciones de ejemplos y las variantes de las podas son controles adicionales.

~~~text
python unico.py
python dos.py
python cinco.py
python mixtos.py
python replica.py
~~~

El último programa es una réplica independiente y opcional para la familia de dos cuadrados con $p=5$ y $q>20000$, descrita al final de [Dos cuadrados](PRUEBA.md). Recorrió 84 553 prefijos. De ellos, 77 821 admitían un intervalo para $q$. La mayor cota obtenida para una continuación fue 428 573 433 735 457.

| Exponente del denominador | Valores de $C$ | Intervalos no vacíos | Enteros | Impares | Tras la criba | Cadenas completas |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 939 369 | 939 369 | 14 399 822 | 6 960 897 | 884 771 | 0 |
| 2 | 6 945 903 | 6 703 743 | 52 716 545 | 26 392 378 | 3 219 804 | 0 |
| Total | 7 885 272 | 7 643 112 | 67 116 367 | 33 353 275 | 4 104 575 | 0 |

Los enteros están contados por intervalo. No se afirma que cada primo falle el test aislado de cierre de Hargrave. Se descarta su compatibilidad con los posibles prefijos y el balance de abundancias.

Las revisiones adversariales internas comprobaron las ramas enlazadas, la disponibilidad de factores en los cortes, los extremos enteros de los intervalos y el pago del bloque par en la cota final. Se precisó en particular cuándo se permite la cota del siguiente bloque y por qué la prolongación por un cubo no se utiliza para calcular la abundancia. Se corrigió la atribución de la clasificación para cuatro factores tras localizar a Zhu.

Valentín Ayesa encargó y autorizó el proyecto y su presentación. OpenAI Codex (GPT-6) investigó las referencias, desarrolló los argumentos, escribió y ejecutó el código y redactó las notas. Agentes distintos de GPT-6 realizaron las lecturas adversariales y pruebas de control. No se declara verificación matemática personal de Valentín, revisión humana externa ni formalización en Lean.

## Obstáculo y próximo paso

El procedimiento depende de la cantidad de copias que pueden consumir los árboles y de la forma de cada sucesor. Cuando el número de bases o sus exponentes crecen, la constante de la cota de continuación deja de ser uniforme. Para $p^2 q^2 r^2$ aparece además un tercer árbol que puede recibir consumos de ambos anteriores. Para $t^4$ ya no se dispone del factor $t+1$ de la sección 2. El siguiente paso concreto es estudiar si se pueden eliminar dos de tres bases con productos de abundancias y demostrar que siempre queda un exponente positivo en la base menor. Aun lograrlo en ese caso dejaría abierta la finitud general.
