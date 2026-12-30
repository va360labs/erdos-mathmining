# Erdős 1052 · Control para $K=1$ o $K=p^e$ con $2\le e\le4$

Sea $K$ el producto de los bloques $p^e$ exactos de un entero positivo $n$ con $p$ primo impar y $e\ge2$. Si $n$ es perfecto unitario, esta búsqueda obtiene la clasificación siguiente.

| Forma de $K$ | Valores de $n$ |
|---|---|
| $1$ | $6,\ 60,\ 87360$ |
| $p^2$ | $90$, con $p=3$ |
| $p^3$ | Ninguno |
| $p^4$ | $146361946186458562560000$, con $p=5$ |

Estos resultados ya figuran en [Mason Hargrave, Unitary perfect numbers with nearly squarefree odd part](https://zenodo.org/records/24734755). Se usa la idea de separar los árboles según sus raíces. La demostración computacional que sigue permite comprobar la búsqueda de prefijos y la reconstrucción inversa sin importar cotas, listas ni certificados de ese trabajo.

## 1. Árboles y prefijos

Se requiere $\prod_{x}(x+1)=2n$, donde $x$ recorre los bloques primarios exactos de $n$. El entero $1$ falla. Si $n>1$ es impar, la valoración en dos permite a lo sumo un bloque y la igualdad es imposible. Denotamos por $2^a$ el bloque par y por simples los bloques primos impares de exponente uno.

Cada simple $z$ divide exactamente una vez uno de los $x+1$. Llamamos a $x$ su padre. Un padre simple satisface $x\ge 2z-1>z$, de modo que cada simple pertenece al árbol de $2^a$ o al de $p^e$, si este último existe. Los factores $p$ de los $x+1$ se cuentan como demandas de copias de $p$ y no como simples. En total hay $e$ copias.

El producto de $1+1/x$ sobre el árbol completo de $p^e$, con su raíz, vale $2^\beta p^{j-e}$ por cancelación de los simples, donde $j$ cuenta sus demandas de $p$ y $\beta\ge1$. Este producto es menor que dos porque falta el árbol par. Así $j<e$. El árbol par debe pedir al menos una copia de $p$, directamente o mediante un simple mayor que $p$. Por tanto $2^a+1\ge p$.

Enumeramos los simples en orden creciente hasta terminar o hasta que el siguiente bloque en el orden de las **bases** sea $p$. Las puntas son los simples vistos que ningún bloque visto ha pedido aún. Si $z$ es el próximo simple del prefijo, debe verificarse $z+1=2^g D$, con $g\ge1$ y $D$ producto de un subconjunto de las puntas. Para admitir $z$ quitamos esas puntas y añadimos $z$. Al comenzar, $N/M=1/2$. En adelante $N/M$ es la mitad del producto de $1+1/x$ sobre los bloques vistos. Al insertar $z$, multiplicamos $N$ por $2^g$ y reemplazamos $M$ por $Mz/D$. Así $M$ es dos veces el producto de las puntas. Es necesario $N<M$ porque falta el bloque par. En particular $z>N/(M-N)$ antes de insertarlo.

## 2. Cota de la próxima base

En un conjunto pendiente de simples, una hoja es un simple sin hijos simples pendientes. Cada simple pendiente pertenece al camino desde alguna hoja hasta la raíz. Si el primer simple de un camino es $z$, el recíproco del simple en posición $i$ es menor que $2^{1-i}/(z-1)$. Por tanto el coste del camino en la suma de $\log(1+1/x)$ es a lo sumo $2/(z-1)$. Se pueden contar repetidamente los caminos compartidos.

Sea $m$ el mínimo entre el siguiente simple pendiente y $p$, omitiendo los términos inexistentes. Si no queda ninguno, se ensaya el cierre del apartado 4. Con $b$ puntas, hay a lo sumo $b+4$ hojas cuyo $z+1$ tiene algún factor impar, pues cada una gasta una punta o una copia de $p$. Para las demás $z+1=2^g$. Al aumentar $g$ en uno, $z-1=2^g-2$ al menos se duplica. El coste conjunto de estas hojas y sus caminos es a lo sumo $4/(m-1)$. La raíz impar cuesta a lo sumo $1/(m-1)$ y también la par, pues $2^a\ge m-1$ por el apartado 1 o porque el árbol par contiene un simple pendiente. En consecuencia

$$
 \frac{M-N}{M}\le\log\frac MN\le\frac{2b+14}{m-1},
 \qquad
 m\le U=1+\left\lfloor\frac{(2b+18)M}{M-N}\right\rfloor .
$$

El programa usa la segunda cota, con margen. Ensaya tanto la continuación por un simple como la elección de $p$, siempre por encima del último simple del prefijo.

## 3. Reconstrucción del árbol impar

Supongamos que en este punto $p$ es la próxima base. Consideremos el bloque $p^e$ junto con todos los simples mayores que $p$ de su árbol. Pueden pedir puntas del prefijo, de producto $D$, y $e-d$ copias de $p$, con $1\le d\le e$. Si $h$ es el total de sus demandas de dos, su contribución a la abundancia es $C/p^d$, con $C=2^hD$. Es mayor que uno y todavía falta el bloque par. Luego

$$
 \frac{NC}{M}<p^d<C,\qquad
 \mathrm{ultimo}^d<C<\frac{U^dM}{N}.
$$

Se toma $\mathrm{ultimo}=1$ para el prefijo vacío. Estos límites dan un intervalo finito para $h\ge1$ y después para $p$. La cota inferior entera de $p$ es $\lfloor\sqrt[d]{\lfloor NC/M\rfloor}\rfloor+1$ y la superior es $\lfloor\sqrt[d]{C-1}\rfloor$, además de las restricciones del prefijo. Para $d=3$ se itera $t'=\lfloor(2t+\lfloor n/t^2\rfloor)/3\rfloor$ desde una potencia de dos superior a la raíz. Por la desigualdad entre las medias aritmética y geométrica, nunca se baja de la parte entera de la raíz, y si $t^3>n$ se decrece. Los demás casos usan raíces cuadradas enteras o son inmediatos.

Para comprobar cada elección, ponemos $Q=p^e+1$ y $P=2^h Dp^{e-d}$. Reconstruimos los simples mayores que $p$ de este árbol en orden creciente. Cada $z$ debe satisfacer $z+1=2^g p^i F$, donde $F$ usa puntas disponibles del árbol, inicialmente las de $D$, e $i$ no supera las copias disponibles. Gastamos estos recursos y añadimos la punta $z$. Reservamos al menos una copia de dos para la raíz. Así $P$ se reemplaza por $Pz/(z+1)$ y en todo momento es el producto de los recursos disponibles.

Al terminar, $P=Q$ expresa exactamente la factorización exigida de la raíz. Si $P<Q$ es imposible terminar. Si $P>Q$, falta un simple. Las hojas pendientes son a lo sumo $e-1$. En efecto, el producto de los hijos simples pendientes de la raíz es a lo sumo $Q/2<p^e$. Sustituir cualquier simple $x$ por sus hijos pendientes disminuye el producto, pues estos tienen producto a lo sumo $(x+1)/2<x$. Al final todas las hojas son mayores que $p$. Como el producto pendiente de $1+1/x$ sobre esos simples y sus caminos es $P/Q$, contando cada simple una vez, el menor de ellos satisface

$$
 z\le\min\left(\left\lfloor Q/2\right\rfloor,
 1+\left\lfloor\frac{2(e-1)P}{P-Q}\right\rfloor\right).
$$

## 4. Árbol par y cierre

En cada prefijo se ensaya $K=1$. También se ensaya cada árbol impar terminado, en cuyo caso se actualiza $N/M$ multiplicándolo por $C/p^d$. Quedan las puntas no usadas del prefijo y $d$ copias de $p$. Los simples que falten pertenecen al árbol par, son mayores que $p$ y no pueden coincidir con los del árbol impar. Se generan en orden por la misma regla $z+1=2^g p^i F$, ahora sin presupuesto de dos. En todo nodo la posibilidad de que ya no falten simples se comprueba exigiendo que

$$
 2^a=\frac{N}{M-N}
$$

sea una potencia entera de dos al menos igual a dos. La igualdad se deduce de $(N/M)(1+2^{-a})=1$.

Para acotar una continuación después del árbol impar, sea $b$ el número de puntas **más** el número de copias disponibles de $p$. Si un camino desde $z$ hasta el último simple tiene $r$ simples, su coste es a lo sumo $(2-2^{1-r})/(z-1)$. Como $2^a$ es al menos el último simple menos uno, se puede incluir el coste de la raíz par en $2/(z-1)$. Así, cuando falta algún simple, el menor satisface

$$
 z\le V=1+\left\lfloor\frac{(2b+4)M}{M-N}\right\rfloor.
$$

El filtro adicional del programa usa $W=4V$. Todas las hojas que no superen $W$ se encuentran entre los candidatos generados con los recursos **actuales**, porque no tienen hijos pendientes. Si el mínimo va a ser $z$, esas hojas deben ser al menos $z$. Las hojas mayores que $W$ con sus caminos aportan a lo sumo $(2b+4)/W$. Si $\mathcal L_z$ reúne los candidatos del intervalo $[z,W]$, es necesario

$$
 W\frac{M-N}{M}<
 2b+4+\sum_{v\in\mathcal L_z}\left\lceil\frac{2W}{v-1}\right\rceil .
$$

La desigualdad es estricta porque $(M-N)/M<\log(M/N)$. Se recorren los candidatos en orden decreciente para calcular esta suma. Cada llamada recursiva mantiene el orden creciente de los simples elegidos.

## 5. Reproducción

Ejecutar [unico.py](unico.py) con Python 3.8 o posterior. Todas las cotas y comparaciones se calculan con enteros. Los ensayos de divisibilidad por primos hasta 97 y de Fermat en bases 2 y 3 solo descartan compuestos, tratando aparte los primos pequeños. Los posibles pseudoprimos amplían la búsqueda. Cada solución final se comprueba directamente mediante división de prueba, distinción de bases y la igualdad unitaria. El recorrido completo terminó con los siguientes recuentos, sin imponer de antemano un máximo para $p$, $a$ ni el número de simples.

* Se visitaron 953 prefijos, con $U$ máximo de 1049304048536.
* Para $d=1,2,3,4$ pasaron la criba 9892, 26273, 38391 y 43832 elecciones, respectivamente, con 7959 bases distintas en conjunto.
* Para $e=2,3,4$ se visitaron 37497, 85303 y 156832 nodos de reconstrucción impar, respectivamente.

| $p$ | $e$ | Configuraciones impares terminadas | Nodos del árbol par |
|---:|---:|---:|---:|
| 3 | 2 | 1 | 21 |
| 5 | 2 | 2 | 13504 |
| 11 | 2 | 6 | 637 |
| 139 | 2 | 7 | 8 |
| 181 | 2 | 101 | 955 |
| 199 | 2 | 2 | 2 |
| 3 | 3 | 1 | 69 |
| 7 | 3 | 1 | 2 |
| 13 | 3 | 1 | 237 |
| 3 | 4 | 1 | 69 |
| 5 | 4 | 2 | 1194718 |
| 7 | 4 | 1 | 2 |
| 11 | 4 | 1 | 1 |
| **Total** | | **127** | **1210225** |

La terminación del recorrido exhaustivo forma parte de la comprobación computacional. La comparación con los cinco números conocidos se hace después de recorrer todas las ramas.
