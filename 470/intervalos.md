# Erdős 470(i) · Elevación simultánea de divisores y una cota para el factor común

Nota de investigación para el [problema 470(i)](https://erdosproblemaday.com/problem/470). El punto de partida es el [trabajo de Javi Lopez, secciones 3 y 4](https://github.com/Javilop/erdos-470-odd-weird/blob/cbc1afb9608b1bd7f67865b848ea62905922f050/paper.tex), evaluado en [jxes3n](https://erdosproblemaday.com/submission/jxes3n). Se retoman su intervalo de sumas con huecos acotados, la construcción con dos grupos de primos y el argumento del primer fallo. [Regnier, Run 239](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/run239.md) ya incorpora varias potencias a la vez y [Run 220](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/run220.md) obtiene un factor común polinómico para cierto prefijo en el caso libre de cuadrados de rango polinómico. Aquí los criterios cuantitativos para bloques permiten controlar el fallo por $k+R^2$ y tratar un producto especificado de potencias exactas.

## Resultado

Un entero positivo $n$ es extraño si $\sigma(n)>2n$ y ninguna suma de divisores propios distintos vale $n$. Aquí $\sigma$ suma todos los divisores positivos, $s(n)=\sigma(n)-n$, $I(n)=\sigma(n)/n$ y $\omega(n)$ cuenta los factores primos distintos. Usamos logaritmos naturales.

**Teorema.** Sean $y$ el menor primo de un número extraño $n$ y $k=\omega(n)$. Para $y$ suficientemente grande y $k\le e^y$, ponemos

$$
 M=\prod_{\substack{p\mid n\\p\le e^{2y}}}p^{v_p(n)},
 \qquad G=\gcd(M,\sigma(M)).
$$

Entonces, con una constante absoluta,

$$
 G\le k^{1+O(\log\log y/\log y)}. \tag{1}
$$

En particular, para cualquier $\theta\ge2$ fijo, si $k\le y^\theta$ entonces

$$
 G\le k(\log y)^{O_\theta(1)},\qquad \Omega(G)\le \lfloor\theta\rfloor,
$$

donde $\Omega$ cuenta los primos con multiplicidad. La segunda afirmación se deduce de $y^{\Omega(G)}\le G$. El máximo común divisor entre cualquier subproducto de potencias exactas de $M$ y su suma de divisores divide a $G$, por multiplicatividad. Por tanto, en el rango $k\le y^{2.07}$ del primer resultado de Lopez, la cota baja de tres a dos y alcanza todos los primos hasta $e^{2y}$. También vale dos para cada exponente fijo $\theta<3$ con $\theta\ge2$.

Para cualquier $\theta<4$ fijo y $k\le y^\theta$ se tiene la cota más precisa

$$
 G\le(1/4+o(1))k\log k .
$$

De aquí $\Omega(G)\le1$ si $k\le c_0 y^2/\log y$ para cualquier $0<c_0<9/2$ fijo e $y$ suficientemente grande, usando también el hueco inicial de la sección 5. Todas las cotas se mantienen si en $M$ sustituimos el extremo $e^{2y}$ por $\exp(cy^2)$ para cualquier $0<c<2^{1736/3375}$ fijo.

Además, si $k\le y^\theta$ y $p_1,p_2$ son dos factores de $G$, contados con multiplicidad, entonces $p_1p_2\le y^\theta(\log y)^{O_\theta(1)}$. Esto restringe sus posiciones, además de su número.

## 1. Sumas de divisores y capas

Para una familia finita de enteros positivos de suma total $S$, usamos la propiedad $\mathcal I(T,R)$ de Lopez. Se exige $2T\le S$, que las sumas de subconjuntos incluyan todos los enteros de $[T,S-T]$ y que la diferencia entre dos sumas alcanzables consecutivas sea a lo sumo $R$. Aquí $T,R$ son enteros positivos. Añadir un peso $v\le S-2T+1$ conserva la propiedad. Los intervalos centrales se solapan o son adyacentes, y los conjuntos de sumas sin y con el nuevo peso tienen amplitudes solapadas o adyacentes y conservan sus propios extremos.

Si $F$ tiene la propiedad y $f\in F$, entonces

$$
 f\le R+\sum_{\substack{b\in F\\b<f}} b. \tag{2}
$$

En efecto, si la suma de los pesos menores es inferior a $f$, no hay suma alcanzable estrictamente entre esos dos números.

Sea ahora $F$ la familia de divisores propios de $u>1$, con $\mathcal I(T,R)$, y pongamos $S=s(u)$, $L=S-2T+1$. Suponemos $S\ge4T$ y $p S\ge2u$ para cada nuevo primo que se vaya a añadir. Todas las potencias nuevas serán de primos ajenos a $u$ y sus exponentes serán arbitrarios, positivos y enteros.

**Lema de elevación.** Las siguientes dos operaciones conservan $\mathcal I(T,R)$ para los divisores propios del producto.

- Incorporar $p^a$ si $pR\le L$.
- Incorporar $B=\prod_{j=1}^r p_j^{a_j}$, con $r\ge8R$ primos distintos $P<p_j\le2P$ y $2P\le L$.

**Prueba.** Para cualquier producto nuevo $B$ queremos insertar primero todas las capas $tF$ con $t\mid B$. Estas capas son disjuntas por coprimalidad. La de $t=1$ ya está presente. Si el total de los pesos disponibles antes de una capa, menos $2T-1$, es al menos $tR$, se puede insertar toda la capa en orden creciente por (2).

En la primera operación, para $t=p^j$ con $1\le j\le a$ ya está disponible la capa de $p^{j-1}$. Se tiene $p^{j-1}S-2T+1\ge p^{j-1}L\ge p^j R$, como se necesita.

En la segunda operación comenzamos por insertar el peso $p_j$ de cada capa simple, posible porque $p_j\le L$ y $1\in F$. Luego completamos esas capas. Al insertar el peso $p_j f$ con $f>1$, además de los pesos anteriores de la propia capa ya disponemos de la capa $F$ y de los $r-1$ primos restantes. Como $L+(r-1)P\ge p_j R$, la desigualdad (2) vuelve a bastar.

Completadas las capas simples, insertamos las demás por orden creciente de $t$. Para $t\mid B$ con $\Omega(t)\ge2$ se cumple

$$
 \sum_{\substack{t'\mid B\\t'<t}}t'\ \ge\ \frac{rt}{8P}. \tag{3}
$$

Si $t$ contiene al menos $r/2$ primos distintos, se divide $t$ por cada uno de ellos para obtener al menos $r/2$ divisores distintos, de tamaño al menos $t/(2P)$. En caso contrario, se quitan de $t$ dos ocurrencias fijas de primos, posiblemente iguales, y se introduce un primo de $B$ ausente en $t$. Hay al menos $r/2$ elecciones distintas. Los nuevos divisores están por debajo de $t$ para $P>2$ y valen al menos $t/(4P)$. La hipótesis de $r$ primos distintos en el intervalo garantiza $P>2$.

Por tanto, antes de insertar $tF$, si $V$ denota la suma en (3), la cantidad disponible es al menos

$$
 SV-2T+1\ \ge\ LV\ \ge\ rt/4\ \ge\ tR.
$$

Finalmente, en ambas operaciones faltan los pesos $ut$ con $t\mid B$, $t<B$. Cada uno es a lo sumo $uB/p_*$, siendo $p_*$ el menor primo de $B$. Las capas ya introducidas tienen suma $S\sigma(B)\ge SB$, y $SB-2T+1\ge SB/2\ge uB/p_*$. Se pueden añadir todos los pesos restantes. Esto prueba el lema.

## Ejemplo en el que ninguna elevación individual sirve

Sea $u=5005=5\cdot7\cdot11\cdot13$. Sus quince divisores propios tienen suma $3059$. Dan $3026$ sumas distintas, con último hueco de la mitad inferior en $57$ y distancia máxima entre sumas consecutivas igual a $4$. Así se tiene $\mathcal I(58,4)$ y $L=2944$.

Tomemos los 32 primos entre $1009$ y $1223$, incluidos los extremos. Para cualquiera de ellos, los divisores de $up$ menores que $u$ son los divisores propios de $u$ y el nuevo primo $p$, puesto que $5p>u$. Suman a lo sumo $4282$. No hay suma de divisores de $up$ entre $4283$ y $5004$. En consecuencia, ningún primer paso individual conserva la propiedad. En cambio, al incorporarlos todos juntos el segundo caso del lema se aplica con $P=1000$, $r=32$ y $R=4$.

El [código de comprobación](capas.py) reproduce los datos finitos del ejemplo y controla (3) en varios productos.

## 2. Qué ocurre si no cabe ninguna operación

Supongamos que los divisores propios de $M$ tienen $\mathcal I(T,R)$ con $T,R^2,k=o(M)$ y $s(M)\ge M/2$. Más adelante verificaremos estas hipótesis. Partiendo de $M$, incorporemos potencias exactas de $n$ por cualquiera de las operaciones mientras sea posible. No es necesario mantener el orden global de los primos.

En cualquier etapa $u$ se tiene $G\mid u$ y $G\mid\sigma(u)$, al tratarse de potencias exactas. Además, $s(u)/u\ge s(M)/M$ por multiplicatividad de $\sigma(u)/u$. Si $G\le T$ ya disponemos de una cota. Supongamos por tanto $G>T$.

No se puede alcanzar una etapa con $\sigma(u)\ge2u$. En la igualdad bastaría tomar todos los divisores propios. En la desigualdad estricta el exceso $s(u)-u$ sería múltiplo positivo de $G$ y pertenecería a $[T,s(u)-T]$. Tomando el complemento de una suma que da el exceso se representaría $u$. Multiplicar los divisores usados por $n/u$ daría una representación de $n$.

Por finitud, se llega a un $u$ deficiente sin ninguna operación disponible. Tenemos $S=s(u)$, $L=S-2T+1\ge u/4$. Todo primo pendiente supera $L/R$. Cada intervalo

$$
 (L/2^{j+1},L/2^j],\qquad j\ge0,\quad 2^j<R,
$$

contiene menos de $8R$ de esos primos. Para los primos pendientes por encima de $L$ empleamos solo su número. En total

$$
 \Lambda=\sum_{\substack{p\mid n\\p\nmid u}}\frac1p
 \ \le\ \frac{k}{L}+\sum_{2^j<R}\frac{8R\,2^{j+1}}{L}
 \ \le\ \frac{k+32R^2}{L}=o(1). \tag{4}
$$

La abundancia de $n$ y $\sigma(n)/n\le(\sigma(u)/u)e^{2\Lambda}$ implican

$$
 G\le 2u-\sigma(u)<\sigma(u)(e^{2\Lambda}-1)
 \ll u\Lambda\ll k+R^2.
$$

Se concluye en todos los casos

$$
 G\ll T+k+R^2 . \tag{5}
$$

### Una variante con constante explícita

Vamos a precisar (5) bajo la hipótesis adicional $kR^2+TR=o(M)$, automática en la sección 5 por las cotas exponenciales allí obtenidas. Además de las operaciones anteriores, en cuanto ninguna elevación individual sea posible, consideramos todos los primos pendientes hasta $L$, ordenados como $p_1<\cdots<p_r$. Cada uno supera $L/R$ y $R^2=o(L)$. Si $G>T$ y $r>0$, se tiene $u-L\le p_1$. En efecto, por la imposibilidad de la elevación individual se cumple $\Lambda\le kR/L$ y, por abundancia y $\prod(1-1/p)\ge1-\Lambda$ para los primos pendientes, $2u-\sigma(u)<2u\Lambda=O(kR)$. Así $u-L=2u-\sigma(u)+2T-1=o(L/R)$. Basta ahora para añadir simultáneamente todas las potencias de estos $r$ primos que

$$
 A=L\sum_{i=1}^r 1/p_i\ge R,\qquad L+u+\sum_{i>1}p_i\ge Rp_1.
$$

En efecto, insertamos los pesos $p_i$ y luego el peso $u$, que ya cabe por $u\le L+p_1$ y es divisor propio del nuevo producto. Lo omitiremos al insertar los pesos finales. Completamos la capa $p_1 F$ mediante la segunda condición y (2). Las demás capas simples ya caben pues $S p_1>LR\ge p_i R$ para $y$ grande. Sea $B$ el nuevo producto de potencias. Para un divisor compuesto $t\mid B$, probaremos que $L\sum_{t'\mid B,\ t'<t}t'/t\ge R$, como en (3).

* Si algún factor $p_j$ de $t$ puede sustituirse por un $p_i$ menor que no divide a $t$, un solo término basta, pues $L p_i/p_j>L/R>R$.
* En caso contrario los primos que dividen a $t$ forman un segmento inicial. Dividir por cada uno aporta $L/p_i$ por primo presente. Quitamos dos factores fijos $q,q'$ de $t$, posiblemente iguales, e introducimos cada $p_i$ ausente. Estos nuevos divisores son distintos de los anteriores, pues contienen un primo ausente. Son menores que $t$ por $qq'>(L/R)^2>L$, y cada uno aporta $L p_i/(qq')\ge L/p_i$ ya que $p_i$ es mayor que los factores presentes. La suma alcanza $A$.

Esto permite completar las capas y los pesos restantes como en la sección 1. Al detenerse con todas las operaciones agotadas, $A=0$ si $r=0$. En caso contrario, o $A<R$ o, poniendo $a=L/p_1$, se cumple $r-1<R-a(1+u/L)$ y $A\le ar<a(R+1-2a)$ porque $L\le u$. En todos los casos $A\le R+(R+1)^2/8$. Por tanto $\Lambda\le(k+R+(R+1)^2/8)/L=o(1)$. El producto de Euler da $2u-\sigma(u)<2u\Lambda$ por $\prod(1-1/p)\ge 1-\Lambda$ sobre los primos pendientes. En particular $L/u=1-o(1)$. Si $G>T$, obtenemos en esta variante

$$
 G\le(2+o(1))\big(k+R+(R+1)^2/8\big).
$$

## 3. Localización de dos grupos de primos

Sea $b=\log\log y/\log y$. Tomamos una constante absoluta $C$ suficientemente grande y definimos

$$
 Y=y(\log y)^3,\qquad X=k^{1/2+Cb}.
$$

Llamamos bueno a un intervalo diádico $[x,2x)$, $x$ potencia de dos, si contiene al menos $x/\log^2 x$ primos que dividen $n$.

**Lema.** Existen dos intervalos buenos $[x,2x),[z,2z)$ dentro de $[Y,X]$ tales que

$$
 x(\log x)^3\le z\le x^{11/10}. \tag{6}
$$

**Prueba.** La abundancia implica $\sum_{p\mid n}1/p\ge\log 2-O(1/y)$ por el producto de Euler y la cota de la suma de cuadrados inversos. También $k\gg y$. Al poner $K=k(\log k)^2$, los primos mayores de $K$ aportan a lo sumo $1/\log^2 k$. Por la fórmula de Mertens $\sum_{p\le v}1/p=\log\log v+c_0+O(1/\log v)$, resulta $\log k\ge(2-o(1))\log y$. Usamos aquí y en la prueba los mismos resultados clásicos sobre primos que [Lopez, sección 2](https://github.com/Javilop/erdos-470-odd-weird/blob/cbc1afb9608b1bd7f67865b848ea62905922f050/paper.tex).

Para $y$ grande se tiene $X\le K$. Acotando por todos los primos de $(X,K]$ y restando la cola,

$$
 \sum_{\substack{p\mid n\\p\le X}}\frac1p
 \ge \log\frac{2\log X}{\log K}-O(1/\log y)
 \ge \log(1+2Cb)-O(b).
$$

La constante implícita de la última cota es independiente de $C$, pues $\log\log k/\log k=O(b)$. Los primos de $[y,Y)$ cuestan $O(b)$.

Por otro lado, si no hay dos intervalos como en (6), la masa recíproca de los primos presentes en $[Y,X]$ es $O(b)$ con constante independiente de $C$. En efecto, los dos intervalos incompletos de los extremos cuestan $O(1/\log Y)$ usando $\pi(v)\ll v/\log v$. Los intervalos no buenos tienen coste total $\ll\sum_{j\ge\log_2 Y}j^{-2}\ll1/\log Y$. Para los buenos, elegir el primer $x_1$ y agrupar con él todos los que empiezan antes de $x_1(\log x_1)^3$. Repetir con el primer intervalo bueno aún sin agrupar. Por ausencia de (6), $x_{i+1}>x_i^{11/10}$. Cada grupo cuesta $O(\log\log x_i/\log x_i)$ porque contiene $O(\log\log x_i)$ intervalos y cada uno cuesta $O(1/\log x_i)$. Sumando y usando $\log x_i\ge(11/10)^{i-1}\log Y$ se obtiene $O(b)$. Esto contradice la cota inferior para $C$ grande fijo e $y$ suficientemente grande.

El argumento superior vale con cualquier extremo derecho en vez de $X$ si no existe un par de la forma (6).

## 4. Construcción de un intervalo central

Elegimos un par que cumpla (6) con $x$ mínimo. Sea $m$ el producto de las potencias exactas de $n$ de los primos de ambos intervalos. Por sus tamaños,

$$
 \log m\ge x/\log x\gg y(\log y)^2,\qquad
 s(m)/m\ge1/(2\log^2 x).
$$

Vamos a obtener para los divisores propios de $m$ la propiedad $\mathcal I(T,R)$ con

$$
 R=2x,\qquad T\ll x(\log x)^{10}. \tag{7}
$$

En el primer intervalo emparejamos primos consecutivos sin repetirlos. La suma de los huecos no supera $x$, de modo que al menos la mitad de los pares tiene hueco $\ll\log^2 x$. Por el principio del palomar hay $\gg x/\log^4 x$ pares con un hueco común $h\ll\log^2 x$. Tomamos solo $\lfloor(\log x)^{10}\rfloor$ de esos pares. Escogiendo un miembro de cada par se realiza una progresión de paso $h$ cuya amplitud inicial es $H=h\lfloor(\log x)^{10}\rfloor$.

Mientras $H<4hx$, ponemos $D=\min(H,x)$. Agrupamos los primos aún disponibles del primer intervalo por residuo módulo $h$ y por subintervalos de longitud $D$. Hay $O(hx/D)$ grupos. Mientras queden al menos $x/(2\log^2x)$ primos, uno contiene $\gg D/\log^4 x$ de ellos. El menor y el mayor forman un par de diferencia múltiplo de $h$, no mayor que $H$ y de tamaño $\gg D/\log^4 x$. Al elegir uno de los dos, se amplía la progresión en esa diferencia, porque las dos progresiones trasladadas se solapan. Hasta alcanzar $x$ la amplitud crece por un factor al menos $1+c_1/\log^4 x$, con $c_1>0$ absoluto. Después aumenta en al menos $c_1 x/\log^4 x$ por paso. Bastan en total $O(\log^6 x)$ pares adicionales. Quedan por tanto los primos exigidos durante todo el procedimiento.

Sean $A,C'$ los extremos finales de la progresión. La suma de todos los primos emparejados es $A+C'$. Tomamos otros $h-1$ primos disponibles de suma $W\le2hx$. Sus sumas de subconjuntos cubren todos los residuos módulo $h$, porque cada primo es una unidad módulo $h$ y trasladar por una unidad aumenta el conjunto de residuos al unirlo al original, salvo si ya se tienen todos. Así se cubre $[A+W,C']$ eligiendo el residuo correcto y restando la suma elegida. Es un intervalo central de amplitud al menos $2hx$, con $T=A+W$ como en (7). El hueco máximo no supera $2x$, pues basta considerar las sumas parciales de todos los pesos utilizados, cada uno a lo sumo $2x$.

Insertamos los restantes primos del primer intervalo, con lo que la amplitud es $\gg x^2/\log^2 x>2z$. Insertamos los del segundo, y la amplitud alcanza $\gg z^2/\log^2 z>4x^2$ por (6). Insertamos los productos de dos primos distintos del primero y se llega a $\gg x^4/\log^4 x>4z^2$.

Finalmente incorporamos todos los divisores propios aún ausentes en orden creciente. Los de hasta dos factores primos, contados con multiplicidad, ya caben. Para cualquier otro divisor propio $v$, los divisores menores que él suman mucho más que $v$ por las siguientes razones.

- Si $v$ contiene al menos $x^{4/5}$ primos distintos, elegimos un primo $p$ cuya multiplicidad en $v$ sea menor que en $m$. Quitamos de $v$ dos factores primos distintos de $p$ y distintos entre sí, e introducimos $p$. Se obtienen $\gg x^{8/5}$ divisores diferentes, con cociente respecto de $v$ entre $x/(4z^2)$ y $2z/x^2$. Son menores que $v$ y suman $\gg x^{2/5}v$.
- Si contiene menos, quitamos tres ocurrencias fijas de primos e introducimos dos primos distintos del segundo intervalo ausentes en $v$. Hay $\gg z^2/\log^4 z$ resultados. Sus cocientes respecto de $v$ están entre $1/(8z)$ y $4z^2/x^3<1$. Su suma es $\gg zv/\log^4z$.

En cada paso la suma de los pesos ya utilizados es al menos $4T$ y, en los dos últimos casos, al menos $2v$. Por tanto se conserva $\mathcal I(T,R)$. Queda demostrada (7).

## 5. Llegar hasta $M$

Por $k\le e^y$ e $y$ grande se tiene $X\le e^y$, y $m\mid M$. Mientras se añaden potencias exactas de $M$ se cumple $pR\le e^{2y}2X\le2e^{3y}$. Por la cota de $\log m$ y la de $s(m)/m$, este valor es menor que $s(m)-2T+1$. La única condición que puede faltar para la primera operación del lema es $p\,s(u)\ge2u$.

Si $s(m)/m\ge2/y$, se cumple siempre por monotonía de $s(u)/u$. En otro caso, $1/(2\log^2x)<2/y$, luego $x>\exp(\sqrt y/2)$. En particular $4y^2<x$ para $y$ grande. Por minimalidad de $x$ no hay un par como en (6) dentro de $[Y,4y^2]$. El argumento superior de la sección 3, junto con la estimación de $[y,Y)$, da $\sum_{p\mid n,\ p\le4y^2}1/p=O(b)$. Los primos mayores de $e^{2y}$ cuestan a lo sumo $k/e^{2y}=o(1)$.

Añadimos primero las potencias exactas pendientes de $M$ con primos superiores a $4y^2$. Se cumple $p\,s(m)/m\ge4y^2/(2\log^2 x)\ge2$. Después se tiene $s(u)/u\ge\sum_{p\mid u}1/p\ge \log2-o(1)$ por abundancia y las dos cotas anteriores. Podemos ya incorporar todos los primos restantes de $M$.

En ambos casos llegamos a $M$ con (7). También $\sigma(M)/M\ge 2\exp(-2k/e^{2y})$ por la abundancia de $n$, por lo que $s(M)\ge M/2$. Se tiene $T,R^2,k=o(M)$ por la cota de $\log m$. La sección 2 da

$$
 G\ll T+k+R^2\ll k+X^2\ll k^{1+2Cb}.
$$

Esto implica (1).

### Mejor hueco cuando $k\le y^\theta$, con $\theta<4$ fijo

Fijemos $\delta>0$, $D=(1+\delta)\sqrt{k\log k}$ y $K=(1+\delta)k\log k$. Por el teorema de los números primos entre $D$ y $K$ hay al menos $k$ primos para $k$ grande. Por comparación con esos primos, la masa de los primos de $n$ mayores que $D$ no excede $\log(\log K/\log D)+o(1/\log k)$, por la [forma con resto de Mertens, lema 2.2](https://math.dartmouth.edu/~carlp/doiA-aa190627-20-1.pdf#page=2). Por abundancia, los de hasta $D$ aportan al menos

$$
 \log(2\log D/\log K)-o(1/\log k)\gg_\delta 1/\log k.
$$

Son al menos una constante por $y/\log k$ primos, todos pertenecientes a $M$, y su suma es $\gg_\delta y^2/\log k>2x$ por $\theta<4$ y la definición de $X$.

Para acotar solo el hueco, introducimos primero $1$ e $y$ y después los demás primos de hasta $D$ que dividen a $n$. El hueco inicial es $y-1$. Cada primo posterior de este grupo da como máximo un hueco nuevo de $\max(0,D-y-1)$ entre la suma total previa y el nuevo peso, pues ya están $1$ e $y$. Cuando se solapan las amplitudes de las dos copias, se mantiene la cota anterior del hueco. Después insertamos los demás primos del primer intervalo de la sección 4, todos menores que la suma ya disponible. A partir de ahí seguimos el orden de las secciones 4 y 5 omitiendo los pesos que ya hayan entrado. Todo peso posterior era a lo sumo la suma anterior más uno en la construcción original, y adelantar pesos no disminuye la suma disponible a su llegada. Un peso de ese tamaño conserva la cota del hueco por solapamiento o adyacencia de las amplitudes. La ventana con extremo $T$ se obtiene por la construcción original, independientemente de este nuevo orden. Podemos por ello usar $R=\max(y-1,\lceil D\rceil-y-1)$ en la variante de la sección 2. Se tiene $D\ge y$ por la masa positiva hasta $D$. Como $T=o(k)$, resulta $G\le((1+\delta)^2/4+o(1))k\log k$. Hacer tender $\delta$ a cero da la cota anunciada.

Si $k\le c_0 y^2/\log y$ con $0<c_0<9/2$ fijo, elegimos $\delta$ suficientemente pequeño para que $(1+\delta)\sqrt{2c_0}<3$. Entonces $D/y\le(1+\delta)\sqrt{2c_0}+o(1)$ y $R/y$ queda estrictamente por debajo de dos con margen fijo. Por $k=o(y^2)$ y $T=o(k)$, resulta $G<y^2$.

### Ampliación del producto

Ya tenemos para el $M$ original $\log G=O(y)$, $I(M)\ge 2\exp(-2k/e^{2y})$ y $I(M)\le 2+T/M$, pues un exceso de al menos $T$ daría una representación por la ventana. Las secciones 1 y 2 de la [prueba del teorema 2](PRUEBA.md) se aplican también a $M$ con $P=y$. Si $\log M>2y^2$, la longitud necesaria ya es inmediata. En el caso restante lo único necesario sobre el factor común era $(\log G)/(y\log y)=o(1)$ y sobre el índice $\log I(M)=\log 2+o(1/\log y)$. En consecuencia $\log M\ge(2^{1736/3375}-o(1))y^2$.

Así cualquier primo pendiente hasta $\exp(cy^2)$ cumple $pR<M/4$ para $y$ grande, pues $\log R=O(y)$. La primera operación de la sección 1 permite incorporar todas sus potencias conservando los parámetros. Se vuelve a aplicar la sección 2, ahora con el máximo común divisor del producto ampliado. Se obtienen las mismas cotas, incluida la de la variante en su rango.

## 6. Por qué el argumento no decide la existencia

La elevación individual de [jxes3n](https://erdosproblemaday.com/submission/jxes3n) exige que $pR$ quepa al añadir una potencia. Los grupos de la sección 1 permiten salvar ese obstáculo si hay bastantes primos en la misma escala. La cota del factor común sigue siendo necesaria, pero no garantiza una contradicción. La última parte de aquel trabajo usa $q+1\mid\sigma(q^a)$ para $a$ impar. Para exponentes pares se puede hacer que todo el factor común desaparezca por completo.

En efecto, sea $\mathcal P$ un conjunto finito de primos impares y $\ell$ un primo mayor que todos ellos. Si $u=\prod_{q\in\mathcal P}q^{\ell-1}$, entonces $\gcd(u,\sigma(u))=1$. Para $p,q\in\mathcal P$ con $p=q$ se tiene $\sigma(q^{\ell-1})\equiv1\bmod p$. Para $p\ne q$ y $q\equiv1\bmod p$ la suma vale $\ell\bmod p$. En el caso restante la divisibilidad por $p$ exigiría que el orden de $q$ módulo $p$ fuese $\ell$, imposible porque $\ell>p-1$.

Incluso se puede elegir $\mathcal P$ con menor primo $y$ y $|\mathcal P|=y^{2+o(1)}$ de forma que $u$ sea abundante. Basta tomar los primos consecutivos desde $y$ hasta que $\prod_{q\in\mathcal P}(1+1/q)>2$. Mertens y el teorema de los números primos dan ese tamaño. Estos ejemplos solo muestran que la abundancia y el tamaño de $k$ no fuerzan por sí solos un factor común grande. No son contraejemplos de la pregunta de Erdős. En particular, el argumento no excluye que la condición adicional de minimalidad de un hipotético extraño permita avanzar más.
