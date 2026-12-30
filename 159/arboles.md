# Árboles entre los pentágonos de una arista

Para una arista $xy$ de un grafo sin $C_4$, denotamos por $S_{xy}$ los vértices opuestos a $xy$ en sus pentágonos. Cada $z\in S_{xy}$ identifica su pentágono $x\,u_z\,z\,v_z\,y\,x$ porque las parejas $x,z$ e $y,z$ tienen a lo sumo un vecino común. Todo pentágono es inducido, pues una cuerda produciría un cuadrilátero.

Para un árbol $F$ con $k\ge1$ vértices, sea $P(F)$ el grafo que se obtiene partiendo de $F$ y de una arista disjunta $xy$. Se une cada vértice $z$ de $F$ a $x$ y a $y$ mediante dos caminos de longitud dos. Todos los $2k$ vértices internos son nuevos y distintos. No se ponen más aristas. Así $P(F)$ tiene $3k+2$ vértices. Cuando decimos que una arista admite $P(F)$ pedimos una copia **inducida** en la que esa arista corresponde a $xy$.

## Teorema

Existe una constante absoluta $c>0$ con la siguiente propiedad. Sea $G$ un grafo sin $C_4$ con $n\ge2$ vértices, $a=\alpha(G)$ y $k\ge1$ entero. Si ninguna arista admite $P(F)$ para todos los árboles $F$ de $k$ vértices, entonces

$$
a\ge c\left(\frac{n^3\log^4 n\,\log(2+k)}{k}\right)^{1/5}.
\tag{1}
$$

El árbol ausente puede depender de la arista. En particular la misma conclusión vale si hay un solo árbol fijo con $P(F)$ ausente. Vale igualmente si cada arista carece de un ciclo inducido de alguna longitud entre $5$ y $k+4$, pues al tomar como árbol un camino de $k$ vértices obtenemos, en la misma arista, todas esas longitudes. Para una longitud $\ell$ se toman $\ell-4$ vértices consecutivos del camino, sus conexiones de longitud dos a $x$ en un extremo y a $y$ en el otro, y la arista $xy$.

Sea $R_k(t)$ el menor orden que fuerza $\alpha\ge t$ en la clase de grafos sin $C_4$ con la restricción del teorema, hereditaria por subgrafos inducidos. Para $k$ fijo se sigue $R_k(t)=O_k(t^{5/3}/\log^{4/3}t)$ por inversión de (1). En general, si $k\le n^{1/2-\epsilon}$ con $\epsilon>0$ fija, se obtiene un exponente al menos $1/2+\epsilon/5$ en la independencia bajo la restricción. No se afirma que la restricción valga en todos los grafos sin $C_4$.

En cuanto a los precedentes, [Scott y Seymour](https://arxiv.org/abs/1509.06563) estudian longitudes consecutivas en grafos sin triángulos de número cromático alto. [Hunter, Milojević, Sudakov y Tomon, teorema 1.4](https://arxiv.org/pdf/2401.10853#page=4) tratan el caso en que se excluye globalmente un ciclo par inducido de longitud fijada en ausencia de un bipartito completo. Aquí importa que la arista sea común a todas las longitudes y que la obstrucción ausente pueda depender de la arista. La cota no se propone como óptima en cada caso particular.

## 1. Inmersión inducida

Si un subgrafo de $G[S_{xy}]$ tiene grado mínimo al menos $8k$, entonces $xy$ admite todos los grafos $P(F)$ indicados. De hecho se puede usar un subgrafo $H\subseteq G$ para elegir tanto los pentágonos por $xy$ como las aristas del árbol, pidiendo que la copia final siga siendo inducida en $G$.

Para probarlo, en el caso más general tomamos solo $z$ de pentágonos de $H$ por $xy$ y un grafo $L$ sobre parte de esos $z$, con aristas de $H$ y grado mínimo al menos $8k$. La familia $u_z$ está en la vecindad de $x$ y fuera de la de $y$, y análogamente la familia $v_z$ está en la de $y$ y fuera de la de $x$. No hay aristas entre ambas familias, pues $G$ no tiene $C_4$. Los $z$ no son vecinos de $x$ ni de $y$ en $G$. La única posibilidad de que $z$ sea vecino de $u_w$ es que $u_w=u_z$, por la unicidad del vecino común con $x$. Análogamente para $v_w$. Dentro de cada familia de conectores la vecindad del extremo correspondiente induce un emparejamiento con posibles aislados, de nuevo por la exclusión de $C_4$.

Enraizamos el árbol y lo recorremos con los padres antes que los hijos. Empezamos con cualquier vértice de $L$. Si hay $j<k$ vértices ya colocados, para el siguiente hijo del vértice colocado en $w$ consideramos los vecinos de $w$ en $L$.

* Desechamos los ya colocados, a lo sumo $j$. Para evitar cuerdas desechamos los vecinos de las otras imágenes anteriores, a lo sumo $j-1$ candidatos por unicidad de vecino común con $w$.
* Para cada extremo descartamos los conectores usados y sus posibles compañeros de emparejamiento. Eso prohíbe a lo sumo $2j$ valores por extremo. Cada valor descarta a lo sumo un candidato, por la misma unicidad aplicada a $w$ y al conector prohibido. Son distintos porque $w$ no es vecino de ningún extremo.

Se pierden menos de $6k$ opciones, así que se puede continuar. Se mantienen los conectores distintos y sin aristas entre ellos. Las observaciones anteriores excluyen todas las aristas sobrantes. Esto prueba la afirmación para todos los árboles y para todas las raíces elegidas.

## 2. Cota superior por arista

Usaremos la estimación de independencia para cualquier grafo sin cuadriláteros de orden $s$ y grado medio a lo sumo $b$,

$$
\alpha\gg s\,\frac{\log(2+b)}{1+b}.
\tag{2}
$$

La [nota sobre celdas, §4](polaridad.md) la deduce del [teorema de Shearer](https://doi.org/10.1016/0012-365X(83)90273-X) por muestreo. En particular, si la independencia es a lo sumo $a$ y $s/a$ es grande, el grado medio es $\gg(s/a)\log(s/a)$, usando primero que es al menos $s/a-1$.

Bajo la hipótesis del teorema, ningún subgrafo no vacío de $G[S_{xy}]$ tiene grado mínimo al menos $8k$. Eliminando sucesivamente vértices de grado inferior a $8k$ se ve que el grado medio es a lo sumo $16k$. Por (2) el número de pentágonos por arista es

$$
|S_{xy}|\ll a\,k/\log(2+k).
\tag{3}
$$

## 3. Cota inferior por promedio

Podemos suponer $n$ suficientemente grande y $a\le n^{3/5}\log^{4/5}n$, pues en otro caso basta tomar pequeña la constante de (1). Escribamos $d$ para el grado medio de $G$. Por (2), $d\gg(n/a)\log n$. Eliminando sucesivamente vértices de grado inferior a $d/4$ obtenemos un grafo inducido $Y$ con al menos $nd/4$ aristas y grado mínimo al menos $d/4$.

Para cada vértice $w$ de $Y$ de grado $d_w$, sea $B_w$ su segunda vecindad en $Y$, de tamaño $s$. Cada vecino de $w$ aporta al menos $d/4-2$ vértices distintos de $w$ y no adyacentes a $w$, porque tiene a lo sumo un vecino dentro de $N_Y(w)$. Los aportados por vecinos distintos son disjuntos por la ausencia de cuadriláteros. Resulta $s\ge d_w d/8$ para $n$ grande, y

$$
\frac{s}{a}\gg\frac{d^2}{a}\gg\frac{n^2\log^2 n}{a^3}
\gg n^{1/5}(\log n)^{-2/5}.
$$

Por (2) hay $\gg s^2(\log n)/a$ aristas en $Y[B_w]$. A lo sumo $s/2$ caen dentro de las ramas individuales, pues la vecindad de cada vecino induce un emparejamiento con aislados. Todas las demás producen pentágonos por $w$ y el término $s/2$ es despreciable. Así hay $\gg d_w^2 d^2(\log n)/a$ pentágonos por $w$. Al sumar, cada pentágono se cuenta cinco veces y $\sum_w d_w^2\ge(d/4)\sum_w d_w$. El promedio de pentágonos por arista de $Y$ es por tanto $\gg d^3(\log n)/a$.

Comparando con (3) y sustituyendo la cota inferior de $d$ se obtiene

$$
\frac{n^3\log^4 n}{a^4}\ll\frac{d^3\log n}{a}
\ll\frac{a k}{\log(2+k)},
$$

que es (1).

## 4. Aplicación a todas las aristas del grafo final

En la [reducción por pentágonos](pentagonos.md), si Erdős tuviera respuesta negativa, los grafos finales $H$ de orden $N$ satisfarían (1) de aquella nota. Cada $S_{xy}$ medido en $H$ tendría tamaño al menos $N^{1-o(1)}$. Su independencia es a lo sumo $N^{1/2+o(1)}$, de modo que su grado medio es al menos $N^{1/2-o(1)}$ por Turán. Contiene un subgrafo de grado mínimo al menos la mitad de ese grado medio, eliminando vértices de grado inferior a la mitad. Por el apartado 1 existe una sucesión de enteros $k=N^{1/2-o(1)}$ tal que cada arista de $H$ admite todos los $P(F)$ de árboles con $k$ vértices. Las cotas son uniformes en la arista. Basta $k=\lfloor(\min_{xy\in E(H)}|S_{xy}|/\alpha(H)-1)/16\rfloor$ para órdenes grandes. Las copias son inducidas incluso en el grafo original sin $C_4$, antes de eliminar los triángulos.

Por tanto, para responder afirmativamente al problema basta obtener una ganancia polinómica en independencia aun con esta condición en cada arista y en el régimen de grados de la reducción. No se ha obtenido aquí esa ganancia sin hipótesis adicionales.
