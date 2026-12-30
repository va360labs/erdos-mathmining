# Umbral para conservar un conjunto infinito prescrito

Todos los conjuntos de esta nota son de enteros positivos. En un $B_2[h]$ contamos como máximo $h$ pares sin ordenar por suma, incluida la diagonal. Usamos $A(x)=|A\cap[1,x]|$.

Sea $P_F(t)$ el número total, posiblemente infinito, de pares $a<a'$ en $F$ con $a'-a\le t$. La restricción $P_F(t)\le W(t)$ se exige para enteros $t\ge1$. Diremos que $F$ tiene la cota local de exponente $\gamma$ si en todo intervalo de longitud $t\ge1$ hay $O_F(t^\gamma)$ elementos de $F$.

## Teorema

Sean $W$ positiva no decreciente, $0<\gamma<1/2$, $0<\epsilon<1/2$ y $\lambda>1$. Son equivalentes las afirmaciones siguientes.

1. $W(t)=O(t^C)$ para algún $C\ge0$.
2. Para todo $F$ de tipo $B_2[2]$ con la cota local de exponente $\gamma$ y $P_F(t)\le W(t)$, y toda sucesión de enteros $T_i\to\infty$ con $T_{i+1}\ge T_i^\lambda$, existe un superconjunto $A$ de $F$ de multiplicidad de sumas uniformemente acotada con

$$ A(x)\gg x^{1/2-\epsilon}\quad(x\text{ grande}),\qquad A(T_i)\gg\sqrt{T_i}\quad(i\text{ grande}). $$

La implicación directa sirve para cualquier tope fijo de sumas de $F$. Incluso basta que cada diferencia entera $d\ge1$ aparezca a lo sumo $D d^C$ veces para constantes finitas $D,C\ge0$, condición que equivale a crecimiento polinómico del total para algún exponente, al sumar sobre $d$. La implicación inversa usa un solo $B_2[2]$ con recuento local $O(\log(2+t))$ que bloquea cualquier crecimiento inferior de potencia positiva, aun sin imponer escalas. El recuento global del obstáculo puede hacerse menor que cualquier función prefijada divergente.

Las dos estimaciones del punto 2 dan contraejemplos para las pérdidas divergentes $g(N)\gg\min(N^\epsilon,\sqrt{N/T_i})$ en $T_i\le N<T_{i+1}$, como en [escalas.md](escalas.md). La equivalencia determina cuándo pueden exigirse simultáneamente esas estimaciones conservando cualquier conjunto de partida de la clase enunciada, con libertad para aumentar el tope de representaciones. La clasificación de todas las funciones del problema 40 sin un conjunto de partida sigue abierta.

## Lema de sumas mixtas

Sea $F$ un conjunto con cada diferencia entera $d\ge1$ repetida a lo sumo $D d^C$ veces, con $D,C\ge0$ finitos. Supongamos que tiene cota local de exponente $\gamma\le 1/2$. Sea $V$ un conjunto aleatorio que verifica para enteros positivos distintos

$$
 \Pr(b_1,\ldots,b_k\in V)\le C_k\prod_{i=1}^k b_i^{-\alpha},\qquad
 \gamma<\alpha<1.
$$

Basta la cota para un entero $k\ge3$ con $2\alpha+(k-2)(\alpha-\gamma)>C+2$. Casi seguramente las sumas $a+b$ con $a\in F,b\in V$ tienen multiplicidad uniformemente acotada, de hecho menor que $k$ salvo para finitos enteros.

Contemos grupos de $k$ pares con la misma suma $n$, ordenando $b_1<b_2=t<\dots<b_k$. Fijados $b_1,t$, la diferencia $t-b_1$ da $O(t^C)$ posibilidades para el par en $F$ y por tanto para $n$. Para cada una,

$$
 \sum_{b>t,\ n-b\in F} b^{-\alpha}\ll t^{\gamma-\alpha}
$$

por bandas diádicas. La esperanza del número total de grupos, sumando también en $n$, queda acotada salvo constante por

$$
 \sum_{t\ge2} t^{C-\alpha}\left(\sum_{b_1<t} b_1^{-\alpha}\right)
 t^{-(k-2)(\alpha-\gamma)}
 \ll \sum_{t\ge2}t^{C+1-2\alpha-(k-2)(\alpha-\gamma)}<\infty.
$$

Esto demuestra el lema sin requerir independencia entre sucesos de distintas sumas.

## Incorporación de los cortes críticos

Supongamos 1. Aplicamos el lema con $\alpha=1/2$ y $\gamma<1/2$ como en el enunciado. Elegimos un entero $h$ tal que $h+1\ge k$ y $1+1/h\le\lambda$. Construiremos un conjunto aleatorio $U$ de tipo $B_2[h]$ que cumpla la hipótesis conjunta del lema y $U(T_i)\gg\sqrt{T_i}$. Los bloques se construyen sin incluir todavía $F$.

Usamos la prueba de [extensión](escalas.md) con $E=\mathbb N$, $X=T_i$, tomando siempre el mismo valor de $\delta$ en esa prueba. Omitimos un número finito de cortes para que $T_{i+1}\ge K T_i$ y se cumplan las condiciones sobre el primo. Exigimos exactamente $\lceil c_0\sqrt{T_i}\rceil$ puntos por bloque con $0<c_0\le1$ pequeño. El prefijo formado por los bloques anteriores tiene tamaño $O(\sqrt{T_{i-1}})=O(X^{h/(2h+2)})$, uniformemente para $c_0\le1$, y está en $[1,X/K]$. En el primer bloque se usa el prefijo vacío. Por tanto el parámetro $m$ de la extensión es $\gg\sqrt X$, independientemente del prefijo realizado.

Fijamos de modo determinista el primo, el tramo y la regla de eliminación. El número de supervivientes tiene esperanza condicional al menos $c_1\sqrt X$ para cierta constante positiva, y es a lo sumo $p\le\sqrt X$. Así, condicionalmente a cualquier historia previa, la probabilidad de obtener al menos $c_1\sqrt X/2$ supervivientes es al menos $c_1/2$. En cada paso tomamos la ley del experimento condicionada a este éxito y conservamos los primeros $\lceil c_0\sqrt X\rceil$ supervivientes, con $c_0<c_1/2$. La construcción secuencial define una sucesión infinita de elecciones, por ejemplo usando una variable uniforme independiente por paso para muestrear su distribución condicional finita.

Si se piden $l\le k$ puntos distintos del bloque, antes de condicionar la probabilidad de que estén en la gráfica es a lo sumo $p^{-l}$ por las evaluaciones del polinomio. Solo puede disminuir al podar. Tras condicionar la cota es $2p^{-l}/c_1\ll_k X^{-l/2}$ para $l\ge1$, uniforme en la historia. Los intervalos reservados para bloques distintos son disjuntos y cada $b$ del bloque satisface $b\le X$. Aplicando esperanza condicional desde el último bloque solicitado hacia atrás, la probabilidad de contener $k$ puntos fijados es $O_k(\prod b_i^{-1/2})$, con constantes que pueden depender también de los parámetros fijos. El lema da la cota para $F+U$ con probabilidad uno. Fijamos una realización que la satisfaga.

## Crecimiento en todo entero

Todo $B_2[h]$ tiene cota local de exponente $1/2$ por recuento de sumas en el intervalo doble. Además los puntos de $U$ en un bloque tienen separación $\gg\sqrt X$ y los de bloques anteriores están como máximo en $X/K$, mientras que el bloque comienza por encima de $\delta X/2$ con $K=16/\delta$. Así un par a distancia $d$ en $U$ tiene su mayor elemento en $[1,O(d^2)]$ y hay a lo sumo $O(d)$ pares con esa diferencia por la cota local. No necesitamos controlar las diferencias entre $U$ y $F$.

Elegimos $B$ con monedas independientes de probabilidades $b^{-1/2-\epsilon}$. En [grupos.md](grupos.md) se demuestra directamente que casi seguramente su recuento es $\gg x^{1/2-\epsilon}$ y sus sumas internas tienen multiplicidad acotada. El lema de sumas mixtas aplicado por separado a $F$ y a $U$ con $\alpha=1/2+\epsilon$ y exponente local $1/2$ controla $F+B$ y $U+B$ simultáneamente. La unión $A=F\cup U\cup B$ sirve. Para que los topes no dependan de la realización se pueden suprimir los elementos de $U$ hasta la última suma excepcional de $F+U$ y los de $B$ hasta la última excepción de las demás sumas que incluyen a $B$. Estas eliminaciones finitas no afectan a las cotas asintóticas. Basta conservar todos los elementos de $F$.

En particular, aun sin suponer $\gamma<1/2$, para conseguir solo el crecimiento en todo entero basta la cota polinómica de diferencias y el tope fijo de sumas. Esto vale para cualquier conjunto de Sidon, en el que cada diferencia positiva aparece a lo sumo una vez.

## Obstrucción por encima del umbral

Supongamos que 1 falla. Fijamos una función cualquiera $u(x)\to\infty$. Construimos $F$ por tandas $k=2,3,\ldots$.

En la tanda $k$ escogemos un entero $N=N_k$ mayor que $100$ veces cualquier centro o etiqueta ya usados y mayor que $100$ veces el número de puntos anteriores, con $N>k+100$ y

$$ W(N)\ge N^{2((k+1)^k+2)}. $$

Es posible por la ausencia de toda cota polinómica. Para $1\le j\le k$ usamos los intervalos enteros de etiquetas

$$
 I_{k,j}=[N^{e_j},N^{k e_j}],\qquad e_j=(k+1)^{j-1}.
$$

En orden de aparición, el mínimo de cada intervalo supera cien veces el máximo del anterior. Para cada tupla $(m_1,\ldots,m_k)\in\prod_{j=1}^k I_{k,j}$ añadimos un bloque

$$ \{R-m_1,\ldots,R-m_k\}.$$

Se usa un centro entero $R$ diferente por tupla, mayor que cien veces el máximo de todas las etiquetas de la tanda y mayor que cien veces el centro anterior. Hacemos $R$ tan grande que el total de puntos hasta ese bloque sea a lo sumo $\log R$, y también a lo sumo $u(x)$ para todo entero $x\ge0.99R$. Como cada tanda es finita, estas elecciones son posibles. Al pasar a la siguiente tanda se elige de nuevo $N$ después de todos esos centros.

### Tamaños y diferencias

Se tiene $F(x)\le u(x)$ para todo entero grande. Si un intervalo de longitud $t$ toca al menos dos bloques y el mayor centro que toca es $R$, entonces $t\ge0.98R$ y contiene a lo sumo $\log R$ puntos. Dentro de un bloque las etiquetas crecen por factores mayores que cien. Si al menos dos están en una ventana de longitud $t$, la mayor de ellas no supera $2t$. Esto da la cota local $O(\log(2+t))$ también para un solo bloque.

La tanda $k$ añade a lo sumo

$$ k\prod_{j=1}^k N^{k e_j}=k N^{(k+1)^k-1} $$

puntos. Todo par cuyo mayor elemento se añadió en esta tanda tiene distancia al menos $N_k$, por la separación tanto de centros como de etiquetas dentro de una tupla. Para $N_k\le t<N_{k+1}$ el total $P_F(t)$ está acotado por el cuadrado del número de puntos hasta la tanda $k$, que por lo anterior es menor que $N_k^{2((k+1)^k+2)}\le W(N_k)\le W(t)$. Antes de $N_2$ es cero.

### Verificación de $B_2[2]$

Los elementos correspondientes al centro $T$ pertenecen a $[0.99T,T]$. Una suma determina el mayor centro por los intervalos disjuntos $[0.99T,2T]$. Distingue además si se han tomado dos elementos de este bloque, en cuyo caso vale al menos $1.98T$, o uno solo, en cuyo caso vale a lo sumo $1.01T$.

En este último caso la suma determina también el centro menor. Si hubiera dos posibilidades $R<R'<T$ y $R'$ se creó en la tanda $i$, los elementos elegidos en los dos bloques menores diferirían en un valor entre $0.98R'$ y $R'$. Debería ser la diferencia absoluta de dos etiquetas de la tupla asociada a $T$. Si $T$ es de la misma tanda que $R'$, esa diferencia es menor que $R'/100$. Si es de una tanda posterior la diferencia no nula es mayor que $R'$ por la elección del nuevo $N$. Contradicción.

Fijados los dos centros, incluso si coinciden, se conoce la suma de las dos etiquetas. El intervalo de la etiqueta mayor se determina de manera única, pues para intervalos $[L,M]$ de etiquetas los rangos $[L,2M]$ son disjuntos. Cada una de las dos tuplas tiene a lo sumo una etiqueta en ese intervalo. Elegir cuál aporta esa etiqueta deja fijada la otra por resta. Hay a lo sumo dos representaciones sin ordenar.

### Toda cota inferior de potencia falla

Sea $B$ cualquier conjunto con $B(x)\ge c x^\sigma$ para algún $c,\sigma>0$ y todo entero grande. Para toda tanda suficientemente avanzada $B$ corta **cada** intervalo $I_{k,j}$, pues

$$ B(N^{k e_j})\ge c N^{k e_j\sigma}>N^{e_j} $$

uniformemente en $j$. Eligiendo una etiqueta suya en cada intervalo obtenemos una tupla que ya figura en la construcción. Para el centro $R$ correspondiente, los $k$ pares $(R-m_j,m_j)$ son representaciones distintas en $F+B$. Por tanto $\limsup (1_F*1_B)(n)=\infty$. Tomando $B$ igual a cualquier supuesto superconjunto con ese crecimiento se contradice su tope de sumas. Esto prueba la implicación inversa.

Si se renuncia a prescribir $W$ se puede bloquear incluso una cota $B(x)\gg f(x)$ prefijada para cualquier función positiva no acotada $f(x)=O(x)$. En cada tanda basta escoger sucesivamente $k$ intervalos $[L,M]$ separados por los mismos factores, con el primero más allá de cien veces el centro anterior y con $f(M)>kL$. Se conserva la prueba de las sumas y el recuento local. La obstrucción depende de $f$ y no es una respuesta universal a la pregunta original.
