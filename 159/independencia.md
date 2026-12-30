# Una barrera local para el problema 159 de Erdős

## 1. Enunciado y alcance

Sea $L$ un recubrimiento de $K_r$ con $q$ vértices por fibra. Esto significa que tenemos $r$ partes independientes etiquetadas $V_1,\ldots,V_r$ de tamaño $q$, y entre cada dos partes hay exactamente un emparejamiento perfecto. Los vértices dentro de las partes también están etiquetados. Sea $\Omega$ el conjunto de estos recubrimientos que no contienen triángulos ni cuadrados. Todos tienen $N=rq$ vértices y son $(r-1)$-regulares.

**Proposición.** Sean $r\to\infty$ y $q\ge10^4 r^2$ enteros. El conjunto $\Omega$ es no vacío. Si se elige $L$ uniformemente en $\Omega$, con probabilidad tendiente a uno se tiene

$$
\alpha(L)\le \tfrac94 q\log r.
$$

Si además $q/r^2\to\infty$, para cada $\epsilon>0$ fijo se tiene con probabilidad tendiente a uno

$$
\alpha(L)\le (2+\epsilon)q\log r.
$$

Los logaritmos son naturales. El resultado se refiere a la distribución uniforme **condicionada** a que no aparezcan ciclos de longitud tres ni cuatro. La prueba cuenta intercambios dentro del espacio condicionado.

En un grafo de cintura al menos cinco, las ramas de la segunda esfera de una raíz son independientes y las aristas entre dos ramas forman un emparejamiento. Recíprocamente, dados los recubrimientos anteriores, se añade un padre por fibra, adyacente a toda ella, y una raíz común adyacente a los padres. No se crea ningún triángulo ni cuadrado, ya que las fibras son independientes y todo vértice exterior a una fibra tiene a lo sumo un vecino en ella antes de añadir los padres. La independencia crece a lo sumo en $r+1$.

Tomando $q=10^4r^2$, se deduce que en $\sqrt q/100$ ramas de tamaño $q$, aun con emparejamientos completos y todas las restricciones de cintura cinco visibles entre ellas, no se puede garantizar una independencia $q^{1+\delta}$ para ningún $\delta>0$. Este ejemplo no afirma que la esfera se pueda completar a un grafo con grado mínimo de orden $q$ y $O(q^2)$ vértices. El recubrimiento tiene grado de orden $N^{1/3}$, mientras que el [problema 159](https://erdosproblemaday.com/problem/159) exige entender la escala $N^{1/2-o(1)}$.

## 2. Emparejamientos permitidos y sucesos prescritos

Al quitar el emparejamiento entre $V_i,V_j$, llamaremos prohibido un par de esas fibras si sus extremos ya están unidos por un camino de longitud dos o tres en el grafo restante. Para cada extremo hay a lo sumo

$$
D=(r-2)+(r-2)(r-3)\le r^2
$$

pares prohibidos, porque al fijar las fibras intermedias el camino desde el extremo es único si existe. En un camino simple de longitud tres las cuatro fibras son distintas, por la propiedad de emparejamiento. Esta cuenta también vale al construir los emparejamientos uno a uno. Para evitar triángulos y cuadrados basta evitar los pares prohibidos. Un ciclo de estas longitudes no puede usar dos aristas del mismo emparejamiento, pues tendrían que ser opuestas en un cuadrado y los otros lados quedarían dentro de las fibras o en el mismo emparejamiento.

El grafo bipartito permitido tiene grado mínimo $q-D>q/2$, así que admite un emparejamiento perfecto por Hall. Esto prueba $\Omega\ne\varnothing$. Condicionado al resto de los emparejamientos en la ley uniforme sobre $\Omega$, el de $V_i,V_j$ es uniforme entre todos los perfectos permitidos.

Supongamos que en cada par de fibras se prescriben a lo sumo $\lfloor q/2\rfloor$ aristas y que en total se prescriben $t$. Entonces

$$
\Pr(\text{aparecen las }t\text{ aristas})\le (3/q)^t. \tag{1}
$$

En efecto, fijemos los demás emparejamientos y algunas de las aristas de este, dejando $b\ge q/2$ vértices por lado. Si un emparejamiento residual contiene una arista prescrita $xy$, hay al menos $b-1-2D$ maneras de intercambiarla con otra $x'y'$ y formar $xy',x'y$ permitidas. Desde el resultado el intercambio inverso es único al conocer $xy$. La probabilidad condicional de $xy$ es a lo sumo $1/(b-2D)\le3/q$. Esto vale también si la arista es imposible. Iterando dentro de un par de fibras se obtiene el factor correspondiente a ese par. Para combinar los pares se condiciona a todos los demás y se aplica la cota uniforme, suprimiendo un par cada vez. No se requiere independencia entre emparejamientos.

## 3. Una cota uniforme sobre los caminos cortos

Fijemos una constante $c>0$, escribamos $m=\lceil c q\log r\rceil$, $\mu=m/q$ y $K=120\max(1,1/c)$. Para conjuntos de vértices $X,Y$, sea $e(X,Y)$ el número de pares ordenados adyacentes en $X\times Y$. Con probabilidad tendiente a uno se cumple

$$
e(X,Y)\le K\mu m\qquad (|X|=|Y|=m). \tag{2}
$$

En efecto, si se viola (2), hay más de $K\mu m/2$ aristas distintas entre $X$ e $Y$. De cada emparejamiento se pueden retener al menos un tercio de sus aristas consideradas empleando como máximo $\lfloor q/2\rfloor$. Así se pueden prescribir $t=\lceil K\mu m/6\rceil$ aristas que satisfacen los requisitos de (1). Para $X,Y$ fijos la probabilidad está acotada por

$$
\binom{m^2}{t}(3/q)^t
\le (18\mathrm e/K)^t.
$$

Como $t\ge20m\log r$ y hay a lo sumo $(\mathrm e r)^{2m}$ elecciones de $X,Y$ para $r$ grande, resulta (2).

Llamaremos bueno a un grafo que cumple (2). En lo que sigue basta que se cumpla la versión con $K+6$ en lugar de $K$. Fijado un conjunto $S$ de tamaño $m$, pongamos $d_S(v)=|N(v)\cap S|$. Para los $m$ vértices de mayor $d_S(v)$, la suma de estos grados es a lo sumo $(K+6)\mu m$. En los restantes cada grado es a lo sumo $(K+6)\mu$. Usando $d_S(v)\le r-1$ y $\sum_v d_S(v)=(r-1)m$ se deduce

$$
\sum_v d_S(v)^2\le2(K+6)\mu r m.
$$

Para cada par de fibras consideramos los pares prohibidos con ambos extremos en $S$, calculados quitando solo el emparejamiento de esas dos fibras. El número total de dichos pares está acotado por las caminatas de longitudes dos y tres entre vértices de $S$ en el grafo entero. Por $2ab\le a^2+b^2$ se obtiene

$$
\sum_v d_S(v)^2 + \sum_{(u,v):\,u\sim v}d_S(u)d_S(v)
\le r\sum_v d_S(v)^2
\le 2(K+6)\frac{r^2}{q}m^2, \tag{3}
$$

con pares ordenados en la suma de adyacencias. Esta cota simultánea permite trabajar con $q$ del orden de $r^2$. Aplicar por separado el máximo $D$ en cada fila sin controlar la interacción con $S$ daría una pérdida mayor.

## 4. Intercambios que crean una arista interna

Fijemos $S$, escribamos $s_i=|S\cap V_i|$, $s_*=\max_i s_i$ y sea $\Omega_0$ la familia de grafos buenos en los que $S$ es independiente. Desde ellos haremos intercambios que añaden exactamente una arista interna de $S$ en cada paso. Sea $\Omega_k$ el conjunto de resultados alcanzables tras $k$ pasos. Para $k\le m^2/q=\mu m$ cada grafo alcanzado cumple (2) con $K+6$, pues un paso introduce tres aristas y puede aumentar cualquier $e(X,Y)$ a lo sumo en seis.

En un grafo de $\Omega_k$ elegimos primero un par permitido $xy$ con $x\in V_i\cap S$, $y\in V_j\cap S$, $i<j$. Exigimos además que en el emparejamiento actual entre estas fibras ni $x$ ni $y$ sean extremos de una arista interna de $S$. Por (3) hay al menos

$$
P_k=\frac{m^2-qm}{2}-2(K+6)\frac{r^2}{q}m^2-2ks_* \tag{4}
$$

elecciones. En efecto, $\sum_{i<j}s_i s_j\ge(m^2-qm)/2$ y cada una de las $k$ aristas internas inutiliza a lo sumo $2s_*$ pares en su emparejamiento.

Escribamos $xy',x'y$ para las aristas actuales, con $x',y'\notin S$. En el mismo emparejamiento elegimos una tercera arista $zw$, con $z\in V_i$, $w\in V_j$, distinta de las dos y sin ser interna de $S$, para sustituir

$$
xy',\ x'y,\ zw \quad\longmapsto\quad xy,\ x'w,\ zy'.
$$

Los dos últimos pares nuevos deben estar permitidos. Hay al menos

$$
Q_k=q-2-2D-\min(k,s_*)
$$

elecciones de $zw$, pues como máximo $\min(k,s_*)$ aristas del emparejamiento son internas de $S$. Los tres pares permitidos forman parte de un mismo emparejamiento, así que el criterio del §2 garantiza que el resultado sigue en $\Omega$. La única arista interna creada es $xy$.

Para invertir la operación hay a lo sumo $k+1$ opciones de $xy$ y a lo sumo $q^2$ maneras de especificar las otras dos aristas en orden. Por doble conteo, cuando ambas cotas inferiores son positivas,

$$
|\Omega_{k+1}|\ge\frac{P_k Q_k}{(k+1)q^2}\,|\Omega_k|. \tag{5}
$$

## 5. Estimación preliminar para $q\ge 10^4r^2$

Tomamos $c=128$. Para acotar $Q_k$ aun si $s_*$ es grande, omitimos los pares de fibras cuyo emparejamiento contiene más de $q/4$ aristas internas de $S$. Hay a lo sumo $4k/q$ de esos pares de fibras y cada uno cuesta a lo sumo $q^2$ primeras elecciones. La pérdida adicional es a lo sumo $4kq$. Pongamos

$$
k_1=\left\lfloor\frac{m^2}{32q}\right\rfloor.
$$

Para $k<k_1$ sobreviven al menos

$$
\left(\frac12-\frac1{2\mu}-\frac{252}{10^4}-\frac{6}{32}\right)m^2
\ge \frac{m^2}{4}
$$

primeras elecciones para $r$ grande. Cada una admite al menos $q-2-2D-q/4\ge q/2$ terceras aristas. La cuenta de (5) con estas dos cotas da $|\Omega_{k+1}|\ge 2|\Omega_k|$. En consecuencia

$$
\Pr(L\text{ bueno y }S\text{ independiente})\le 2^{-k_1}. \tag{6}
$$

Como $\binom{rq}{m}\le(\mathrm e r)^m$ y $k_1\ge 4m\log r-1$, la probabilidad de que exista un tal $S$ tiende a cero. Junto con (2) esto da la cota preliminar con coeficiente 128. La misma cota (6) es válida para cualquier $c>0$ fijo si $q/r^2\to\infty$, puesto que en ese caso el término $2(K+6)r^2/q$ tiende a cero.

## 6. El coeficiente dos si $q/r^2\to\infty$

Fijemos $0<\epsilon<1$ y supongamos que existe un conjunto independiente de tamaño $m_0=\lceil(2+\epsilon)q\log r\rceil$. Llamemos pesadas a las fibras que contienen más de $q/\log r$ de sus vértices. Hay $O(\log^2 r)$ fibras pesadas.

Si estas contienen conjuntamente al menos $m'=\lceil(\epsilon/4)q\log r\rceil$ vértices del conjunto, existe un conjunto independiente de tamaño $m'$ soportado en a lo sumo $B=\lceil4\log^2 r\rceil$ fibras. El número de tales candidatos es a lo sumo

$$
\binom rB\binom{Bq}{m'}
\le\exp\big(O(\log^3 r)+O_\epsilon(m'\log\log r)\big)
=\exp(o(m'^2/q)).
$$

Aplicando (2) y (6) con $c=\epsilon/4$, esta posibilidad tiene probabilidad tendiente a cero.

En el otro caso, al eliminar las fibras pesadas se puede escoger un conjunto independiente $S$ de tamaño $m=\lceil(2+\epsilon/2)q\log r\rceil$ con $s_*\le q/\log r$. Para este perfil, uniformemente en $0\le k\le m^2/q$, las cotas (4) y (5) dan

$$
P_k\ge(1-o(1))m^2/2,\qquad Q_k\ge(1-o(1))q,\qquad
|\Omega_{k+1}|\ge\frac{R}{k+1}|\Omega_k|,\quad
R=(1-o(1))\frac{m^2}{2q}.
$$

Iterando hasta $b=\lfloor R\rfloor$ y usando Stirling,

$$
\Pr(L\text{ bueno y } S\text{ independiente})
\le b! R^{-b}
\le \exp\left(-(1-o(1))\frac{m^2}{2q}\right).
$$

Ahora $m/(2q)\ge(1+\epsilon/4)\log r$, de modo que la unión sobre los a lo sumo $(\mathrm e r)^m$ candidatos cuesta $o(1)$. Aplicar (2) con este último valor de $m$ termina la prueba.

### 6.1. Un coeficiente uniforme para $q\ge10^4r^2$

Conservamos la misma división entre pesadas y ligeras, ahora con

$$
m_0=\lceil(9/4)q\log r\rceil,\qquad
m'=\lceil(1/8)q\log r\rceil,\qquad
m=\lceil(17/8)q\log r\rceil.
$$

En el primer caso del apartado anterior, para el tamaño $m'$ el valor de $K$ es $960$. Aplicamos la demostración del §5 hasta $k_1=\lfloor(m')^2/(128q)\rfloor$ en lugar de la elección anterior. La fracción de primeras opciones respecto de $(m')^2$ es al menos

$$
1/2-2(960+6)/10^4-6/128-o(1)>1/4 .
$$

De nuevo hay al menos $q/2$ terceras opciones, por lo que el crecimiento es al menos dos hasta ese $k_1$. La probabilidad $2^{-k_1}$ basta porque el número de candidatos soportados en las fibras pesadas es $\exp(o((m')^2/q))$.

En el segundo caso quedan al menos $m_0-m'+1\ge m$ vértices en fibras ligeras. Para ese tamaño $K=120$. Hasta $k\le m^2/q$, usando $s_*\le q/\log r$, se tiene

$$
P_k\ge(0.4748-o(1))m^2,\qquad Q_k\ge(0.9998-o(1))q.
$$

Se puede usar $R=(0.4748\cdot0.9998-o(1))m^2/q$ en la iteración anterior. Como $(17/8)\cdot0.4748\cdot0.9998>1$, Stirling y la unión sobre los a lo sumo $(\mathrm e r)^m$ candidatos dan probabilidad tendiente a cero. La bondad se exige para los dos tamaños $m',m$ y la probabilidad de que falle alguna de las dos cotas (2) tiende a cero. Esto prueba la afirmación con $9/4$ de forma uniforme.

## 7. Comparación con trabajos anteriores

* El intercambio de tres aristas y el recuento por niveles de aristas internas tienen antecedentes en [Krivelevich, Sudakov, Vu y Wormald, teorema 2.2, caso 1, (4)](https://www.math.tau.ac.il/~krivelev/34.pdf) y [Cooper, Frieze, Reed y Riordan, §3.2, lema 3](https://www.math.cmu.edu/~af1p/Texfiles/indcol.pdf#page=13). En esta nota se efectúan los intercambios en un solo par de fibras, conservando el recubrimiento y la exclusión simultánea de triángulos y cuadrados.
* [Hoory](https://arxiv.org/abs/2401.01238) estudia existencia y órdenes mínimos de recubrimientos con cintura grande. El interés aquí es la independencia bajo la distribución uniforme condicionada con base creciente.

* [Amit, Linial y Matoušek, Random lifts of graphs: Independence and chromatic number, 2002](https://onlinelibrary.wiley.com/doi/abs/10.1002/rsa.10003), estudian la independencia por perfiles de fibras en recubrimientos aleatorios. El coeficiente superior dos para la ley sin condicionar se entiende directamente por el primer momento. Para un conjunto fijo de perfil $(s_i)$ y tamaño $m$, la probabilidad de independencia en esa ley es

$$
\prod_{i<j}\frac{\binom{q-s_i}{s_j}}{\binom q{s_j}}
\le\exp\left(-\sum_{i<j}\frac{s_i s_j}{q}\right)
\le\exp\left(-\frac{m^2-qm}{2q}\right).
$$

  La unión sobre los $\binom{rq}{m}$ conjuntos da el coeficiente $2+\epsilon$. Este producto deja de ser la fórmula para la probabilidad condicionada. La aportación propuesta en los §§2–6 es recuperar la escala $q\log r$ con $q$ tan pequeño como $10^4r^2$, y recuperar el coeficiente superior dos cuando $q/r^2\to\infty$, manteniendo el recubrimiento perfecto y la cintura al menos cinco.

  Para cuantificar la diferencia, cabe intentar condicionar directamente el primer momento. Construyendo las parejas de fibras en orden, si hasta ahora no hay ciclos cortos, cada emparejamiento independiente debe evitar a lo sumo $Dq$ aristas. Al prohibirlas una a una, el intercambio de dos aristas del §2 con $b=q$ da probabilidad condicional de evitar la siguiente al menos $1-2/q$. Por tanto la probabilidad de que un recubrimiento sin condicionar pertenezca a $\Omega$ es al menos $(1-2/q)^{Dq\binom r2}\ge\exp(-2r^4)$ para $r$ grande. En la ley sin condicionar el primer momento anterior da probabilidad de fallo $\exp(-\Omega_\epsilon(q\log^2 r))$ para el umbral $(2+\epsilon)q\log r$. Dividir esas dos estimaciones basta si $q\log^2 r\gg r^4$ con cociente tendiendo a infinito. En la escala $q\asymp r^2$ esa división no da una cota útil.

* En [Node and Edge Averaged Complexities of Local Graph Problems, §§4.2 y 4.5–4.6](https://arxiv.org/pdf/2208.08213#page=13), el lema 12 controla la independencia sobre cliques levantados y la aplicación usa que cada nodo tenga poca probabilidad de ver un ciclo cercano. La cintura global del recubrimiento no queda impuesta en ese argumento.

* [Linial y Simkin, A randomized construction of high girth regular graphs](https://arxiv.org/abs/1911.09640), dan un proceso aleatorio voraz para obtener grafos regulares de cintura grande con grado fijo. Aquí crece el grado y se estima la independencia bajo una ley uniforme de recubrimientos.
* La [definición 1.3 de Colouring graphs with forbidden bipartite subgraphs](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/colouring-graphs-with-forbidden-bipartite-subgraphs/CEA9F0C38B954C6343406893669AA47C) usa fibras independientes y emparejamientos parciales en una cubierta de correspondencias. En nuestro modelo las correspondencias son perfectas. La independencia contada permite seleccionar números arbitrarios de etiquetas por fibra, incluso cero, lo que difiere del objetivo de elegir un representante por fibra al colorear.
* Con $q=10^4r^2$ obtenemos $\alpha=O(N^{2/3}\log N)$. Considerado únicamente como ejemplo para Ramsey, da $R(C_4,K_t)=\Omega((t/\log t)^{3/2})$. El [teorema 1.3 publicado de Bohman y Keevash](https://people.maths.ox.ac.uk/keevash/papers/hfree-process-journal.pdf#page=5) ya alcanza $\Omega(t^{3/2}/\log t)$ para el problema sin estructura prefijada. El interés de esta nota se limita a la estructura de ramas con todos los emparejamientos perfectos y a la ley condicionada.

La comparación delimita el alcance de la propuesta. No establece prioridad bibliográfica.
