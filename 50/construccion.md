# Cadenas de primos con transiciones dependientes de la escala anterior

**Resultado parcial sobre [Erdős 50](https://erdosproblemaday.com/problem/50).** Sean $X_p$ independientes con $\Pr(X_p=1)=1/p$, $\Pr(X_p=0)=1-1/p$, y sea $\mu$ la ley de

$$
 S=\sum_p X_p w(p),\qquad w(x)=\log\frac{x}{x-1}.
$$

**Teorema.** Para todo compacto $K\subset(0,\infty)$ se cumple uniformemente para $t\in K$ y $h>0$ suficientemente pequeño

$$
 \mu((t,t+h))\ \gg_K\ \frac{h}{(\log(1/h))^{11/3}}. \tag{1}
$$

Por el cambio de variable $x=e^{-t}$, en cada compacto interior de $(0,1)$ los dos cocientes de diferencias de la función de distribución de $\varphi(n)/n$ son al menos una constante positiva por $(\log(1/h))^{-11/3}$. La cota tiende a cero y deja abierta la pregunta sobre la existencia de una derivada positiva finita.

La construcción parte de [Fabio Italiano, "A uniform logarithmic lower bound from pruned variable prime chains"](https://github.com/tanoy2k/erdos-50-partial-bounds/blob/v1.1.0/proofs/variable_prime_chain.md), que obtiene exponente 5. Se conservan su aproximación por residuos, la eliminación de candidatos que conducen a intervalos deficientes y el cálculo de las probabilidades finales. El [apéndice de la nota de Cassidy sobre renovación a dos pasos](https://github.com/eliottcassidy2000/math/blob/main/05-knowledge/results/erdos50_two_step_almost_all_prime_renewal_20261211.md#addendum-adapt-the-second-window-to-the-first-landing-exponent-453) ya adapta la segunda escala a la primera y obtiene exponente 4,53. Aquí guardamos **el cociente de las dos últimas escalas logarítmicas en cada transición**, sin reiniciar después de dos pasos, y empleamos cotas cuantitativas del conjunto excepcional. Si ese cociente es bajo se dispone de más candidatos y se puede exigir que el paso siguiente admita intervalos más cortos. Para cocientes altos se exige menos al paso siguiente. Una desigualdad matricial con pesos positivos equilibra las pérdidas. Las comprobaciones numéricas de la sección 2 se reproducen con [construccion.py](construccion.py).

## 1. Estimación para intervalos deficientes

Usamos [Gafni y Tao, "On the number of exceptional intervals to the prime number theorem in short intervals", versión 1](https://arxiv.org/pdf/2505.24017v1). Sus exponentes para el conjunto excepcional se denotarán por $\mu_{\rm GT}$ para distinguirlos de la medida $\mu$ de (1). Para $0<\tau\le 0.85001$ definimos

$$
 E(\tau)=
 \begin{cases}
 \max\{1/7+6\tau/5,\ 3\tau/2\},&\tau<1/2,\\
 \max\{\tau,\ 2/5+9\tau/13,\ 13/25+9\tau/17,\ 3/5+9\tau/22,\ \min(3\tau/2,7/10+3\tau/10)\},&\tau\ge1/2.
 \end{cases}
$$

Afirmamos que

$$
 \mu_{\rm GT}(1-\tau)\le E(\tau). \tag{2}
$$

Para $\tau<13/30$ se usa el [teorema 1.1(i) y la tabla 1](https://arxiv.org/pdf/2505.24017v1#page=3), con $A_0=30/13$. Para $13/30\le\tau<1/2$ basta el [lema 1.1(iii)](https://arxiv.org/pdf/2505.24017v1#page=5), exclusivamente en su rango $1-\tau>1/2$. En el tramo $13/30\le\tau\le19/42$ hay que comprobar

$$
 \frac{36\tau^2+24\tau-5}{3+36\tau}\le \frac17+\frac65\tau.
$$

Al multiplicar la diferencia por $35(3+36\tau)$ queda $252\tau^2-534\tau+190$, decreciente hasta $19/42$ y nulo allí. Los otros dos tramos del lema dan directamente los dos términos del máximo.

Para $1/2\le\tau\le0.85001$, aplicamos el [teorema 1.2, fórmula (1.9)](https://arxiv.org/pdf/2505.24017v1#page=6). Además del término $\tau$, se debe acotar

$$
 \tau(1-\sigma) A(\sigma)+2\sigma-1
$$

en $1/2<\sigma<1$ con $A(\sigma)\ge 1/\tau-\varepsilon$, haciendo tender $\varepsilon$ a cero por valores positivos. Estos mayorantes de $A(\sigma)$ se deducen de la [tabla 1 de Gafni y Tao](https://arxiv.org/pdf/2505.24017v1#page=3) por comparación de fracciones de denominador positivo.

| Rango de $\sigma$ | Mayorante |
|---|---:|
| $[1/2,7/10]$ | $3/(2-\sigma)$ |
| $[7/10,19/25]$ | $15/(3+5\sigma)$ |
| $[19/25,4/5]$ | $9/(8\sigma-2)$ |
| $[4/5,7/8]$ | $3/(2\sigma)$ |
| $[7/8,1)$ | $3/(10\sigma-7)$ |

En el tercer rango las cotas intermedias de la tabla son menores o iguales a $9/(8\sigma-2)$. En el último, basta comparar los tramos racionales hasta $\sigma=59/60$ y observar que en la familia final de la tabla, de parámetro $n\ge6$, el denominador de $3/[n(1-2(n-1)(1-\sigma))]$ es al menos $n-1$, mientras que $10\sigma-7\le3$.

El primer mayorante da una función creciente, ya que $2-3\tau/(2-\sigma)^2>0$. Los cuatro restantes dan funciones convexas, pues $(1-\sigma)/(b\sigma+c)$ tiene segunda derivada $2b(b+c)/(b\sigma+c)^3>0$ en estos casos. En los tres primeros tramos se puede ignorar la restricción inferior sobre $A$. Los extremos quedan acotados por los tres términos afines de la segunda línea de $E$ con ordenadas en el origen $2/5,13/25,3/5$. En el cuarto tramo el extremo derecho admisible es a lo sumo $\min(7/8,3\tau/2)$ en el límite. En el quinto es a lo sumo $7/10+3\tau/10$ y solo puede haber contribución si $\tau\ge7/12$. Las evaluaciones en los cortes activos dan $3\tau/2$ o $7/10+3\tau/10$, según sea $\tau\le7/12$ o $\tau\ge7/12$. En $\sigma=7/8$, cuando el extremo es admisible, se tiene $3/4+3\tau/14\le7/10+3\tau/10$. En $\sigma=4/5$ se tiene $3/5+3\tau/8\le3/5+9\tau/22$. La restricción relajada se justifica aplicando esos cortes primero con $\tau$ reemplazado por $1/(1/\tau-\varepsilon)$ en la admisibilidad de cada mayorante y pasando al límite por continuidad en cada tramo cerrado. Esto demuestra (2).

Fijamos de aquí en adelante

$$
 \eta=10^{-5},\qquad \epsilon=10^{-4},\qquad \Delta=10^{-4}.
$$

Sea $Z$ grande. Llamaremos deficiente a un intervalo $J=(a,a+H]$ con $a\asymp Z$, $a+H\ll Z$, cuando contiene menos de $(1-\epsilon)H/\log a$ primos. Fijado $\beta=1-\tau$ como en (2), para cualquier familia finita de intervalos deficientes disjuntos con $H\gg Z^{\beta+\eta}$ se tiene

$$
 \sum_J |J|\ll Z^{E(\tau)+\eta}. \tag{3}
$$

Para demostrarlo consideramos, en cada $J$, los inicios $x\ge a$ con $x+x^\beta\le a+H$. Su longitud total es $H-O(Z^\beta)$. Integramos en esos inicios la suma de von Mangoldt sobre $(x,x+x^\beta]$ dividida por $x^\beta$. Cada entero $n$ aporta como máximo $(1+o(1))\Lambda(n)$, pues los inicios que lo cuentan están a distancia $O(Z^\beta)$ de $n$, tienen medida a lo sumo $(1+o(1))n^\beta$ y satisfacen $x^\beta=(1+o(1))n^\beta$. Los primos aportan a lo sumo $(1-\epsilon+o(1))H$. Para las potencias de grado $k\ge2$ hay $O(1+H/\sqrt Z)$ enteros de esa forma por grado, por la separación entre potencias consecutivas a escala $Z$. Hay $O(\log Z)$ grados y $\Lambda(n)\ll\log Z$. Su aportación es $O((1+H/\sqrt Z)\log^2 Z)=o(H)$ incluso cuando $\beta<1/2$.

Por positividad, una proporción $\gg\epsilon$ de los inicios tiene suma normalizada menor que $1-\epsilon/2$. Estos conjuntos son disjuntos para distintos $J$. Se aplica (2) y la definición 1.1 de Gafni y Tao con tolerancia $\epsilon/2$ y holgura $\eta$ en un número acotado de escalas diádicas. Los exponentes $\beta$ usados abajo forman un conjunto finito, de modo que se pueden uniformizar las constantes.

## 2. Tipos y certificado de renovación

Para $i=2,\ldots,850$ escribimos

$$
 v_i=1+i/1000,\qquad J_i=[v_i-1/1000,v_i),\qquad
 E_i=E(v_i-1+\eta).
$$

La transición de $i$ a $j$ se permite si

$$
 v_i(E_j+v_j-1)\le 2-10^{-4}. \tag{4}
$$

Para cada $i$ los $j$ admisibles forman un segmento inicial no vacío, cuyo último índice es $m_i$. Ponemos $B_i=v_{m_i}$. El certificado comprueba

$$
 E_{m_i}+\eta<0.99,\qquad
 v_i(E_{m_i}+B_i-1+\eta)<2-1/20000. \tag{5}
$$

Además hay pesos positivos $f_i$ tales que

$$
 \sum_{j=2}^{m_i} f_j\int_{J_j} v^{5/3}\,dv\ \ge\ 1.002 f_i
 \qquad(2\le i\le850). \tag{6}
$$

Para comprobar (6) sin potencias aproximadas, sea $w_j=\lfloor10^9(v_j-1/1000)^{5/3}\rfloor$. La matriz entera $A$ tiene entrada $w_j$ si se permite la transición y cero si no. Tomamos $f=A^{12}\mathbf1$ y se verifica componente a componente $Af\ge1.002\cdot10^{12} f$. Como $\int_{J_j}v^{5/3}\,dv\ge w_j/10^{12}$, esto implica (6). Los $w_j$ se calculan por raíz cúbica entera del cociente entero de $10^{27}(1000+j-1)^5$ entre $1000^5$.

~~~text
python -I -B construccion.py
Tipos: 849
Transiciones: 512199
Mínimo y máximo de tipos admitidos: 425 849
Mayor exponente excepcional: 1285009/1300000
Cota inferior de renovación en millonésimas: 1004399
~~~

El mínimo de los cocientes $(Af)_i/(10^{12}f_i)$ es por tanto al menos $1.004399$. Solo se usará la cota más débil de (6).

## 3. Construcción de las cadenas

Fijamos $N=\log(1/h)$. Si la suma de los pesos ya elegidos deja un residuo positivo $d$ hasta el objetivo $t$, la escala actual es $s=-\log d$. Se trabajará con $s_0\le s\le N$, donde $s_0$ es una constante absoluta grande. El inverso de $w$ es

$$
 P(z)=(1-e^{-z})^{-1},\qquad -P'(z)=P(z)(P(z)-1)\sim z^{-2}\quad(z\downarrow0).
$$

El tipo $i$ del estado indica que el cociente entre $s$ y la escala anterior pertenecía a $J_i$. El primer estado se inicializa aparte.

* **Estado terminal.** Cuando $s\ge N/B_i$ se usa una sola ventana de primos con $d+h/4\le w(p)<d+h/2$. Es $(P(d+h/2),P(d+h/4)]$, de comienzo comparable a $e^s$ y longitud comparable a $h e^{2s}\ge e^{(2-B_i)s}$.
* **Estado recursivo.** Cuando $s<N/B_i$, para cada $2\le j\le m_i$ dividimos $sJ_j$ en $M(s)=\lceil s/(1000\Delta)\rceil$ intervalos semiabiertos de la misma longitud $L$, con $\Delta/2\le L\le\Delta$ para $s$ grande. En cada intervalo $[U,U+L)$ se eligen primos con nuevo residuo $z=d-w(p)>0$ y nueva escala $u=-\log z\in[U,U+L)$. El estado hijo es de tipo $j$. La ventana correspondiente es

$$
 (P(d-e^{-(U+L)}),P(d-e^{-U})].
$$

En el caso recursivo $X=e^s$ y $U\ge1.001s$. Como $e^{-U}/d=o(1)$, la ventana empieza en $(1+o(1))X$, y por integración de $-P'$ su longitud es

$$
 H=(1+o(1))X^2 e^{-U}(1-e^{-L}). \tag{7}
$$

En particular $H\gg X^{2-B_i}$. Todo hijo tiene $s<u<N$. Llamamos bueno a un estado si ninguna de las ventanas que le corresponden es deficiente en el sentido de la sección 1. La definición se refiere a los recuentos de primos antes de descartar hijos.

Para iniciar la construcción, desde una escala $s$ en un intervalo fijo $[s_0,s_1]$ se usa solo la ventana recursiva de (7) con $U=1.1005s$, $L=\Delta$, dentro del tipo $j=101$ para $s_0$ grande. Se supone $N$ suficientemente grande en función de $s_1$. La longitud de esa ventana es comparable a $X^{0.8995}$. Por el teorema 1.1(i) de Gafni y Tao con exponente $3/5$, esta ventana no es deficiente para $s$ suficientemente grande. En efecto, se puede subdividir en intervalos consecutivos de longitud $x^{3/5}$ a partir de su extremo izquierdo $x$, descartando al final un resto de tamaño $O(X^{3/5})$. Cada subintervalo tiene la asintótica de primos por el citado teorema y la estimación de las potencias de grado mayor de la sección 1.

## 4. Pérdida al descartar hijos

Fijemos una sola ventana recursiva de tipo de destino $j$, incluida la ventana de inicio. Escribamos $v=U/s$, $X=e^s$, $Z=e^U=X^v$. La longitud de la ventana es comparable a $X^{2-v}$. Probaremos que los enteros $p$ de esa ventana que producen un estado hijo no bueno son

$$
 O\big((1+s) X^{2-v-1/20000}\big). \tag{8}
$$

Para cada entero candidato el residuo $z=d-w(p)$ es comparable a $1/Z$. Los residuos de candidatos distintos están separados al menos por una constante por $X^{-2}$, pues $-w'(x)=1/[x(x-1)]$. Separamos los hijos terminales y los recursivos. En estos últimos el número $M(u)$ puede tomar un número acotado de valores porque $u$ varía en un intervalo de longitud a lo sumo $\Delta$. Fijamos ese número, un índice de transición admisible a partir de $j$ y una posición de subintervalo dentro de esa transición. Hay en total $O(1+s)$ elecciones de estos datos, que llamaremos etiquetas, contando una etiqueta adicional para los terminales.

Para una etiqueta recursiva el comienzo de la ventana que comprueba al hijo es $P(z-z^w)$ con exponente fijo $1.001\le w\le B_j$, correspondiente al extremo derecho del subintervalo en escala relativa. La derivada respecto a $z$ tiene módulo comparable a $Z^2$ porque $w z^{w-1}=o(1)$. Para la etiqueta terminal el comienzo es $P(z+h/2)$, también con derivada en módulo comparable a $Z^2$, pues $z\ge h$. Así, fijada la etiqueta, los comienzos están separados por al menos una constante por $Z^2/X^2$. Esta comparación se hace entre cualesquiera dos candidatos de la etiqueta, usando la misma fórmula en todo el segmento intermedio.

Para todos esos hijos los comienzos son comparables a $Z$ y las longitudes son al menos una constante por $Z^{2-B_j}$. En (3) elegimos el único exponente de prueba

$$
 \beta=2-B_j-\eta>0,\qquad E(1-\beta)=E_{m_j}.
$$

Entre las ventanas deficientes de la etiqueta, elegimos una familia disjunta recorriéndolas de mayor a menor longitud y aceptando cada una que no corte las ya elegidas. Cada ventana rechazada corta una elegida de longitud al menos igual a la suya. Para una elegida de longitud $H'$ los comienzos de todas las ventanas que se le asignen están en un intervalo de longitud a lo sumo $3H'$. Por la separación se le pueden asignar $O(1+H'X^2/Z^2)$ candidatos, incluida ella misma.

La suma de las longitudes elegidas es $O(Z^{E_{m_j}+\eta})$ por (3), y el número de elegidas se acota dividiendo esa cantidad por el mínimo de sus longitudes. El número de candidatos malos para esta etiqueta queda acotado por

$$
 O\left(Z^{E_{m_j}+\eta+B_j-2}
       +X^2 Z^{E_{m_j}+\eta-2}\right).
$$

Relativamente al tamaño $X^{2-v}$ de la ventana del padre, los dos exponentes en base $X$ son

$$
 v(E_{m_j}+\eta+B_j-1)-2,\qquad
 v(E_{m_j}+\eta-1).
$$

El primero es menor que $-1/20000$ porque $v\le v_j$ y vale (5). El segundo es menor que $-0.01$. La unión sobre todas las etiquetas demuestra (8). No se supone independencia entre las ventanas de padres e hijos.

Al dividir (8) por $H/\log X$ se obtiene $O((1+s)^2 e^{-s/20000})$. Por tanto, en cada ventana recursiva de un estado bueno, y también en la de inicio, al descartar todos los hijos no buenos conservamos al menos $(1-2\epsilon)H/\log a$ primos, con $a$ el extremo izquierdo de la ventana. La constante $s_0$ se elige de una vez para todas las estimaciones uniformes anteriores.

## 5. Renovación y probabilidades

Para un estado bueno de tipo $i$ y escala $s$, sea $W_N(s,i)$ la suma, sobre sus continuaciones admitidas hasta elegir un primo terminal, de los productos de $1/(p-1)$ de sus primos. Normalizamos por

$$
 F_N(s,i)=\frac{d}{h} W_N(s,i).
$$

En un estado terminal bueno, el recuento en su ventana, las relaciones $p\asymp e^s$ y $H\asymp h e^{2s}$ dan $F_N(s,i)\ge b/s$ para cierta constante $b>0$. En un estado recursivo bueno la igualdad exacta es

$$
 F_N(s,i)=
 \sum_{j=2}^{m_i}\sum_{p\ \mathrm{conservado\ de\ tipo}\ j}
 \frac{e^{u_p-s}}{p-1} F_N(u_p,j),
 \qquad u_p=-\log(d-w(p)).
$$

En cada subintervalo $[U,U+L)$ el número de primos conservados y (7) dan

$$
 \sum_{p\ \mathrm{conservado}}\frac{e^{u_p-s}}{p-1}
 \ge (1-2\epsilon)(1-\epsilon)\frac{1-e^{-L}}s.
$$

Aquí se usa $e^{u_p}\ge e^U$ y $1/(p-1)=(1+o(1))/X$, absorbiendo los errores de comparación y de (7) con el factor $1-\epsilon$. También $(1-e^{-L})/L\ge1-\epsilon$ y $(U/(U+L))^{5/3}\ge1-\epsilon$ para $s_0$ grande. Multiplicando por $f_j U^{5/3}$ y sumando las cotas inferiores obtenemos

$$
 \begin{aligned}
 \sum_{j,p}\frac{e^{u_p-s}}{p-1} f_j u_p^{5/3}
 &\ge\frac{1-5\epsilon}{s}\sum_{j=2}^{m_i}f_j\int_{sJ_j}u^{5/3}\,du\\
 &\ge (1-5\epsilon)1.002 f_i s^{5/3}
 \ge f_i s^{5/3}.
 \end{aligned}
$$

El segundo paso es (6). Por inducción hacia atrás, con $b'=b/\max_i f_i$, resulta

$$
 F_N(s,i)\ge b'f_i\,s^{5/3}/N^{8/3}. \tag{9}
$$

En efecto, en un terminal esto se sigue de $s\le N$. En los otros estados se aplica la igualdad recursiva y la suma anterior. La inducción es finita porque el paso a un hijo aumenta la escala en al menos $0.001s_0$, que podemos suponer mayor que uno.

Para empezar en cualquier $t\in K$, elegimos un primer primo con peso $w(p)$ menor que $\min K$ y que $e^{-s_0}$. Agregamos sus sucesores primos consecutivos hasta justo antes de alcanzar o superar $t$, lo que ocurre por divergencia de $\sum_p w(p)$. El prefijo elegido es no vacío y deja residuo $0<d\le w(p_{\rm siguiente})<\min(e^{-s_0},w(q))$, donde $q$ es su último primo. Como las desigualdades exteriores son estrictas, valen con ese mismo prefijo en una vecindad de $t$ donde además el residuo es al menos la mitad del inicial. Por compacidad basta una lista finita de prefijos y las escalas iniciales están en un intervalo fijo $[s_0,s_1]$. Para cada objetivo se fija un único prefijo. La ventana de inicio de la sección 3, con la estimación de la sección 4 y (9) en los hijos, da una suma de productos de $1/(p-1)$ para las continuaciones de al menos $c_K h/N^{8/3}$. El producto correspondiente al prefijo fijo también tiene un mínimo positivo en la lista.

Los primos de cada camino son estrictamente crecientes. El primer primo tras el prefijo tiene peso menor que $d<w(q)$. En cada paso recursivo o de inicio el residuo nuevo es a lo sumo la cuarta parte del actual, tomando $s_0$ suficientemente grande. El peso actual es al menos tres veces el residuo nuevo y el siguiente a lo sumo una vez y media ese residuo, incluso en un terminal. Como cada residuo es al menos $h$, cada peso de la continuación es al menos $3h/4$. Así todos los primos usados quedan por debajo de $Y=\lceil16/h\rceil$, incluidos los prefijos fijos para $h$ pequeño. La lista creciente se recupera del conjunto elegido y determina sus tipos, subintervalos y punto de terminación. Las continuaciones distintas dan sucesos disjuntos al exigir que los éxitos de los Bernoulli hasta $Y$ sean exactamente los de su lista.

La probabilidad de cada suceso es el producto correspondiente de $1/(p-1)$ multiplicado por el factor común de Mertens $\prod_{p\le Y}(1-1/p)\asymp1/N$. En todos ellos la suma parcial queda en $[t+h/4,t+h/2)$. La cola independiente tiene esperanza a lo sumo $\sum_{n>Y}1/[n(n-1)]=1/Y\le h/16$, luego es a lo sumo $h/4$ con probabilidad al menos $3/4$. Esto prueba (1), pues $8/3+1=11/3$.

Para identificar la ley de $e^{-S}$ con la distribución de los cocientes de Euler basta truncar en primos hasta $Y$. Para enteros uniformes, los patrones de divisibilidad por un número finito de primos tienen en el límite las probabilidades del modelo por el teorema chino de los restos. La misma estimación de la esperanza de la cola se aplica uniformemente al entero aleatorio, pues la proporción de múltiplos de $p$ es a lo sumo $1/p$. Se obtiene convergencia débil al quitar la truncación. La ley límite no tiene átomos. Los productos de $p/(p-1)$ para subconjuntos distintos de primos hasta $Y$ son distintos, como se ve al cancelar los factores comunes y examinar el mayor primo restante. La mayor masa puntual de la truncación es $\prod_{p\le Y}(1-1/p)$, que tiende a cero. La cola independiente no puede aumentar esa masa máxima. Por tanto la convergencia de las funciones de distribución se da en todo punto. Para la afirmación de los cocientes de diferencias bastan los intervalos abiertos interiores, cuyas imágenes por $-\log x$ tienen longitudes comparables a $h$ en compactos de $(0,1)$.

## 6. Qué impide deducir una derivada positiva

La construcción aproxima **cada** objetivo por muchas continuaciones y suma sus masas. La pérdida de renovación y el factor final de Mertens impiden obtener una cota positiva constante para los cocientes. Tampoco se pueden igualar los cocientes a todas las escalas mediante una sola continuación dominante. En efecto, en un punto de derivada finita la medida de cualquier intervalo de longitud $o(h)$ a distancia $O(h)$ del punto es $o(h)$, restando las dos aproximaciones afines de la función de distribución. Un prefijo hasta $Y\asymp1/h$ tiene cola de esperanza $O(h/\log(1/h))$ por sumación parcial del teorema de los números primos. Con probabilidad tendente a uno su masa queda en longitud $o(h)$ junto al valor del prefijo. Por tanto ningún prefijo situado a distancia $O(h)$ puede aportar masa comparable con $h$ en una sucesión de escalas. Esta obstrucción individual es conocida, véase [Zhu, sección de aproximaciones](https://github.com/vzhu08/math-results/blob/main/results/totient-tangents/README.md). La posibilidad de compensación entre muchos prefijos ligeros sigue abierta.
