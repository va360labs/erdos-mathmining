# Pentágonos en cada arista y el problema de Erdős 159

Un grafo será simple y finito. Los logaritmos sin base indicada son naturales. Escribimos $\alpha$ para el tamaño máximo de un conjunto independiente. Un pentágono es un ciclo de longitud cinco sin punto de partida ni orientación. La cintura es la longitud del ciclo más corto, infinita si no hay ciclos. El [problema 159](https://erdosproblemaday.com/problem/159) pregunta si existen $c>0$ y una cota $R(C_4,K_t)=O(t^{2-c})$.

## 1. Resultado

La pregunta de Erdős es equivalente a la siguiente afirmación.

> Para algún $\gamma>0$, todo grafo de cintura al menos cinco con $N$ vértices, $N$ suficientemente grande, en que **cada arista está en al menos $N^{1-\gamma}$ pentágonos**, tiene un conjunto independiente de tamaño al menos $N^{1/2+\gamma}$.

Es posible además restringir la pregunta a grafos con todos los grados entre $N^{1/2-\gamma}$ y $N^{1/2+\gamma}$. El número de pentágonos que contienen una arista nunca excede $N$, pues el vértice opuesto a la arista determina los dos restantes al haber a lo sumo un vecino común por pareja.

Más precisamente, si la respuesta a Erdős fuera negativa habría una sucesión de grafos de cintura al menos cinco con $N$ tendiendo a infinito y simultáneamente

$$
\alpha=N^{1/2+o(1)},\qquad
\deg(v)=N^{1/2+o(1)}\ \text{uniformemente en }v,\qquad
\min_e\#\{\text{pentágonos que contienen }e\}\ge N^{1-o(1)}.
\tag{1}
$$

Las aristas y sus pentágonos pertenecen **al mismo grafo final**. La reducción alcanza también las dos conclusiones siguientes en la sucesión.

* Cada arista tiene $N^{1/2-o(1)}$ pentágonos que, salvo los dos extremos comunes, son disjuntos en vértices.
* Para toda parte $S$ de los vértices del grafo final, la independencia de la restricción a $S$ aumenta a lo sumo por un factor $N^{o(1)}$ respecto del grafo de cintura cinco previo a la poda. El factor es uniforme en $S$.

La [reducción de noviembre de 2026](https://github.com/GuillaumeBAUD-coder/open-math-agents/blob/c19bf049448c45e082cbcf835e0dbadd8b57ac2e/reductions/Erdos159.erdos_159.R2.lean#L482) ya trata el borrado aleatorio de triángulos. La [entrega H347EE](https://erdosproblemaday.com/submission/h347ee) y su [fuente](https://github.com/Ivaj1/erdos-159-girth-five) reducen el problema a cintura al menos cinco y estudian el número total de pentágonos y su abundancia en vértices típicos. Véanse también [Conlon, Fox, Sudakov y Zhao, §3](https://people.math.ethz.ch/~sudakovb/sparse-regularity.pdf#page=10) para el recuento en segundas vecindades. Aquí precisamos una reducción a abundancia local después de las eliminaciones. El paso central es aplicar intersecciones aleatorias de segundas vecindades del grafo final para controlar simultáneamente el aumento de independencia en todas las partes. La idea de tomar intersecciones al azar es el método conocido como [elección aleatoria dependiente, Fox y Sudakov](https://arxiv.org/abs/0909.3271).

## 2. Un recuento en subconjuntos

Supongamos en los apartados 2 a 4 que $G$ tiene orden $n\ge1$, cintura al menos cinco e independencia $a$. Entonces $\Delta(G)\le a$, pues cada vecindad es independiente. Además, $m$ vértices abarcan a lo sumo $m^{3/2}$ aristas. En efecto, contando caminos de longitud dos sin orientación, los grados internos $d_i$ satisfacen $\sum_i d_i(d_i-1)\le m(m-1)$. Por Cauchy, el grado medio no supera $(1+\sqrt{4m-3})/2$ si $m\ge1$.

Recordamos el argumento de las segundas vecindades para el recuento global, con constantes holgadas. En cualquier conjunto de $m\ge16a^{3/2}$ vértices hay al menos

$$
\frac{m^5}{40960a^5}
\tag{2}
$$

pentágonos. En el subgrafo inducido borramos sucesivamente vértices de grado inferior a $d=m/(4a)$. En el orden inverso los borrados admiten una coloración con $\lceil d\rceil$ colores. Son a lo sumo $a\lceil d\rceil\le m/2$ vértices. Queda un grafo de grado mínimo al menos $d$.

Desde cada vértice restante $v$ salen al menos $d(d-1)$ caminos de longitud dos sin retroceso, todos con extremos distintos a distancia exactamente dos. Esto se debe a la ausencia de triángulos y cuadriláteros. Los extremos de cada rama, definida por el primer paso del camino, forman un conjunto independiente. Así cada arista entre vértices de la segunda vecindad completa un único pentágono por $v$. Si la vecindad tiene tamaño $s$, entonces $s\ge m^2/(32a^2)\ge2a$. El número de aristas internas es al menos $(s^2/a-s)/2\ge s^2/(4a)$ por la cota de Turán aplicada al complemento. Multiplicando por $m/2$ y dividiendo por cinco se obtiene (2).

## 3. Poda con umbrales

Fijemos $D\ge2$ y $T>0$. Repetimos en cualquier orden admisible los dos pasos siguientes hasta que ninguno se aplique.

1. Eliminar un vértice cuyo grado actual sea inferior a $D$, junto con todas sus aristas.
2. Eliminar una arista contenida en menos de $T$ pentágonos actuales.

Sean $H$ el grafo final, $n=|V(G)|$ y $m=n-|V(H)|$. Se cumple

$$
m\le\max\left\{16a^{3/2}, (81920\,a^5 T)^{2/7},
 (81920\,D^2a^6)^{1/4}\right\}.
\tag{3}
$$

Para probarlo, si $m\ge16a^{3/2}$ aplicamos (2) al conjunto de los vértices eliminados, medido en $G$. Cada pentágono allí contado desaparece en una primera operación. Las operaciones de arista responsables son a lo sumo $m^{3/2}$ y cada una destruye menos de $T$ de esos pentágonos. En una operación de vértice se elige una pareja de vecinos actuales del vértice eliminado y se completa entre ellos un camino de longitud tres. Hay a lo sumo $a$ caminos para una pareja fijada, porque tras escoger el primer paso, con a lo sumo $a$ opciones, el siguiente vértice tiene que ser vecino común del elegido y del extremo final. Se destruyen a lo sumo $D^2a$ pentágonos en esa operación. Luego

$$
\frac{m^5}{40960 a^5}\le Tm^{3/2}+mD^2a .
$$

Uno de los términos de la derecha cubre al menos la mitad de la izquierda, lo que da (3).

## 4. Control hereditario de la independencia

Pongamos $p=D(D-1)/n$, $q=T/n$. Si $H$ no es vacío, $0<p\le1$. Para cualquier entero $r\ge1$ y cualquier conjunto no vacío $S\subseteq V(H)$ de tamaño $s$, se cumple

$$
\alpha(G[S])\ \ge\ p^r\,\alpha(H[S])-q^r\,e_G(S),
\tag{4}
$$

donde $e_G(S)$ cuenta las aristas de $G[S]$. En particular, si $n^{3/2}q^r\le1/2$,

$$
\alpha(H[S])\le2p^{-r}\alpha(G[S])
\quad\text{para todos los }S\subseteq V(H).
\tag{5}
$$

En efecto, sea $U\subseteq S$ independiente en $H$ de tamaño $\alpha(H[S])$. Para $x\in U$ sea $B_x$ el conjunto de vértices a distancia dos de $x$ en $H$. Tiene tamaño al menos $D(D-1)$ por el argumento del apartado 2. Si $xy$ es una arista original con $x,y\in U$, se eliminó mediante el paso de arista. Afirmamos que

$$
|B_x\cap B_y|< T.
\tag{6}
$$

En efecto, para cada $z$ en la intersección hay caminos $xuz$ e $y wz$ en $H$. Los dos vértices intermedios son distintos porque, en otro caso, formarían un triángulo con $xy$ en $G$. Tampoco coinciden con el extremo opuesto, pues $xy$ falta en $H$. Así $xuzwyx$ era un pentágono intacto justo antes del borrado de $xy$. Todas las otras aristas sobreviven hasta el final. Distintos $z$ dan pentágonos distintos y de ahí (6).

Tomamos $r$ vértices independientes y uniformes de $V(G)$ con reemplazo. Retenemos $x\in U$ si todos los vértices elegidos están en $B_x$. Cada $x$ se retiene con probabilidad al menos $p^r$. Para cada arista de $G[U]$ la probabilidad de retener los dos extremos es a lo sumo $q^r$. El valor esperado del número de retenidos menos el número de aristas de $G$ entre ellos es al menos la derecha de (4). Quitando un extremo de cada arista retenida queda un independiente de $G[S]$ y se obtiene (4). Usamos $e_G(S)\le n^{3/2}$ y $\alpha(G[S])\ge1$ para (5). La demostración se aplica por separado a cada $S$, sin pedir una única elección aleatoria válida para todos ellos.

**Una misma partición para todas las partes.** Sea $J$ el grafo de las aristas de $G[V(H)]$ ausentes en $H$. Bajo la hipótesis de (5) se tiene

$$
\chi(J)\le\left\lceil \tfrac32 p^{-r}\log(2n)\right\rceil .
$$

En efecto, (6) vale para toda arista de $J$. En el argumento aleatorio podemos empezar con cualquier conjunto no vacío $W$ y quitar extremos solo de aristas de $J$. Resulta $\alpha(J[W])\ge p^r|W|-1/2$. Como también es al menos uno, es al menos $(2/3)p^r|W|$. Retirar sucesivamente independientes de esos tamaños deja después de $l$ pasos a lo sumo $n\exp(-(2/3)p^r l)$ vértices, lo que prueba la cota. En cada clase de color coinciden los grafos inducidos por $G$ y $H$.

## 5. Parámetros y equivalencia

Sea $0<\delta<1/100$ fija y supongamos $a\le n^{1/2+\delta}$. Tomemos

$$
D=n^{1/2-4\delta},\qquad T=n^{1-\sqrt\delta},\qquad
r=\lceil 2/\sqrt\delta\rceil.
$$

Los tres exponentes que aparecen en la cota (3) son a lo sumo $3/4+3\delta/2$, $1+(10\delta-2\sqrt\delta)/7$ y $1-\delta/2$. Los tres son menores que uno. Queda por tanto un grafo con $N=n-o(n)$ vértices, grado mínimo al menos $D$ y al menos $T$ pentágonos por arista. Al ser $p\ge n^{-8\delta}/2$ para $n$ grande y $q^r\le n^{-2}$, por (5) la pérdida multiplicativa de independencia es a lo sumo

$$
2^{r+1} n^{8\delta r}\le n^{18\sqrt\delta}
\tag{7}
$$

para $n$ suficientemente grande dependiendo de $\delta$. En efecto $8\delta r\le16\sqrt\delta+8\delta$.

Para completar la reducción damos la variante hereditaria del argumento de triángulos antes citado. Si $G_0$ es un grafo sin $C_4$ con $n\ge2$ vértices e independencia $a_0$, sus triángulos no comparten aristas. Borramos de cada triángulo una arista, elegida al azar con independencia y uniformemente. Si un conjunto $U$ de $s$ vértices contiene un triángulo o una arista que no pertenece a ningún triángulo, no puede quedar independiente. En otro caso las aristas pertenecen a triángulos distintos y la probabilidad de independencia es $3^{-e_{G_0}(U)}$. La probabilidad de que algún conjunto no vacío con $e_{G_0}(U)\ge2s\log_3 n$ quede independiente es a lo sumo $\sum_{s=1}^n n^{-s}<1$. Fijamos un resultado $G$ sin tal evento.

Todo conjunto independiente en $G$ induce en $G_0$ un grafo en que cada parte no vacía tiene grado medio inferior a $4\log_3 n$. Eliminando sucesivamente un vértice de grado mínimo y coloreando en orden inverso bastan $1+\lceil4\log_3 n\rceil$ colores. En particular $a=O(a_0\log(2n))$.

Por definición de los números de Ramsey, el problema 159 equivale a preguntar si para algún $\epsilon>0$ todo grafo sin $C_4$ de orden $n$ suficientemente grande tiene independencia al menos $n^{1/2+\epsilon}$. Se invierten los exponentes y se absorben las constantes en una pérdida arbitrariamente pequeña. Una respuesta positiva implica inmediatamente la afirmación del apartado 1 incluso sin las condiciones adicionales, para $\gamma$ suficientemente pequeño.

Si la respuesta fuera negativa, para cada $\delta$ anterior habría grafos sin $C_4$ de orden arbitrariamente grande con $a_0\le n^{1/2+\delta/2}$. Tras la reducción de los triángulos se cumple $a\le n^{1/2+\delta}$ para $n$ grande. Aplicamos (3) y (7) y hacemos tender $\delta$ a cero en una sucesión diagonal de órdenes suficientemente grandes. El grado máximo es a lo sumo $a$ y la independencia en $H$ es al menos su grado mínimo. Esto prueba (1), incluida la conservación de independencia por subconjuntos. Contradice la afirmación del apartado 1 para cualquier $\gamma>0$ fijo, también en su versión con grados restringidos.

Para la conclusión sobre pentágonos disjuntos, fijemos una arista $xy$ en $H$. Cada vértice opuesto determina un pentágono. Los otros dos vértices interiores se hallan respectivamente en $N_H(x)$ y $N_H(y)$, mientras que el opuesto no puede estar en ninguna de esas vecindades. Al fijar uno de los dos vecinos interiores, existen a lo sumo $\Delta(H)$ opciones para el otro y a lo sumo una para el vértice opuesto. La elección voraz de un pentágono elimina a lo sumo $2\Delta(H)+1$ opciones por posibles intersecciones internas, incluida la elegida. Así se obtienen al menos $T/(2\Delta(H)+1)$ pentágonos disjuntos salvo en $x,y$.

Las dos conclusiones admiten refuerzos. Para pesos no negativos arbitrarios, un independiente de $H$ se particiona primero por la coloración de $J$ en independientes de $G$ y luego por el argumento de triángulos en independientes de $G_0$. Con los parámetros de la sucesión esto cuesta $N^{o(1)}$ clases, así que incluso la independencia ponderada aumenta a lo sumo en ese factor desde el grafo **original**. Además [la nota sobre árboles, §4](arboles.md) muestra que cada arista está en ciclos inducidos de todas las longitudes desde cinco hasta $N^{1/2-o(1)}$, inducidos incluso antes de la poda y del borrado de triángulos.

La reducción no da todavía un conjunto independiente de tamaño $N^{1/2+\gamma}$ en la clase restringida. El problema asintótico sigue abierto en esta nota.
