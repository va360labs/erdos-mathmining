# El coste de salida de un entorno de puntos con tangente positiva

**Erdős 50 · Resultado parcial.** Sean $S=\sum_p B_p\log(p/(p-1))$, con variables independientes de Bernoulli de parámetros $1/p$, y $\mu$ su ley. Escribimos $A_r=\{z:\operatorname{dist}(z,A)\le r\}$ para los entornos cerrados. Usamos logaritmos naturales.

**Teorema.** Existe una constante absoluta $\epsilon>0$ con la siguiente propiedad. Sea $A$ un conjunto acotado y sean $d,\rho>0$. Supongamos que en cada $x\in A$ existe $D_x\in[d,2d]$ tal que, para todo $0<h<\rho$, ambas masas $\mu([x-h,x])$ y $\mu([x,x+h])$ están entre $(1-\epsilon)hD_x$ y $(1+\epsilon)hD_x$. Entonces

$$
\int_1^\infty t^{3/5}\,\mu(A_{\exp(-t)})\,dt<\infty.
\tag{1}
$$

En particular $\mu(A_{\exp(-t)})=o(t^{-8/5})$. El conjunto donde la función de distribución de $\varphi(n)/n$ tiene derivada finita estrictamente positiva es nulo para la medida de Hausdorff con calibre $h(\log(1/h))^{8/5}$ cerca de cero.

El antecedente directo es [Italiano, Power gain](https://github.com/tanoy2k/erdos-50-partial-bounds/blob/8f16040/proofs/power_gain.md), con un exponente $1+\delta$ para los entornos y $\delta>0$ sin especificar. De allí tomamos los prefijos adaptados, los radios aumentados, la descripción por salidas y reentradas y la idea de estudiar el coste logarítmico de las salidas. En esta prueba se ponderan todas las escalas a la vez. En las salidas ponderadas se conserva la ley de los primeros cocientes de logaritmos de primos en el interior de los dominios admisibles de hasta cuatro pasos. El coste mínimo resultante contradice una desigualdad de evolución para una función racional explícita de la altura. La [nota sobre los primos seleccionados](COCIENTES.md), secciones 1 a 4 y 7.1 a 7.2, da la transferencia para pasos de uno y dos primos. No se requieren sus cálculos de entropía.

## 1. Preparación y uniformidad

La ley de $e^{-S}$ es la distribución asintótica del cociente de Euler por el argumento de truncación de la nota enlazada. La ley $\mu$ no tiene átomos. Los productos de $(p-1)/p$ sobre subconjuntos de los primos hasta $T$ son distintos, como se ve cancelando factores comunes y examinando el mayor primo restante. La probabilidad máxima de un prefijo es $\prod_{p\le T}(1-1/p)\ll1/\log T$ por Mertens. Condicionar sobre la cola y hacer crecer $T$ da la afirmación. Podemos sustituir $A$ por su clausura, pasando a una subsucesión convergente de las pendientes al aproximar cada centro.

Fijamos $a=7/10>30/43$ y $\gamma=8/5$. Escribimos

$$
S_n^*=\sum_{p\le e^n}B_p\log(p/(p-1)),\quad
L_n=\sum_{p\le e^n}B_p\log p,\quad Y_n=L_n/n-1,\quad
r_n=n^6e^{-n},\quad C_n=\{S_n^*\in A_{r_n}\},\quad P_n=\Pr(C_n).
$$

Basta obtener $\sum_{n\ge10} n^{\gamma-1} P_n<\infty$. La esperanza de la cola de $S$ tras el prefijo es $O(e^{-n})$, luego $\mu(A_{\exp(-n)})\le P_n+O(n^{-6})$. La monotonía da (1) y, al integrar entre $t/2$ y $t$, la estimación de orden pequeño.

Supongamos que para cada $i\ge 3$ hay una fila con $\epsilon_i=1/i$, conjunto compacto no vacío $A_i$, parámetros $d_i,\rho_i$ y serie divergente. En cada fila empezamos en un entero $m_i\ge i$ suficientemente grande para que

$$
1+|\log d_i|+|\log\rho_i|\le \sqrt{m_i}.
\tag{2}
$$

Se omite el subíndice de fila. Las afirmaciones uniformes siguientes valen cuando $i$ tiende a infinito para cualquier elección $n\ge m_i$.

Sean $p_1>p_2>\cdots$ los primos seleccionados hasta $e^n$ y pongamos $u_j=(\log p_j)/n$, $u_0=1$, $v_j=u_j/u_{j-1}$. Consideramos patrones de hasta cuatro pasos. En cada paso admitimos una de estas dos posibilidades para las siguientes razones consecutivas.

* Una razón $r$ con $a<r<1$.
* Dos razones $r,s/r$ con $54/100<r<69/100$ y $1/2<s<r$.

Los dominios de la primera razón son disjuntos, así que los pasos se leen sin ambigüedad. Para un patrón fijo no vacío sea $V\subset(0,1)^k$ su dominio abierto en las razones ordinarias $v_j$, donde $k\le8$ es el número de primos del patrón. Para una función $g$ dos veces continuamente diferenciable con soporte compacto dentro de $V$, sea $G_n=g(v_1,\ldots,v_k)$, igual a cero si faltan primos, extendiendo $g$ por cero fuera de $V$. Usaremos

$$
\mathbb E[G_n;C_n]=P_n\left(\int_{V}g(v)\,dv+o(1)\right).
\tag{3}
$$

La misma fórmula vale para funciones continuas de soporte compacto, por aproximación uniforme.

**Justificación de (3).** Primero se reemplaza $A_{r_n}$ por $x+r_n I$ con $x\in A$ y un intervalo acotado fijo $I$ de longitud positiva. Se aplica la ley de prefijos de la [sección 7.2 de la nota](COCIENTES.md) con $T=e^n$. En efecto, $15/28<54/100$ y $69/100<30/43$. El límite para las primeras $k$ razones en el interior de $V$ es Lebesgue. Se detallan las adaptaciones para que el argumento sea uniforme.

* Normalizamos las medidas por $d_i$ y pasamos a una subsucesión con $D_x/d_i$ convergente, de límite en $[1,2]$. Restando los incrementos desde el centro, la masa normalizada de $x+hJ$ dividida por $h$ tiende a ese límite por $|J|$ para todo intervalo acotado fijo $J$, siempre que $h=T^{-s}$ con $s$ en un compacto de $(0,\infty)$. El error antes de pasar al límite de las pendientes es a lo sumo $\epsilon_i(D_x/d_i)$ por la suma de los valores absolutos de los extremos de $J$.
* Para el paso a la ley truncada en $R=T^s$ de la sección 3 de la nota, fijamos primero cada caja de exponentes. Así $s$ varía en un compacto positivo y la cota superior centrada es $O(d_i v)$ para $1/R\le v\le \rho_i/3$ por positividad de la cola independiente $Z$. Para $Z>\rho_i/4$ se usa $\mathbb E\exp(RZ)\le\exp(O(1/\log R))$, pues $R\log(p/(p-1))\le2$ para $p>R$ y $\mathbb E Z\ll1/(R\log R)$. Esa probabilidad es $o(d_i/R)$ por (2). Para $\eta v<Z\le\rho_i/4$ a escala exponencial $v\ge1/R$, se usa la cota centrada con radio $Z+(1+\sup_{u\in J}|u|)v\le\rho_i/3$. Tras dividir por $d_i v$ el aporte es $O_J(\Pr(Z>\eta v)+\mathbb E Z/v)=o(1)$ para $\eta>0$ fijo. Se trata $Z\le\eta v$ desplazando los extremos y luego haciendo tender $\eta$ a cero. En la serie inversa de la nota se trunca después de $\lfloor(\log R)^2\rfloor$ términos. El resto normalizado a escala $1/R$ es $O((R/d_i)\beta^{\lfloor(\log R)^2\rfloor})=o(1)$ con una constante $\beta<1$. Para órdenes $j$ menores, los radios $O_J(j/P)$ de la estimación diádica son menores que $\rho_i/3$ por (2), pues $P$ es al menos una potencia positiva de $R$ salvo un factor constante. Esto prueba la versión uniforme del corte inicial.
* En las cajas interiores de la sección 7.2 de la nota, la resolución final es ahora $T^{-s_n}$ con $s_n=1-6\log n/n$. Para toda caja fija, $s_n$ sigue en el intervalo abierto permitido por la última transferencia. En particular los márgenes de potencia en el muestreo de los intervalos excepcionales de la sección 7.1 siguen siendo estrictos y sus cotas solo usan masas locales ya normalizadas. La normalización de la masa total de la ventana para $S_n^*$ se justifica por la cola tras $T$, usando $r_n\ge1/T$. Al dividir se cancela el límite de $D_x/d_i$. Primero se pasa al límite de fila para una partición fija y después se refina la partición sobre el soporte de $g$. El argumento de subsucesiones da la uniformidad en los centros.

Para volver al conjunto $A_{r_n}$, cada componente es un intervalo con extremos $x-r_n,y+r_n$ para $x,y\in A$. Hay un número finito de componentes, pues cada una tiene longitud al menos $2r_n$. Cortamos los intervalos largos en trozos de longitud entre $r_n$ y $2r_n$. Para cada trozo elegimos el centro del conjunto más próximo a su punto medio. Este punto medio queda a distancia a lo sumo $r_n$ del centro y los extremos a lo sumo a $2r_n$. Los extremos normalizados están en un compacto y la estimación local es uniforme también para tales intervalos por aproximación interior y exterior. Para un extremo individual, la masa es $o(d_i r_n)$ por comparación con intervalos arbitrariamente pequeños a esta escala. Se pueden usar por tanto trozos semiabiertos disjuntos. Su masa es al menos $d_i r_n/2$ para $i$ grande, y al sumar los errores relativos uniformes se obtiene (3).

## 2. Escalas de salida

Sea $E_n=C_{n-1}\setminus C_n$ y $F_n=C_n\setminus C_{n-1}$. En esta sección $m=m_i$ y $N>m$. Las reentradas son insignificantes. Si $J_n$ cuenta los primos seleccionados en $(e^{n-1},e^n]$, cada desplazamiento es $O(e^{-n})$ y $F_n$ exige un desplazamiento mayor que $r_{n-1}-r_n\gg n^6e^{-n}$. Por el teorema de los números primos $\mathbb E J_n=(1+o(1))/n$, y $\mathbb E[J_n(J_n-1)]=O(n^{-2})$. Los momentos exponenciales de $J_n$ y de $L_n/n$ a cualquier parámetro fijo positivo son uniformemente acotados. Para lo segundo basta usar $e^{ct}-1\le (e^c-1)t$ en $[0,1]$ y $\sum_{p\le e^n}(\log p)/p=n+O(1)$. Por tanto incluso ponderadas por $n^\gamma(1+Y_n^2)$ las reentradas y los sucesos $J_n>n^3$ tienen suma de esperanzas finita y uniformemente acotada.

Definimos

$$
B=\sum_{n=m+1}^{N} n^{\gamma-1}P_{n-1},\qquad
\mathcal E(H)=N^\gamma\mathbb E[H_N;C_N]+
\sum_{n=m+1}^N n^\gamma\mathbb E[H_n;E_n].
$$

Se incluye el final del recorrido aunque no haya salida. En cada fila elegimos $N=N_i$ tan grande que $B\ge i(1+m^\gamma)$, posible por divergencia. Para cualquier proceso integrable adaptado $H_n$ se tiene la identidad telescópica

$$
\begin{aligned}
\mathcal E(H)={}&m^\gamma\mathbb E[H_m;C_m]
+\sum_{n=m+1}^N n^\gamma\mathbb E[H_n;F_n]\\
&+\sum_{n=m+1}^N\mathbb E[n^\gamma H_n-(n-1)^\gamma H_{n-1};C_{n-1}].
\end{aligned}
\tag{4}
$$

En particular $\mathcal E(1)/B\longrightarrow\gamma$.

**Transporte a las salidas.** Para el proceso de (3), condicionado al pasado hasta $n-1$, si no aparece ningún primo en el nuevo bloque solo cambia $v_1$, que se multiplica por $1-1/n$. Si aparece alguno, $v_1\ge1-1/n$ y $G_n=0$ para $n$ suficientemente grande por el soporte. Esta segunda posibilidad tiene probabilidad $(1+o(1))/n$. Por Taylor, la esperanza condicional del último incremento en (4) es

$$
n^{\gamma-1}\big((\gamma-1)g-v_1\partial_1g+o(1)\big)
$$

evaluada en las razones del paso anterior, con valor principal cero si faltan primos. El error es uniforme. Aplicamos (3) y usamos integración por partes en la primera variable. Incluso cuando el primer paso es doble, trabajamos aquí en las coordenadas ordinarias $(r,s/r)$, de las que solo la primera cambia. Como el soporte es compacto en $V$, la extensión por cero no produce términos de borde. Obtenemos

$$
\lim_{i\to\infty}\frac{\mathcal E(G)}B
=\int_{V}((\gamma-1)g-v_1\partial_1g)\,dv
=\gamma\int_{V}g\,dv .
\tag{5}
$$

Esta identidad interior basta. No se supone independencia entre la salida y el último primo.

## 3. Cota inferior del coste de salida

Tomamos la función

$$
f(y)=y^2+\frac{71}{10}y-\frac{149y}{10(3+y)},\qquad y\ge-1.
$$

Es creciente y convexa en $[0,\infty)$, pues $f'(0)=32/15$ y $f''(y)=2+447/(5(3+y)^3)$. Además $f(0)=0$. En $C_n$ y también en $E_n$ salvo si $J_n>n^3$, la suma $S_n^*$ está a distancia $O(r_n)$ de un punto $x\in A$. Tras retirar los primeros $k\le8$ primos correspondientes a un patrón de a lo sumo cuatro pasos, la suma restante dista de $x$ a lo sumo $O(n^6 e^{-n u_k})$. Esto incluye $k=0$ con $u_0=1$. El patrón restante, con los bits retirados a cero, tiene probabilidad al menos

$$
\frac c n \exp\left(-L_n+n\sum_{j=1}^k u_j\right)
$$

por Mertens. La cota centrada de la sección 1 y $u_k\ge 1/16$ acotan esta probabilidad por $O(d_i n^6 e^{-n u_k})$, pues todo el patrón está en la ventana de la suma truncada. En consecuencia

$$
Y_n\ge H_k-1-o(1),\qquad H_k=\sum_{j=1}^k u_j+u_k,\quad H_0=1.
\tag{6}
$$

El error es uniforme por (2). En particular $Y_n\ge-o(1)$ ya en $C_n$ sin excepciones. Cada paso simple o doble aumenta $H$ en $u_{\rm previo}(2r-1)$ o $u_{\rm previo}(r+2s-1)$ respectivamente, donde $u_{\rm previo}$ es el último exponente antes del paso, inicialmente uno.

Sumamos los incrementos positivos $f(H_k-1)-f(H_{k'}-1)$ sobre los primeros cuatro pasos, deteniéndonos antes si falla la condición de continuación. Aquí $k'$ y $k$ cuentan primos antes y después del paso. Por (6) su suma es a lo sumo $f(Y_n)+o(1)$ fuera del conjunto excepcional, porque todos los argumentos de las cotas inferiores están en un intervalo fijo. Cada incremento restringido al interior se puede aproximar desde abajo por funciones suaves de soporte compacto. Los errores uniformes cuestan $o(B)$ por (4) con el proceso constante. Los casos excepcionales cuestan $o(B)$ por el control de momentos. Así (5) da una cota inferior mediante las integrales de los incrementos sobre cada patrón, con medida $dr$ en cada paso simple y $dr\,ds/r$ en cada paso doble. Sustituimos esta última medida por la menor $(7/5)dr\,ds$, lo que solo reduce las integrales. Obtenemos

$$
\liminf_i\frac{\mathcal E(f(Y))}B\ge\gamma\,\mathbb E f(H-1),
\tag{7}
$$

donde $H$ se calcula con el siguiente modelo auxiliar. En cada intento se elige un paso de acuerdo con las dos medidas reducidas indicadas, de masa total

$$
 c=1-a+\frac75\int_{54/100}^{69/100}(r-1/2)\,dr=\frac{6483}{20000}.
$$

Con la masa restante se termina. Los intentos son independientes y se conservan como máximo cuatro pasos. Tomamos $H=H_k$ para el número final de primos. Así la esperanza de (7) suma exactamente las integrales reducidas de los incrementos, porque para contar cada uno solo importa el prefijo hasta él. No se necesita identificar la ley en el borde de los dominios.

Condicionando a tener exactamente $j$ pasos, las marcas de esos pasos son independientes con la medida de un paso dividida por $c$. Si el primer paso es simple, $H=r(1+H')$, y si es doble, $H=r+s(1+H')$, con $H'$ calculado sobre los pasos restantes empezando en uno. Al integrar se obtiene la media $m_j$ con $m_0=1$ y

$$
m_j=\frac{189271+179107m_{j-1}}{216100}.
$$

Por Jensen,

$$
\gamma\,\mathbb E f(H-1)
\ge \frac85\left((1-c)\sum_{j=1}^3 c^j f(m_j-1)
+c^4 f(m_4-1)\right)>\frac{227}{100}.
\tag{8}
$$

## 4. Cota superior por evolución

Escribimos $y=Y_{n-1}$. En el siguiente paso,

$$
Y_n=y-\frac{1+y}{n}+\sum_{e^{n-1}<p\le e^n}B_p\frac{\log p}{n}.
$$

En ausencia de saltos se aplica Taylor al desplazamiento determinista. Con un salto se evalúa el incremento en $y+1$ salvo un error $O((1+y^2)/n)$ antes de multiplicar por su probabilidad. El suceso de dos o más saltos aporta un error condicional $O((1+y^2)/n^2)$ porque $\mathbb E[J_n^2;J_n\ge2]=O(n^{-2})$. La derivada segunda de $f$ es acotada en $[-1,\infty)$ y la primera crece a lo sumo linealmente. Se obtiene, condicionalmente al pasado,

$$
\mathbb E[n^\gamma f(Y_n)-(n-1)^\gamma f(y)\mid\mathcal F_{n-1}]
=n^{\gamma-1}\left(Q(y)+o(1)(1+y^2)\right),
$$

donde $\mathcal F_{n-1}$ es la información del prefijo y

$$
Q(y)=\tfrac35 f(y)+f(y+1)-(1+y)f'(y).
$$

Se tiene $Q(y)<227/100$ en $y\ge0$. En efecto, multiplicando $227/100-Q(y)$ por $100(3+y)^2(4+y)$ queda

$$
P(y)=102-417y+870y^2-429y^3-26y^4+40y^5.
$$

Para $y\in[j,j+1)$ con $j=0,1$ se pone $y=j+z/(1+z)$. Los coeficientes ascendentes de $(1+z)^5 P(j+z/(1+z))$ son $102,93,222,699,568,140$ y $140,832,1755,1540,617,180$, respectivamente. Para $y=2+z$, $z\ge0$, los de $P(2+z)$ son $180,283,872,963,374,40$. Todas las entradas son positivas. Las cuentas de (8) y de este polinomio se pueden reproducir con [coste.py](coste.py).

Como $Q(y)/y^2$ tiende a $-2/5$ en infinito, el error uniforme $o(1)(1+y^2)$ se absorbe para $y$ grande. En un compacto se usa la continuidad y $y\ge-o(1)$ en $C_{n-1}$. Por (4), con los momentos iniciales y las reentradas ya controlados,

$$
\limsup_i\frac{\mathcal E(f(Y))}B\le227/100.
$$

Esto contradice (7) y (8). Queda probado (1).

## 5. Calibre de Hausdorff

Para un estrato fijo con la tolerancia obtenida, un conjunto maximal de centros de $A$ separados por $h$ tiene cardinal a lo sumo $C\,\mu(A_h)/(dh)$. Basta sumar las cotas inferiores en intervalos disjuntos de radio $h/3$. Los intervalos de radio $h$ centrados en esos puntos cubren $A$. Su coste total para el calibre anunciado tiende a cero por (1). Una unión numerable de estratos, usando cotas enteras del centro, escalas iniciales recíprocas de enteros y bandas diádicas para la pendiente, cubre los puntos de tangente positiva finita.

El cambio de coordenadas $x\mapsto e^{-x}$ en $[0,\infty)$ es Lipschitz y en puntos interiores la existencia de una derivada positiva finita implica la condición de tangente para $\mu$. Los dos extremos forman un conjunto finito y no afectan a la medida de Hausdorff. La conclusión no implica que el conjunto sea vacío.
