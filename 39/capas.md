# Recuento regular de una sucesión de Sidon en todas las escalas

## Enunciado

Para $A\subseteq\mathbb N$ escribimos $A(X)=|A\cap[1,X]|$. Un conjunto es de Sidon si las sumas de dos elementos, con repetición permitida y sin distinguir el orden, son únicas. Ponemos

$$
c=\sqrt2-1,\qquad \delta=7\sqrt2-9,\qquad
g(X)=\frac{X^c}{(\log_2 X)^\delta\log_2\log_2 X}.
$$

**Teorema.** Hay un conjunto de Sidon infinito para cada una de las dos estimaciones siguientes. Los conjuntos pueden ser diferentes.

$$
A(X)=g(X)+O\left(\frac{g(X)}{(\log_2\log_2 X)^5}\right). \tag{I}
$$

$$
A(X)=X^{2/5}+O(X^{27/80}). \tag{II}
$$

En ambos casos se puede especificar una regla determinista para listar los términos hasta $X$ en tiempo polinómico en $X$. La regla es muy costosa. Para (II), todo intervalo $[X,X+C X^{15/16}]$ con $C$ suficientemente grande y $X$ grande contiene una marca, por el teorema del valor medio.

Se trata de un resultado parcial sobre el [problema 39](https://erdosproblemaday.com/problem/39). Se busca regularidad en todas las escalas. El exponente máximo de esta nota sigue siendo el de Ruzsa. [Koch, teorema 1](https://doi.org/10.5281/zenodo.25692409) ya obtiene orden de magnitud $X^c/(\log X)^\delta$ y completa diferencias. En (I) se sacrifica un factor $\log_2\log_2 X$ en el tamaño para prescribir la función de recuento con error relativo tendente a cero. No se pretende una mejora del tamaño de aquel conjunto ni se exige representar todas las diferencias.

Partimos de las capas de Koch, con el método de Cilleruelo y Ruzsa. Las usamos en índices consecutivos, llenando intervalos enteros de escalas con uno o cinco grupos según el salto del módulo auxiliar. Separamos los bordes por márgenes pequeños y tratamos las colisiones con una única marca en la última capa. El control de las pérdidas y la discrepancia local permiten seleccionar las marcas para seguir una función dada.

## 1. Capas consecutivas

Escribimos $f=g$ en (I), $f(X)=X^{2/5}$ en (II). Para $n\ge16$ entero sean

$$
N=2^n,\qquad D_n=\min\{3^j:3^j\ge1000n\},\qquad X_n=D_n N,
\qquad h_n=2D_{n+1}/D_n-1\in\{1,5\}.
$$

Las capas son $[X_n,X_{n+1})$. El parámetro $a$ es $c$ en (I) y $2/5$ en (II). Elegimos alturas

$$
U_n\asymp 2^{an} n^r/F(n),\qquad
(r,F(n))=
\begin{cases}
(9-6\sqrt2,\log_2 n) &\text{en (I)},\\
(1+a,1)&\text{en (II)}.
\end{cases}
$$

Precisamos una elección para evitar constantes no efectivas en el algoritmo. Sea $b_n=\lfloor\log_2 n\rfloor$. Tomamos

$$
U_n=2^{40}\,2^{\lfloor 8an\rfloor/8+\lfloor r b_n\rfloor}
\big/
\begin{cases}
 b_n &\text{en (I)},\\
 1 &\text{en (II)} .
\end{cases}
$$

El cociente $U_{n+1}/U_n$ es acotado y es eventualmente mayor que $6/5$, pues el primer factor variable crece al menos por $2^{3/8}$ y $b_{n+1}/b_n$ tiende a uno. Utilizamos los primos $p$ entre $5U_n/6$ y $U_n$ (extremo inferior excluido) con $p\equiv5\bmod 8$. Se ignora una capa si $U_n^2\ge N$ o si su intervalo de primos se superpone con algún intervalo de índice anterior. Esto solo suprime un número finito de capas. Denotamos por $P_n$ el número de etiquetas utilizadas.

Por el teorema de los números primos en la progresión fija, $P_n\sim U_n/(24\log U_n)$, donde $\log$ sin subíndice es natural. Así $P_n\asymp f(X_n)$, pues $r-1=c-\delta$ en (I). Distribuimos por orden los primos cíclicamente en $h_n$ grupos de tamaños casi iguales. Para $n$ grande, cada tamaño es al menos $10 f(X_n)$. En efecto $\log U_n<n$, $P_n\ge U_n/(30n)$ y $U_n\ge 2^{36}N^a n^r/F(n)$ para $n$ grande, mientras que $f(X_n)\le 3000^a N^a n^{r-1}/F(n)$.

Por $v_2(5^{2^i}-1)=i+2$, que se obtiene por cuadrados sucesivos, las potencias de cinco recorren exactamente los residuos iguales a uno módulo cuatro entre las unidades módulo $4N$. Sea $L_n(p)$ el exponente de $p$ módulo $N$ en esa enumeración. Es impar. Las reducciones a módulos menores son compatibles. Las diferencias $L_n(p)-L_n(p')$ para parejas ordenadas de primos distintos de la misma capa son distintas módulo $N$. En efecto una igualdad da una congruencia de productos cruzados módulo $4N$, que por tamaño es una igualdad y determina la pareja por factorización única.

Elegimos un entero 2-ádico impar $t$ con bits superiores independientes y uniformes. En el grupo $h\in\{1,\ldots,h_n\}$ ponemos

$$
z_n(p)=[tD_n^{-1} L_n(p)]_N,\qquad
Y_n(p)=n+D_n(hN+z_n(p)).
$$

Aquí los corchetes dan el representante en $[0,N)$. Cada grupo ocupa su subintervalo de longitud $X_n$ en la capa. Las marcas son distintas. Módulo $N$ valen $n+tL_n(p)$ y módulo $D_n$ valen $n$. Descartamos las marcas a distancia menor que $R_n=D_n\lceil N^{37/40}\rceil$ de cualquiera de los dos extremos de la capa. Llamaremos interiores a las restantes.

## 2. Un control de intervalos

Para $H$ un conjunto fijo de residuos módulo $N$, si $Z$ es la mayor discrepancia absoluta de $tD_n^{-1}H$ respecto a $|H||I|/N$ en intervalos cíclicos $I$ de residuos, se tiene

$$
\|Z\|_2\ll n\sqrt{|H|}. \tag{1}
$$

Recordamos el argumento de [Koch, sección 3](https://zenodo.org/records/25692409/files/Koch-39.pdf). El coeficiente normalizado de la indicadora del intervalo a frecuencia $0<|u|\le N/2$ es $O(1/|u|)$ por la serie geométrica. Por ortogonalidad, al promediar el cuadrado del módulo de la suma de caracteres de frecuencia $u$ sobre todos los multiplicadores, solo contribuyen pares con $u(v-v')=0\bmod N$. Hay a lo sumo $|H|\gcd(u,N)$ pares. Restringir a multiplicadores impares cuesta como mucho dos. La desigualdad triangular en $L^2$ y la suma sobre $u=2^j v$ con $v$ impar dan (1), ya que $\sum_j 2^{-j/2}<\infty$.

Fijamos tolerancias enteras

$$
T_n=\begin{cases}
\lceil P_n/b_n^5\rceil &\text{en (I)},\\
\lceil N^{27/80}\rceil &\text{en (II)}.
\end{cases}
$$

Salvo con probabilidad exponencialmente pequeña en $n$, cada grupo, antes del recorte, tiene discrepancia en sus residuos $z$ a lo sumo $T_n$. Basta aplicar (1) y Chebyshev a cada grupo. En cada subintervalo real de su región, la discrepancia correspondiente de las marcas respecto a la densidad uniforme del grupo es a lo sumo $T_n+2$, por redondeo de los extremos. En consecuencia el recorte cuesta $O(T_n)$ marcas, ya que $P_n N^{-3/40}=O(T_n)$ en ambos casos.

## 3. Colisiones que usan capas distintas abajo

Una colisión es una igualdad de sumas con pares no ordenados diferentes. Los dos lados no pueden compartir una marca. Si las cuatro están en la capa $n$, la reducción módulo $N$ y la igualdad de productos excluyen la colisión, también para dobles. Si las dos marcas de un lado están en la capa mayor $n$ y ninguna del otro lado lo está, los tamaños la excluyen. Consideramos únicamente marcas interiores.

**Máximo repetido en lados opuestos.** Supongamos que

$$
Y_n(p)-Y_n(p')=Y_m(q)-Y_l(q'),\qquad n\ge m>l.
$$

La orientación se elige para que la capa mayor de la derecha vaya primero. La congruencia módulo $D_l$, que divide $D_n$ y $D_m$, implica $D_l\mid m-l$. Por ello $l\le n/1000$. Dada la reducción de $t$ módulo $2^l$, la marca de índice $l$ está fijada. Al reducir módulo $2^m$, el coeficiente de $t$ es impar por ser suma con signos de tres exponentes impares. Queda a lo sumo una extensión módulo $2^m$, con probabilidad a lo sumo $2^{l-m}$. Ahora la parte derecha está fijada y la extensión módulo $N$ tiene probabilidad a lo sumo $2^{m-n+v}$, con $v=v_2(p-p')-2=v_2(L_n(p)-L_n(p'))$.

Por recuento de diferencias divisibles por $2^i$ entre enteros distintos hasta $U_n$,

$$
\sum_{p\ne p'} 2^v\ll n U_n^2.
$$

En efecto para cada $i$ hasta $\log_2 U_n$ hay $O(U_n^2/2^i)$ pares divisibles en ese sentido. Así para $m,l$ fijos la esperanza del número de colisiones es $O(n U_n^2 P_m P_l 2^{l-n})$. Esto también cubre $m=n$ y las coincidencias de etiquetas del mismo lado.

**Una sola marca en la capa máxima.** Escribimos la igualdad como

$$
Y_n(p)+Y_l(q')=Y_m(q)+Y_j(s),\qquad n>m\ge j.
$$

La separación del borde da $Y_j(s)\ge R_n$, pues $Y_m(q)<X_n$. Como $Y_j(s)<X_{j+1}\le D_n 2^{j+1}$, se deduce $j\ge 37n/40-1$. Si $l>n/1000$, la reducción módulo $D_{\min(l,j)}$ da $n+l=m+j$ para $n$ grande. En efecto si $l>n/1000$ el módulo supera $n$, y $|n+l-m-j|<n$ ya que $m,j\ge37n/40-1$ y $l<n$. Luego $l\ge17n/20-2$. La reducción de la igualdad de sumas módulo $2^{\min(j,l)}$ cancela las etiquetas de capa y da una igualdad de productos módulo $2^{\min(j,l)+2}$. Los productos son $2^{2an+o(n)}$ o menores y $2a<17/20$. La igualdad entera resultante es imposible al no aparecer el primo de la capa $n$ a la derecha.

Si $l\le n/1000$, fijamos $t$ módulo $2^l$ y usamos la paridad de los otros tres exponentes módulo $2^j$. La probabilidad es a lo sumo $2^{l-j}$.

Sumando ambos casos y todas las elecciones de índices, la esperanza es a lo sumo

$$
2^{(3a+(1+a)/1000-37/40+o(1))n}.
$$

El exponente es estrictamente menor que el de $T_n$, tanto para (I) como para (II). Por Markov la probabilidad de superar $T_n$ colisiones en conjunto es exponencialmente pequeña.

## 4. Dos capas con dos marcas cada una

Queda

$$
Y_n(p)-Y_n(p')=Y_m(q)-Y_m(q'),\qquad n>m.
$$

Con $M=2^m$, $U=U_n$, $B=U_m$, la reducción módulo $M$ implica

$$
pq'-p'q=4Mj,\qquad 0<|j|\le UB/(4M). \tag{2}
$$

Las etiquetas de las dos capas son disjuntas. Sea $H_{n,m}$ el conjunto de residuos $L_n(p)-L_n(p')$ de parejas ordenadas con $p\ne p'$ que admiten (2) con $q\ne q'$. Cada uno determina la pareja superior. Además la diferencia de las dos $z_n$ debe estar a distancia cíclica a lo sumo $6M$ de cero, pues $Y_m<X_{m+1}\le6MD_m$ y $D_m\le D_n$. Para $m<n/3$ el número de parejas superiores por índice $m$ es $O(M)$ por inyectividad, suficiente en los dos casos.

Cuando $m\ge n/3$, (2) da $m\le a n/(1-a)+O(\log n)$. Usamos la cota

$$
|H_{n,m}|\ll\frac{U^2 B^2}{M n^4}. \tag{3}
$$

Damos el detalle para precisar la uniformidad de la aplicación de la criba de [Koch, sección 3](https://doi.org/10.5281/zenodo.25692409). Para $q,q',j$ fijos, como $q\ne q'$ son primos, las soluciones enteras forman una progresión $(p_0+qu,p'_0+q'u)$ con parámetro en un intervalo de longitud $O(L)$, donde $L=U/B$ y $\log L\asymp n$. Para cada primo impar $\ell\le L^{1/16}$ que no divide $jqq'$ hay dos clases excluidas, diferentes por (2). Tanto $q$ como $q'$ superan $L^{1/16}$ para $n$ grande, y lo mismo vale para $p,p'$. Por la gran criba en la forma de Montgomery y Vaughan (Corolario 1 de [The large sieve](https://doi.org/10.1112/S0025579300004708)), hay $O(L/G)$ posibilidades. Aquí $G$ suma $\prod_{\ell\mid d}2/(\ell-2)$ sobre productos libres de cuadrados de esos primos hasta $\sqrt L$.

Sin truncar en $\sqrt L$ el producto de sumas da peso proporcional a la ley que incluye cada primo con probabilidad $2/\ell$, independientemente. La media de $\log d$ es a lo sumo $(\log L)/8+O(1)$ por Mertens. Por Markov se conserva al menos la mitad del peso. La otra estimación de Mertens da $G\gg n^2/\prod_{\ell>2,\ \ell\mid j}(1+2/(\ell-2))$. El producto del denominador tiene media acotada sobre $1\le |j|\le J$ para todo $J\ge1$, expandiendo por divisores y usando la convergencia de $\prod_{\ell>2}(1+2/(\ell(\ell-2)))$. Multiplicar por $O(B^2/n^2)$ parejas inferiores y sumar en $j$ prueba (3).

**Caso (I).** Por (3),

$$
|H_{n,m}|\le 2^{(2c-(1-2c)/3+o(1))n}.
$$

Aplicando (1), con probabilidad de excepción exponencialmente pequeña la discrepancia de cada uno de estos conjuntos es a lo sumo $T_n/(10n)$. El término de la media cuesta como máximo $O(M|H_{n,m}|/N)$ por capa. Escribamos $\rho=c/(1-c)=1/\sqrt2$. Por (2) y $F(m)\asymp F(n)$,

$$
m\le \rho n+\frac{2r\log_2 n-2\log_2 F(n)}{1-c}+O(1).
$$

Así, tras dividir por $P_n$, el coste de todas las medias es a lo sumo

$$
O\left(\frac{U_n}{N n^3}\sum_m U_m^2\right)
=O(F(n)^{-3-4\rho}),
$$

donde la suma va hasta el corte anterior. Se usa crecimiento geométrico, $c+2c\rho=1$ y $(3+4\rho)r=3$. Como $3+4\rho>5$, el coste es $o(T_n)$. Contamos parejas superiores, aunque hubiera varias formas de completar una colisión.

**Caso (II).** Basta promediar directamente. Para un residuo no nulo $v$ de valoración $s$, $tD_n^{-1}v$ es uniforme entre los múltiplos impares de $2^s$ módulo $N$. La probabilidad de distancia cíclica a lo sumo $6M$ es $O(M/N)$, también si $2^s>6M$, cuando es cero. Por (3) y el corte $m\le 2n/3+O(\log n)$, la suma de las esperanzas para $m\ge n/3$ es a lo sumo

$$
2^{(2a+2a\cdot 2/3-1+o(1))n}=2^{(1/3+o(1))n}.
$$

Por Markov la probabilidad de necesitar más de $T_n$ parejas es exponencialmente pequeña, ya que $27/80>1/3$.

## 5. Selección de la sucesión

Para cada colisión en la lista original de marcas interiores se borran todas sus marcas cuyo índice de capa es máximo entre los cuatro. No se recalculan las colisiones tras los borrados. Queda un conjunto de Sidon, pues toda colisión habría sido eliminada a más tardar en su capa superior.

Sea $E_n$ el suceso de que alguna discrepancia de grupo antes del recorte exceda $T_n$, o que el borrado por colisiones quite más de $20T_n$ marcas de la capa $n$. Por los apartados anteriores $\mathbb P(E_n)\le 2^{-n/1000}$ para todo $n$ suficientemente grande. En efecto en (II) el margen de exponentes más pequeño usado en Markov es $27/80-1/3=1/240$, y en (I) el margen para el segundo momento en (1) con (3) es $(1-2c)/3$. Los demás márgenes son mayores que $1/1000$. En particular casi seguramente solo ocurre un número finito de estos sucesos.

Fijamos tal $t$. Para todo intervalo $[v,w)$ dentro de una capa suficientemente grande hay al menos

$$
f(w)-f(v)-O(T_n)
$$

marcas supervivientes en él. En efecto antes de los descartes, cada subintervalo de longitud $X_n$ asignado a un grupo tiene densidad uniforme de referencia al menos $10 f(X_n)/X_n$, y $0\le f'(x)\le f(X_n)/X_n$ en toda la capa para $n$ grande. Se suman a lo sumo cinco errores de discrepancia y el coste total de los descartes. En particular la misma cota para un intervalo que atraviesa capas vale con el error de la última capa salvo un factor constante, pues $\sum_{j\le n} T_j=O(T_n)$ eventualmente por comparación con una exponencial multiplicada por potencias de $n$ y de $\log n$. Las excepciones iniciales se absorben en la constante.

Recorremos los enteros $m$ desde 16. Para cada uno elegimos un racional $u_m$ con $|u_m-f(m)|\le 1$. Si hay marca superviviente en $m$, la tomamos cuando el recuento anterior es menor que $u_m$. El recuento nunca excede $f(m)+O(1)$ porque $f$ es eventualmente creciente. Para la otra desigualdad, sea $v$ la última marca superviviente que se omitió antes o en $m$. Entonces ya se tenían al menos $f(v)-1$ marcas y se tomaron todas las supervivientes siguientes hasta $m$. Se aplica la cota de intervalo con extremos $v+1,m+1$ y se usan los incrementos acotados de $f$. Si no hubo omisión, se aplica la cota desde el inicio. Resulta $A(m)=f(m)+O(T_n)$ para $X_n\le m<X_{n+1}$. La misma estimación se extiende a $X$ real. Sustituyendo $T_n$ se obtienen (I) y (II).

## 6. Regla determinista

Cada $E_n$ se decide con los bits de $t$ módulo $2^n$ y tiempo $2^{O(n)}$. Se pueden enumerar enteros, probar primalidad por divisiones, formar las tablas de potencias por multiplicaciones sucesivas, comprobar las sumas por enumeración y calcular las discrepancias en todos los intervalos de residuos. Los redondeos de las alturas solo precisan raíces enteras o comparaciones de números cuadráticos, elevando a la octava potencia para las etiquetas. Las aproximaciones $u_m$ se pueden hacer por intervalos racionales, por ejemplo con las series de exponencial y logaritmo tras reducción de rango, con precisión absoluta uno en tiempo polinómico en $m$. Se fija una regla única de aproximación, independiente del límite de enumeración solicitado.

A partir del bit inicial impar, dado el prefijo módulo $2^k$, se comparan las dos extensiones por un bit. Se toma la que minimiza

$$
\sum_{16\le n\le4000k}\mathbb P(E_n\mid\text{extensión}),
$$

resolviendo empates a favor del bit cero. Se calcula cada probabilidad por enumeración exacta de las extensiones necesarias. Sea $V_k$ la misma suma condicional sobre **todos** los $n$ para el prefijo elegido de $k$ bits. Al pasar al hijo la parte truncada no sube respecto a la suma truncada del padre, por la propiedad de la media. La cola del hijo es a lo sumo $2^k\sum_{n>4000k}\mathbb P(E_n)$, cuyo total sobre $k$ es finito por la cota exponencial eventual. Por tanto $V_k$ está acotado. Cada suceso que ha ocurrido para $n\le k$ contribuye uno a $V_k$. Solo ocurren finitas excepciones, sin necesitar el umbral a partir del cual valen las cotas analíticas.

Para listar hasta un entero $X$ se genera completa la última capa que lo intersecta, incluso las marcas por encima de $X$ en esa capa, y se filtra al final. Su extremo derecho no supera $6X$. Las capas posteriores no borran marcas de esta capa ni de las anteriores. Así bastan $O(\log X)$ bits del prefijo común. El trabajo para elegir el bit siguiente es $2^{O(k)}$ por enumeración, lo que establece la cota polinómica declarada. Esta parte es un argumento de computabilidad y complejidad, no un cálculo práctico de los primeros términos de la regla.


## 7. Variación del factor de pérdida

Más generalmente, para cada racional fijo $0<\beta\le1$ hay una sucesión de Sidon que satisface

$$
A(X)=\frac{X^c}{(\log_2 X)^\delta(\log_2\log_2 X)^\beta}
\left(1+O_\beta((\log_2\log_2 X)^{-5\beta})\right).
$$

En (I) se reemplazan $F(n)$ por $(\log_2 n)^\beta$, el divisor $b_n$ de $U_n$ por $b_n^\beta$ y el divisor $b_n^5$ de $T_n$ por $b_n^{5\beta}$. La nueva función objetivo sigue siendo eventualmente creciente con la misma cota para su derivada en cada capa. El cociente de los nuevos divisores consecutivos sigue tendiendo a uno, y $F(m)\asymp F(n)$ para $n/3\le m\le n$. El cálculo del apartado 4 conserva el ahorro $F(n)^{-3-4\rho}=o(F(n)^{-5})$ respecto a $P_n$. Los demás márgenes son exponenciales y las nuevas comparaciones exactas en las capas se obtienen elevando a un múltiplo común de los denominadores. No se toma $\beta=0$.
