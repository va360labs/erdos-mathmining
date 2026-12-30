# Concentración simultánea en intervalos arbitrariamente alejados para el problema 41 de Erdős

**Valentín Ayesa** · Investigación asistida por OpenAI Codex (GPT-6) · 30 de diciembre de 2026

## 1. Qué afirma el resultado

Sea $A\subseteq\mathbb Z$. Supongamos que dos subconjuntos de $A$ con tres elementos y la misma suma son iguales. Esta hipótesis se cumple en particular para los conjuntos $B_3$ del [problema 41](https://erdosproblemaday.com/problem/41), donde se exige también unicidad con repeticiones.

Fijemos un bloque de $N$ índices enteros consecutivos no negativos. En cada índice $j$ pongamos $X=2^j$. Para un intervalo $J$ de longitud $X$, sea $c_N(J)$ el mínimo, al elegir hasta $N$ subintervalos disjuntos de $J$, de

$$
 \frac{\text{longitud total elegida}}{X}
 +\frac{\#\{\text{puntos de }A\cap J\text{ sin cubrir}\}}{X^{1/3}} .
$$

Podemos tomar $J=[y,y+X)$ y subintervalos con extremos arbitrarios, incluidos intervalos de un punto. Sea $\alpha_j=\#(A\cap[0,X))/X^{1/3}$. Entonces

$$
 \boxed{\quad \frac1N\sum_j \min\left(\alpha_j,\ \sup_{y\in\mathbb R} c_N([y,y+X))\right)
 \le 2^{-(1-o(1))\log_2^*N} .\quad} \tag{1}
$$

La estimación es uniforme en $A$ y en el inicio del bloque. El logaritmo iterado $\log_2^*N$ cuenta las aplicaciones del logaritmo en base dos hasta obtener un valor a lo sumo uno. La tasa es muy lenta.

Así, **si existiera un contraejemplo a la conjetura de Erdős**, en todo bloque largo y suficientemente tardío, salvo una fracción pequeña de los índices, la concentración se cumpliría simultáneamente en todos los intervalos de longitud $X$, por muy lejos del origen que se encuentren. El número de intervalos de la cubierta se puede fijar en función de la precisión, independientemente de $N$. El teorema finito de abajo lo precisa. Para el propio prefijo se puede omitir el mínimo con $\alpha_j$ sin ninguna hipótesis de densidad, pues basta elegir la cubierta vacía.

Esta es una restricción parcial. No se consigue excluir la acumulación de puntos dentro de las partes cubiertas. En particular, (1) no demuestra que $\liminf\alpha_j=0$.

## 2. Teorema finito de orden impar

Sean $h=2r+1\ge3$ y $A\subseteq\mathbb Z$ tales que **la suma identifica cada subconjunto de $h$ elementos distintos**. Ahora usamos $\alpha_j=X^{-1/h}\#(A\cap[0,X))$. Se permite cambiar el origen de estos prefijos mediante una traslación fija de $A$.

Para $1\le t\le r$ elegimos intervalos $[y_i,y_i+X)$ de forma independiente, y signos $\sigma_i\in\{-1,1\}$. Consideramos todas las tuplas ordenadas de puntos $x_i\in A\cap[y_i,y_i+X)$, con repeticiones permitidas. La suma con signos tiene coordenada normalizada

$$
 z=\frac{1}{tX}\sum_{i=1}^{t}
 \begin{cases}
 x_i-y_i&\text{si }\sigma_i=1,\\
 X-(x_i-y_i)&\text{si }\sigma_i=-1 .
 \end{cases}
$$

Partimos $[0,1]$ en $2^K$ celdas iguales, semiabiertas por la derecha salvo la última, que incluye el uno. Para cada celda $V$ sea $n_V$ el número de tuplas con $z\in V$. Definimos

$$
 p=\sum_V\min\left(2^{-K},X^{-t/h}n_V\right),
 \qquad
 P_j(K)=\min\left(\alpha_j,\ \sup_{t,\sigma,y}p\right).
$$

En cada celda se puede elegir pagar su longitud o dejar fuera sus tuplas. Por tanto $p$ es exactamente el coste mínimo en esta partición. No supera uno y no aumenta al refinar la partición. Para un $j,K$ fijos el supremo se alcanza, pues las cantidades de puntos por intervalo están acotadas y solo hay un número finito de vectores enteros de recuentos posibles.

Para un entero $m\ge1$ sea $\delta=2^{-m}$. Todos los logaritmos siguientes son en base dos. Tomemos

$$
 C=2^{10h^2},\qquad b=m+\lceil\log_2(h+2)\rceil+1,\qquad
 Q\ge 2^{4m+20h^2}\ \text{entero},\qquad
 c=\lceil\log_2(256 b^2)\rceil .
$$

Con $L_0=0$ definimos para $0\le i<b$

$$
 D_i=L_i+c,\qquad I_i=Q D_i,\qquad L_{i+1}=2^{2I_i},\qquad K=L_b.
$$

**Teorema.** En cualquier bloque de $N\ge QK$ índices enteros consecutivos no negativos se cumple

$$
 \frac{\#\{j:P_j(K)\ge\delta\}}N
 \le \frac{2h+3b}{Q}\le\delta^2,
 \qquad
 \frac1N\sum_j P_j(K)\le\delta+\delta^2 . \tag{2}
$$

En particular, en un bloque donde todos los $\alpha_j\ge\delta$, fuera de la misma excepción de tamaño $\delta^2 N$, cada elección de intervalos y signos tiene una cubierta de coste menor que $\delta$ con a lo sumo $2^K$ celdas. La cubierta puede depender de la elección.

## 3. Dos recuentos elementales

Cualquier intervalo de longitud $Y\ge1$ contiene a lo sumo $4hY^{1/h}$ elementos de $A$. En efecto, para $n\ge h$ puntos se tiene $(n/h)^h\le\binom nh\le hY+1$, contando sumas distintas. Para $n<h$ la cota también es inmediata.

Un entero $u$ tiene a lo sumo $2^h h!$ representaciones ordenadas

$$
 u=\sum_{\ell=1}^{r+1} a_\ell-\sum_{\ell=1}^r b_\ell
$$

con los $h$ elementos de $A$ todos distintos. Para verlo, sean $P,B$ los conjuntos positivo y negativo de una representación. Los sucesos "todos los de $P$ rojos y todos los de $B$ azules" en una coloración independiente y equiprobable son disjuntos para distintos pares $(P,B)$. Si dos sucesos fueran compatibles, $P\cup B'$ y $P'\cup B$ tendrían cada uno $h$ elementos distintos y la misma suma. La hipótesis los iguala, y los colores recuperan las dos partes. Como cada suceso tiene probabilidad $2^{-h}$, basta multiplicar por las ordenaciones. Se puede aplicar este argumento a cualquier familia finita de representaciones.

## 4. Elección de escalas y energía

Llamamos bueno a un índice del bloque con $P_j(K)\ge\delta$. Al buscar $k$ se usa siempre esta familia original de índices buenos, antes de los descartes. Descartamos los $j<2hK$. También descartamos los buenos para los que en algún nivel $i$ falte un buen $k$ a distancia $D_i\le j-k\le I_i$. Por nivel hay a lo sumo $D_i$ descartes de esta clase en cada ventana de $I_i+1$ posiciones. En efecto, el primero y el último no pueden distar $D_i$ o más. En el bloque la fracción descartada es a lo sumo

$$
 \frac{2hK}{N}+\sum_{i=0}^{b-1}
 \left(\frac{D_i}{I_i+1}+\frac{D_i}{N}\right)
 \le\frac{2h+2b}{Q}. \tag{3}
$$

Para cada buen $j$ restante fijamos datos con $p\ge\delta$. A cada tupla de una celda $V$ no vacía asignamos peso $\min(X^{-t/h},2^{-K}/n_V)$. La masa total es $p$. Completamos cada tupla hasta $r$ coordenadas añadiendo $r-t$ puntos de $A\cap[0,X)$ de signo positivo, de manera independiente y uniforme. Si $n$ es el tamaño de ese prefijo, $n\ge\delta X^{1/h}$. Cada tupla ampliada tiene peso a lo sumo

$$
 w=X^{-t/h}n^{-(r-t)}.
$$

Su nueva posición es $(tz+\sum_{\ell=t+1}^r x_\ell/X)/r\in[0,1]$. Para cada profundidad $0\le s\le K$ sea $f_s$ la densidad constante por celda de longitud $2^{-s}$ que reparte uniformemente la masa de las posiciones en la celda, extendida por cero fuera de $[0,1]$.

Se tiene $\|f_s\|_\infty\le h+2$. En efecto, fijadas las coordenadas añadidas, la preimagen de una celda para la variable $z$ tiene longitud a lo sumo $(r/t)2^{-s}$. Toca a lo sumo $(r/t)2^{K-s}+2$ celdas finas, cada una de masa a lo sumo $2^{-K}$. Promediar en las coordenadas añadidas conserva la cota.

Las energías $E_s=\int f_s^2$ son crecientes en sentido amplio, pues los promedios en particiones anidadas son proyecciones ortogonales. Tenemos $E_0=p^2$ y $E_K\le(h+2)p$. Hay algún nivel $i$ con

$$
 E_{L_{i+1}}\le (2-1/b)E_{L_i},
$$

pues $(2-1/b)^b\ge 2^{b-1}\ge (h+2)/\delta$ por la desigualdad de Bernoulli. Asignamos un solo nivel así a cada $j$ y elegimos un $k$ bueno a la distancia indicada para ese nivel.

## 5. Correlación y paso a tuplas distintas

Abreviemos $L=L_i$, $D=D_i$, $I=I_i$ y $U=L_{i+1}$. Para todo entero $U/2\le s\le U$ ponemos $H=2^{j-s}$. Tomamos como desplazamientos los

$$
 a\in A\cap [2^{k-d},2^k),\qquad d=h\lceil\log_2(8h/\delta)\rceil .
$$

Hay al menos $(\delta/2)2^{k/h}$ opciones. En efecto, $k\ge j-I\ge d$, y por la sección 3 el prefijo suprimido contiene a lo sumo $(\delta/2)2^{k/h}$ puntos.

Sean $F=f_s$, $G=f_L$, $e=E_L$ y $\tau=a/(rX)\le2^{-D}$. Escribimos $T F(x)=F(x+\tau)$. La parte de cada celda gruesa que permanece en ella da $\langle G,TG\rangle\ge(1-2^L\tau)e$, pues $G$ es no negativa. Luego

$$
 \|TG-G\|_2^2\le2^{1-c}e,\qquad
 \langle F+TF,G\rangle\ge (2-2^{1-c/2})e.
$$

La segunda cota usa $\langle F,G\rangle=e$, $\|F\|_2^2\le2e$ y Cauchy con $T^{-1}G-G$. Aplicando Cauchy de nuevo,

$$
 2\langle F,TF\rangle
 \ge (2-2^{1-c/2})^2 e-2(2-1/b)e
 \ge e/b\ge\delta^2/b. \tag{4}
$$

Si $S(\mathbf x)=\sum_{\ell=1}^r\sigma_\ell x_\ell$ con los signos añadidos positivos, cada par de tuplas ampliadas aporta a la correlación a lo sumo $2^s w^2$. Para aportar algo tiene que cumplir

$$
 |a+S(\mathbf x)-S(\mathbf y)|<2rH . \tag{5}
$$

En efecto, la posición es $S/(rX)$ más una constante común. El solapamiento positivo de dos celdas trasladadas permite usar un punto interior y su traslación, cada uno a distancia estrictamente menor que $2^{-s}$ de la posición correspondiente, incluso para posiciones en el extremo uno.

Por (4) hay al menos

$$
 \frac{\delta^2}{2b}2^{-s}X^{2t/h} n^{2(r-t)}
 \ge\frac{\delta^{2r}}{2b}2^{-s} X^{2r/h}
$$

pares por cada $a$. Entre ellos los que presentan una repetición en las $h$ posiciones, incluido $a$, son a lo sumo $h^2(4h)^{2r-1} X^{(2r-1)/h}\le C X^{(2r-1)/h}$. Basta elegir dos posiciones iguales y contar las libres con la sección 3. Este error es a lo sumo la mitad de la última cota inferior, pues $j/h-s\ge K$ y $2^K\ge4b C\delta^{-2r}$.

Al multiplicar por el número de desplazamientos quedan al menos

$$
 \frac{\delta^h}{8b} 2^{-I/h} H \tag{6}
$$

tuplas ordenadas de $h$ entradas distintas. En cada $j$ las ordenamos por los signos, dejando $a$ en la primera posición. Esta reordenación fija es inyectiva.

## 6. Por qué se pueden mover los intervalos sin límite

Para un mismo nivel $i$ y un mismo $H$, la sección 3 limita el número de tuplas distintas de (5) a $4rH\,2^h h!$. Una tupla podría haber sido usada en varios índices $j$, dado que los intervalos elegidos pueden estar a cualquier distancia. Pero su primera entrada satisface

$$
 2^{j-I-d}\le a<2^j .
$$

Por tanto admite a lo sumo $I+d+1\le3I$ índices $j$ y, para cada uno, un solo $s$ dado $H$. Esta es la razón para haber retirado el prefijo más pequeño de los desplazamientos. Así la suma de las cuentas, dividida cada una por $H$, está acotada por $C I$ para cada $H$ de ese nivel.

Hay a lo sumo $N+K$ valores de $j-s$. Por otro lado, (6) da por cada índice asignado al nivel al menos $(\delta^h/(16b)) 2^{-I/h}U$ al sumar las cuentas normalizadas sobre $s$. La fracción de índices asignados al nivel es a lo sumo

$$
 32 b C I\delta^{-h}2^{-(2-1/h)I}\le1/Q .
$$

Para comprobar el margen de las constantes, $32b C\le Q$, $d\le Q$, $\delta^{-1}\le Q$, $I\ge Q$, $I\le 2^{I/2}$ y $Q^{h+2}\le2^Q$. La última desigualdad se deduce de $\log_2 Q\le\sqrt Q$ y $\sqrt Q\ge h+2$. Estos márgenes dan también $2^K\ge4b C\delta^{-2r}$ y $12r\,2^h h!\le C$.

Sumando sobre los $b$ niveles y añadiendo (3) obtenemos (2).

## 7. Inversión y consecuencias

Fijemos $h$ y tomemos $Q=2^{4m+20h^2}$. Sea $T_m=QK$ con los parámetros de (2). Si $Z_i=8Q(L_i+c)$, entonces $Z_{i+1}\le2^{Z_i}$, pues

$$
 \log_2 Z_{i+1}\le\log_2(8Q)+1+2Q(L_i+c)\le Z_i.
$$

Así $\log_2^* T_m\le b+\log_2^*(8Qc)=m+O_h(1+\log_2^*m)$. Para $N$ suficientemente grande elegimos el mayor $m$ con $T_m\le\log_2 N$. Por maximalidad, aplicando la cota anterior a $m+1$ se obtiene $\log_2^*N\le m+O_h(1+\log_2^*m)$. También $m\le\log_2^*N$ por la recurrencia. Como $2^K\le N$, las celdas de la cubierta son admisibles en (1). La estimación (2) da (1) y su análoga para las sumas con signos.

**Puntos separados.** En un intervalo de longitud $X$, sea $B$ un subconjunto de $A$ separado por al menos $\theta X^{1-1/h}$, con $\theta>0$. Para $j\ge hK$, el coste de dejar fuera una celda dividiendo su número de puntos por $X^{1/h}$ domina la contribución normalizada de $B$ en ella. Si se cubre, esa contribución es a lo sumo $X^{-1/h}+2^{-K}/\theta\le (1+1/\theta)2^{-K}$. Para los índices $j<hK$ usamos la cota $4h$ de la sección 3 y su fracción a lo sumo $h/Q$. Por tanto (1) vale también, con factor $O_h(1+1/\theta)$, para el máximo número normalizado de puntos separados en un intervalo móvil, manteniendo el mínimo con $\alpha_j$. Para el propio prefijo se puede suprimir ese mínimo.

**Alcance.** La [nota de antecedentes](RESEARCH.md) distingue esta estimación de las cubiertas cualitativas de prefijos y de los argumentos anteriores de energía diádica. Las constantes de (2) crecen como torres. La cota asintótica no constituye una prueba computacional de la conjetura.


## 8. Para el orden tres, una sola cubierta en toda la recta

Supongamos que $h=3$ y $\alpha_j\ge\lambda>0$ para todo $j$ suficientemente grande. Sea $0<\eta<1$ con $\eta^3<\lambda$. Para toda tolerancia $\rho>0$ existe $M=M(\eta,\rho)$ tal que en cualquier bloque suficientemente largo, salvo a lo sumo una fracción $\rho$ de los índices, existe para cada índice restante una **misma** unión $E_X$ de $O_\lambda(\eta^{-2}M)$ intervalos tal que

$$
 |E_X|\ll_\lambda\eta X,\qquad
 \sup_y\#\big((A\setminus E_X)\cap[y,y+X)\big)\le2\eta X^{1/3}. \tag{7}
$$

Aquí $|E_X|$ indica longitud y la unión puede depender de $X$ pero es independiente de $y$. El inicio del bloque es arbitrario. Los índices iniciales donde falle la densidad o los umbrales de tamaño solo cuestan una cantidad fija de excepciones.

En efecto, para cualquier intervalo de longitud $X$, hay $O_\lambda(X^{2/3})$ pares ordenados $x\ne y$ de $A$ con diferencia en ese intervalo. Cada uno admite al menos $\lambda X^{1/3}-2$ elecciones de $a\in A\cap[0,X)$ distinto de ambos. Los enteros $a+x-y$ están en un intervalo de longitud $2X$ y tienen multiplicidad acotada por la sección 3. Para $X$ grande se sigue la cuenta, válida a la vez en todos los traslados.

Partimos la recta en $[vX,(v+1)X)$ para $v\in\mathbb Z$. Solo $O_\lambda(\eta^{-2})$ de ellos pueden contener al menos $\eta X^{1/3}$ puntos, pues en cada uno habría $\gg\eta^2 X^{2/3}$ pares distintos de diferencia en $(-X,X)$, y basta usar la cuenta anterior dos veces. Elegimos en (2) $\delta\le\min(\eta^3,\sqrt{\rho/2})$ y $M=2^K$. Fuera de la excepción, cubrimos cada intervalo de esta familia con coste a lo sumo $\eta^3$. La unión de las cubiertas da (7), pues cualquier ventana de longitud $X$ corta a lo sumo dos de los intervalos de la partición.

La cubierta controla también patrones con dos desplazamientos arbitrarios. Para cualesquiera $u,v\in\mathbb R$ hay $O_\lambda(X)$ ternas de puntos distintos $x,y,z\in A$ con

$$
 y-x\in[u,u+X),\qquad z-x\in[v,v+X).
$$

De ellas, a lo sumo $O_\lambda(\eta X)$ tienen algún punto fuera de $E_X$. Basta contar los pares $x,y$ por la primera condición y usar para $z$ la cota trivial de la sección 3 o, si queda fuera, (7). El mismo razonamiento sirve si queda fuera $y$. Si queda fuera $x$, contamos primero los pares $y,z$ pues su diferencia pertenece a un intervalo de longitud $2X$, y usamos (7) para $x$ en un intervalo semiabierto por la izquierda. Se puede trasladar ligeramente la ventana para conservar sus puntos enteros. Por ejemplo, con $u=v=0$, ordenar las ternas del prefijo poniendo primero el menor da $\gg_\lambda X$ ternas. No se afirma una cota de error relativo para patrones con pocas realizaciones.

## 9. Obstrucción en sentido contrario, incluso con cubiertas móviles

Seguimos con $h=3$ y la misma hipótesis de densidad inferior. Para $n\ge1$ sea $M_n$ un entero positivo. Supongamos que para cada $n$, en una fracción al menos $\beta>0$ de los índices de cada bloque suficientemente largo, se pueden capturar al menos $\gamma X^{1/3}$ puntos de $A$ con $M_n$ intervalos de longitud total a lo sumo $2^{-n} X$. Las constantes $\beta,\gamma>0$ son fijas. Los lugares de los intervalos son arbitrarios, sin necesidad de estar dentro de una misma ventana. El umbral para la longitud del bloque puede depender de $n$. Entonces necesariamente

$$
 \sum_{n\ge1}\left(\frac{2^{2n}}{M_n}\right)^{1/3}<\infty . \tag{8}
$$

En particular, no bastaría $M_n=O(2^{2n}n^3)$ ni siquiera para esa captura. Esto se aplica a cualquier método de cobertura del prefijo de coste a lo sumo $2^{-n}$ con frecuencia al menos $\beta$, tomando $\gamma=\lambda/2$ y omitiendo los primeros $n$ si hace falta. Para esta aplicación podemos reducir $\beta$ a $\beta/2$ al absorber los primeros índices $j$ donde aún no rige la densidad. Las torres de (2) son mucho mayores.

Fijemos $H=2^j$ grande y partamos la recta en $J_i=[iH,(i+1)H)$ con $i\in\mathbb Z$. Ordenemos en orden decreciente los números

$$
 H^{-1/3}\max(0,\#(A\cap J_i)-1)
$$

y llamémoslos $u_1,u_2,\ldots$, completando con ceros. Por el recuento de pares de la sección 8 con longitud $H$, solo hay un número finito de entradas positivas y $\sum_i u_i^2\ll_\lambda 1$, pues $(a-1)^2\le a(a-1)$ para $a\ge1$. Se sigue que

$$
 \sum_{q\ge0}2^{-q}\left(\sum_{1\le i\le2^q}u_i\right)^2\ll_\lambda 1 . \tag{9}
$$

En efecto, agrupamos los índices en $\{1\}$ y $(2^{l-1},2^l]$ para $l\ge1$. Sea $w_l$ la norma euclídea del grupo $l$, con $l=0$ para el primero. Por Cauchy, $2^{-q/2}\sum_{i\le2^q}u_i\le\sum_{l=0}^q2^{-(q-l)/2}w_l$. La norma cuadrática de esta última sucesión es a lo sumo $\sum_{d\ge0}2^{-d/2}$ veces la de $(w_l)$, por la desigualdad triangular aplicada a sus traslaciones.

Sea $B$ un tope finito arbitrario. Para $1\le n\le B$ ponemos

$$
 v_n=\lceil\log_2(2^n M_n)\rceil,\qquad X_n=2^{v_n}H,\qquad q_n=\lceil\log_2(4M_n)\rceil .
$$

Si el índice $j+v_n$ admite la captura, los intervalos tienen longitud total a lo sumo $2^{-n}X_n\le2M_n H$. Tocan a lo sumo $4M_n$ celdas, pues un intervalo de longitud $a$ toca a lo sumo $a/H+2$. Por tanto

$$
 \gamma X_n^{1/3}\le 4M_n + H^{1/3}\sum_{i\le2^{q_n}}u_i.
$$

Para $j$ suficientemente grande en función del tope finito, el primer sumando es a lo sumo la mitad del lado izquierdo. El término $q_n$ de (9) es entonces al menos $(\gamma^2/32)(2^{2n}/M_n)^{1/3}$, ya que $2^{q_n}<8M_n$ y $2^{v_n}\ge 2^n M_n$. Para todos los $n$ con el mismo $q_n$ los $M_n$ difieren a lo sumo en un factor dos. La suma de los pesos $(2^{2n}/M_n)^{1/3}$ de los $n$ con captura en ese grupo está acotada por una constante absoluta veces el peso del mayor de esos $n$, por la serie geométrica.

Sumando (9), para cada tal $j$ la suma en (8) restringida a los $n\le B$ con captura en $j+v_n$ es $O_\lambda(\gamma^{-2})$. Promediamos ahora en un bloque de índices $j$ suficientemente largo y tardío para los finitos umbrales. Cada término entra con frecuencia al menos $\beta$, por lo que la suma parcial es $O_\lambda(1/(\beta\gamma^2))$ con independencia de $B$. Esto prueba (8).
