# Un prefijo arbitrario y escalas prescritas

Para $A\subseteq\mathbb N$ escribimos $A(x)=|A\cap[1,x]|$. En un $B_2[h]$ cada entero se escribe a lo sumo de $h$ maneras como suma de dos elementos sin distinguir el orden y admitiendo sumandos iguales. Consideramos $h\ge1$ entero. Todos los conjuntos de esta nota están en los enteros positivos.

## Teorema de extensión

Sea $E$ un conjunto de densidad inferior positiva. Existen constantes $K>1$, $c>0$ y $X_0$ tales que para todo entero $X\ge X_0$ y todo $B_2[h]$ finito $F\subseteq[1,X/K]$ podemos añadir a $F$ un conjunto $U\subseteq E\cap(X/K,X]$ sin perder la propiedad $B_2[h]$, con

$$
 |U|\ \ge\ c\min\left(\sqrt X,\frac{X}{\max(1,|F|)^{1+1/h}}\right).
$$

La separación entre elementos distintos de $U$ puede tomarse al menos $c\sqrt X$. Las constantes pueden depender de $h$ y de $E$.

### Localización

Tomamos $0<\delta<1$ con $E(X)\ge\delta X$ para todo $X$ grande y $K=16/\delta$. Por el postulado de Bertrand hay un primo impar $p$ entre $\sqrt{\delta X/256}$ y $2\sqrt{\delta X/256}$ para $X$ grande. En $(\delta X/2,X]$ hay al menos $\delta X/2$ puntos de $E$. Partimos los enteros del intervalo en tramos consecutivos completos de longitud $2p^2$ y descartamos el resto final, de longitud menor que $2p^2\le\delta X/32$. Cada tramo completo se divide en dos partes de $p^2$ posiciones de la forma

$$
 a+2p x+y,\qquad 0\le x,y<p,
$$

con $a$ el primer entero del tramo o el primero más $p$. Por promedio, una de las partes tiene al menos $\delta p^2/4$ puntos de $E$. La fijamos. Si $L$ es el inicio del tramo, las sumas antiguas son menores que $L$, las mixtas están entre $L$ y $L+2p^2+X/K<2L$ y las nuevas internas son al menos $2L$.

### Gráfica y eliminación

Sea $d$ el mínimo entero par mayor o igual que $h+1$. En particular $d\le 2h$. Elegimos sobre $\mathbb F_p$ un polinomio mónico aleatorio $P$ de grado $d$, con los $d$ coeficientes restantes independientes y uniformes. Tomamos $p>d$. En cualesquiera $k\le d$ abscisas distintas las evaluaciones son independientes y uniformes, por el menor de Vandermonde de las primeras $k$ columnas.

La gráfica entera consta de los $p$ números $a+2px+[P(x)]_p$, usando representantes de $0$ a $p-1$. Su separación es al menos $p+1$. Una suma interna determina $s=x+x'$ y la suma de las dos ordenadas, pues esta última es menor que $2p$. Módulo $p$, fijadas esas cantidades, la ecuación para $x$ tiene la forma

$$P(x)+P(s-x)=t.$$

El coeficiente principal es $2$. Hay a lo sumo $d$ raíces. Cada par no diagonal da dos raíces y a lo sumo un par es diagonal. Luego hay a lo sumo $d/2\le h$ pares, pues $d$ es par.

Ponemos $M=\max(1,|F|)$ y $m=\eta\min(\sqrt X,X/M^{1+1/h})$, con $\eta>0$ fijo tan pequeño que $m\le p$. Entre los puntos de la gráfica pertenecientes a $E$ retenemos cada uno independientemente con probabilidad $m/p$, usando monedas independientes del polinomio. El número esperado de puntos retenidos es al menos $\delta m/4$.

Para un entero dado $n$ y $h+1$ elementos distintos $b_i$ de $F$, la probabilidad de retener los $h+1$ puntos $n-b_i$ es a lo sumo $(m/p^2)^{h+1}$. Si dos posiciones exigen distintas ordenadas para una misma abscisa, la probabilidad es cero. En los demás casos basta usar la independencia anterior o descartar posiciones fuera de la parte elegida. El número esperado de grupos de $h+1$ representaciones mixtas de una misma suma está acotado por

$$
 2X (Mm/p^2)^{h+1}
 \le 2(256/\delta)^{h+1}m\,\frac{M^{h+1}m^h}{X^h}
 \le 2(256/\delta)^{h+1}\eta^h m.
$$

Fijando $\eta$ suficientemente pequeño esto es a lo sumo $\delta m/8$. Existe una realización con al menos $\delta m/8$ puntos tras descontar un punto por grupo. Basta borrar un punto nuevo de cada grupo original que siga intacto al visitarlo. No se crean sumas. Las tres clases de sumas están separadas, lo que prueba la extensión.

## Perfiles escalonados

Sean $X_j$ enteros crecientes con $X_{j+1}\ge K X_j$, y $m_j\ge1$ reales con

$$
 m_j\ll\sqrt {X_j},\qquad
 m_j\left(1+\sum_{i<j}m_i\right)^{1+1/h}\ll X_j.
$$

Existe un mismo $B_2[h]$ infinito $A\subseteq E$ tal que $A(X_j)\gg\sum_{i\le j}m_i$ para todo $j$ suficientemente grande.

Para incluir también las peticiones acotadas y $h=1$ tomamos $X_j$ grandes y pedimos $\lceil\lambda m_j\rceil$ puntos en cada paso, con $\lambda>0$ pequeño. El tamaño previo es como máximo $\lambda\sum_{i<j}m_i+j$. Por las hipótesis, para controlar el sumando $j$ de este tamaño basta
$m_j j^{1+1/h}=o(X_j)$, lo cual se sigue del crecimiento geométrico. Por tanto, con $\lambda$ suficientemente pequeño y el primer índice suficientemente grande, el lema da al menos $\lambda m_j$ puntos y al ser entero da el techo. Más explícitamente, $M^{1+1/h}m_j\le C X_j$ con $C$ independiente de $0<\lambda\le1$, y el término $\sqrt{X_j}$ también domina $m_j$ salvo constante. Los primeros índices omitidos afectan en una constante aditiva. La unión cumple la restricción porque cada violación tendría un testigo finito.

## Puntos de densidad crítica con una cota para todo entero

Sea $\theta=h/(2h+2)$. Para cualquier sucesión infinita de enteros $T_i\to\infty$ con $T_{i+1}\ge T_i^{1+1/h}$ existe $A\subseteq E$ de tipo $B_2[h]$ que verifica simultáneamente

$$
 A(x)\gg x^\theta\quad(x\text{ grande}),\qquad
 A(T_i)\gg\sqrt{T_i}\quad(i\text{ grande}).
$$

Para verlo intercalamos enteros auxiliares de modo que la razón entre consecutivos esté entre $K$ y una constante fija. A partir de $T_i$ multiplicamos por $D=\lceil K\rceil+1$ mientras el próximo auxiliar sea a lo sumo $T_{i+1}/D$ y después pasamos a $T_{i+1}$. Las razones quedan entre $D$ y $D^2$ tras omitir un prefijo. En cada $T_i$ pedimos $\sqrt{T_i}$. Sean $\beta=h/(2h+1)$ y $T<Y$ dos puntos críticos consecutivos. Para $T<X<Y$ pedimos $X^\beta$ si $\sqrt T<X^\beta\le Y^\theta$ y un punto en otro caso.

Las peticiones unitarias acumuladas hasta $X$ son $O(\log X)$. Antes de cada punto crítico $Y$, la suma de las peticiones auxiliares de potencia es $O(Y^\theta)$ porque las escalas crecen geométricamente y toda petición anterior de este tipo está acotada por $Y^\theta$. Las peticiones críticas anteriores suman $O(\sqrt T)=O(Y^\theta)$. Por tanto basta $\sqrt Y(Y^\theta)^{1+1/h}=Y$.

En un auxiliar $X$ con petición $X^\beta$ la suma previa es $O(X^\beta)$ por crecimiento geométrico y por la condición $\sqrt T<X^\beta$. Basta $\beta(2+1/h)=1$. Para una petición unitaria usamos que la suma previa es $O(\sqrt X)$ y $(1+1/h)/2\le1$. Se cumplen las condiciones del perfil.

Para $T\le x<Y$ obtenemos

$$
 A(x)\gg\max\left(\sqrt T,\min(x^\beta,Y^\theta)\right).
$$

En efecto $P=Y^{\theta/\beta}\ge T$. Tomamos el último punto de malla $Z\le\min(x,P)$, de tamaño comparable a ese mínimo. Si $Z=T$ o $Z^\beta\le\sqrt T$, el corte en $T$ ya da lo que se pide. En los demás casos tenemos la petición $Z^\beta$. Como $\beta>\theta$ e $Y\ge x$, se deduce también la cota uniforme anunciada.

### Funciones del problema 40

Por tanto la implicación falla si $g(N)\to\infty$ y, para $T(N)=\max\{T_i:T_i\le N\}$,

$$
 g(N)\gg\min\left(N^{1/(2h+2)},\sqrt{N/T(N)}\right).
$$

Se usa el mismo $A$ en todos los enteros y su convolución ordenada está acotada por $2h$. Por ejemplo se puede tomar el máximo del mínimo anterior y $\log\log(10+N)$. En cada $T_i$ esa función cae por debajo de toda potencia positiva fija a partir de cierto índice. Con la estimación mejorada basta incluso $g(N)\gg\sqrt N/\max(\sqrt T,\min(N^\beta,Y^\theta))$ entre cortes $T\le N<Y$. La ganancia en el problema 40 afecta a pérdidas oscilantes. Si $g$ es no decreciente, evaluando esta última condición en $T-1$ se obtiene $g(T-1)\gg T^{1/2-\theta}$, pues en el intervalo anterior ambos términos del máximo están acotados por $T^\theta$. Para $T\le N<Y$, si $N^\beta\le\sqrt T$ usamos la monotonía y $T\ge N^{2\beta}$, y si $N^\beta>\sqrt T$ la condición ya implica $g(N)\gg N^{1/2-\beta}$. En ambos casos se obtiene una cota inferior polinómica.

Si se busca una estimación uniforme sola, el perfil $m_j=X_j^{h/(2h+1)}$ en una progresión geométrica de razón entera suficientemente grande recupera un exponente conocido. No afirmamos mejorar ese exponente.
