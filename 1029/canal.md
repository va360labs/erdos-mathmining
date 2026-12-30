# Recoloración en un solo sentido con tasas dependientes de los tipos

Sean $n=k-1$, $m=\binom{k}{2}$ y $d=n-r$. Escribimos $a(G)$ para la mitad del rango polar del patrón $G$ en el subespacio de vectores de suma cero sobre $\mathbb F_2$. Usamos las funciones de [López Sanz, manuscrito 14](https://github.com/llopez-s/erdos-1029-ramsey/blob/0f53eecc6f95b9eece1d5ebbc8dc652e84241ec2/multiplicity.pdf),

$$
Z(u)=\sum_{j\ge0}(-1)^j h_j 2^{-uj-\binom j2},
\qquad h_j=\prod_{\ell=1}^{\lfloor j/2\rfloor}(1-4^{-\ell})^{-1},
$$

$$
2F(x)=e^{-x}+\sum_{j\ge0}\frac{x^j}{j!}Z(j),
\qquad \gamma=\min_{x\ge0} F(x).
$$

Ponemos $z=Z(0)$ y $\delta=Z(1)-z$. Para $j\ge0$, $Z(j)$ crece hasta uno.

## Enunciado e hipótesis

Los grafos $H_k$ y $T$ en los mismos $k$ vértices proceden de un grafón conjunto que puede variar con $k$. Se sortean tipos independientes e idénticamente distribuidos y, dadas las parejas de tipos, se sortean independientemente en cada arista los dos bits de pertenencia a $H_k$ y $T$. Ambos bits de una misma arista pueden tener cualquier distribución conjunta simétrica en los tipos. Las restricciones a conjuntos disjuntos de vértices son independientes. Este proceso es independiente de las etiquetas de la construcción cuadrática. El patrón cuadrático inicial tiene bits $Q(X_i+X_j)$ para etiquetas independientes uniformes en $\mathbb F_2^{2r}$ y una forma cuadrática $Q$ de polar no degenerada. Tras sumar $H_k$ módulo dos al patrón, forzamos al rojo todas las aristas de $T$.

Sea $D_k$ la probabilidad de monocromaticidad dividida por $2^{1-m}$. Supongamos $r-n/2\to\infty$ y los dos lemas de rango siguientes, que solo necesitaremos en sucesiones con $D_k$ acotado. Para cada entero fijo $t\ge0$ y cada constante fija $C$,

$$
\Pr\bigl(a(H_{k-t})<d\le a(H_k)\bigr)=o(1),
\tag{1}
$$

$$
\Pr\bigl(T=\varnothing,\ a(H_k)\le d+C,\ a(\overline{H_k})\le d+C\bigr)=o(1).
\tag{2}
$$

Aquí $H_{k-t}$ es la restricción a los primeros $k-t$ vértices de la misma muestra. Demostraremos que

$$
\liminf_{k\to\infty}D_k\ge\gamma .
$$

## 1. Estimaciones iniciales

Escribimos $H=H_k$ y $W(G)$ para $2^m$ veces la probabilidad de que el patrón cuadrático inicial sea exactamente $G$. La contribución roja condicional, normalizada por $2^{-m}$, y la identidad para ambos colores son

$$
R(H,T)=\sum_{J\subseteq T} W(H\triangle J),
\qquad
2D_k=\mathbb E\bigl[R(H,T)+\mathbf 1_{\{T=\varnothing\}}W(\overline H)\bigr].
\tag{3}
$$

En efecto, para obtener rojo se admite cualquier conjunto $J$ de aristas azules dentro de $T$ y ninguna fuera. Para obtener azul hace falta que no haya aristas forzadas.

Usamos las estimaciones uniformes de la sección 4 del manuscrito citado, con $u=a(G)-d$,

$$
\begin{aligned}
W(G)&\ge z+\delta\,\mathbf 1_{\{u<0\}}-o(1),\\
W(G)&\ge Z(j)-o(1) && (u\ge j,\ j\ge0\text{ fijo}),\\
W(G)&\ge 1-o(1) && (u\to+\infty).
\end{aligned}
\tag{4}
$$

Para la primera línea conviene precisar la igualdad $Z(-1)=Z(1)$. Si $L(s)=\sum_{\ell\ge0} h_{2\ell}s^{2\ell}2^{-\ell(2\ell-1)}$, entonces $Z(u)=L(s)-sL(s/2)$ para $s=2^{-u}$. Restando término a término se obtiene $L(s)-L(s/2)=s^2L(s/4)/2$. Aplicar esta identidad en $s=2$ y $s=1$ prueba la igualdad. Para $u\le-2$ fijo se usa la cota $Z(u)\ge2Z(-1)$. Cuando $u\to-\infty$, la fórmula (15) del manuscrito da divergencia si el signo de la forma ambiente y el del patrón tienen producto $-1$. Los otros casos dan al menos $1-o(1)$.

Basta considerar una subsucesión tal que $D_k$ converja a $D\le\gamma$. Sea $e=|T|$. Por (3) y (4), $\mathbb E 2^e=O(1)$. Definimos

$$
x_k=\mathbb E e=m\Pr(12\in T),
\qquad
w_k=\mathbb E\sum_{v=1}^k\binom{\deg_T(v)}2,
\qquad
b_k=\Pr(a(H_k)<d).
$$

Aquí $12$ denota la pareja de los vértices 1 y 2. Como $w_k\le\mathbb E\binom e2$, podemos pasar a una subsucesión en la que $x_k,w_k,b_k$ converjan a $x,w,b$, respectivamente.

En las muestras con $T=\varnothing$ podemos contar conjuntamente los dos colores y obtener al menos $z+1+\delta\mathbf 1_{\{a(H)<d\}}$ salvo una pérdida de esperanza $o(1)$. Para verlo, fijamos $C\ge0$. Fuera de la excepción (2), si $a(\overline H)>d+C$ se aplica (4) a ambos términos con la mejora $\delta$ para $H$ cuando proceda. En el caso restante $a(H)>d+C$, el indicador se anula y se intercambian los papeles de ambos términos. El error aparte de $o(1)$ es a lo sumo $1-Z(\lfloor C\rfloor)$, que tiende a cero al hacer crecer $C$. Para $T\ne\varnothing$ sumamos la primera cota de (4) y retenemos la mejora $\delta$ solo para $J=\varnothing$. Resulta

$$
2D_k\ge z\mathbb E2^e+\delta b_k+\Pr(T=\varnothing)-o(1).
\tag{5}
$$

La probabilidad de que $T$ esté vacío es al menos $e^{-x}-o(1)$. En efecto, cada suceso de pertenencia a $T$ tiene probabilidad $\mu=x_k/m$ y es independiente en conjunto de los sucesos en aristas disjuntas de la suya. Hay a lo sumo $\Delta=2(k-2)$ aristas vecinas. Con $q=\mu(1+k^{-1/2})$, para $k$ grande se tiene $\mu\le q(1-q)^\Delta$ porque $\Delta q=O(k^{-1})$. Al condicionar a que falten otras aristas, la probabilidad de presencia de una arista sigue siendo a lo sumo $q$. Se prueba por inducción en el número de condiciones. Se condiciona primero a las ausencias de las aristas disjuntas, lo que deja la probabilidad en $\mu$. La probabilidad condicional de las ausencias vecinas es al menos $(1-q)^\Delta$ por la regla del producto y la hipótesis inductiva. Por tanto $\Pr(T=\varnothing)\ge(1-q)^m=e^{-x}+o(1)$.

Para cada $j$ fijo, la esperanza del número de emparejamientos de $j$ aristas contenidos en $T$ es

$$
\frac{(k)_{2j}}{2^j j!}\mu^j=\frac{x^j}{j!}+o(1),
\tag{6}
$$

donde $(k)_s$ es el factorial descendente. Entre los $2^e$ subconjuntos de $T$, además de estos emparejamientos podemos contar los pares de aristas incidentes. Sumando primero un número finito de niveles y pasando al límite obtenemos

$$
2\gamma\ge2D\ge e^{-x}+z(e^x+w)+\delta b.
\tag{7}
$$

Como $e^{-x}+ze^x\ge2\sqrt z$, se deducen las cotas $w<0.082$ y $b<0.34$. Además $x<0.57$ porque $e^{-x}+ze^x$ ya supera $2\gamma$ en $0.57$ y crece a partir de ese punto. El certificado numérico figura al final.

## 2. Pivotes en las aristas forzadas

Para un grafo $T$, sea

$$
S(T)=\sum_{\substack{M\subseteq T\\M\text{ emparejamiento}}} Z(|M|),
\qquad
B(T)=\bigl[S(T)-2^e z\bigr]_+,
$$

donde $[v]_+=\max(v,0)$. Sea $U$ el conjunto de vértices sin aristas incidentes en $T$ y $a_0=a(H[U])$. Fijamos un entero $N$ y trabajamos por ahora con $e\le N$ y $k>2N$.

Si $a_0\ge d$, probaremos que

$$
R(H,T)\ge S(T)-o_N(1)
\tag{8}
$$

uniformemente para estos grafos, donde $o_N(1)$ tiende a cero cuando $k$ crece con $N$ fijo. Escogemos un vértice de $U$ y expresamos su coordenada como la suma de las demás en el espacio de paridad par. En estas coordenadas, cada arista $ij$ de $T$ solo modifica el par de entradas simétricas $ij,ji$ de la matriz polar.

Tomamos $J$ uniforme entre los subconjuntos de $T$. Sus bits son justos e independientes. Primero separamos un bloque no degenerado de dimensión $2a_0$ dentro del espacio soportado en $U$, mediante un cambio de base en ese espacio y eliminación por el complemento de Schur. Esta operación solo añade constantes a las entradas aleatorias restantes. Fijamos un orden de las aristas de $T$ y recorremos las que aún estén activas.

* En una arista activa revelamos el valor actual de su entrada. Es el bit original de $J$ más una constante determinada por lo ya revelado. Registramos el valor actual en una nueva máscara de aristas.
* Si el valor es cero, pasamos a la siguiente arista. Si es uno, los dos índices forman un bloque alternante invertible de orden dos. Revelamos los bits todavía ocultos en sus filas y columnas, registrándolos sin cambio en la máscara. Eliminamos los dos índices tomando el complemento de Schur y descartamos las aristas incidentes.

Después de cada eliminación, la corrección a cualquier entrada restante depende solo de los bits revelados. Las entradas nulas ya examinadas pueden cambiar, pero nunca vuelven a examinarse como candidatas a pivote. La máscara es uniforme porque cada bit que se registra es un bit justo nuevo, eventualmente sumado a una constante ya conocida, y el orden de revelación depende solo del pasado. Equivalentemente, dada la máscara se puede reproducir el recorrido y recuperar todos los bits originales.

Si la máscara es un emparejamiento $M$, cada una de sus aristas origina un pivote porque ninguna puede haber sido descartada por otra de ellas. El semirrango total es al menos $a_0+|M|$. Se aplica (4) con $j=|M|$, se suman los pesos de las máscaras que son emparejamientos y se omiten los demás pesos, todos no negativos. Esto demuestra (8).

Si $a_0<d$, basta la cota $2^e z+\delta\mathbf 1_{\{a(H)<d\}}-o_N(1)$ para $R(H,T)$. Por la monotonía del rango al ampliar el espacio, cuando $a_0\ge d$ ese indicador vale cero. Para $T=\varnothing$ tenemos $S(T)=z$ y $B(T)=0$, y aplicamos la estimación conjunta de los dos colores de la sección 1. Así,

$$
\begin{aligned}
2D_k\ge {}&\Pr(T=\varnothing)+\delta b_k+
\mathbb E\bigl[\mathbf 1_{\{e\le N\}} S(T)\bigr]\\
&-\mathbb E\bigl[\mathbf 1_{\{e\le N,\ a_0<d\}}B(T)\bigr]-o_N(1).
\end{aligned}
\tag{9}
$$

En $e>N$ solo se ha retenido la mejora $\delta$ del sumando $J=\varnothing$. Para recuperar los emparejamientos de tamaño fijo $j$ en el término positivo de (9), la contribución excluida al recuento es a lo sumo

$$
\mathbb E[2^e]\sup_{h>N}\binom hj 2^{-h},
$$

que tiende a cero uniformemente cuando $N$ crece. Por (6), tomando primero un número finito de niveles,

$$
\lim_{N\to\infty}\liminf_{k\to\infty}
\mathbb E\bigl[\mathbf 1_{\{e\le N\}} S(T)\bigr]
\ge\sum_{j\ge0}Z(j)\frac{x^j}{j!}.
\tag{10}
$$

## 3. Los grafos que pueden contribuir al error

Como $Z(j)\le1$, para que $B(T)>0$ la probabilidad de que un subconjunto uniforme de las aristas de $T$ sea un emparejamiento debe superar $z>0.52$. Esta probabilidad solo puede disminuir al añadir aristas y se multiplica en componentes disjuntas.

Un vértice de grado tres o mayor, un triángulo, un ciclo de cuatro aristas o un camino de cuatro aristas reducen la probabilidad a lo sumo a $1/2$. Basta contar los subconjuntos que son emparejamientos en esos cuatro casos, que son respectivamente $4$ de $8$ en una estrella de tres aristas, $4$ de $8$, $7$ de $16$ y $8$ de $16$. Quedan solo componentes que son caminos de una, dos o tres aristas, además de los vértices aislados. Para los caminos de dos y tres aristas las probabilidades son $3/4$ y $5/8$. Tres caminos de dos aristas, dos de tres, o uno de cada longitud vuelven a dar como máximo $1/2$.

Así, aparte de los vértices aislados y de $c$ componentes de una arista, solo quedan cuatro posibilidades para el grafo restante $C_i$. Escribimos $e_i$ para su número de aristas y $P_i(t)$ para el polinomio cuyo coeficiente de grado $j$ cuenta sus emparejamientos de tamaño $j$.

| $i$ | $C_i$ | $e_i$ | $P_i(t)$ | Cota $L_i$ |
|---|---|---|---|---|
| 0 | Vacío | 0 | $1$ | $1$ |
| 1 | Un camino de dos aristas | 2 | $1+2t$ | $w$ |
| 2 | Un camino de tres aristas | 3 | $1+3t+t^2$ | $2x^2$ |
| 3 | Dos caminos disjuntos de dos aristas | 4 | $1+4t+4t^2$ | $w^2/2$ |

La última columna acota el límite superior del número esperado de copias de $C_i$ en $T$, sin exigir que sean inducidas. Para $i=1$ lo da la definición de $w_k$. Para $i=2$ cada camino se obtiene uniendo dos aristas disjuntas de cuatro maneras posibles. Olvidar la arista central y aplicar (6) da $4x^2/2=2x^2$. Para $i=3$ se usan dos caminos de dos aristas sobre conjuntos de vértices disjuntos. Sus sucesos son independientes y se divide por dos para olvidar el orden. Por la misma independencia y (6), si añadimos $c$ componentes disjuntas de una arista a $C_i$ la cota pasa a ser $L_i x^c/c!$.

Para un grafo de esta lista con $s$ vértices incidentes, fijemos una copia concreta $G$ en $[k]$. En el suceso $T=G$, la condición $a_0<d$ solo mira el patrón $H$ sobre los $k-s$ vértices externos a la copia. Al relajar $T=G$ a $G\subseteq T$ manteniendo esa condición sobre los vértices externos, obtenemos

$$
\Pr(T=G,\ a_0<d)
\le \Pr(G\subseteq T)\Pr(a(H_{k-s})<d)
=\Pr(G\subseteq T)(b_k+o(1)).
\tag{11}
$$

La desigualdad usa independencia en soportes disjuntos. La igualdad usa (1) y la monotonía del rango al ampliar el espacio. Como $e\le N$, hay solo un número finito de valores posibles de $s$.

Definimos

$$
A_i(x)=\sum_{c\ge0}\frac{x^c}{c!}
\left[
\sum_{j\ge0} Z(j)\,[t^j]\bigl((1+t)^cP_i(t)\bigr)-2^{c+e_i}z
\right]_+ .
$$

Aquí $[t^j]$ extrae el coeficiente de $t^j$. La parte positiva es precisamente $B(G)$ para la forma correspondiente. Al sumar (11) sobre las copias con $e\le N$ y ampliar la suma de las cotas positivas a todos los $c$, se obtiene

$$
\limsup_{k\to\infty}\mathbb E\bigl[\mathbf 1_{\{e\le N,\ a_0<d\}}B(T)\bigr]
\le b\sum_{i=0}^3L_i A_i(x)\le b A(x),
$$

donde, por (7),

$$
A(x)=A_0(x)+0.082 A_1(x)+2(0.57)^2 A_2(x)
+\frac{(0.082)^2}{2} A_3(x).
$$

Cada serie converge porque la parte positiva está acotada por $2^{c+e_i}$. Combinando (9) y (10) y haciendo crecer $N$ resulta

$$
2D\ge 2F(x)+b\bigl(\delta-A(x)\bigr).
\tag{12}
$$

## 4. Comparación con el mínimo

La función $A$ es no decreciente. La función $F$ es estrictamente convexa y $F'(0.35)>0$, por lo que crece a partir de $0.35$. Usaremos $\delta>0.126$ y las siguientes desigualdades estrictas.

| $x$ | Cota superior de $A(x)$ | Cota inferior de $2F(x)-2\gamma$ |
|---|---|---|
| $0.35$ | $0.096$ | $0.021$ |
| $0.45$ | $0.154$ | $0.058$ |
| $0.57$ | $0.254$ | $0.129$ |

Si $x\le0.35$, el término adicional de (12) es no negativo. Si $0.35\le x\le0.45$, la pérdida es a lo sumo $0.34(0.154-0.126)<0.021$, y si $0.45\le x\le0.57$, es a lo sumo $0.34(0.254-0.126)<0.058$. En todos los casos $D\ge\gamma$, como se quería demostrar.

## 5. Verificación racional

El programa [comprobar_canal.py](./comprobar_canal.py) verifica con fracciones exactas la tabla, el signo de $F'(0.35)$ y las desigualdades usadas después de (7). Para acotar $\gamma$ por arriba comprueba que $F(0.19706258)<0.7430320221$.

En $Z(j)$ con $j\ge0$ se conservan los términos de índice hasta 14. Como $h_\ell\le3/2$, el error absoluto es a lo sumo $(3/2)2^{-105}/(1-2^{-15})<10^{-28}$. Para acotar $A_i(x)$ por arriba se usan $c\le14$ y se suma una cota para la cola,

$$
2^{e_i}\frac{(2x)^{15}}{15!}\frac{1}{1-2x/16}.
$$

En las series positivas de $2F$ y $2F'$ basta truncar para una cota inferior. La cota superior de la serie positiva de $2F$ usa $Z(j)\le1$ y la misma estimación de la cola exponencial con argumento $x$. Para $e^{-x}$ en los puntos de la tabla y en $0.19706258$ se usan las sumas alternadas hasta grados 13 y 14. El programa solo requiere la biblioteca estándar de Python.
