# Familias de escalas que se acumulan en la escala logarítmica

## Resultado

Fijemos un entero $r\ge1$ y enteros $Q_1,Q_2,\ldots$ suficientemente grandes con $Q_{j+1}\ge Q_j^4$. Formamos

$$
 \mathcal T_r=\left\{\prod_{i\in S} Q_i: 1\le |S|\le r,\ S\subset\mathbb N_{>0}\right\}.
$$

Existe un mismo conjunto infinito $A$ de tipo $B_2[2^{r-1}]$ con $A(T)\gg_r\sqrt T$ para **todo** $T\in\mathcal T_r$. Además, para cualquier $0<\epsilon<1/2$ se puede engrosar $A$ hasta un $B_2[H]$ con $H$ dependiente solo de $r,\epsilon$, que además tenga recuento $\gg x^{1/2-\epsilon}$ en todo $x$ grande.

Por consiguiente, con $T(N)=\max(\mathcal T_r\cap[1,N])$ para $N$ grande, la implicación del problema 40 falla para cualquier $g(N)\to\infty$ con

$$
 g(N)\gg\min\left(N^\epsilon,\sqrt{N/T(N)}\right).
$$

En particular se puede elegir el máximo de este mínimo y cualquier función positiva que tienda a infinito. Tomando por ejemplo $\log\log(10+N)$ como esa función se obtienen pérdidas que en todos los cortes prescritos acaban por debajo de cada potencia positiva.

Si $Q_j=b^{4^j}$ con $b$ entero grande fijo, hay $\asymp_r(\log\log X)^r$ cortes distintos hasta $X$, por unicidad en base cuatro de los exponentes. En efecto los índices posibles están acotados por $\log_4\log_b X$ y basta tomar índices hasta una unidad menos para que incluso el producto completo quepa. Para $r\ge2$ los cortes $Q_j Q_i$, $1\le i\le\lfloor j/2\rfloor$, están todos en $[Q_j,Q_j^{1+o(1)}]$. No hay una partición en un número finito de listas con razón de logaritmos consecutivos uniformemente mayor que uno, pues en cada lista cabe a lo sumo uno de esos cortes para $j$ grande. Así, para $r=2$, incluso el tope de dos representaciones sin ordenar permite densidad crítica en esos grupos. Tras engrosar se garantiza el tope $H$ y una convolución ordenada acotada por $2H$. No se afirma un límite inferior positivo a escala raíz cuadrada.

Para $r\ge2$ y $Q_j=b^{4^j}$, el ejemplo con $g(T)=\log\log(10+T)$ queda fuera del criterio de cortes críticos de [escalas.md](escalas.md), incluso en su forma mejorada. Consideremos $\lceil j/3\rceil\le i\le\lfloor j/2\rfloor$. La estimación entre cortes de aquella nota exigiría para cada $T=Q_j Q_i$ un corte anterior o igual en $[cT/(\log\log(10+T))^2,T]$ para alguna constante $c>0$, pues el término de potencia $T^\beta$ es insuficiente. Estos intervalos son disjuntos para $j$ grande, su número tiende a infinito y todos sus puntos tienen logaritmo $(1+o(1))\log Q_j$. Tampoco basta una unión fija de listas de ese tipo.

Hay una separación también respecto a las estimaciones que garantiza el perfil escalonado general de aquella nota. Para un perfil admisible escribamos $S(t)=\sum_{X_i\le t}m_i$ y $L(t)=\log\log(10+t)$. Si $S(t)\gg\sqrt t/L(t)$, para $u>t$ se tiene

$$ S(u)\ll\sqrt t+u(L(t)/\sqrt t)^{1+1/h}.$$

En efecto $S(t)\ll\sqrt t$ por la razón geométrica y para $t<X_i\le u$ se tiene $m_i\ll X_i/S(t)^{1+1/h}$. Para dos cortes $t<u$ del grupo anterior, con $j/3\le i\le j/2$, se cumple $u=t^{1+o(1)}$ y $u/t$ crece más rápido que cualquier potencia fija de $L(u)$. Así la cota da $S(u)=o(\sqrt u/L(u))$. Una familia finita de esos perfiles no certifica el recuento en todos los cortes. La comparación concierne a lo garantizado por las cotas. Un conjunto construido con ellas podría contener elementos adicionales.

La ampliación corresponde a funciones oscilantes. Si $g$ es no decreciente, en $N=Q_j-1$ se tiene $T(N)\le Q_j^{1/3}$ y de ahí $g(N)\gg Q_j^{\min(\epsilon,1/3)}$. La monotonía propaga la cota hasta $Q_j^2$. De $Q_j^2$ a $Q_{j+1}-1$ se usa $T(N)\le Q_j^{4/3}\le N^{2/3}$. En conjunto $g(N)\gg N^{\min(\epsilon/2,1/6)}$.

## Construcción

Para cada $j$ tomamos una regla de Sidon $U_j$ en $[Q_j/3,3Q_j/8]$, de tamaño $\gg\sqrt{Q_j}$ y separación $\gg\sqrt{Q_j}$. En concreto, para $Q=Q_j$ tómese un primo impar $p$ entre $\sqrt{Q}/20$ y $\sqrt{Q}/10$, y las posiciones

$$
 \lceil Q/3\rceil + 2p x+[x^2]_p,\qquad 0\le x<p.
$$

Aquí $[z]_p$ denota el representante entre $0$ y $p-1$. El exceso sobre el inicio es inferior a $2p^2\le Q/50$. La separación es al menos $p+1$. La suma da $x+x'$ y $x^2+(x')^2$ módulo $p$, lo que determina el par sin ordenar.

Partimos de $A_{j,0}=A_{0,s}=\{0\}$ para $j,s\ge0$. Para $j,s\ge1$ definimos

$$
 A_{j,s}=A_{j-1,s}\ \cup\ (U_j+Q_j A_{j-1,s-1}).
$$

El cero se elimina de la unión final $A=(\bigcup_j A_{j,r})\setminus\{0\}$. Por inducción todos los elementos de $A_{j,s}$ son menores que $\prod_{i\le j}Q_i$, incluido el caso del producto vacío igual a uno. En particular el máximo anterior es menor o igual que $Q_j^{1/3}$, por la suma de la serie geométrica de exponentes. Cada selección de índices $S$ de tamaño a lo sumo $r$ aporta $\prod_{i\in S}|U_i|$ enteros distintos menores que $\prod_{i\in S} Q_i$ mediante la misma recursión, omitiendo los índices ausentes. La inyectividad se obtiene al recuperar la última cifra elegida por reducción módulo el mayor $Q_i$ de la selección. Esto prueba el recuento.

Comprobemos el tope por inducción en $j$. Módulo $Q_j$ las sumas antiguas tienen representantes en $[0,2Q_j^{1/3}]$, las mixtas en $[Q_j/3,3Q_j/8+Q_j^{1/3}]$ y las de dos puntos del bloque nuevo en $[2Q_j/3,3Q_j/4]$. Estos intervalos son disjuntos y no hay acarreo de los residuos. En una suma mixta el residuo identifica el elemento de $U_j$ porque su separación supera el máximo antiguo. El residuo determina entonces el sumando antiguo y por resta el otro.

Para dos elementos nuevos se conoce el par sin ordenar de cifras de $U_j$ y la suma de las cifras altas de $A_{j-1,s-1}$. Para $s=1$ estas últimas son ambas cero y la suma es única. Para $s\ge2$ hay a lo sumo $2^{s-2}$ pares altos por inducción y dos maneras de emparejar cada uno con el par bajo. La cota es $2^{s-1}$. Toda violación en la unión se manifestaría en alguna etapa finita. Además, seleccionando $r$ índices y dos valores distintos en cada una de sus cifras, las parejas opuestas de las $2^r$ tuplas dan $2^{r-1}$ representaciones de una misma suma. El tope es exacto para el conjunto construido antes de engrosarlo.

## Cómo engrosar un conjunto separado

Si $a\in A$ aparece en el bloque $j$ entonces $a\le Q_j^{4/3}$ y su distancia a cualquier otro elemento es $\gg\sqrt{Q_j}\gg a^{3/8}$. En efecto, dos copias distintas de $U_j$ dentro de ese bloque distan al menos $Q_j/2$ y los demás bloques están separados por el límite para el máximo anterior.

Sea en general $A$ un $B_2[h]$ con distancia de cada $a$ a los demás al menos $c a^\delta$, donde $0<\delta<1$. Elegimos $B$ incluyendo cada entero positivo $b$ independientemente con probabilidad $b^{-1/2-\epsilon}$. Casi seguramente $B(x)\gg_\epsilon x^{1/2-\epsilon}$ para todo $x$ grande. En las potencias de dos basta aplicar Chebyshev usando que la varianza no supera la esperanza, de orden $x^{1/2-\epsilon}$, y sumar la serie de probabilidades por Borel y Cantelli. Se interpola por monotonía.

Para $a+b=n$ hay a lo sumo una posibilidad con $b<c' n^\delta$ para $c'$ suficientemente pequeño y $n$ grande, por la separación en $[n/2,n]$. En los restantes términos, para $D\le b<2D$ hay $O_h(\sqrt D)$ candidatos, pues las sumas de dos elementos de $A$ en un intervalo de longitud $D$ ocupan a lo sumo $2D+1$ posiciones con multiplicidad a lo sumo $h$. Por suma sobre bandas que duplican su inicio a partir de $c'n^\delta$, el número esperado de pares con $b$ grande es $O_{h,c,\epsilon}(n^{-\delta\epsilon})$. Para una suma fija intervienen monedas distintas. La probabilidad de al menos $k$ éxitos es a lo sumo la potencia $k$ de la esperanza dividida por $k!$, sumando sobre subconjuntos de tamaño $k$.

También las representaciones internas sin ordenar de $n$ por $B$ con sumandos distintos usan parejas disjuntas de monedas. Su esperanza es

$$
 \sum_{1\le b<n/2} b^{-1/2-\epsilon}(n-b)^{-1/2-\epsilon}
 \ll_\epsilon n^{-2\epsilon}.
$$

La diagonal añade a lo sumo una. Fijado $k>1/(\delta\epsilon)$ entero, ambas colas son sumables. Con probabilidad uno quedan menos de $k$ pares mixtos de término grande y menos de $k$ pares internos no diagonales para cada $n$ suficientemente grande. Eliminando de $B$ un prefijo finito que cubra todos los $n$ excepcionales, $A\cup B$ es $B_2[h+2k]$. Los posibles solapamientos de los dos conjuntos solo reducen el recuento respecto a sumar los tres topes. Aplicamos esto con $\delta=3/8$ y $h=2^{r-1}$.

## Por qué iterar sin límite presenta dificultades

Sean $s$ grupos de cifras con conjuntos de opciones de tamaños $m_1,\ldots,m_s$. Supongamos que codificamos las tuplas inyectivamente por una suma de contribuciones de cada grupo y usamos una fracción $\rho$ de las tuplas. Si la imagen es $B_2[h]$ con $h<2^{s-1}$, entonces

$$
 \rho^{2^s}\le\sum_{i=1}^s m_i^{-1}.
$$

En efecto elegimos dos valores independientes uniformes en cada grupo. La probabilidad de que las $2^s$ esquinas estén todas presentes es al menos $\rho^{2^s}$. Para comprobarlo fijamos los pares de los primeros $s-1$ grupos. La probabilidad condicionada es el cuadrado de la probabilidad de éxito con un solo valor de la última coordenada. Aplicamos Jensen, después la inducción a las secciones de última coordenada fija y de nuevo Jensen a sus densidades. Para una coordenada hay igualdad. Si todos los pares elegidos fueran distintos dentro de cada grupo, las parejas opuestas darían $2^{s-1}$ representaciones de una misma suma. Por tanto el evento implica que en algún grupo se repitió valor y basta la cota de unión. Incluso si se añade una etiqueta de $L$ valores que contribuye por una traslación dependiente de la etiqueta, se aplica la cota a una fibra de densidad al menos $\rho/L$. Cuando se pueden formar $s$ grupos de tamaño al menos una potencia positiva de la escala, una etiqueta de tamaño subpolinómico no permite densidad relativa subpolinómica inversa en ese modelo. El argumento no cubre cambios arbitrarios de la codificación.
