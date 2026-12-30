# Dos cuadrados en la parte impar repetida de un número perfecto unitario

**Erdős 1052. Resultado parcial asistido por ordenador.** Sea $K$ el producto de todos los bloques impares $p^e\parallel n$ con $e\ge2$. Escribimos $\Omega$ para el número de factores primos contados con multiplicidad. La pregunta [1052](https://erdosproblemaday.com/problem/1052) pregunta si existen solo finitos números perfectos unitarios.

**Teorema.** No existe un número perfecto unitario con $K=p^2q^2$ para primos impares $p<q$.

**Corolario.** Los números perfectos unitarios con $\Omega(K)\le4$ son exactamente $6,\ 60,\ 90,\ 87360,\ 146361946186458562560000$.

El corolario se deduce ya de [Mason Hargrave, versión 6](https://zenodo.org/records/24734755) y del cierre de su familia R1 por [Vincent Zhu, 12 de diciembre de 2026](https://github.com/vzhu08/math-results/blob/13e71667f264c22e15a9a81be812d0a550feade2/results/unitary-perfect/R1.md). Zhu también emplea un prefijo creciente, recursos disponibles y una reconstrucción ascendente. Aquí damos una demostración uniforme como paso hacia [el resultado para cinco factores](GRADO5.md). El argumento siguiente trata el dominio entero desde $3\le p<q$, sin las reducciones aritméticas ni los barridos de Hargrave. La idea es eliminar $q$ antes de buscar $p$ y reconstruir desde sus extremos los árboles que quedan. Cuando la abundancia parcial se acerca a dos, la anchura relativa de los intervalos a explorar tiende a cero. No se afirma la finitud para $K$ arbitrario.

## 1. Árboles y cortes

Por definición, un divisor unitario $d$ de $n$ cumple $\gcd(d,n/d)=1$. Sus posibles bloques son las potencias primarias exactas de $n$, elegidas independientemente. Escribamos $R(X)=\prod_{x\in X}(1+1/x)$ para un conjunto de bloques. La condición de perfección unitaria es $R=2$ sobre todos ellos. Un impar con dos o más bloques es imposible por valoración en dos de $\prod(x+1)=2n$, y uno o cero bloques tampoco sirven. Así, en nuestro caso,

$$
n=2^a p^2q^2\prod_{s\in S}s,\qquad a\ge1,
$$

donde $S$ consta de primos impares simples, todos distintos de $p,q$.

Para cada primo impar $t$, la suma de las valoraciones de $x+1$ en $t$ coincide con $v_t(n)$. En particular cada simple $s$ tiene un padre único $x$ con $s\mid x+1$. Si $x$ es impar, $x\ge 2s-1$. Los simples forman árboles con raíces $2^a,p^2,q^2$. Las apariciones de $p,q$ en las factorizaciones de los $x+1$ se cuentan como consumos, sin trazar aristas a los respectivos cuadrados. Es la identidad forestal del teorema F de Hargrave. Desarrollamos lo necesario para aplicarla a cortes variables.

En un árbol de raíz impar $w$, sustituir un nodo $x$ por la parte impar de $x+1$ disminuye el producto, pues esa parte es a lo sumo $(x+1)/2<x$. Al parar en ciertos hijos y seguir sustituyendo los demás, el producto de los hijos retenidos y los consumos impares acumulados queda por debajo de $w$. En particular el árbol de $q^2$ consume como máximo una copia de $q$. El de $p^2$ consume a lo sumo una de $p$ o una de $q$, nunca ambas. Si consume $q$, entonces $q\le (p^2+1)/2$.

## 2. Búsqueda creciente de simples

Mantenemos una lista con repeticiones $r$ de factores impares disponibles y un numerador $N$, potencia de dos. Sea $M=2\prod r$. La abundancia de lo ya incluido, dividida por dos, es $N/M$. Al empezar $N=1$ y la lista está vacía. Una punta es un simple incluido cuyo padre todavía no está incluido. La lista contiene esas puntas y, para los cuadrados ya incorporados, las copias de sus bases aún sin consumir. Se conserva $N<M$ porque siempre queda el bloque par.

Antes del primer cuadrado se incorporan en orden los simples menores que $p$. Más adelante podrá hacerse otro recorrido hasta $q$ o un recorrido final. El último simple añadido en el recorrido, o su umbral inicial, se indica por $l$. El siguiente simple $x>l$ satisface

$$
x+1=2^sD,\qquad s\ge1,\quad D=\text{producto de una sublista de }r.
$$

En efecto, los factores impares de $x+1$ son menores que $x$. Las bases repetidas aún desconocidas son mayores. Ningún factor simple que ya tenga padre se puede reutilizar. Retiramos la sublista, añadimos $x$, y multiplicamos $N$ por $2^s$. Se excluyen los simples ya fijados fuera de orden y las bases repetidas ya conocidas. La desigualdad estricta de abundancia requiere $x>N/(M-N)$.

**Cota de continuación.** Se usa solo cuando ninguna base pendiente se ha consumido todavía. Esto ocurre en el primer recorrido, en el segundo de la rama separada y en el recorrido final. En la rama enlazada primero se completa el árbol de $q^2$ por otro método. Si queda algún bloque impar, sea $y$ el mínimo entre los simples pendientes y las bases de los cuadrados pendientes. Entonces

$$
y\le H=1+\left\lfloor(2|r|+18)M/(M-N)\right\rfloor.
$$

Primero, $2^a\ge y-1$. Si ninguna base pendiente divide $2^a+1$, todos los denominadores impares pendientes se cancelan dentro de ese conjunto. En efecto, sus bases tienen todas sus multiplicidades aún pendientes, pues las ya consumidas solo corresponden a bloques incluidos. El producto de abundancias pendiente impar sería un entero par, imposible pues aún falta el bloque par y el total es dos. Si el bloque par suministra una de estas bases, se cumple la cota.

Partimos los simples pendientes en cadenas ascendentes. Cada simple con hijos simples pendientes elige uno de ellos y conserva la arista que sube desde el hijo elegido. Así cada vértice tiene a lo sumo un vecino en cada dirección. Los inicios son los simples sin tales hijos. A lo largo de una cadena los valores $x-1$ al menos se duplican, así que para un inicio $v$ la suma de $1/x$ es a lo sumo $2/(v-1)$. Hay a lo sumo $|r|+4$ inicios que consumen algún factor impar, contando también las cuatro posibles copias de bases pendientes. Los demás son $2^s-1$. Si $s_0$ es mínimo con $2^{s_0}-1\ge y$, todas estas cadenas juntas aportan como máximo

$$
\sum_{s\ge s_0}\frac{2}{2^s-2}\le\frac{4}{2^{s_0}-2}\le\frac4{y-1}.
$$

Los cuadrados aportan a lo sumo $2/y^2$ y el bloque par a lo sumo $1/(y-1)$. Con $\log(1+t)\le t$ se obtiene $1-N/M\le\log(M/N)\le(2|r|+18)/(y-1)$, dejando holgura. Si no queda ningún impar, basta comprobar directamente el bloque par.

## 3. Eliminar el segundo primo antes de enumerar el primero

En cada prefijo inicial probamos que ya se han incluido todos los simples menores que $p$. Esto obliga a $l<p\le H$. Cortamos los dos árboles impares justo antes de los simples menores que $p$. Sean $U,V$ las abundancias de las porciones superiores, incluidas las raíces $p^2,q^2$, respectivamente. Tenemos $U,V>1$ y $UV<M/N$ por el bloque par. Al multiplicar, los simples interiores se cancelan. Sean $D_1,D_2$ productos de sublistas disjuntas de $r$, correspondientes a los simples de la frontera consumidos en cada porción.

* Si el primer árbol no consume $q$, entonces $U=2^hD_1/p^e$ con $e=1,2$ y $h\ge1$. Ningún simple menor que $p$ puede consumir $q$.
* Si lo consume, entonces $U=2^hD_1q/p^2$ y $V=2^bD_2p^j/q^d$ con $d=1,2$, $0\le j\le2$, $h,b\ge1$. El caso $d=1,j=2$ haría $UV\ge4$. En los restantes,

$$
1<U^d V=\frac{2^{hd+b}D_1^dD_2}{p^{2d-j}}<(M/N)^d.
$$

Por tanto basta tomar $d=1$ y $k=1,2$, o $d=2$ y $k=2,3,4$. Para cada punta $t$ se permite el multiplicador $1,t,t^d$. Si $C$ es el producto de estos multiplicadores por una potencia positiva de dos, los únicos candidatos cumplen

$$
C N^d/M^d < p^k < C,\qquad l<p\le H.
$$

La primera alternativa para $U$ está incluida con $d=1$. Se duplican los valores de $C$ desde el primero mayor que $(l+1)^k$ hasta que $CN^d\ge H^k M^d$. Los extremos de cada intervalo se calculan con raíces enteras. Esta eliminación evita recorrer todos los primos hasta $H$.

## 4. Descenso desde el primer cuadrado

Por encima del corte, un nodo del primer árbol no puede dar dos factores mayores que $p$ porque la parte impar de su sucesor no supera $(p^2+1)/2$. Empezamos con $x=p^2$ y añadimos dos copias de $p$ a la lista. Quitamos de $x+1$ todos los doses y los factores disponibles, retirando cada copia usada. En una solución real retirarlos es forzoso porque todos son a lo sumo $p$.

Si queda uno, terminamos en la rama separada. Si queda un primo $t>p$, ensayamos las dos posibilidades. O bien $t=q$ y pasamos a la rama enlazada, o bien $t$ es simple y repetimos con $x=t$. Cada paso multiplica el numerador por la potencia de dos retirada. En una cadena completada los simples internos ya tienen padre y quedan excluidos de todas las búsquedas posteriores.

### 4.1. Rama separada

Ahora los simples restantes son mayores que $p$. Los generamos por la sección 2 hasta un posible corte inmediatamente anterior a $q$. Los simples previamente fijados por la cadena, incluso si son mayores que $q$, se omiten. El árbol de $q^2$ por encima del corte tiene abundancia $C/q^k$ con $C=2^hD$, $D$ producto de una sublista actual y $k=1,2$. Se aplica la sección 3 con $d=1$ para generar $q$. Luego se repite el descenso de la sección 4 con $q$ en lugar de $p$, admitiendo solo un final sin primo pendiente. El recorrido final de simples empieza por encima de $q$.

Se puede reducir cada intervalo a un único candidato. Si la cadena consume $q$, lo hace al final, pues otra continuación por un simple mayor que $q$ exigiría un producto superior a $q^2$. En la cadena sobre $q$, escribamos $x_0=q^2$, $x_1,\ldots,x_{m-1}>q$ para los simples y $x_m=q^{2-k}$. Con $u_i=(x_{i-1}+1)/x_i$ enteros pares se tiene

$$
C=\prod_{i=1}^m u_i,\qquad Cx_m=q^2+E,\qquad E=1+u_1+\cdots+u_1\cdots u_{m-1}\le C-1,
$$

donde $E=1$ si $m=1$. Para $k=1$, $q<C$ y $C(q-1)\le q^2-1$, luego $q=C-1$. Para $k=2$, $u_m\ge q+2$ y $E\le 2C/u_m-1$ por suma geométrica. Así $q^2<C\le(q^2-1)(q+2)/q<(q+1)^2$. En ambos casos $q=\lfloor\sqrt[k]{C-1}\rfloor$.

### 4.2. Rama enlazada

Al detener la cadena en $q$ queda una copia de $q$ por suministrar. Antes de incluir el segundo árbol la abundancia es $Nq/\prod r$. Añadimos una copia de $q$ a la lista y probamos cada sublista que pueda consumir el segundo árbol, de producto $B$. Su abundancia por encima de $p$ tiene la forma $2^b B/q^2$. Debe estar estrictamente entre uno y dos, así que solo hay que probar el menor $b\ge1$ con $2^bB>q^2$. Al terminar este árbol el numerador será $2^bN$ y permanecerá la sublista complementaria.

Para realizar la comprobación, partimos de las copias elegidas y del presupuesto $b$. Generamos los simples de este árbol mayores que $p$ de menor a mayor por la regla de la sección 2, sin usar el propio $q$ ni simples fijados en la cadena anterior. Al añadir $z$ con $z+1=2^sD$, consumimos $s$ unidades de presupuesto, que debe seguir siendo positivo para la raíz. Sea $P$ el producto de los factores libres en esta reconstrucción por dos elevado al presupuesto restante, y $W=q^2+1$. En cada paso $P$ se multiplica por $z/(z+1)$. Por cancelación $P/W$ es el producto de abundancias de los simples que aún faltan en este árbol sobre el corte. Si $P<W$ se descarta, y si $P=W$ se acepta el árbol.

Cuando $P>W$, el siguiente simple $z$ satisface

$$
z\le\min\left(\lfloor W/2\rfloor,\ 1+\lfloor 6P/(P-W)\rfloor\right).
$$

En efecto $q\le(p^2+1)/2$ implica $W/2<p^4$. Las hojas mayores que $p$ del árbol truncado tienen producto a lo sumo $W/2$ por la contracción de la sección 1. Hay a lo sumo tres, así que se cubren todos los simples del árbol con a lo sumo tres cadenas. Los que faltan forman segmentos finales de ellas. Ahora $1-W/P\le\log(P/W)\le6/(z-1)$. Tras esta reconstrucción, los restantes simples del árbol par se buscan por encima de $p$.

## 5. Recorrido final

Se examina en cada prefijo si $2^a=N/(M-N)$ es una potencia entera de dos al menos dos. Es exactamente la ecuación pendiente. Si quedan simples, todos pertenecen al árbol par. Para el mínimo $y$ se mejora la sección 2 a $H=1+\lfloor(2|r|+5)M/(M-N)\rfloor$, pues ya no hay cuadrados pendientes.

Puede acotarse con mayor precisión la contribución de los posibles inicios de cadena. Se fija $L=4H$ y se enumeran por la regla de sucesores todos los posibles inicios $v\le L$ mayores que $l$ y $N/(M-N)$. Para un siguiente simple $y$ solo valen los inicios $v\ge y$. Los inicios superiores a $L$ que coexisten en una solución contribuyen como máximo $(2|r|+4)/L$. El bloque par se carga a una cadena que termina en un divisor de $2^a+1$, incluso si esa cadena empieza por encima de $L$. Para una cadena de longitud $m$ iniciada en $v$, el ahorro de truncar la serie geométrica es $2^{1-m}/(v-1)$, al menos $2^{-a}$ porque $2^a\ge2^{m-1}(v-1)$. Por tanto basta exigir

$$
L(1-N/M)\le 2|r|+5+\sum_{y\le v\le L}\left\lceil 2L/(v-1)\right\rceil.
$$

Se ha mantenido una unidad de margen en $2|r|+5$. La suma puede incluir inicios incompatibles entre sí. Solo agranda el conjunto de candidatos. El programa la acumula en orden decreciente.


## 6. Comprobación exhaustiva

Ejecutar [dos.py](dos.py) con Python 3.9 o posterior. El programa utiliza enteros de precisión arbitraria y la biblioteca estándar. No necesita tablas de primos, datos externos ni límites elegidos para $p,q,a$ o el número de simples. Para obtener raíces enteras usa raíz cuadrada, dos raíces cuadradas sucesivas o bisección para el cubo. El menor exponente positivo $s$ con $2^sD>t$ se obtiene con la longitud binaria de $\lfloor t/D\rfloor$, tomando al menos uno.

La función de criba conserva todos los primos impares. Para los divisores de prueba hasta 41 comprueba la igualdad con el propio divisor. Luego usa las condiciones necesarias de Fermat en bases dos y tres. Un compuesto que pase la criba solo puede originar ramas adicionales. No se utiliza la recíproca del pequeño teorema de Fermat. Los cálculos de factores y consumos son forzosos sobre la rama de una solución real, en la que todos los factores llamados primos sí son primos.

Cada prolongación de un prefijo se procesa en la pila o se descarta por las cotas demostradas. Para cada prefijo también se prueba la posibilidad de detener el recorrido creciente en ese punto. Los bucles sobre potencias duplican una magnitud acotada, las cadenas descendentes disminuyen y la reconstrucción inversa gasta presupuesto. La terminación efectiva de la búsqueda de prefijos es parte de la comprobación por ordenador. No se usa un tope de profundidad como criterio de descarte.

| Operación | Recuento |
|---|---:|
| Prefijos iniciales | 953 |
| Candidatos a $p$ distintos dentro de cada prefijo, sumados | 414 526 |
| Cadenas separadas admitidas antes del segundo recorrido | 119 |
| Cortes tentativos en $q$ de la rama enlazada, antes del filtro de abundancia | 33 485 |
| Prefijos del segundo recorrido separado | 93 584 |
| Candidatos a $q$ de ese recorrido, sumados por prefijo | 609 383 |
| Entradas al recorrido par desde la rama separada | 648 |
| Entradas al recorrido par desde la rama enlazada | 15 |
| Estados examinados en los recorridos pares | 589 239 |
| Cierres en una potencia de dos | 0 |

Las 663 entradas al recorrido par representan 19 parejas distintas.

~~~text
(3,5) (3,11) (3,181)
(5,7) (5,11) (5,17) (5,97) (5,137) (5,139) (5,181) (5,199) (5,277) (5,521)
(11,139) (11,181) (19,181) (139,181) (181,199) (181,271)
~~~

El programa lanza una excepción si detecta un cierre. Terminó sin excepciones y sin supervivientes. Puesto que toda solución de la forma indicada habría dado un cierre, esto prueba el teorema mediante la comprobación reproducible.

Para el corolario solo quedan $K=1,p^2,p^3,p^4$. Son casos conocidos. El [apéndice](unico.md) vuelve a comprobarlos con el mismo método sin importar certificados previos. En esos casos se recuperan los cinco ejemplos y se comprueba directamente la igualdad unitaria y la primalidad de sus bases. Esto agota las posibilidades para $\Omega(K)\le4$.

### Réplica específica de R1

Se incluye además [replica.py](replica.py), un segundo programa escrito de forma independiente para la familia de Hargrave $p=5,\ q>20000$. Por el corolario F2 de Hargrave, $25+1=2\cdot13$, $13+1=2\cdot7$, $7+1=8$, de modo que se pueden incorporar de entrada $25,13,7$ con abundancia $32/25$. No se consume ninguna de las dos copias de cinco. El árbol de $q^2$ consume como máximo una copia de $q$, de modo que el árbol par consume al menos una y $2^a+1\ge q$. La sección 2 se aplica a los simples aún sin incluir por debajo de $q$. Se comienza con $N/M=16/25$ y, en toda esta réplica, $N/M$ sigue siendo la mitad de la abundancia. Se usa $2b+18$ con $b$ igual al número de puntas simples, sin incluir las copias de cinco. Basta porque entre esas copias y las dos de $q$ nunca se exceden cuatro.

Para cada sublista de puntas y cada número admisible de cincos se genera $C$ como en 4.1. La réplica recorre los intervalos completos sin aplicar el lema de raíz única. Acepta inclusive el extremo $q^k=C$ como candidato para comprobar. Por descenso desde $q^2$ exige gastar exactamente los factores elegidos, incluidos los doses y las copias previstas de $q$. Este control solo usa la parte del árbol hasta el corte. No llega a necesitar el recorrido par en el rango estudiado. Los recuentos se detallan en [el registro](RESEARCH.md).
