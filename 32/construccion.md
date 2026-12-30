# Erdős 32 · Constantes y límites de la selección independiente

Escribimos $\mathbb P$ para los primos, $B(x)=|B\cap[1,x]|$ y $r_B(n)=|\{b\in B:n-b\in\mathbb P\}|$. Todos los logaritmos son naturales.

**Teorema 1.** Existe $B\subset\mathbb N$ tal que

$$
 B(x)\sim\frac{36}{35}(\log x)^2,\qquad
 r_B(n)\ge1\quad\text{para todo }n\text{ suficientemente grande}.
$$

De hecho, dada cualquier función $g(n)\ge1$ con $g(n)=o(\log n)$, se puede exigir $r_B(n)\ge g(n)$ para todo $n$ suficientemente grande. Bajo la hipótesis de Lindelöf para $\zeta$, el mismo resultado vale con constante $1$.

La pregunta de si se puede conseguir $B(x)=o((\log x)^2)$ sigue abierta en este argumento. La constante $36/35$ procede de las estimaciones incondicionales de intervalos excepcionales que usamos. No se afirma que sea la mejor posible para los primos.

## 1. Antecedentes y estrategia

[Erdős, 1954, teorema 1 y lema, pp. 847–849](https://erdosproblems.ai/wiki/library/additive_bases/erdos_1954_results_additive_number_theory/theorem_1), obtuvo $B(x)\ll\log^2 x$ con una constante absoluta sin especificar. Su lema selecciona un bloque de desplazamientos de tamaño comparable a $N^{5/8}$ en valor, con $O(\log^2 N)$ elementos, para cubrir a la vez los objetivos entre $N^{5/8}$ y $N$. El [informe sobre el problema 32](https://erdosproblemaday.com/report/32) discute el coste de cubrir por separado cada intervalo diádico. El [corolario 1 de Kolountzakis, que se deduce de su teorema 2](https://eigen-space.org/ps/except.pdf#page=3), construye conjuntos de crecimiento equivalente al de los primos para los que todo complemento tiene $\liminf B(x)/\log^2 x\ge1$. Ese resultado se refiere a otros conjuntos de sumandos.

[Erdős, 1956, sección 4, página 133](https://users.renyi.hu/~p_erdos/1956-17.pdf#page=7) ya empleó una muestra independiente con probabilidades proporcionales a $(\log b)/b$ y el lema de Borel y Cantelli. Aquí cuantificamos la constante con una estratificación de los intervalos excepcionales y estudiamos en las secciones 5 y 6 el fallo de las muestras demasiado delgadas. La contribución al número esperado de representaciones de $n\asymp X$ por desplazamientos entre $X^\theta$ y $X$ será al menos $(C(1-\theta^2)-o(1))\log X$, salvo en un conjunto excepcional. La clave es comparar el ahorro necesario con el tamaño de ese conjunto en cada escala. Usar solo la estimación para todos los intervalos de [Guth y Maynard](https://arxiv.org/abs/2405.20552), con exponente $17/30+\varepsilon$, daría por este método el umbral $1/(1-(17/30)^2)=900/611$. El uso de los objetivos excepcionales permite acercarse más a $1$.

## 2. Transferencia de la medida de excepciones al coste de cobertura

Para $0<\theta<1$ y $\delta>0$ sean

$$
 E_\delta(X,\theta)=
 \left\{x\in[X,2X]:
 \left|\sum_{x<j\le x+x^\theta}\Lambda(j)-x^\theta\right|
 \ge\delta x^\theta\right\},
$$

donde $\Lambda$ es la función de von Mangoldt y se mide $E_\delta$ por longitud. Usamos el exponente $\mu(\theta)$ de [Gafni y Tao, definición 1.1](https://arxiv.org/pdf/2505.24017#page=4), de modo que para $\delta,\varepsilon>0$ fijos se tiene $|E_\delta(X,\theta)|\ll_{\theta,\delta,\varepsilon}X^{\mu(\theta)+\varepsilon}$ si el exponente es finito. Si la medida admite cotas con cualquier exponente negativo, las estimaciones que siguen permiten tomar cualquiera de ellos.

Elegimos cada entero $b\ge2$ de manera independiente con probabilidad

$$
 q_b(C)=\min(1,2C\log b/b),\qquad C>0.
$$

Sea $L_C(n)=\sum_{b\ge2}q_b(C)\mathbf1_{\mathbb P}(n-b)$.

**Lema de transferencia.** Para $\theta$ fijo y cualquier $\varepsilon>0$, todos los enteros $X\le n<2X$, salvo $O_{\varepsilon,\theta,C}(X^{\mu(\theta)+\varepsilon})$ de ellos, satisfacen

$$
 L_C(n)\ \ge\ (C(1-\theta^2)-\varepsilon)\log X. \tag{1}
$$

Si el teorema de los números primos en intervalos de longitud $x^\theta$ vale para todo $x$ suficientemente grande, (1) no tiene excepciones para $X$ suficientemente grande.

**Prueba.** Fijemos $\eta,\tau,\delta>0$ pequeños, con $\theta+\eta<1-\eta$. Formamos bloques consecutivos $(Y,(1+\tau)Y]$ desde $Y=X^{\theta+\eta}$ con razón $1+\tau$ hasta $X^{1-\eta}$, omitiendo el bloque incompleto final. Para cada $n$ se asocia a cada bloque el intervalo

$$
 I_{n,Y}=[n-(1+\tau)Y,n-Y).
$$

Todos ellos están en $[X/2,2X]$ para $X$ grande. Sea $E=E_\delta(X/2,\theta)\cup E_\delta(X,\theta)$. Para cada bloque,

$$
 \sum_{X\le n<2X}|I_{n,Y}\cap E|\le(\tau Y+2)|E|.
$$

En efecto, cada punto de $E$ pertenece como mucho a $\tau Y+2$ intervalos de la suma. Descartamos los $n$ con $|I_{n,Y}\cap E|>\delta\tau Y$ en algún bloque. Su número es $O_{\delta,\tau}(|E|\log X)$, que da la excepción indicada usando $\varepsilon/2$ en la estimación de la medida.

Para cualquier $n$ restante integramos la suma de $\Lambda$ sobre los inicios $x\in I_{n,Y}\setminus E$, omitiendo además los últimos $(2X)^\theta+1$ del intervalo para garantizar que $(x,x+x^\theta]$ queda dentro de $I_{n,Y}$. Como $x^\theta=(1+o(1))n^\theta$ uniformemente y $X^\theta=o(Y)$, la integral es al menos

$$
 ((1-\delta)^2-o(1))\tau Y n^\theta .
$$

Cada entero de $I_{n,Y}$ aparece con una medida de inicios a lo sumo $n^\theta$. Las potencias $p^a$ con $a\ge2$ contribuyen $o(Y)$ a la suma de $\Lambda$ del bloque. En efecto, para cada exponente, dos potencias de enteros consecutivos en esta región distan $\gg\sqrt X$, y hay $O(\log X)$ exponentes posibles. El coste total es $O((1+Y/\sqrt X)\log^2 X)$. Por tanto el bloque da al menos $((1-\delta)^2-o(1))\tau Y/\log X$ desplazamientos $b$ con $n-b$ primo.

Cada uno tiene $q_b(C)\ge 2C\log Y/((1+\tau)Y)$ para $X$ grande. Sumando la progresión aritmética de los $\log Y$ se obtiene

$$
 \frac{L_C(n)}{\log X}\ge
 C((1-\delta)^2-o(1))
 \frac{\tau}{(1+\tau)\log(1+\tau)}
 ((1-\eta)^2-(\theta+\eta)^2).
$$

Basta elegir los tres parámetros suficientemente pequeños en función de $\varepsilon,\theta,C$. El argumento no requiere uniformidad en un continuo de exponentes.

## 3. Estratificación y paso a la constante límite

Supongamos que existe $K\ge1$ con

$$
 \mu(\theta)\le K(1-\theta^2)\quad(0<\theta\le\theta_0)
 \tag{2}
$$

y que el teorema de los números primos en intervalos de longitud $x^\theta$ vale para todos los inicios grandes cuando $\theta>\theta_0$, con $\theta_0<1$. Fijamos $C>K$. Elegimos una partición finita $0=t_0<t_1<\cdots<t_m<1$ con $t_m>\theta_0$ y tal que

$$
 C(1-t_j^2)>K(1-t_{j-1}^2)\qquad(1\le j\le m).
$$

Existe tomando el paso suficientemente pequeño y el extremo final fijo. En $[X,2X)$ clasificamos cada entero por el primer $j\ge1$ para el que vale (1) con $\theta=t_j$ y un $\varepsilon>0$ fijo mucho menor que las holguras anteriores. El último nivel siempre funciona. Para $j=1$ hay a lo sumo $X$ enteros cuando $X$ es diádico. Para $j>1$ con $t_{j-1}>\theta_0$ la clase es vacía para $X$ grande. En las demás clases con $j>1$, por el fallo en $j-1$, hay a lo sumo $O(X^{K(1-t_{j-1}^2)+\varepsilon})$ enteros, cota válida también en $j=1$.

Por independencia, para cada $u>0$,

$$
 \Pr(r_B(n)<g(n))
 \le \exp\{u g(n)-(1-e^{-u})L_C(n)\}.
$$

Tomando $u$ fijo suficientemente grande y usando $g(n)=o(\log n)$, la suma de las probabilidades en $[X,2X)$ es $O(X^{-\kappa})$ para algún $\kappa>0$. Es sumable sobre $X=2^\ell$. En particular solo hay finitos fallos casi seguramente.

Para obtener $K$ sin incremento fijo ponemos $C_j=K+1/j$. Elegimos enteros $M_j$ estrictamente crecientes de modo que en el modelo de parámetro constante $C_j$ la suma de probabilidades de fallo para $n\ge M_j$ sea menor que $2^{-j}$. Ahora elegimos los $b$ de modo independiente con probabilidades $q_b(C_j)$ cuando $M_j\le b<M_{j+1}$, y $q_b(C_1)$ antes de $M_1$. Si $M_j\le n<M_{j+1}$ todos los desplazamientos que sirven a $n$ se seleccionan con probabilidad al menos $q_b(C_j)$. Por acoplamiento, la suma de probabilidades de fallo sigue siendo finita. El primer lema de Borel–Cantelli da la cobertura solicitada.

La esperanza de $B(x)$ es $(K+o(1))\log^2 x$ por sumación de las probabilidades. Su varianza es a lo sumo la esperanza. Chebyshev y Borel–Cantelli en $x=2^\ell$ y después la monotonía entre puntos consecutivos dan $B(x)\sim K\log^2 x$ casi seguramente.

## 4. Comprobación de la constante $36/35$

Usamos [Gafni y Tao, teoremas 1.1 y 1.3](https://arxiv.org/pdf/2505.24017#page=6), con $\theta_0=17/30$. Para $0<\theta\le2/15$ se tiene la cota trivial $\mu(\theta)\le1\le(36/35)(1-\theta^2)$. Para $2/15\le\theta\le17/30$ su teorema 1.3 acota $\mu(\theta)$ por el máximo de $1-\theta$ y

$$
 \inf_{\epsilon>0}\ \sup_{\substack{1/2<s<1\\A(s)\ge1/(1-\theta)-\epsilon}}
 \min\bigl\{(1-\theta)(1-s)A(s)+2s-1,\,
 (1-\theta)(1-s)A^*(s)+4s-3\bigr\}.
$$

Aquí $A(s)$ y $A^*(s)$ son los exponentes de densidad y energía aditiva de ceros normalizados como en ese trabajo. Usamos los siguientes mayorantes, que denotamos por $a=A_0/B_0$ y $b=D/E$ respectivamente.

| Intervalo de $s$ | $a(s)$ | $b(s)$ |
|---|---|---|
| $[1/2,7/10]$ | $30/13$ | $61/10$ |
| $[7/10,3/4]$ | $15/(3+5s)$ | $61/10$ |
| $[3/4,4/5]$ | $15/(3+5s)$ | $12/(4s-1)$ |
| $[4/5,7/8]$ | $3/(2s)$ | $12/(4s-1)$ |
| $[7/8,1]$ | $3/(10s-7)$ | $12/(4s-1)$ |

Para $a$ véanse [ANTEDB, teoremas 11.16 y 11.20 y corolario 11.31](https://teorth.github.io/expdb/blueprint/zero-density-chapter.html), además de la [tabla 1 de Gafni y Tao](https://arxiv.org/pdf/2505.24017#page=3). Para $b$ basta [Heath-Brown, recogido en el teorema 12.6 de ANTEDB](https://teorth.github.io/expdb/blueprint/zero-density-energy-chapter.html). Sus dos expresiones para $s\le3/4$ son a lo sumo $61/10$, como se comprueba al multiplicar por los denominadores y completar cuadrados.

En cada intervalo de la tabla basta comprobar la cota para

$$
 2/15\le\theta\le 1-1/a(s).
$$

En efecto, en la fórmula con $\epsilon$ se puede tomar una subsucesión de los valores de $s$ que se acerquen al supremo al hacer $\epsilon\to0$, todos en una misma fila y convergentes en su intervalo cerrado. La continuidad de los mayorantes de esa fila da la restricción anterior. En particular $s\le24/25$.

Sea $M_2=(1-\theta)(1-s)a+2s-1$, $M_4=(1-\theta)(1-s)b+4s-3$. Comprobamos $35\min(M_2,M_4)\le36(1-\theta^2)$. La diferencia entre el lado derecho y el izquierdo es cóncava en $\theta$ en cada tramo donde la rama del mínimo es fija. En el extremo $2/15$ basta $M_2\le1$ por $a\le30/13$. Los otros puntos que comprobar son el extremo $1-1/a$ y, si pertenece al intervalo, el cruce $1-2/(b-a)$. Para $s>25/28$ se tiene $b>3a$, por lo que el cruce queda más allá del extremo.

Para abreviar, escribimos $A=A_0$, $B=B_0$, $R=DB-AE$. En el extremo basta usar $M_4$ para $s\le25/28$ y $M_2$ después. Al eliminar los denominadores positivos se obtiene la condición $P(s)\ge0$, donde

$$
 P(s)=
 \begin{cases}
 36(2AB-B^2)E-35((4s-3)A^2E+(1-s)DAB),&s\le25/28,\\
 36(2AB-B^2)-35sA^2,&s\ge25/28 .
 \end{cases}
$$

Para el cruce la condición es $Q(s)\ge0$, donde

$$
 Q(s)=144BE(R-BE)-35((2s-1)R^2+2(1-s)AER).
$$

Se da un certificado elemental de los signos. Para cada intervalo $[l,r]$ sustituimos $s=(l+rz)/(1+z)$, con $z\ge0$. Las columnas contienen los coeficientes en orden creciente de $(1+z)^3 P(s)$ y $(1+z)^4 Q(s)$, respectivamente, escalados por una constante positiva hasta enteros coprimos. Cada signo es no negativo. El extremo $r$ se obtiene por continuidad. El archivo [construccion.py](construccion.py) reproduce las operaciones con racionales.

| $[l,r]$ | $P$ | $Q$ |
|---|---|---|
| $[1/2,7/10]$ | 719, 1639, 1121, 201 | 809430, 2571677, 2858451, 1239591, 143387 |
| $[7/10,3/4]$ | 8844, 19904, 13679, 2619 | 2294192, 7516980, 8242636, 3085053, 65205 |
| $[3/4,4/5]$ | 1485, 4476, 4028, 1036 | 3375, 13320, 20907, 15206, 4242 |
| $[4/5,7/8]$ | 584, 1600, 1025, 0 | 28964, 112970, 162300, 100250, 21875 |
| $[7/8,25/28]$ | 0, 931, 2072, 1116 | 84035, 321048, 433062, 236250, 40176 |
| $[25/28,24/25]$ | 775, 19010, 26859, 8624 | No se necesita |

Esto prueba (2). El cociente del mayorante por $1-\theta^2$ llega a $36/35$ en $s=7/8$, $\theta=5/12$, donde $M_4=17/20$. Una mejora por esta vía requeriría refinar los datos o aprovechar más información sobre los distintos niveles excepcionales.

Finalmente, bajo Lindelöf, [Gafni y Tao, sección 3](https://arxiv.org/pdf/2505.24017#page=13), dan $\theta_0=1/2$ y $\mu(\theta)\le1-\theta/2\le1-\theta^2$ en $0<\theta\le1/2$. La sección 3 de esta nota da entonces el resultado con $K=1$. La prueba de $36/35$ no usa esta hipótesis.

## 5. Una barrera casi segura para las muestras independientes

**Teorema 2.** Sean $q_b\in[0,1]$ probabilidades deterministas con $q_b\le D(\log b)/b$ para $b$ suficientemente grande, donde $D$ es una constante. Elegimos los $b$ independientemente con esas probabilidades. Si

$$
 c=\liminf_{x\to\infty}\frac{\sum_{b\le x}q_b}{\log^2 x}<1,
$$

entonces, casi seguramente, para todo $\varepsilon>0$ existen infinitos enteros $X$ tales que

$$
 \#\{X\le n<2X:r_B(n)=0\}\ge X^{1-c-\varepsilon}. \tag{3}
$$

En particular, la muestra de las secciones 2 y 3 con parámetro fijo $C<1$ falla casi seguramente, incluso reutilizando todas las elecciones anteriores. El resultado permite probabilidades irregulares dentro de la envolvente indicada. El suceso de probabilidad uno es para cada perfil determinista fijado de antemano. Trata de los resultados típicos de este procedimiento. No excluye elecciones excepcionales, probabilidades concentradas fuera de la envolvente o una construcción que coordine las elecciones.

La dificultad de pasar de una esperanza grande de huecos a (3) está en que dos objetivos $n,m$ pueden compartir muchos desplazamientos útiles. La prueba acota un momento exponencial de ese solapamiento. Las estimaciones auxiliares se dan con sus dependencias en el orden del momento.

### 5.1. Criba de tuplas y un factor aritmético

Definimos $S(0)=0$ y, para entero $h\ne0$,

$$
 S(h)=\prod_{p\mid h}(1-1/p)^{-1}.
$$

Si $I$ es un intervalo de longitud $U$ grande, $1\le k\le(\log\log U)^3$ y $b_1,\ldots,b_k$ son enteros distintos, se tiene con una constante absoluta $C_0$

$$
 \#\{t\in I\cap\mathbb Z:t+b_i\in\mathbb P\ (1\le i\le k)\}
 \le U\left(\frac{C_0 k^2}{\log U}\right)^k
       \prod_{i<j} S(b_i-b_j)^k . \tag{4}
$$

Para comprobar la uniformidad, sean $R=U^{1/10}$, $z=U^{1/(100k)}$ y $P$ el producto de los primos $2k<p\le z$ que no dividen ninguna diferencia de los $b_i$. Cada uno excluye $k$ residuos distintos. Para $d\mid P$ el número de enteros en los residuos excluidos simultáneamente para cada primo de $d$ es $U k^{\omega(d)}/d+O(k^{\omega(d)})$, donde $\omega(d)$ cuenta los primos distintos de $d$. La [criba superior de Selberg, teorema 30 en las notas de Tao](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/), da para los supervivientes la cota

$$
 \frac{U}{G}+O(R^6),\qquad
 G=\sum_{\substack{d\mid P\\d\le R}}\prod_{p\mid d}\frac{k}{p-k}.
$$

En efecto, la suma de errores se acota por una constante absoluta por $\sum_{d\mid P,\ d\le R^2}3^{\omega(d)}k^{\omega(d)}\le\sum_{d\le R^2}d^2$. Para contar todos los valores primos se añaden a lo sumo $kz$ enteros por los casos $t+b_i\le z$ con $t+b_i$ primo.

Si incluimos cada $p\mid P$ con probabilidad $k/p$ independientemente, el logaritmo del producto elegido tiene media $\le k(\log z+O(1))$ por el primer teorema de Mertens. Para $U$ grande esto es menor que $(\log R)/2$. Por Markov la probabilidad de producto $\le R$ es al menos $1/2$. Al expandir la distribución, resulta

$$
 G\ge\tfrac12\prod_{p\mid P}(1-k/p)^{-1}.
$$

Usamos $1-k/p\le(1-1/p)^k$ para $p\mid P$. Por el producto de Mertens, los primos hasta $z$ dan un factor $\ll1/\log z$, y retirar los de hasta $2k$ cuesta $O(\log(2k))$, antes de elevar a $k$. El coste restante es a lo sumo $\prod_{i<j}S(b_i-b_j)$. Como $\log z=(\log U)/(100k)$, esto prueba (4), absorbiendo los errores $R^6+kz=O(U^{3/5})$ en su lado derecho, que es al menos $U^{1-o(1)}$.

Para dos enteros aleatorios independientes $T,T'$ con la misma distribución no creciente en un intervalo finito de enteros, se tiene

$$
 \mathbb E S(T-T')^q\le (C_1\log(q+2))^q\qquad(q\ge1) \tag{5}
$$

con $C_1$ absoluto. En efecto, $\Pr(T\ne T',\,d\mid T-T')\le 2/d$. Una vez fijado $T=t$, la masa de $T'$ en $t+d,t+2d,\ldots$ es a lo sumo $1/d$, sumando cada tramo de $d$ enteros inmediatamente anterior e incluido su extremo derecho. Se usa después simetría. Expandiendo el producto que define $S^q$ y omitiendo $T=T'$, la esperanza es a lo sumo

$$
 2\prod_p\left(1+\frac{(1-1/p)^{-q}-1}{p}\right).
$$

Hasta $p\le 2q$ cada factor está acotado por $(1-1/p)^{-q}$. Los restantes tienen logaritmo $O(q/p^2)$, lo que prueba (5). En consecuencia, con constantes absolutas positivas,

$$
 \Pr(S(T-T')\ge s)\le C_2\exp(-c_2\exp(c_2s))\qquad(s\ge1). \tag{6}
$$

Basta tomar $q=\lfloor\exp(c_3s)\rfloor$ con $c_3$ suficientemente pequeño en Markov para $s$ grande y ajustar las constantes para los demás valores.

### 5.2. Momento exponencial del solapamiento

Sean $X$ entero grande, $L=\log(2X)$, $Y=\exp(L^{1/3})$. Para cualesquiera pesos $0\le w_b\le D'\log b/b$ en $Y<b\le2X$ definimos

$$
 V(n,m)=\sum_{Y<b\le2X} w_b
           \mathbf1_{\mathbb P}(n-b)\mathbf1_{\mathbb P}(m-b).
$$

Se cumple uniformemente

$$
 \sum_{\substack{X\le n,m<2X\\n\ne m}}e^{V(n,m)}\ll_{D'} X^2. \tag{7}
$$

Para probarlo tomamos $n,m$ independientes uniformes en los enteros de $[X,2X)$. Podemos suponer $D'>0$. Para cada $j\ge0$ con $u_j=L2^{-j}>\log Y$ sea

$$
 J_j=(\exp(u_j/2),\exp(u_j)],\quad
 v_b=D'\log b/b,\quad
 W_j=\sum_{b\in J_j}v_b\mathbf1_{\mathbb P}(n-b)\mathbf1_{\mathbb P}(m-b).
$$

Hemos ampliado el último bloque si es preciso, por lo que $V\le\sum_j W_j$. Para $n\ne m$ la cota de pares de (4) da

$$
 W_j\le C_4 S(n-m)^2. \tag{8}
$$

En efecto, se cubre $J_j$ por $O(u_j)$ intervalos diádicos $(U,2U]$ con $\log U\asymp u_j$. Se aplica (4) con $k=2$ y variable $t=-b$ en cada uno. Multiplicando por el máximo peso, cada contribución es $O_{D'}(S(n-m)^2/u_j)$.

Por otra parte, para $1\le k\le(\log L)^3/2$ entero,

$$
 \mathbb E W_j^k\le \exp(C_5 k^4)\,4^{-jk}. \tag{9}
$$

Las constantes de aquí en adelante pueden depender de $D'$. Sea $M_j=\sum_{b\in J_j}v_b\asymp_{D'} u_j^2$. Al expandir la potencia, las tuplas con alguna repetición tienen peso total a lo sumo $\binom{k}{2}M_j^{k-1}\max_{b\in J_j}v_b$. Es $O_{D'}(\exp(-L^{1/3}/4))$ uniformemente, pues $u_j>L^{1/3}$ y $k\le(\log L)^3/2$. Este error es $o(4^{-jk})$.

Para las tuplas distintas aplicamos (4) en $[X,2X)$ a $n$ y a $m$ por separado. El rango de $k$ está incluido en el de (4) para $U=X$ grande. Tomando $T_1,\ldots,T_k$ independientes con masas $v_b/M_j$ en $J_j$, obtenemos la cota

$$
 M_j^k\left(\frac{C_0 k^2}{\log X}\right)^{2k}
 \mathbb E\prod_{a<b}S(T_a-T_b)^{2k}.
$$

Para $k\ge2$ usamos Hölder con $h=\binom{k}{2}$ factores y (5) con $q=2kh$. La esperanza es a lo sumo $(C_1\log(2kh+2))^{2kh}\le\exp(O(k^4))$. Para $k=1$ es uno. Dado que $M_j\ll_{D'}L^2 4^{-j}$, se obtiene (9).

Sea $J$ el mayor índice $j$ con $W_j>2^{-j}$, o cero si no hay ninguno. Por (9) y Markov, para entero $a\ge1$,

$$
 \Pr(J\ge a)\le 2\exp(C_5 k^4)2^{-ak}.
$$

Por (8), fuera de la diagonal,

$$
 V(n,m)\le 2+C_4 S(n-m)^2(J+1).
$$

Agrupamos los pares según el entero $s\ge1$ con $s\le S(n-m)<s+1$ y ponemos $A_s=C_4(s+1)^2$. Basta considerar $s=O(\log L)$, pues para $1\le|n-m|\le X$ el producto hasta $p\le L$ es $O(\log L)$ por Mertens, y el de los divisores primos mayores que $L$ es $O(1)$ al haber a lo sumo $L/\log L$ de ellos. Elegimos $k=\lceil(2A_s+1)/\log 2\rceil$, admisible en (9) para todo $s$ relevante si $X$ es suficientemente grande. Sumando la cota de la cola de $J$ se obtiene $\mathbb E e^{2A_s J}\le\exp(O_{D'}((s+1)^8))$. Por Cauchy,

$$
 \mathbb E\!\left[e^V\mathbf1_{\{s\le S(n-m)<s+1\}}\right]
 \le e^{2+A_s}\Pr(S(n-m)\ge s)^{1/2}
           (\mathbb E e^{2A_s J})^{1/2}.
$$

La suma sobre $s$ converge uniformemente por (6). Esto prueba (7).

### 5.3. Segundo momento de los huecos

Basta demostrar (3) para cada $0<\varepsilon<1-c$ fijo y tomar después una sucesión numerable que tienda a cero. Elegimos enteros $X$ arbitrariamente grandes con

$$
 \sum_{b\le2X}q_b\le(c+\varepsilon/8)\log^2 X.
$$

Existen por la definición de $c$, tomando $X=\lfloor x/2\rfloor$ en una subsucesión adecuada. Mantenemos $L,Y$ de la sección anterior. Primero fijamos las elecciones hasta $Y$. Si hay a lo sumo $L^{5/6}$ desplazamientos elegidos hasta allí, cubren solo $o(X)$ objetivos de $[X,2X)$ por el teorema de los números primos.

En $Y<b\le2X$ ponemos $w_b=-\log(1-q_b)$. Se cumple $w_b\le2D\log b/b$ para $X$ grande y $w_b=(1+o(1))q_b$ uniformemente. La probabilidad $p_n$ de que $n$ permanezca descubierto por estos nuevos desplazamientos satisface

$$
 -\log p_n=\sum_{Y<b\le2X} w_b\mathbf1_{\mathbb P}(n-b).
$$

Cada $b$ aparece en esta suma para a lo sumo $(1+o(1))X/\log X$ objetivos. Esto se sigue de $\pi(t)=t/\log X+o(X/\log X)$ uniformemente en $0\le t\le2X$, separando $t\le X/\log^2 X$ y usando el teorema de los números primos en el resto. Así, la media de $-\log p_n$ es a lo sumo $(c+\varepsilon/4)\log X$ para $X$ grande. Por Markov, el conjunto $T$ de objetivos sin cubrir hasta $Y$ y con $p_n\ge X^{-c-\varepsilon/2}$ tiene tamaño $\gg_{\varepsilon,c}X$.

Sea $Z=\sum_{n\in T}\mathbf1_{\{r_B(n)=0\}}/p_n$. Condicionando en las elecciones hasta $Y$, la media es $|T|$. Para dos objetivos distintos de $T$ la probabilidad de fallo conjunto es $p_np_m e^{V(n,m)}$, pues los desplazamientos compartidos se deben contar una sola vez. Por (7),

$$
 \mathbb E Z^2\le X^{1+c+\varepsilon/2}
       +\sum_{\substack{n,m\in T\\ n\ne m}}e^{V(n,m)}
 \ll_D X^2.
$$

Por Cauchy, la probabilidad condicional de $Z\ge |T|/2$ es al menos una constante positiva independiente de $X$ y de todas las elecciones anteriores que cumplan el límite $L^{5/6}$. En ese suceso hay al menos $(|T|/2)X^{-c-\varepsilon/2}\ge X^{1-c-\varepsilon}$ huecos para $X$ grande.

Para concluir, elegimos las escalas anteriores $X_j$ tan separadas que $Y_{j+1}>2X_j$ y $\sum_j L_j^{-1/6}<\infty$. La esperanza de $B(Y_j)$ es $O_D(L_j^{2/3})$, por lo que casi seguramente solo hay finitos índices con $B(Y_j)>L_j^{5/6}$. En cada índice llamemos éxito a que se cumpla (3) en esa escala o que falle el límite de $B(Y_j)$. La probabilidad de éxito condicionada en las elecciones hasta $Y_j$ es al menos una constante $\alpha>0$ para todo $j$ grande. Todos los éxitos anteriores se conocen entonces. Por iteración la probabilidad de $r$ fallos seguidos desde un índice grande es a lo sumo $(1-\alpha)^r$. Casi seguramente hay infinitos éxitos, y solo finitos debidos al exceso de $B(Y_j)$. Esto prueba (3).

## 6. Huecos con probabilidad tendente a uno

**Corolario.** Bajo la misma hipótesis de independencia y la misma cota superior para $q_b$ del teorema 2, supongamos que $Q(x)=\sum_{b\le x}q_b=o(\log^2 x)$. Entonces para cada $0<\varepsilon<1$ se tiene

$$
 \Pr\!\left(\#\{X\le n<2X:r_B(n)=0\}\ge X^{1-\varepsilon}\right)
 \longrightarrow1
$$

al tender $X$ a infinito por todos los enteros.

**Prueba.** Retomamos la sección 5.3 con $c=0$. En cada escala, la probabilidad de $B(Y)>L^{5/6}$ es $O_D(L^{-1/6})$ por Markov. En el caso complementario $|T|=(1-o(1))X$, pues la media de $-\log p_n$ es ahora $o(\log X)$. Para dos enteros $n,m$ independientes uniformes en $[X,2X)$, el recuento de primos de la sección 5.3 da

$$
 \mathbb E_{n,m}V(n,m)\ll Q(2X)/\log^2 X=o(1).
$$

Por (7) aplicada a $2w_b$ se tiene $\mathbb E_{n,m}[\mathbf1_{\{n\ne m\}}e^{2V}]=O_D(1)$. Luego

$$
 \mathbb E_{n,m}[\mathbf1_{\{n\ne m\}}(e^V-1)]=o(1).
$$

En efecto, para $V\le\delta$ el integrando es a lo sumo $e^\delta-1$, y para $V>\delta$ la contribución es $O_D(\Pr(V>\delta)^{1/2})$ por Cauchy. Basta tomar primero $X\to\infty$ y después $\delta\to0$.

Así la suma de las covarianzas fuera de la diagonal en el segundo momento condicional de $Z$ es $o(X^2)$, uniformemente en las elecciones admitidas hasta $Y$. La diagonal cuesta a lo sumo $X^{1+\varepsilon/2}=o(X^2)$. Por Chebyshev, $Z\ge |T|/2$ con probabilidad tendente a uno. Como cada hueco contribuye a $Z$ a lo sumo $X^{\varepsilon/2}$, resulta la afirmación.
