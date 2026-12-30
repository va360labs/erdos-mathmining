# Números perfectos unitarios con $\Omega(K)\le5$

**Valentín Ayesa · Erdős 1052 · 30 de diciembre de 2026**

**Resultado parcial asistido por ordenador.** Sea $K$ el producto de las potencias primarias impares exactas $p^e\parallel n$ con $e\ge2$. Así $\Omega(K)$ es la suma de esos exponentes. Puede haber un número arbitrario de primos de exponente uno en la entrada de la búsqueda y no se fija el exponente de dos.

**Teorema.** Si $n$ es perfecto unitario y $\Omega(K)\le5$, entonces

$$
n\in\{6,\ 60,\ 90,\ 87360,\ 146361946186458562560000\}.
$$

Además se excluye $K=p^3q^3$ para dos primos impares distintos. Los cinco números de la lista sí son perfectos unitarios. Esto deja abierta [la pregunta de Erdős](https://erdosproblemaday.com/problem/1052) sobre la finitud sin restricciones.

## 1. Qué había que comprobar

Para $\Omega(K)\le4$ la clasificación ya se obtiene combinando [Hargrave, versión 6](https://zenodo.org/records/24734755) y [Zhu, 12 de diciembre](https://github.com/vzhu08/math-results/blob/13e71667f264c22e15a9a81be812d0a550feade2/results/unitary-perfect/R1.md). Hargrave también excluye $K=p^5$ en su teorema P5 con la comprobación de $3^5$. Proponemos avanzar a los dos casos de un cuadrado y un cubo. El método cubre también los dos cubos. Para facilitar el control incluimos una demostración computacional autónoma de todos los casos, sin importar listas, barridos ni certificados externos.

| Forma de $K$ | Argumento y comprobador | Resultado |
|---|---|---|
| $1,p^2,p^3,p^4$ | [Una base o ninguna](unico.md) y [unico.py](unico.py) | Los cinco ejemplos |
| $p^2q^2$ | [Dos cuadrados](PRUEBA.md) y [dos.py](dos.py) | Ninguno |
| $p^5$ | Sección 5 y [cinco.py](cinco.py) | Ninguno |
| $p^2q^3,p^3q^2,p^3q^3$ | Secciones 2 a 4 y [mixtos.py](mixtos.py) | Ninguno |

Siempre que hay dos bases distintas se usa $p<q$. El material que sigue utiliza las secciones 1, 2, 4 y 5 de [Dos cuadrados](PRUEBA.md).

## 2. Un cubo en el recorrido creciente

Supongamos

$$
n=2^a p^e q^f\prod_{s\in S}s,\qquad
(e,f)\in\{(2,3),(3,2),(3,3)\},
$$

donde $S$ son los primos impares simples. Cada simple tiene padre único. En el recorrido de simples antes de la próxima base repetida, se mantiene una lista $r$ de puntas y copias disponibles, con $M=2\prod r$ y $N/M$ la mitad de la abundancia acumulada. Sigue valiendo la cota

$$
H=1+\left\lfloor(2|r|+18)M/(M-N)\right\rfloor
$$

para el mínimo entre los simples pendientes y las bases repetidas pendientes. Por tanto acota la próxima base repetida en el prefijo donde se supone que no queda un simple menor. En efecto, la prueba de la sección 2 de [Dos cuadrados](PRUEBA.md) utiliza ahora a lo sumo $|r|+6$ inicios que consumen algún impar. Las cadenas de esos inicios cuestan $2|r|+12$ en unidades de $1/(y-1)$, donde $y$ es la base mínima pendiente. Las cadenas de Mersenne cuestan a lo sumo cuatro, las dos raíces impares a lo sumo una en total, y la par a lo sumo una. La suma es $2|r|+18$. Se aplica la cota solo antes de elegir $p$, en la rama separada antes de elegir $q$ y, en su versión más ajustada, después de ambos árboles.

Para cada base $t$ cuyo bloque sea un cubo usamos

$$
t^3+1=(t+1)(t^2-t+1).
$$

Si $t$ es la próxima base repetida, todos los factores impares de $t+1$ son menores que $t$. Pueden provenir únicamente de la lista disponible. Así, con $l$ el último valor o el umbral inicial, enumeramos

$$
l<t=2^s D-1\le H,\qquad s\ge1,\quad D=\text{producto de una sublista de }r.
$$

La función de sucesores permite exactamente este paso. Se descuenta $D$, se conserva la potencia de dos en el numerador y se quita la punta provisional $t$ que hubiera creado un simple. Se agregan tres copias de $t$ para contabilizar su exponente. Al determinar las bases candidatas **no** se exige $t>N/(M-N)$, pues esa prueba solo correspondería a un simple.

Ahora se procesa $t^2-t+1$. Como es menor que $t^2$, tiene a lo sumo un factor mayor que $t$ contado con multiplicidad. Tras retirar todos los factores disponibles, el resto debe ser uno o un primo mayor que $t$. En este último caso el descenso continúa por su sucesor si es simple, y antes de continuar se prueba también un posible corte en $q$ si $t=p$. La gestión de multiplicidades se hace en orden incluso si los dos factores de $t^3+1$ comparten un primo.

De esta forma se cubre el primer corte cuando $e=3$. Se cubre asimismo la elección de $q$ en la rama separada cuando $f=3$. Si allí $f=2$, se aplica sin modificación la raíz única de la sección 4.1 de [Dos cuadrados](PRUEBA.md). Los simples ya fijados por el primer árbol quedan excluidos. Falta explicar cómo elegir $p$ si $(e,f)=(2,3)$.

## 3. Prolongar una cadena a través de un cubo

Supongamos $K=p^2q^3$. Conocemos todos los simples menores que $p$ y sus puntas. Desde $p^2$ descendemos por el único hijo posible mayor que $p$. Si aparece $q$, prolongamos la cadena **solo para acotar $p$** usando $q+1$ en lugar de $q^3+1$. Este factor existe en la identidad anterior. Por tanto todos sus consumos son parte de los consumos reales y los simples que cuelgan de él sí pertenecen al árbol real de $q^3$. Los factores impares de $q+1$ son menores que $q$, así que no puede volver a aparecer $q$. Omitir el factor $q^2-q+1$ en este paso no crea exigencias nuevas.

Consideremos la cadena prolongada o la cadena original si nunca llegó a $q$. En ella cada nodo mayor que $p$ tras la raíz actúa como un simple. El producto de los consumos impares acumulados y el nodo aún abierto disminuye al sustituir este por la parte impar de su sucesor. Por tanto hay a lo sumo una aparición de $p$, necesariamente en el último paso. Una copia de $p$ junto a un hijo mayor que $p$ ya excedería $p^2$. Todos los otros factores impares que salen de la cadena son puntas distintas del prefijo. Esto vale también si el mismo primo divide $q+1$ y $q^2-q+1$, pues un simple no puede consumirse dos veces y las copias de $p$ se cuentan aparte.

Sea $C=2^hD$, con $D$ producto de las puntas consumidas, y $k=2$ menos el número de apariciones de $p$ en la cadena. El argumento de raíz única de la sección 4.1 utiliza únicamente las ecuaciones $x_{i-1}+1=u_i x_i$, con $u_i$ pares, $x_0=p^2$, interiores mayores que $p$ y $x_m=p^{2-k}$. Por ello

$$
p=\lfloor\sqrt[k]{C-1}\rfloor,\qquad k\in\{1,2\}.
$$

No se compara la abundancia de la cadena prolongada con la de la solución. Para $l<p\le H$ basta probar las potencias positivas de dos que cumplan

$$
(l+1)^k<C\le(H+1)^k.
$$

La función de bases conserva los posibles primos así obtenidos. A partir de aquí se comienza de nuevo desde $p^2$ en el árbol real, sin gastar ninguna punta del argumento auxiliar. Se ensayan los cortes reales y se procesa siempre el bloque completo $q^3$.

## 4. Cuando el primer árbol consume la segunda base

En el primer árbol, por encima de $p$, el factor inicial relevante es la parte impar de $p^2+1$ o el entero $p^2-p+1$. Ambos son menores que $p^2$. De aquí $q<p^2$ y el consumo de $q$ es único si ocurre. Al detener la cadena, la abundancia acumulada es $Nq/\prod r$, donde $N$ ya cuenta los doses del descenso.

Se procede como en la sección 4.2 de [Dos cuadrados](PRUEBA.md), con $f-1$ copias adicionales de $q$. Si se eligen recursos de producto $B$, el segundo árbol truncado tiene abundancia $2^b B/q^f$ entre uno y dos. Solo se ensaya el mínimo $b\ge1$ con $2^b B>q^f$. Se parte de $P=2^bB$ y $W=q^f+1$. La identidad de cancelación para los simples pendientes sigue siendo $P/W$. Como $W/2<p^{2f}$, el producto de las hojas mayores que $p$ da un máximo de $2f-1$ hojas. Si $P>W$, el siguiente simple $z$ por reconstruir satisface

$$
z\le\min\left(\lfloor W/2\rfloor,\ 1+\left\lfloor\frac{2(2f-1)P}{P-W}\right\rfloor\right).
$$

La igualdad $P=W$ permite concluir la reconstrucción. Con las copias complementarias se continúa por el árbol par por encima de $p$. En la rama separada el recorrido final comienza por encima de $q$. Ambos usan el mismo comprobador de la sección 5 de [Dos cuadrados](PRUEBA.md).

## 5. Una potencia quinta

Para $K=p^5$ se usa el [argumento de una base](unico.md) con $e=5$. Antes de elegir $p$ hay a lo sumo $b+5$ hojas que usan algún impar si hay $b$ puntas. La cota intermedia es ahora $2b+16$, dentro de $2b+18$. En el árbol de $p^5$ se consumen a lo sumo cuatro copias de $p$ porque la abundancia del árbol completo es menor que dos. En la reconstrucción quedan a lo sumo cuatro hojas grandes por la desigualdad $(p^5+1)/2<p^5$. Se prueban $1\le d\le5$ para el exponente del denominador $p^d$. Para la raíz quinta de $m$ se itera

$$
t'=\left\lfloor(4t+\lfloor m/t^4\rfloor)/5\right\rfloor.
$$

Se comienza por encima de la raíz. Como en el caso cúbico, la media aritmética es al menos la geométrica y tomar la parte entera interior no cambia el redondeo final. La iteración disminuye si $t^5>m$ y no pasa por debajo de la raíz entera.

## 6. Reproducción del teorema

Descargar esta carpeta y ejecutar con Python 3.9 o posterior, sin dependencias externas.

~~~text
python unico.py
python dos.py
python cinco.py
python mixtos.py
~~~

El criterio de primalidad durante el recorrido es solo necesario. Un compuesto que pase la criba no puede eliminar la rama de una solución real. Las cinco soluciones finales se verifican por división de prueba y mediante la igualdad unitaria. No hay un límite predeterminado para los primos, para $a$ ni para la cantidad de simples. El agotamiento efectivo de las ramas forma parte de la prueba computacional. Los dos primeros programas y sus recuentos se describen en las notas enlazadas.

El tercer programa visitó 953 prefijos, con $H$ máximo de 1 049 304 048 536. Para $d=1,2,3,4,5$ se conservaron respectivamente 9 892, 26 273, 38 391, 43 832 y 42 943 candidatos contados con repeticiones. Hubo 10 650 bases distintas. Los 252 224 nodos del árbol impar dejaron una sola configuración completa. Corresponde a $p=3$, simples $31,61$, cinco copias libres de tres y $N/M=256/486$. Los 765 009 nodos pares no dieron cierres.

El cuarto programa obtuvo la tabla siguiente. Los candidatos se suman por prefijo y las entradas al recorrido par se cuentan antes de descartar repeticiones de una misma pareja.

| Recuento | $(2,3)$ | $(3,2)$ | $(3,3)$ |
|---|---:|---:|---:|
| Prefijos iniciales | 953 | 953 | 953 |
| Candidatos a $p$ | 5 360 | 985 | 985 |
| Ramas separadas admitidas | 119 | 3 | 3 |
| Cortes tentativos en $q$ | 1 027 | 116 | 116 |
| Prefijos antes de $q$ en la rama separada | 93 584 | 1 940 | 1 940 |
| Candidatos a $q$ en esa rama | 96 835 | 9 305 | 1 989 |
| Entradas al recorrido par desde esa rama | 2 | 288 | 3 |
| Entradas al recorrido par desde la rama enlazada | 5 | 3 | 1 |
| Parejas distintas al entrar al recorrido par | 6 | 15 | 3 |
| Nodos pares | 13 465 | 12 967 | 71 |
| Cierres | 0 | 0 | 0 |

Junto con las otras formas de la tabla inicial, esto agota las particiones de un entero a lo sumo cinco en partes de tamaño al menos dos, incluida la partición vacía, y trata adicionalmente la partición $3+3$. Queda probada la clasificación indicada con la asistencia de los cálculos.

El [registro de investigación](RESEARCH.md) recoge los antecedentes, las pruebas de control, el uso de IA y el obstáculo para la generalización.
