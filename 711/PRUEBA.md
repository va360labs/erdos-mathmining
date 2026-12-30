# Cuántos inicios pueden fallar en el problema de los múltiplos distintos

Valentín Ayesa · 30 de diciembre de 2026 · Investigación con OpenAI Codex (GPT-6) · Resultado parcial para [Erdős 711(i)](https://erdosproblemaday.com/problem/711).

## 1. Resultado

En los $H$ enteros $m+1,\ldots,m+H$ queremos elegir un múltiplo distinto de cada entero $d$ de 1 a $n$. El inicio $m$ es malo si esto resulta imposible. Equivale a $f(n,m)>H+1$ en la convención del intervalo abierto. Denotamos por $E(n,H;M,T)$ la fracción de inicios malos entre los enteros $M\le m<M+T$, con $M\ge0$ y $T\ge1$ enteros. El subíndice $\mathbb P$ restringe la petición a los primos hasta $n$.

Sean $\alpha=1{,}675130\ldots$ la raíz mayor de $x^3-4x+2$ y $\lambda_0=1/(5-\alpha)=0{,}300763\ldots$. Fijamos $0<\lambda<1/3$ y $H=n\lceil n^\lambda\rceil$.

**Teorema 1.** Para todo $0<c<C(\lambda)$, existen $a>0$ y $n_0$, dependientes solo de $\lambda,c$, tales que, si $n\ge n_0$, para todo $M$ y todo $T\ge\exp(n^c)$,

$$
 E(n,H;M,T)\le\exp(-a n^c).
$$

Con $t$ entero, se puede tomar

$$
 C(\lambda)=
 \begin{cases}
 3\lambda & \lambda_0<\lambda<1/3,\\
 (1+2/(2+\alpha))\lambda & 1/4<\lambda\le\lambda_0,\\
 (1+1/t)\lambda & 1/(t+2)<\lambda\le 1/(t+1),\quad t\ge3.
 \end{cases}
$$

Para **solo primos** se puede tomar $3\lambda$ en todo el rango. Probaremos además una comparación en ambos sentidos con el número mínimo de primos de una obstrucción.

[Rosales, teorema 1(i)](https://github.com/Iro007/erdos-711-exceptional-sets/blob/16cb654ad5a954a772efe3f10c3b13a69c05865f/paper.tex) obtiene $(1+1/t)\lambda$ cuando $1/(t+2)<\lambda$, $t\ge1$. Para $\lambda=0{,}31$ su fórmula permite $c<0{,}465$ y aquí se obtiene $c<0{,}93$. Comparamos para los mismos $T$ admisibles por la nueva cota. Para bloques más cortos se puede escoger un $c$ menor. El tercer tramo recupera la cota anterior. No se afirma que estos exponentes sean óptimos.

El problema de Erdős y Pomerance pide la cota $n^{1+o(1)}$ para el **peor** inicio. La estimación de la frecuencia todavía permite excepciones. El primer tramo usa una proposición de un manuscrito reciente de Montero Canete. Más abajo indicamos qué se obtiene sin ella.

## 2. El soporte de una obstrucción y la frecuencia de los fallos

Una obstrucción en $m$ es una familia no vacía $D\subseteq[1,n]\cap\mathbb Z$ cuyos múltiplos en el bloque ocupan menos de $|D|$ posiciones. Por Hall, las obstrucciones caracterizan los inicios malos. Su soporte es el conjunto de primos que dividen al menos un elemento de $D$.

Escribimos $s(n,H)$ para el mínimo tamaño de soporte de una obstrucción en **algún** inicio, con valor infinito si no existe ninguna. Análogamente $s_{\mathbb P}$ para las peticiones primas. Denotamos por $\rho$ y $\rho_{\mathbb P}$ las fracciones de inicios malos de un periodo completo, por ejemplo el mínimo común múltiplo de $1,\ldots,n$.

**Teorema 2.** Con $H$ como arriba y para $0<\epsilon<\lambda/2$, pongamos $H'=\lfloor H/n^\epsilon\rfloor$. Existen $a,A>0$ y $n_0$ dependientes solo de $\epsilon,\lambda$ tales que para todo entero $n\ge n_0$ se tiene

$$
 n^{-s(n,H)}\le \rho(n,H)\le n^{-a\,s(n,H')},\qquad
 n^{-s_{\mathbb P}(n,H)}\le\rho_{\mathbb P}(n,H)\le n^{-a\,s_{\mathbb P}(n,H)}.
 \tag{1}
$$

Más precisamente, para $T\ge n^A$ y en todo bloque de inicios se tiene

$$
 E(n,H;M,T)\le\exp\{-a\min(\log T,s(n,H')\log n)\}.
 \tag{2}
$$

En la versión prima de (2) se usa $s_{\mathbb P}(n,H)$ sin acortar el bloque. Adoptamos $n^{-\infty}=0$. Los resultados valen también con $H=n^{1+\lambda+o(1)}$ para una sucesión fijada, con el umbral correspondiente.

La cota inferior de (1) es inmediata. Una obstrucción fija persiste al trasladar el inicio por el mínimo común múltiplo de sus módulos. Ese periodo divide al general y es a lo sumo $n^s$ pues cada potencia prima máxima es a lo sumo $n$. Para la cota superior bastará (2) tomando $T$ múltiplo del periodo y arbitrariamente grande. Si el soporte requerido es infinito, la monotonía en $H$ excluye cualquier fallo.

### 2.1 Marcar grupos de primos distintos

En un inicio $m$ elegimos posiciones $x\in[1,H]\cap\mathbb Z$ en las que $m+x$ es divisible por al menos $b$ primos aún sin marcar de entre los primos hasta $n$. Marcamos exactamente $b$ de ellos por paso. Se permite repetir una posición con otros primos. Al terminar, cada posición tiene menos de $b$ divisores primos distintos sin marcar. Escribimos $R$ para el número total marcado.

En el caso general ponemos $\gamma=\lambda/8$, $r=\lceil 1/\gamma\rceil$ y elegimos $b=\lceil n^\tau\rceil$ con $0<\tau<\epsilon/(3r)$. Añadimos provisionalmente al conjunto marcado todos los primos hasta $n^\gamma$. Descomponemos cada $d\in D$ como $hu$, donde $h$ contiene todas las potencias de los primos que siguen sin marcar y $u$ las demás. Por tanto $h$ tiene a lo sumo $r$ factores primos contados con multiplicidad. En cada posición ocupada por múltiplos de $D$ hay a lo sumo $(1+b)^r$ posibilidades para $h$, enumerando listas con repeticiones y rellenando con unos.

Llamemos $D_h$ al grupo con la misma parte $h$ y $U_h$ a sus posiciones. Como $D$ es una obstrucción,

$$
 \sum_h |U_h|\le(1+b)^r\left|\bigcup_h U_h\right|<(1+b)^r|D|.
$$

Para algún $h$ se tiene $|U_h|<(1+b)^r |D_h|$. Dentro del bloque hay $\lfloor n^\epsilon\rfloor$ bloques disjuntos de longitud $H'$. Son más de $(1+b)^r$, luego en alguno $D_h$ sigue siendo una obstrucción. Su soporte está contenido en los primos marcados, los primos pequeños añadidos y los de $h$. Así

$$
 s(n,H')\le R+n^\gamma+r. \tag{3}
$$

En §3 veremos que $s(n,H')\ge n^{\lambda-\epsilon-o(1)}$. En particular, para cualquier inicio malo $R\ge s(n,H')/2$ si $n$ es grande.

Para las peticiones primas podemos prescindir de la reducción de longitud. Tomamos $b=\lfloor H/(4n)\rfloor$. Cada primo de $D$ tiene al menos $\lfloor H/n\rfloor\ge 4b$ múltiplos en el bloque. Los primos sin marcar de $D$ aportan en total menos de $b|D|$ incidencias con posiciones, luego $R\ge 3|D|/4\ge 3s_{\mathbb P}(n,H)/4$.

### 2.2 El coste de especificar las posiciones

En ambos casos escribimos $s_*$ para el soporte que interviene en la cota superior y suponemos que es finito. Si hay un inicio malo se marcan suficientes primos para tomar

$$
 k=\left\lfloor\min\left(\frac{s_*}{2b},\frac{\log T}{2b\log n}\right)\right\rfloor
$$

grupos completos. Supongamos primero que el mínimo antes de redondear es al menos 1. Enumeramos $k$ posiciones ordenadas y en cada una un conjunto de $b$ primos. Los $kb$ primos son todos distintos. Para una elección fija el teorema chino del resto limita los inicios compatibles a una clase módulo el producto $P$ de los primos. Como $P\le n^{kb}\le T$, hay a lo sumo $2T/P$ inicios. Al sumar se obtiene

$$
 E\le 2\left[H\,\frac{(\sum_{p\le n}1/p)^b}{b!}\right]^k .
 \tag{4}
$$

En la suma de pesos se pueden permitir repeticiones entre grupos para mayorar la expresión, después de haber usado la distinción para el recuento modular. Como $H\le n^2$, $\sum_{p\le n}1/p\le 1+\log n$ y $b$ crece como una potencia positiva de $n$, el corchete es a lo sumo $n^{-a_1 b}$ para alguna constante $a_1>0$. El redondeo pierde a lo sumo un factor dos en $k$. Esto prueba (2) en este rango.

Para completar (2) cuando $\log T<2b\log n$ no basta con sustituir $b$ por un número muy pequeño en (4). En cambio elegimos **subconjuntos de un solo grupo**. Como $s_*/(2b)\ge1$ para $n$ grande por §3, todo inicio malo tiene una posición con $b$ primos. Con $j=\lfloor\log T/(2\log n)\rfloor<b$, esa posición aporta al menos $\binom bj$ testigos de tamaño $j$. Por el mismo recuento,

$$
 E\le 2H\,\frac{(1+\log n)^j}{j!\binom bj}
 \le 2H\left(\frac{e(1+\log n)}{b}\right)^j .
$$

Aquí $j!\binom bj\ge (b/e)^j$ por la media geométrica de los $j$ mayores factores de $b!$. Tomando $A$ suficientemente grande, $T\ge n^A$ permite absorber $2H$ y se obtiene $E\le T^{-a}$, como se quería.


## 3. Cuántos primos hacen falta

Probaremos para $H_0=n^{1+\nu+o(1)}$, con $0<\nu<1/3$, que

$$
 s(n,H_0)\ge n^{C(\nu)-o(1)},\qquad
 s_{\mathbb P}(n,H_0)\ge n^{3\nu-o(1)}. \tag{5}
$$

En particular $C(\nu)\ge\nu$, lo que justifica las estimaciones pendientes en §2, sin usar ningún resultado de esa sección. Las desigualdades asintóticas inferiores admiten soporte infinito.

### 3.1 Herramientas utilizadas

Usamos los siguientes resultados en su forma para filas con supresiones. Los exponentes, la longitud de las filas y el tamaño de las familias se mantienen separados.

1. [Shin, §2, lema de filas primas](https://github.com/La5u/erdos-711/blob/2fb09395ff8c05374229210a0979ffa41f727a47/paper/erdos711.tex), basado en [Chen y Korsky](https://arxiv.org/abs/2607.26450v2) y en el teorema de proyecciones de [Katz y Tao](https://arxiv.org/abs/math/0102135). Fijado $\alpha<\beta\le2$, existe $\eta>0$ con la siguiente propiedad. Para $v$ primos distintos de $(P,2P]$ se toma una fila de $L$ múltiplos consecutivos por primo. Todas las filas están contenidas en un intervalo común de diámetro menor que $P^2$. Tras borrar a lo sumo $\eta L$ de cada fila, si $v\le L^3$ y $L$ es suficientemente grande, la unión tiene tamaño al menos
$$
 c_\beta v\min\{L,(L^3/v)^{1/(1+\beta)}\}.
 \tag{6}
$$
La versión completa del lema tiene además $(L^3/v)^{1/2}$ dentro del mínimo, que en este rango puede omitirse.
2. [Montero Canete, proposición 3 del manuscrito sobre inicios moderados](https://github.com/mocca95/erdos-711-distinct-multiples/blob/c609a46cf0a577b331b10ba21695dd415c73bbf1/moderate.tex). Para $\lambda_0<\sigma<1/3$, $L=\lceil n^\sigma\rceil$, sean $P_1,P_2>8L$, $P_1P_2\le n$. Se toman módulos distintos $p_1p_2$ con $p_i$ primo en $(P_i,2P_i]$, un orden por módulo. Sus filas de $L$ múltiplos consecutivos están en un intervalo común de diámetro a lo sumo $8LP_1P_2$. Se permiten a lo sumo $\eta L$ supresiones por fila con $\eta$ suficientemente pequeño. Si cada punto retenido tiene a lo sumo $C_0P_i/L$ divisores primos distintos en la escala $i$ para $i=1,2$ y $C_0$ fijo, la unión retenida tiene al menos $n^{c_0}$ veces tantos puntos como filas, con $c_0>0$ fijo y $n$ suficientemente grande. Es importante que esta proposición sea uniforme en la posición del intervalo. No usamos la cota del teorema 1 de ese manuscrito, que sí restringe el inicio.

La segunda herramienta solo se necesita para obtener el corte $\lambda_0$. Con el resultado de [Shin, §5, proposición sobre tipos con número de factores grandes distinto de uno](https://github.com/La5u/erdos-711/blob/2fb09395ff8c05374229210a0979ffa41f727a47/paper/erdos711.tex), se puede sustituir $\lambda_0$ por $\alpha/(2+2\alpha)$. Para ello basta usar directamente esa proposición en las clases con dos factores grandes de la partición de §3.3, con los tipos de Shin, que incluyen la escala de la parte lisa. Las otras dos franjas de la fórmula de $C$ no usan la segunda herramienta.

### 3.2 Solo primos

Sea $D$ una obstrucción de tamaño $v$, $l=\lfloor H_0/n\rfloor$ y $L=\lfloor l/2\rfloor$. Cada primo aporta al menos $l$ puntos, así que $v>l$. Hay al menos $v/2$ primos de $D$ mayores que $L$. Tomamos una fila de $L$ múltiplos consecutivos por cada uno de ellos. Su unión $U$ tiene menos de $v$ puntos.

Sea $b(x)$ el número de filas en $x$. Por Cauchy, $\sum b(x)(b(x)-1)\gg vL^2$. Para cada par ordenado de primos distintos $(p,e)$ con filas que pasan por $x$, hay $\gg L$ múltiplos no nulos $t$ de $e$ con $x+t,x+2t$ en la fila de $e$, usando el lado más largo. El par $(p,t)$ recupera $e$ como único primo mayor que $L$ que divide $t$, pues $1\le |t|/e<L$. Recupera también $x$ pues $p>L$ solo puede dividir un punto de la fila de $e$. Hay por tanto $\gg vL^3$ pares distintos.

Para cada $p$ y clase $a$ módulo $p$ sea $m_p(a)$ el número de elementos de $U$ en la clase. Los pares cuyo segundo componente es congruente con $a$ módulo $p$ se cuentan a lo sumo $m_p(a)m_p(2a)$ veces, pues los dos puntos recuperan $t$. Sumando y usando que los primos considerados son impares,

$$
 vL^3\ll\sum_{p,a}m_p(a)^2\ll_\nu v|U|+|U|^2\ll v^2.
$$

La penúltima cota se debe a que una diferencia no nula de tamaño menor que $H_0$ tiene a lo sumo $\log H_0/\log L=O_\nu(1)$ divisores primos mayores que $L$. Esto demuestra la parte prima de (5) directamente, adaptando el recuento de filas de Shin a escalas simultáneas. El exponente de esta desigualdad para el tamaño de la familia también se deduce del [lema 2.1 de Chen y Korsky](https://arxiv.org/pdf/2607.26450v2#page=2). La restricción a primos mayores que $L$ evita aquí una pérdida logarítmica al contar divisores.

### 3.3 Todos los módulos

Elijamos $0<\sigma<\nu$ tan próximo a $\nu$ como se desee dentro de la misma franja de $C$. Tomamos $L=\lceil n^\sigma\rceil$. Probaremos que para todo $0<z<C(\sigma)$, una familia con soporte de tamaño $S\le n^z$ admite representantes en cualquier bloque de longitud $H_0$ para $n$ grande.

Seguimos la separación en clases de Shin. En las bandas $R/2<d\le R$, con $R=\lfloor n/2^i\rfloor$ hasta llegar a 1, se escribe

$$
 d=k p_1\cdots p_r,\quad L<p_1\le\cdots\le p_r,
$$

con los factores repetidos según su multiplicidad y $k$ sin factores primos mayores que $L$. Se separa por $r$, por $K\le k<2K$ con $K$ potencia de dos, y por $P_i<p_i\le2P_i$ con $P_i$ de la forma $2^jL$, $j\ge0$. Hay a lo sumo $(\log n)^{O_\sigma(1)}$ clases pues $r\le1/\sigma$. Se asigna a cada una un bloque disjunto de $RL$ enteros consecutivos dentro del original. Caben porque $\sigma<\nu$. En cada clase y para cada módulo de la familia se eligen $L$ múltiplos consecutivos, que existen porque $d\le R$.

Consideremos cualquier subfamilia no vacía de una clase. Basta por Hall que la unión de sus filas tenga al menos tantos puntos como módulos. Fijemos $\eta$ suficientemente pequeño para los lemas que se vayan a usar. Tras borrar a lo sumo $\eta L$ puntos de cada fila, cada punto retenido $x$ satisface lo siguiente.

- Tiene $n^{o(1)}$ divisores hasta $n$ sin factores primos mayores que $L$.
- En la escala de cada $p_i$, hay $O_{\sigma,\eta}(1+\min(P_i,S)/L)$ primos **del soporte** que dividen $x$. Hay también $O_{\sigma,\eta}(P_i/L)$ divisores primos de toda la escala.

En efecto, en $x=dq$ los cocientes $q$ recorren $L$ enteros consecutivos. La media del número de divisores primos distintos de $q$ hasta $L$ es $O(\log\log n)$ por la suma de recíprocos de primos y el error de redondeo. Cada primo mayor que $L$ divide a lo sumo un cociente de la fila. Sumamos tanto sobre toda la escala como sobre su intersección con el soporte y aplicamos Markov con presupuesto repartido entre las pruebas. Los primos de $d$ añaden a lo sumo $1/\sigma$ primos grandes. Para un divisor pequeño en el sentido del primer punto, su máximo común divisor con $d$ admite a lo sumo $\tau(d)=n^{o(1)}$ posibilidades, y el cociente divide $q$ y tiene como mucho $(1+\log_2 n)^{O_{\sigma,\eta}(\log\log n)}$ posibilidades.

Por tanto el número de filas en cualquier punto retenido es a lo sumo

$$
 n^{o(1)}\min\{(1+S/L)^r,\ n/L^r\}. \tag{7}
$$

La segunda cota usa $\prod_i P_i\le n$. El recuento directo de las incidencias da la desigualdad de Hall si esta expresión es menor que $L$ por una potencia fija de $n$.

Si $1/(t+2)<\sigma\le1/(t+1)$ con $t\ge3$, para $r\le t$ basta el primer término por $z<(1+1/t)\sigma$ y para $r\ge t+1$ basta el segundo. Queda el caso $\sigma>1/4$. Se excluyen así $r=0$ y $r\ge3$.

**Un factor grande.** Fijamos $k$. Si $P_1\le8L$, el recuento directo basta. En otro caso, al dividir por $k$, las filas quedan en un intervalo de diámetro menor que $4LP_1<P_1^2$. Su número $v$ es a lo sumo $S\le n^z$, con $z<3\sigma$. Por (6) la unión tiene al menos $n^{c_1}$ veces tantos puntos como filas para algún $c_1>0$. Al sumar sobre $k$ se pierde como mucho el factor $n^{o(1)}$ del primer punto de la lista.

**Dos factores grandes y $1/4<\sigma\le\lambda_0$.** Si $P_2\le8L$ basta (7) en su forma por escalas. Si no, fijamos $k,p_1$. Al dividir por $kp_1$ el diámetro es menor que $4LP_2<P_2^2$. Se tienen a lo sumo $S$ filas primas distintas en cada grupo. Usamos (6) con $\beta>\alpha$ suficientemente próximo a $\alpha$ para que

$$
 \min\{\sigma,(3\sigma-z)/(1+\beta)\}>\max(0,z-\sigma).
$$

Esto es posible precisamente en el rango requerido, pues $z<(1+2/(2+\alpha))\sigma$. El miembro izquierdo es un exponente inferior para el factor de expansión de cada grupo, salvo constantes. El derecho acota el exponente de solapamiento de los grupos, salvo $o(1)$, por la lista de propiedades de $x$ aplicada a $k$ y a los primos del soporte en la primera escala. Sumando se obtiene la expansión necesaria.

**Dos factores grandes y $\lambda_0<\sigma<1/3$.** Si $P_1\le8L<P_2$ usamos los mismos grupos, ahora con solapamiento $n^{o(1)}$ y a lo sumo $2P_2\le2n/L$ filas por grupo. Así $L^3/(2P_2)\ge n^{4\sigma-1}/2$ y (6) basta. Si ambas escalas son pequeñas se aplica el recuento directo. Si ambas superan $8L$, se fija solo $k$. Al dividir por $k$ el diámetro es menor que $8LP_1P_2$ pues $R<2d\le8kP_1P_2$. El segundo punto de la lista proporciona la cota para todos los primos de cada escala. La proposición 3 de Montero Canete se aplica con $P_1P_2\le n$ y da una ganancia de potencia fija que absorbe el solapamiento $n^{o(1)}$ entre valores de $k$.

Esto prueba Hall en cada clase. Haciendo que $\sigma$ se aproxime a $\nu$ por debajo obtenemos (5) por continuidad por la izquierda de $C$.

## 4. Conclusión

Dado $c<C(\lambda)$ escogemos $\epsilon$ suficientemente pequeño para que $c<C(\lambda-\epsilon)$. Por (5), $s(n,H')\log n\ge n^c$ para $n$ grande. Sustituimos en (2). Para primos se usa directamente el segundo miembro de (5) sin acortar. Esto prueba el teorema 1.

Rosales ya cuenta primos repartidos entre varios cocientes de una fila. Aquí marcamos grupos disjuntos en posiciones arbitrarias del bloque y extraemos una obstrucción en un subbloque con soporte controlado. Esto permite estimar la frecuencia en función del soporte mínimo. Las estimaciones de expansión de filas usadas para calcular ese soporte proceden de los trabajos citados. El argumento deja sin resolver si alguna obstrucción puede persistir para $H=n^{1+\lambda}$ con $\lambda>0$ fijo y $n$ arbitrariamente grande.
