# El exceso relativo de un número extraño y el tamaño de su prefijo

Resultado parcial para [Erdős 470(i)](https://erdosproblemaday.com/problem/470). La existencia de números extraños impares sigue sin decidirse en este trabajo.

Sea $N$ abundante y sin representación como suma de divisores propios distintos. Sean $P$ su menor primo e $I(N)=\sigma(N)/N$. Usamos logaritmos naturales. La primera parte de la prueba es el [teorema 1 sobre prefijos](PREFIJO.md). Lo que sigue no supone que $N$ sea primitivo, ni acota el número o tamaño de los primos o sus exponentes.

**Teorema 2.** Cuando $P$ tiende a infinito se tiene, para $\alpha=1736/3375$,

$$
 0<I(N)-2\le\exp\big(-(2^\alpha-o(1))P^2\big).
 \tag{1}
$$

Aquí $2^\alpha>1.428$. Más precisamente, el prefijo $m$ del teorema 1 cumple $\log m\ge (2^\alpha-o(1))P^2$. Si cada primo de $N$ en $(P^{43/25},P^{161/80}]$ tiene exponente impar, entonces

$$
 \log m\gg P^{161/80}\log P,\qquad
 I(N)-2\le \exp(-cP^{161/80}\log P)
 \tag{2}
$$

para cierta constante absoluta $c>0$.

Por ejemplo, en cualquier divisor abundante $M\mid N$, si $r$ es primo y divide a $N/M$, se requiere

$$
 (v_r(M)+1)\log r\ge(2^\alpha-o(1))P^2.
$$

Basta observar que $I(Mr)-I(M)=I(M)/(r\,\sigma(r^{v_r(M)}))\ge r^{-v_r(M)-1}$, y que $I(N)\ge I(Mr)$. Para un primo nuevo esto da una exclusión directa por tamaño. La misma consecuencia con la escala de (2) vale en el caso indicado.

[Regnier, Run 245](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/run245.md) obtuvo el coeficiente general 1 y una cota más fuerte para cuadrados. Ya dio la escala de (2) para exponentes impares y la consecuencia sobre supervivencia de potencias. Su prueba solo necesita la imparidad en la franja indicada para esa escala. Aquí se propone subir el coeficiente general a $2^\alpha$, y controlar un prefijo mediante [parejas de capas de divisores](PREFIJO.md#4-capas-emparejadas). Las ideas de contar primos $p\mid q+1$ que dividen también al entero proceden de [Regnier, Run 221](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/audit221.md) y aparecen asimismo en [Lopez](https://erdosproblemaday.com/submission/jxes3n). La resta mediante un multiplicador aparece en [el análisis de estabilidad para cuadrados de Regnier](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/squares245.md#stability-at-the-minimum-size). La novedad propuesta es combinar una proporción local de primos ausentes o repetidos en cada escala con la optimización del corte $tP^2$ en el caso general. En el [apéndice sobre el factor común](intervalos.md) se desarrolla una cota específica en términos del número de primos distintos.

## 1. Muchos primos no pueden tener exponente uno

Para probar (1) podemos suponer $\log m\le 2P^2$, pues en caso contrario basta el teorema 1. Escribamos $X=P^2$. Dado cualquier intervalo fijo $0<a<b$, probaremos que

$$
 \#\{aX<q\le bX:\ q\ \text{primo},\ v_q(m)\ne1\}
 \ \ge\ (\alpha-o(1))\frac{(b-a)X}{\log X}.
 \tag{3}
$$

Se incluyen los primos ausentes, de exponente cero. La afirmación vale incluso en intervalos con $b<1$.

**Receptores.** Por el teorema 1, con $G=\gcd(m,\sigma(m))$, tenemos $\log G\ll P^{1/5}$ y $\log I(m)=\log 2+o(1/\log P)$. La suma de $1/p$ sobre primos $p\in[P,X]$ ausentes de $m$ es $O(1/\log P)$. En efecto, por Mertens todos los primos de esa franja aportan $\log 2+o(1/\log P)$, los de $m$ por encima de $X$ aportan a lo sumo $\log m/(X\log X)$ y al aproximar $\log I(m)$ por la suma sobre sus primos el error es $O(1/P)$. También

$$
 \sum_{p\mid G}1/p\le\frac{\log G}{P\log P}=o(1).
$$

Fijemos $0<\delta<1/4$. Para $aX<q\le bX$, consideremos los factores primos $p\mid q+1$ en $P<p\le q^{1-\delta}$. Para $X$ grande todos son menores que $X$. Si $v_q(m)=1$, entonces $q+1\mid\sigma(m)$, de modo que cada uno de esos $p$ o está ausente o divide a $G$. Por Brun–Titchmarsh, cada $p$ admisible recibe a lo sumo $O_{b,\delta}(X/(p\log X))$ primos $q$ en la progresión $-1\bmod p$. Sumando, solo $o(X/\log X)$ primos con exponente uno pueden tener un factor de ese tipo.

**Masa de factores grandes.** Promediamos sobre los primos $q\in(aX,bX]$ con pesos iguales. Sea $p_q$ el mayor factor primo de $q+1$ y definamos $W_q=(\log p_q)/\log X$ si $p_q>P$, y cero en otro caso. Se tiene

$$
 \mathbb E W_q\ge 1/2-o(1).
 \tag{4}
$$

Damos el detalle del argumento clásico de factores de primos desplazados para precisar la escala y el signo. La suma de $\log(q+1)$ en el intervalo es $(b-a+o(1))X$. Fijado $0<\epsilon<1/4$, la contribución de los divisores primos $p\le X^{1/2-\epsilon}$, contados una vez por cada $q$, es

$$
 \big(\operatorname{Li}(bX)-\operatorname{Li}(aX)\big)
 \sum_{p\le X^{1/2-\epsilon}}\frac{\log p}{p-1}+o(X)
 =(1/2-\epsilon+o(1))(b-a)X.
$$

Aquí se aplica Bombieri–Vinogradov en ambos extremos con cualquier ahorro mayor que dos potencias de logaritmo, absorbiendo el peso $\log p$. Para $X^{1/2-\epsilon}<p\le C\sqrt X$, con $C>\max(1,\sqrt{b+1})$ fijo, Brun–Titchmarsh da un coste $O_b(\epsilon X)+o(X)$ por sumación de $\log p/(p-1)$.

Las contribuciones adicionales de potencias $p^j$, $j\ge2$, son $o(X)$. Hasta $\sqrt X$ se usa Brun–Titchmarsh y la convergencia de $\sum_{p,j\ge2}\log p/\varphi(p^j)$, entendiendo la suma sobre todos los primos y $j\ge2$. Por encima de $\sqrt X$ basta contar múltiplos hasta $bX+1$ y usar la cola convergente de $\sum_{p,j\ge2}\log p/p^j$. Queda a lo sumo un factor superior a $C\sqrt X$ por $q$, y se cuenta en $W_q$. Haciendo tender $\epsilon$ a cero se obtiene (4).

**Conversión a densidad.** Para $0<s<1/4$ fijo,

$$
 \limsup_{X\to\infty}\Pr(W_q>1-s)\le \frac{8s}{(1-s)^2}.
 \tag{5}
$$

En efecto, escribimos $q=dp-1$ con $p>X^{1-s}$, $d$ par y $d\le (b+1)X^s$. Aplicamos el [lema 1 de Ding](https://arxiv.org/pdf/2402.09829#page=3) a las formas $n,dn-1$ en $((aX+1)/d,(bX+1)/d]$, de longitud $Y=(b-a)X/d$. El discriminante en valor absoluto es $d$. Hay una raíz módulo cada primo divisor de $d$ y dos para los demás, igual que en su fórmula (3) con el otro signo. El número para cada $d$ es a lo sumo

$$
 (16C_2+o(1))\frac{Y}{\log^2 Y}
 \prod_{\ell\mid d,\ \ell>2}\frac{\ell-1}{\ell-2},
 \qquad C_2=\prod_{\ell>2}\left(1-\frac{1}{(\ell-1)^2}\right),
$$

con productos sobre primos y error uniforme por $\log Y\ge(1-s)\log X+O_{a,b}(1)$. Al expandir en divisores impares libres de cuadrados se obtiene

$$
 \sum_{\substack{d\le H\\2\mid d}}\frac1d
 \prod_{\ell\mid d,\ \ell>2}\frac{\ell-1}{\ell-2}
 \le\frac{1+\log H}{2}\prod_{\ell>2}\left(1+\frac1{\ell(\ell-2)}\right)
 =\frac{1+\log H}{2C_2}.
$$

Dividiendo por el número de primos del intervalo resulta (5).

Para $\eta=1/16$, la identidad de integración de las colas, con $W_q\le 1+O_b(1/\log X)$, da

$$
 \mathbb E W_q\le (1-\eta)\Pr(W_q>0)
 +\int_0^\eta\Pr(W_q>1-s)\,ds+o(1).
$$

Como el integrando está entre cero y uno, el límite superior de la integral es a lo sumo la integral del límite superior. Por (5) no supera $4\eta^2/(1-\eta)^2$. Con (4),

$$
 \liminf\Pr(W_q>0)\ge
 \frac{1/2-4\eta^2/(1-\eta)^2}{1-\eta}=\frac{1736}{3375}.
$$

Los casos $p_q>q^{1-\delta}$ cuestan a lo sumo $16\delta/(1-2\delta)^2+o(1)$ en proporción por (5) con $s=2\delta$, pues $q\ge aX$ y podemos tomar $\delta<1/8$. El resto con $W_q>0$ y $v_q(m)=1$ tiene proporción nula por el apartado de receptores. Dejando tender $\delta$ a cero se prueba (3).

## 2. Coste de las potencias

Para una constante fija $t>0$ sea $\lambda=tX\log(tX)$. Por el teorema 1,

$$
 \sum_{q\mid m,\ q\ {\rm primo}} 1/q=\log 2+o(1/\log X).
$$

En $\log m-\lambda\sum_{q\mid m,\ q\ {\rm primo}}1/q$ el mínimo término posible asociado a un primo $q\ge P$ es $\min(0,\log q-\lambda/q)$. Si $v_q(m)\ne1$ lo podemos sustituir por $\min(0,2\log q-\lambda/q)$. Para $q\le tX$ la mejora en la cota inferior es entonces

$$
 g(q)=\min(\log q,\lambda/q-\log q).
$$

Para $q>tX$ la cota original ya es cero. Por tanto

$$
 \log m\ge\sum_{P\le q\le tX}\log q+
 \lambda\left(\log 2-\sum_{P\le q\le tX}1/q\right)
 +\sum_{\substack{P\le q\le tX\\v_q(m)\ne1}}g(q)+o(X),
$$

donde todas las sumas son sobre primos. Por el teorema de los números primos y [Mertens con resto $o(1/\log X)$, lema 2.2](https://math.dartmouth.edu/~carlp/doiA-aa190627-20-1.pdf#page=2) los dos primeros términos suman $(t-t\log t+o(1))X$. En efecto, la suma recíproca vale $\log 2+\log t/\log X+o(1/\log X)$.

Para $q/X=r$ en cualquier compacto de $(0,t]$, $g(q)/\log X$ converge uniformemente a $\min(1,t/r-1)$. Usamos (3) en una partición fija de $[a,t]$, tomando el mínimo de la función en cada tramo. Refinamos después de pasar al límite inferior y finalmente hacemos $a$ tender a cero. La contribución inferior por unidad de $X$ de la última suma es al menos

$$
 \alpha\int_0^t\min(1,t/r-1)\,dr=\alpha t\log 2.
$$

Concluimos que $\log m/X\ge t(1-\log t+\alpha\log 2)-o(1)$. Escogiendo $t=2^\alpha$ se obtiene la longitud anunciada y (1) por el teorema 1. Al usarlo, $6F(m)^4/m$ decrece para $m$ grande.

## 3. Exponentes impares en una franja

Usamos la estimación de aristas ponderadas de [Regnier, cálculo cuantitativo de Run 221](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/audit221.md#quantitative-replacement-for-the-shifted-prime-estimate). Indicamos exactamente la parte utilizada para separar esa estimación del nuevo argumento. Si $\log m>P^3$ ya se tiene (2). De otro modo, $\log G\le4P^{3/10}$ por el teorema 1.

Sean $a=43/25$, $b=161/80$, $\delta=9/1000$. Para cada primo $P^a<q\le P^b$ se toman los primos $p\mid q+1$ con $\max(P,\sqrt q)\le p\le q^{1-\delta}$ y se asigna a cada pareja peso $(\log p)/(q\log q)$. La estimación citada da peso total al menos $\kappa-o(1)$ y peso entrante en $p$ a lo sumo $(C+o(1))/p$ uniformemente, con

$$
 \kappa=(1/2-8\delta/(1-\delta)^2)\log(b/a)
 -2\int_a^2\log\left(\frac{u}{2u-2}\right)\frac{du}{u},
 \qquad C=2\log\frac{1-a(1-\delta)/b}{\delta},
$$

y $\kappa/(1+C)>\log(b/2)+10^{-5}$. El peso saliente de $q$ es a lo sumo $(1+o(1))/q$ por factorización. La estimación trata solo de primos, sin hipótesis sobre $m$.

Sea $U$ la masa recíproca de los primos ausentes de $m$ entre $P$ y $P^b$. Si ambos extremos están presentes, $p\mid G$, ya que la potencia de $q$ en $m$ es la misma que en $N$ y su exponente es impar. Tales receptores tienen masa a lo sumo $(\log G)/(P\log P)=o(1)$. Así $\kappa\le(1+C)U+o(1)$. Pero por Mertens y el teorema 1,

$$
 \log 2\le \log b-U+\sum_{\substack{p\mid m\\p>P^b,\ p\ {\rm primo}}}1/p+o(1).
$$

La suma final es mayor que una constante positiva para $P$ grande. Se requieren $\gg P^b$ primos de $m$ por encima de $P^b$, lo que prueba (2). Esta sección traslada al prefijo la estimación de Regnier para un subproducto de potencias exactas. El exponente $161/80$, el cálculo de las aristas y la deducción de la escala del exceso relativo son de Regnier.
