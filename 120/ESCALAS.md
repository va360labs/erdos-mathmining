# Dilataciones excepcionales para la sucesión factorial y para huecos logarítmicos crecientes

**Valentín Ayesa** · Investigación asistida por OpenAI Codex (GPT-6) · 30 de diciembre de 2026

Resultado parcial para el [problema 120 de Erdős](https://erdosproblemaday.com/problem/120). La estimación concierne a la proyección sobre las dilataciones, incluidos todos los centros posibles.

## 1. Resultado

Para una sucesión $A=\{a_n:n\ge1\}$ de números reales positivos con límite cero y un compacto $E\subset[0,1]$ sea

$$
 D_E(A)=\{t\ne0:\ \exists x\in\mathbb R,\ x+tA\subset E\}.
$$

Un calibre $h$ es una función positiva no decreciente en $(0,1]$ que tiende a cero en cero. Usamos la medida de Hausdorff $\mathcal H^h$ con coste $h$ del diámetro. Como en [Kulkarni y Mora Cuéllar, §1](https://arxiv.org/abs/2611.15734), definimos

$$
 \Psi_h(S)=\sup_{0\le s\le S}\max(0,\ s+\log h(e^{-s})).
$$

Todos los logaritmos sin subíndice son naturales.

**Teorema.** Sean $\alpha,\beta\ge0$ y $C>0$ constantes fijas. Supongamos que para infinitos enteros $N$ suficientemente grandes se cumple, en todo el bloque $N\le n<2N$,

$$
 \log 2\ \le\ \log(a_n/a_{n+1})\ \le\
 W=C(\log N)^\alpha(\log\log N)^\beta,\qquad C>0. \tag{1}
$$

Para cada $\varepsilon>0$ y cada familia numerable de calibres $h$ que satisfacen

$$
 \Psi_h(S)=o\left(
 \frac{S\log\log S}{(\log S)^\alpha(\log\log S)^\beta}
 \right) \qquad(S\longrightarrow\infty), \tag{2}
$$

existe un mismo compacto $E\subset[0,1]$ de medida mayor que $1-\varepsilon$ tal que $\mathcal H^h(D_E(A))=0$ para todos los calibres de la familia.

En particular,

- Para $a_n=1/n!$ basta $\Psi_h(S)=o(S\log\log S/\log S)$. Esto incluye, por ejemplo, $h(u)=u\exp(S\sqrt{\log\log S}/\log S)$ con $S=\log(1/u)$ suficientemente grande.
- Para $a_n=\exp(-n\log\log n)$, tomando $n\ge3$, basta $\Psi_h(S)=o(S)$. En este caso (1) se sigue del teorema del valor medio.

Los ejemplos de fórmulas locales para calibres se prolongan por una constante fuera de un entorno pequeño de cero. La conclusión no dice que $D_E(A)$ sea vacío, ni que funcione el mismo compacto para una familia arbitraria no numerable.

El argumento usa el árbol de la prueba de OpenAI para sucesiones geométricas y las ventanas locales de Jiang y Xi. La diferencia que importa para la proyección es que **cada arista tiene una sola fase del centro**, independiente del número de puntos de la ventana. Las frecuencias aleatorias controlan los choques entre direcciones de consulta. Las hojas conservan las direcciones de entrada para que un choque posterior no haga coincidir dos pruebas ya separadas. El [apéndice sobre prefijos](PREFIJOS.md) demuestra que ciertos vetos de cifras dependientes de todo el prefijo no permiten alcanzar el calibre factorial $h(u)=u\exp(S/\ln S)$. Véanse también las [comparaciones y referencias](RESEARCH.md).

## 2. Parámetros de una etapa

Fijemos $0<p<1/8$ y un entero $T\ge2$. Trabajaremos simultáneamente con las dilataciones en $J_T=[-T,-1/T]\cup[1/T,T]$. En esta etapa todos los umbrales de tamaño pueden depender de $p,T,C,\alpha,\beta$. Elegimos $N$ de (1) y definimos

$$
 m=\lfloor(\log\log N)/4\rfloor,\quad
 d=\lceil 2^m\log(1/p)\rceil,\quad R=\lceil\sqrt N\rceil,\quad
 B=N^4,\qquad g=\lceil 10\log_2 N\rceil.
$$

Tomamos un árbol de altura $d$ con $m$ hijos por vértice interno. En cada uno hay además la posibilidad de detenerse por defecto, sin arista adicional. Hay $K=\sum_{l=1}^d m^l=N^{o(1)}$ aristas. En efecto $d=O_p((\log N)^{(\log 2)/4})$, por lo que $d\log(4m)=o(\log N)$.

Listamos en preorden las aristas con sus subárboles, del primer hijo al último. A partir de $N$, asignamos a cada arista $e$ una ventana consecutiva $[u_e,v_e]$ de índices. Dejamos $g$ índices libres entre ventanas consecutivas. Para una arista que sale de un nodo de altura $l$ usamos longitud

$$
 r_l=R(4m)^{l-1}.
$$

La extensión total de un subárbol de altura $l$, con huecos interiores, es a lo sumo $2m r_l$. En efecto, contando incluso un hueco tras cada ventana, la extensión queda acotada recursivamente por $s_0=0$ y $s_l=m(r_l+g+s_{l-1})$. Aquí $g\le r_l/2$ y $s_{l-1}\le r_l/2$. Así, el índice final $v^*_e$ de una arista junto con su subárbol cumple $v^*_e-u_e+1\le 2r_l$. Todo cabe en $[N,2N)$ porque $2m r_d=N^{1/2+o(1)}$.

## 3. Fases, selectores y centros

Para cada arista elegimos independientemente $\omega_e$ uniforme en $[1/a_{v_e},2/a_{v_e}]$. La dirección de consulta de $z$ en esa arista es

$$
 J_e(z)=\lfloor B\{\omega_e z\}\rfloor\in\{0,\ldots,B-1\}.
$$

En cada arista hay una tabla de $B$ bits independientes y equiprobables. Las tablas son independientes entre sí y de las frecuencias. El recorrido de $z$ en un vértice lee los bits en las direcciones $J_e(z)$ de las aristas de salida por orden y toma la primera con un uno. Si todos son cero se detiene allí por defecto. Al llegar a una hoja también se detiene.

En **cada** vértice hay otra tabla independiente de bits de probabilidad $p$ de valer uno, indexada por las listas de direcciones a lo largo de las aristas tomadas desde la raíz hasta ese vértice. Esto incluye la lista vacía en la raíz. Al detenerse se consulta el bit de la lista correspondiente. Llamamos $F$ al conjunto de puntos con bit final uno. Condicionalmente a las frecuencias y a los selectores, cada punto pertenece a $F$ con probabilidad $p$. Por tanto $\mathbb E|F\cap[0,1]|=p$.

Para un centro $x$ fijo, la probabilidad de llegar a una hoja sin detenerse antes por defecto es $(1-2^{-m})^d\le p$. Sea $L$ el conjunto de estos centros en $[0,1]$.

Diremos que $x\in[0,1]$ es estable si para cada arista $f$ que no sea la última, con $e$ la siguiente en preorden, se cumple

$$
 \operatorname{dist}(\omega_f x,B^{-1}\mathbb Z)>T\omega_f a_{u_e}.
$$

Sea $U$ el conjunto de centros inestables. La parte de $[0,1]$ excluida por $f$ mide a lo sumo $2T a_{u_e}(B\omega_f+2)$, contando fronteras interiores y las dos de los extremos. Para $N$ grande, $a_{v_f}<1$ y $a_{u_e}\le 2^{-g}a_{v_f}$. Se obtiene $|U|\le 8TKB2^{-g}=o(1)$ uniformemente en las frecuencias. Si $x$ es estable, para todo $t\in J_T$ y todo $n$ en una ventana posterior a $f$,

$$
 J_f(x+t a_n)=J_f(x). \tag{3}
$$

Al final de la etapa retiraremos de $[0,1]$ los puntos de $F$, $L$ y $U$, con una ampliación abierta pequeña. Si $x+tA$ está en el compacto definitivo, entonces también $x$ está en él por ser límite. Así podemos suponer que $x$ es estable y que se detiene por defecto en algún vértice interno $P$.

## 4. Lema de colisiones para una ventana

Fijemos un vértice interno $P$ de altura $l\ge1$, pongamos $r=r_l$ y dividamos cada componente de $J_T$ en intervalos cerrados de diámetro a lo sumo

$$
 \Delta_l=\exp(-3Wr).
$$

Bastan $4T/\Delta_l$ intervalos, elegidos antes de los sorteos. Sea $I$ uno de ellos y $t_0\in I$ fijo. Para cada arista $e$ que sale de $P$, para $n$ de su ventana y $f$ igual a $e$ o perteneciente a su subárbol se tiene

$$
 \omega_f a_n\Delta_l\le 2\exp(2Wr)\Delta_l\le B^{-1}. \tag{4}
$$

Usamos la cota superior de (1) y la extensión local de la sección 2.

Para cada $e$ de salida llamamos marcado a un índice $n$ de su ventana si para algún $b$ igual a cero o a $a_{n'}$ con $n'>n$ de la misma ventana se cumple

$$
 \|t_0\omega_e(a_n-b)\|_{\mathbb R/\mathbb Z}\le 3/B.
$$

Si hay menos de $r/2$ marcados, llamaremos buena a la arista. Para cada $t\in I$ y cualquier $x$, los índices no marcados tienen direcciones $J_e(x+t a_n)$ distintas entre sí y de $J_e(x)$. En efecto, coincidir en una celda exigiría distancia circular a lo sumo $1/B$ y el desplazamiento desde $t_0$ cambia la diferencia en a lo sumo $1/B$ por (4).

**Lema.** La probabilidad de que $e$ no sea buena es a lo sumo $\exp(-c_0 r)$ con $c_0>0$ absoluto, para $N$ suficientemente grande.

Pongamos $D=\lceil\log_2(4B)\rceil$. Si hay al menos $r/2$ marcados, eligiendo de izquierda a derecha y descartando tras cada elección las $D-1$ posiciones siguientes obtenemos al menos $k=\lfloor r/(2D)\rfloor$ índices a distancia mutua al menos $D$. Hay a lo sumo $(2r^2)^k$ maneras de fijar los $k$ índices y un testigo $b$ de cada uno.

Para esta elección, $\omega_e=V/a_{v_e}$ con $V$ uniforme en $[1,2]$. Los números $\lambda=|t_0|(a_n-b)/a_{v_e}$, listados por $n$ decreciente, satisfacen $\lambda_1\ge1/(2T)$ y $\lambda_{i+1}/\lambda_i\ge2^{D-1}\ge B$. Esto se debe a $a_n/2\le a_n-b\le a_n$.

Para estimar la medida de los $V$ con $\|\lambda_i V\|\le3/B$ para todos los $i$, en el primer paso bastan $\lambda_1+2$ intervalos de longitud $6/(B\lambda_1)$. Un intervalo de la etapa anterior se corta con a lo sumo $6\lambda_i/(B\lambda_{i-1})+2\le8\lambda_i/(B\lambda_{i-1})$ de los nuevos intervalos. Multiplicando y usando la longitud final, la medida es a lo sumo $(1+4T)(8/B)^k$. Al sumar sobre las elecciones da

$$
 (1+4T)(16r^2/B)^k\le e^{-c_0 r}.
$$

En la última desigualdad usamos $r\le N$, $B=N^4$, $D=O(\log N)$ y $r\ge\sqrt N$. Esto prueba el lema. Las frecuencias de las aristas de salida son independientes. Por ello, salvo con probabilidad a lo sumo $2^m\exp(-c_0 mr/2)$, hay al menos $m/2$ aristas buenas en $P$ para $I$.

## 5. Control simultáneo de todos los centros

Llamamos malo para $P$ a un intervalo $I$ de la sección 4 si existen $t\in I$ y $x\in[0,1]$ estable que se detiene por defecto en $P$ y satisface

$$
 x+t a_n\notin F\quad\text{para todos los índices de las ventanas de salida de }P.
$$

Probaremos que la probabilidad de este suceso es a lo sumo

$$
 \exp(-c p m r) \tag{5}
$$

con una constante absoluta $c>0$ para $N$ suficientemente grande. Es importante que la cuantificación en $x$ sea interior al suceso.

Fijamos las frecuencias y suponemos que al menos $m/2$ aristas son buenas. Un patrón de consulta consiste en las direcciones del centro en las aristas del camino a $P$ y, para cada $e$ de salida, las direcciones de los puntos $x+t a_n$ de su ventana en $e$ y en todas las aristas bajo $e$. Podemos incluir también todas las direcciones del centro.

Hay a lo sumo $\exp(O(K\log N))$ patrones. Para verlo, en cada arista $f$ sustituimos la fase del centro por una variable libre $z_f\in[0,1]$. Para esa arista basta considerar las etiquetas

$$
 \lfloor B\{z_f+t\omega_f a_n\}\rfloor
$$

para los $r$ índices de la ventana de su arista superior de salida de $P$, y la etiqueta del centro con desplazamiento cero. Para las demás aristas basta esta última. En el rectángulo $[0,1]\times I$ cada expresión cambia solo en a lo sumo $B+3$ rectas por (4). Las $O((r+1)B)$ rectas delimitan $O(((r+1)B)^2)$ caras contando las de dimensiones cero, uno y dos, e incluyendo los bordes del rectángulo. En cada cara relativamente abierta las etiquetas son constantes. Multiplicar estas cotas sobre las aristas solo aumenta el recuento, aunque libera tanto las fases como la dilatación entre aristas. En la unión de probabilidades podemos usar únicamente los patrones realizables, determinados por las frecuencias antes de leer tablas. Los sucesos son medibles. Por ejemplo, a frecuencias acotadas para esta etapa hay finitas opciones de partes enteras, y la existencia de $x,t$ con las desigualdades indicadas equivale a una proyección de un conjunto semialgebraico.

Fijemos un patrón realizable por un centro estable y una dilatación. Usamos los índices no marcados de las aristas buenas, en total al menos $mr/4$. Para cada uno de ellos, si el centro se detiene en $P$, el punto $y=x+t a_n$ sigue por (3) los mismos pasos hasta $P$ y rechaza las aristas de salida anteriores a $e$. Si el bit de $e$ en $J_e(y)$ es uno, el punto toma esa arista. A partir de ahí el patrón y los selectores determinan el vértice de parada y la lista para la consulta final. En el prefijo hasta $P$ se usan las direcciones del centro.

Los bits de entrada de los índices elegidos son independientes y equiprobables por la separación de la sección 4 y la independencia entre aristas. Para calcular la cota podemos ignorar la exigencia de que el centro se detenga en $P$ e imponer solo que cada bit de entrada igual a uno conduzca a un bit final cero, simulando en ese caso el recorrido desde el hijo de $e$ con el prefijo fijado. Es una condición necesaria para el suceso malo con ese patrón. Condicionados todos los selectores, las consultas finales así obtenidas son distintas. Salir por aristas diferentes lleva a subárboles disjuntos, y en una misma arista las listas recuerdan las distintas direcciones de entrada incluso si las consultas posteriores coinciden. Para $b$ bits de entrada iguales a uno la probabilidad condicional es $(1-p)^b$. Promediar sobre los selectores da una cota $(1-p/2)^{mr/4}$.

Finalmente, la probabilidad buscada es a lo sumo

$$
 2^m e^{-c_0 mr/2}+\exp(O(K\log N))(1-p/2)^{mr/4}.
$$

Como $K=N^{o(1)}$ y $r\ge\sqrt N$, obtenemos (5).

## 6. Coste y paso al compacto

Para un calibre $h$ de la familia, formamos la unión de las familias de intervalos malos al recorrer todos los vértices internos $P$ de altura $l=l(P)\ge1$. El coste total esperado de la cubierta está acotado por

$$
 \sum_{P}4T\exp\left(\Psi_h(3Wr_l)-c p m r_l\right). \tag{6}
$$

En efecto, cada intervalo cuesta a lo sumo $h(\Delta_l)$ y se usa (5). Uniformemente en $l$ se cumple $\log(3Wr_l)=(1/2+o(1))\log N$. Por (1) y (2) tenemos $\Psi_h(3Wr_l)=o(r_l\log\log N)=o(m r_l)$. Por tanto (6) tiende a cero, incluso sumando sobre todos los vértices. También tiende a cero el diámetro máximo. Estas afirmaciones valen simultáneamente para cualquier lista finita de los calibres.

En la etapa $j\ge1$ tomamos $T=j+1$ y $p=p_j$ con $0<p_j<1/8$ y $\sum_j 6p_j<\varepsilon$. Consideramos los primeros $j$ calibres de una enumeración, o todos si hay menos. Elegimos un $N$ admisible tan grande que $|U|\le p_j$, los diámetros sean menores que $2^{-j}$ y la suma de los costes esperados para esos calibres sea menor que $p_j 2^{-j}$. Por las esperanzas anteriores existe una realización tal que

$$
 |(F\cap [0,1])\cup L\cup U|+2^j\sum_h \text{coste de la cubierta para } h \le 4p_j,
$$

con la suma restringida a esa lista. Retiramos un abierto de medida menor que $5p_j$ que contenga esos puntos de $[0,1]$. Al quitar todos los abiertos de $[0,1]$ queda un compacto $E$ de la medida requerida.

Si $x+tA\subset E$, entonces $x\in E$. Para cada etapa con $t\in J_T$, ese centro estable se detiene por defecto en un vértice interno $P$. Los puntos de las ventanas correspondientes evitan $F$ porque están en $E$. En consecuencia $t$ pertenece a la cubierta de intervalos malos. Para cada $T_0\ge2$ fijo y para cada calibre de la familia, obtenemos así cubiertas de $D_E(A)\cap J_{T_0}$ de diámetro y coste tendentes a cero. La unión numerable en $T_0$ prueba el teorema.
