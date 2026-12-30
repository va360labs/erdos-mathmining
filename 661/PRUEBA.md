# Distancias desde centros arbitrarios a una cuadrícula densa. Orden óptimo de la pérdida por excepciones

Valentín Ayesa · 30 de diciembre de 2026 · Investigación con OpenAI Codex (GPT-6) · Resultado parcial para [Erdős 661](https://erdosproblemaday.com/problem/661).

## 1. Enunciado

Sean $G_M=\{0,\ldots,M-1\}^2$, $B\subseteq G_M$ y $D_x(B)$ el número de distancias **positivas** distintas desde $x\in\mathbb R^2$ a $B$. Fijamos $0<\delta<1$. Para $0<\epsilon<1$ sea $C_\delta(\epsilon)$ el supremo de las constantes $c\ge0$ para las cuales, para todo entero $M$ suficientemente grande en función de $\delta,\epsilon,c$ y todo $B$ con $|B|\ge\delta M^2$, se cumple

$$
\#\{x\in\mathbb R^2:D_x(B)< c M^2/\sqrt{\log M}\}<\epsilon M^2.
$$

La cardinalidad se toma en todo el plano. Los logaritmos sin subíndice son naturales. Sea $\Phi$ la función de distribución normal estándar. Para $0<\epsilon<\exp(-e)$ escribamos

$$
q_\delta=\Phi^{-1}(1-\delta),\qquad T=\log\log\log(1/\epsilon).
$$

**Teorema.** Cuando $\epsilon$ tiende a cero con $\delta$ fijo,

$$
\boxed{\displaystyle
 C_\delta(\epsilon)\asymp_\delta
 \frac{\exp\!\big(-(\log 2-1/2)T-(\log 2)q_\delta\sqrt T\big)}{\sqrt T}.}
\tag{1}
$$

Las constantes de comparación pueden depender de $\delta$. Primero se fija $\epsilon$ y luego se toma $M$ suficientemente grande. No se afirma uniformidad para $\epsilon$ dependiente de $M$.

Esto responde a la pregunta sobre el exponente de $\log\log(1/\epsilon)$ para densidad fija en el primer problema de la [sección 7 de Leon Thanh Le](https://github.com/ovolee37/erdos-661-preprints/blob/a1fc785ffaa5fe243dbee8c5e6d4d0407d0e1900/paper3/source/main.tex#L1516). El exponente de la pérdida es $\log 2-1/2$. La fórmula da además la corrección por el cuantil normal y el factor $1/\sqrt T$. Para $\delta=1/2$ el cuantil es cero.

La construcción de la cota superior da simultáneamente un conjunto de al menos $\epsilon M^2$ centros de la propia cuadrícula, disjunto de $B$, con la misma cota para el número **total** de distancias cruzadas. Así se obtiene el mismo orden si en la definición se exige una cota para la unión de distancias desde cualquier conjunto de al menos $\epsilon M^2$ centros externos a $B$. La cota inferior se deduce tomando un solo centro fuera del conjunto excepcional.

En el [problema 661](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/661.lean) se permite que los dos conjuntos de igual tamaño sean arbitrarios. Aquí hay que suponer denso en una cuadrícula uno de los lados. La conclusión cualitativa para densidad positiva ya es de Le. El problema general queda abierto en esta nota.

### Antecedentes y estrategia

Seguimos a [Le, secciones 4 y 6](https://github.com/ovolee37/erdos-661-preprints/tree/a1fc785ffaa5fe243dbee8c5e6d4d0407d0e1900/paper3) en agrupar centros por altura, excluir una dirección por primo descompuesto, estimar el segundo momento en los centros y usar una subcuadrícula de periodo primorial para la construcción. Le obtiene una pérdida con exponente 2 y un ejemplo con exponente $\log 2-1/2-o(1)$. Aquí separamos los pares por el logaritmo del coste de los primos pequeños. Aplicamos una criba distinta en cada franja, **condicionada a los residuos que fijan la franja**. El error total resulta del orden de la masa de una franja. Para la cota opuesta cambiamos la distribución de los divisores mediante un peso exponencial. Damos el argumento completo.

## 2. Herramientas aritméticas y probabilísticas

Escribimos $Q(z)=z_1^2+z_2^2$, identificando los vectores enteros con enteros gaussianos. Llamaremos descompuestos a los primos racionales $p\equiv1\bmod4$. Usamos los siguientes resultados clásicos.

- Por [Mertens en progresiones, Williams](https://doi.org/10.1016/0022-314X(74)90032-8), $\sum_{p\le v,\ p\equiv1(4)}1/p=\frac12\log\log v+O(1)$ para $v\ge3$. También usaremos $\sum_{p\le v}(\log p)/p\ll\log v$, por la cota de Chebyshev y sumación parcial.
- El [teorema de Landau y Ramanujan](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LandauRamanujan.pdf#page=7) da $N(X)\sim c_*X/\sqrt{\log X}$ con $c_*>0$ para el número de enteros positivos hasta $X$ representables por $Q$.
- Usamos la [desigualdad de Berry y Esseen para sumandos independientes](https://courses.grainger.illinois.edu/ece534/fa2026/Notes2026/ECE534L11%2C12.pdf#page=9). El error uniforme de aproximación normal tras centrar y dividir por la desviación típica $\sigma$ es a lo sumo una constante absoluta por la suma de los terceros momentos absolutos centrados dividida por $\sigma^3$.

Para un primo descompuesto, en dos coordenadas uniformes módulo $p^a$,

$$
\Pr(p^a\mid Q(z))=(a+1-a/p)p^{-a}. \tag{2}
$$

Una raíz de $-1$ módulo $p$ se levanta a todas las potencias, pues la derivada es invertible. Un cambio lineal invertible convierte $Q$ en el producto de dos coordenadas uniformes independientes. Se suman los casos en que la primera tiene valuación de $0$ a $a-1$ y el caso en que se anula módulo $p^a$.

Consideremos, sobre los descompuestos hasta $W$, variables independientes $V_p$ con probabilidades de cola (2). Las tres sumas siguientes se consideran por separado, con sumandos independientes dentro de cada una.

1. $\sum\log_2(1+V_p)$.
2. Una suma de Bernoulli de parámetros $2/p-1/p^2$.
3. Una suma de Bernoulli de parámetros $2/(p+1)$.

Cada una tiene media y varianza $\log\log W+O(1)$ y suma de terceros momentos absolutos centrados $O(1+\log\log W)$ para $W\ge5$. En la primera, cada momento bruto de orden $1,2,3$ del sumando es $2/p+O(p^{-2})$ por (2), pues el aporte de $V_p\ge2$ es $O(p^{-2})$. Las otras dos se calculan directamente. Por tanto, si $\log\log W=T+O(1)$ con error absoluto, sus distribuciones en $T+u\sqrt T$ son $\Phi(u)+O(1/\sqrt T)$, uniformemente en $u$. Aquí se usa que cambiar el centro y la varianza en $O(1)$ cambia la aproximación normal uniformemente en $O(1/\sqrt T)$. En particular, cualquier intervalo de longitud uno tiene probabilidad $O(1/\sqrt T)$.

## 3. Cota superior por una construcción periódica

Fijemos $\epsilon$ pequeño y pongamos $z=\frac12\log(1/\epsilon)$ y $J=\prod_{p\le z,\ p\equiv1(4)}p$. Por el teorema de los números primos en la progresión, $\log J=(1/2+o(1))z$, así que $J^{-2}>2\epsilon$ y $J^{-2}=o(1/\sqrt T)$. Sean

$$
A=J\mathbb Z^2\cap G_M,\qquad
B=\{b\in G_M\setminus A:\omega_J(Q(b))\ge k\},\qquad
k=\lfloor T+q_\delta\sqrt T-C_1\rfloor ,
$$

donde $\omega_J$ cuenta los primos distintos de $J$ que dividen al argumento. Podemos suponer $k\ge1$. Para $\epsilon$ fijo y $M$ tendiendo a infinito los residuos de la cuadrícula son uniformes en el límite. Por (2) y el teorema chino del resto, la distribución límite de $\omega_J$ es la segunda del apartado 2 con $W=z$. Puesto que $\log\log z=T+O(1)$ y la densidad normal en $q_\delta$ es positiva, escoger $C_1=C_1(\delta)$ suficientemente grande garantiza una probabilidad de al menos $\delta+2/\sqrt T$ para la cola desde $k$. Eliminar $A$ cuesta $o(1/\sqrt T)$ en densidad límite. De aquí $|B|\ge\delta M^2$ y $|A|\ge\epsilon M^2$ para $M$ grande.

Todos los cuadrados de distancias cruzadas son enteros representables $m\le 2M^2$ con $\omega_J(m)\ge k$, pues $a-b\equiv-b\bmod J$. Entre los enteros representables hasta $X$, la probabilidad de divisibilidad por un divisor $l$ de $J$ es $N(X/l)/N(X)$, por la caracterización de las sumas de dos cuadrados mediante los exponentes pares de los primos $3\bmod4$. Para $J$ fijo converge a $1/l$. Por inclusión y exclusión, $\omega_J$ en este segundo modelo converge en distribución a $Z$, suma de Bernoulli independientes de parámetros $1/p$.

Al multiplicar la probabilidad de cada resultado por $2^Z$ y normalizar, se obtiene la tercera ley del apartado 2, que denotamos por $\Pr_*$. El factor de normalización es

$$
\mathbb E 2^Z=\prod_{p\mid J}(1+1/p)\asymp\sqrt{\log z}\asymp e^{T/2}.
$$

En consecuencia

$$
\Pr(Z\ge k)=\mathbb E 2^Z\sum_{j\ge0}2^{-k-j}\Pr_*(Z=k+j)
\ll e^{T/2}2^{-k}/\sqrt T.
$$

Para cada $\epsilon$ fijo tomamos $M$ suficiente para que el error de paso al límite sea menor que esta última escala. Multiplicar por $N(2M^2)$ acota el número total de distancias cruzadas. Para cualquier constante estrictamente mayor que la cota superior así obtenida tras normalizar, todos los centros de $A$ son excepcionales. Esto prueba el sentido superior de (1).

## 4. Reducción para la cota inferior

Solo consideramos $\epsilon$ suficientemente pequeño según $\delta$. Escribimos $n=M^2$ y supondremos que hay al menos $\epsilon n$ centros que ven menos radios que una constante pequeña por la escala de (1) multiplicada por $n/\sqrt{\log M}$. Si ningún radio positivo contiene tres puntos, $D_x(B)\ge (|B|-1)/2$, que basta. En otro caso el centro es el circuncentro de tres puntos enteros no alineados. Restar las ecuaciones cuadráticas proporciona dos ecuaciones lineales independientes con coeficientes $O(M)$ y términos independientes $O(M^2)$. Por la regla de Cramer,

$$
x=s/d,\quad s\in\mathbb Z^2,\quad d>0,\quad\gcd(s_1,s_2,d)=1,\quad
d\ll M^2,\quad |s|\ll M^3.
$$

Agrupamos los centros por $R\le\max(d,|x|/M)<2R$, con $R=1,2,4,\ldots$. Tenemos $R\le M^4$ y, para $b\ne x$,

$$
1\le t_x(b)=Q(s-db)\le M^{10}. \tag{3}
$$

En cada intervalo fijamos $d$, los dos residuos de $s$ módulo $d$ y el cuadrado de lado $M$ de la partición de $\mathbb Z^2$ que contiene $\lfloor x\rfloor$ por coordenadas. Hay a lo sumo $C_0R^5$ grupos, pues $\sum_{d<2R}d^2\ll R^3$ y bastan $O(R^2)$ cuadrados. Como $\sum_R1/R=2$, existe un grupo $X$ de centros excepcionales con

$$
|X|\ge \frac{\epsilon n}{4 C_0 R^6}. \tag{4}
$$

Las diferencias de dos centros de $X$ son vectores enteros de longitud a lo sumo $2M$.

### Cómo contar un radio

Por factorización única en $\mathbb Z[i]$, dado $t>0$ el vector $s-db$ de norma cuadrada $t$ se determina hasta cuatro unidades fijando, para cada primo descompuesto, la distribución de $v_p(t)$ entre los dos factores conjugados. Los demás primos no dan elecciones. Si $p\mid d$, la clase $s-db\equiv s\bmod p$ tiene al menos una coordenada no nula. Por tanto, si $p\mid t$, solo uno de los dos factores gaussianos puede dividir al vector, y cuál de ellos queda fijado por $s$. Esos primos no cuestan elecciones.

También usaremos la siguiente observación para $R$ grande. Consideremos una parte $t_0$ de $t$ formada por potencias completas de primos descompuestos, con $t_0\le R/100$. Fijadas todas las distribuciones restantes, escribimos $s-db=w v$ con el mismo $w$ en todos los casos y $Q(v)=t_0$, permitiendo las unidades en $v$. Hay a lo sumo una elección realizable de $v$. Si $d\ge R$, dos elecciones satisfacen $w(v-v')\equiv0\bmod d$. Multiplicando por $\overline{v-v'}$ y usando que las dos coordenadas de $w$ son conjuntamente coprimas con $d$, se obtiene $d\mid Q(v-v')\le4t_0<d$. Si $|x|\ge RM$, la igualdad de radios y el diámetro de la cuadrícula dan

$$
|v-v'|\le\frac{\sqrt{2t_0}}{R-\sqrt2}<1.
$$

En ambos casos $v=v'$. La coprimalidad usada en el primero se sigue de que un primo común a las dos coordenadas de $w$ y a $d$ dividiría las dos coordenadas de $wv=s-db$ y por ello también las de $s$.

## 5. Criba de una dirección y varianza condicionada

De momento $R\le M^{1/10}$. Ponemos

$$
W=(\log(2R/\epsilon))^2,\quad
\eta_m=\frac1{20(8m+12)},\quad Y_m=M^{\eta_m},
$$

donde $m\ge1$ es entero. Para cada $\epsilon$ solo utilizaremos un número finito de valores de $m$ independientes de $M$. Siempre tomamos $M$ bastante grande para que $Y_m>W$. En esta sección los primos de la criba son los descompuestos $W<p\le Y_m$ con $p\nmid d$. Fijamos para cada uno una raíz $i_p^2=-1\bmod p$ y $\ell_p(v)=v_1+i_p v_2\bmod p$. Definimos

$$
S_x^{(m)}=\{b\in G_M:\ell_p(s-db)\ne0\text{ para todo primo de la criba}\},\qquad
P_m=\prod_{p}(1-1/p).
$$

En un radio positivo que sobrevive, la distribución entre conjugados para cada primo de la criba está fijada. Por Mertens, omitir los divisores de $d$ solo aumenta el producto, luego

$$
P_m\gg\sqrt{\log W/\log M} . \tag{5}
$$

Trabajaremos en una clase $b\equiv b_0\bmod l$ dentro de $G_M$, con $l$ coprimo con los primos de la criba y $l\le M^{1/4}$. Las probabilidades y esperanzas en esta clase son uniformes. Escribimos $P=P_m$, $S_x=S_x^{(m)}$. Si $x,x'\in X$ son distintos, las condiciones que se evitan en $b$ coinciden módulo $p$ exactamente cuando $\ell_p(x-x')=0$. En particular, el factor local para sobrevivir en ambos conjuntos es $1-1/p$ en ese caso y $1-2/p$ en el otro. Se tiene

$$
\begin{aligned}
\Pr(S_x)&=P(1+O(e^{-m}+M^{-1/2})),\\
\Pr(S_x\cap S_{x'})&\le P^2(1+O(e^{-m}+M^{-1/2}))F(x-x'),\\
F(v)&=\prod_{p:\ell_p(v)=0}(1-1/p)^{-1}
\end{aligned} \tag{6}
$$

con el último producto sobre los primos de la criba y con constantes absolutas.

**Prueba de (6).** En el modelo de residuos independientes la probabilidad de exclusión por $p$ es $g_p=1/p$ o $2/p$. Para aproximar el producto de supervivencia $\prod(1-g_p)$, dividimos los primos en bloques $j\ge0$ según $Y_m^{2^{-j-1}}<p\le Y_m^{2^{-j}}$, siempre restringidos a la criba. Por Mertens, $\sum_{p\in j}g_p\le C$ y $P_j'=\prod_{p\in j}(1-g_p)$ está acotado inferiormente por una constante absoluta positiva.

Sea $E_{j,k}$ la suma de productos de $k$ indicadores de exclusión distintos del bloque, con $E_{j,0}=1$. Definimos

$$
r_j=2(m+j),\quad U_j=\sum_{k=0}^{r_j}(-1)^k E_{j,k},\qquad \Delta_j=E_{j,r_j+1}.
$$

Bonferroni sitúa el indicador de supervivencia del bloque entre $U_j-\Delta_j$ y $U_j$. En particular $U_j\ge0$. Por telescopaje, para todos los bloques juntos sirven las cotas superior e inferior

$$
U=\prod_j U_j,\qquad L=U-\sum_j\Delta_j\prod_{i\ne j}U_i .
$$

En el modelo independiente $\mathbb E E_{j,k}\le C^k/k!$. Por tanto $\sum_j\mathbb E\Delta_j/P_j'\ll e^{-m}$, usando el decrecimiento factorial, y ambas medias difieren del producto de supervivencia en un error relativo $O(e^{-m})$. En detalle, con $a_j=\mathbb E\Delta_j/P_j'$, la razón de la media superior al producto está entre $1$ y $\exp(\sum a_j)$, y la de la diferencia de medias es a lo sumo $\exp(\sum a_j)\sum a_j$.

Cada monomio tiene periodo divisor de un producto $q$ de primos distintos con a lo sumo $2(m+j)+1$ en el bloque $j$. Por las series geométricas, $q\le Y_m^{4m+6}\le M^{1/20}$. Dentro de la clase módulo $l$, las frecuencias relativas de los residuos módulo $q$ difieren de las uniformes en un error multiplicativo $1+O(lq/M)$ por recuento en cada coordenada. El teorema chino del resto identifica la media uniforme de cada monomio con su media independiente. La suma de las medias de los monomios con coeficientes en valor absoluto es $\le 2\prod_p(1+g_p)\ll\log M$. En efecto, en la suma correctora de $L$ el bloque que excede su truncamiento queda determinado por el monomio. El error absoluto es $O(M^{-7/10}\log M)$ y el producto de supervivencia es $\gg1/\log M$, lo que basta. Para la intersección se usa además $1-2/p\le(1-1/p)^2$.

**Segundo momento.** Sea $X'\subseteq X$ de tamaño $a$ con

$$
a\ge |X|/\max(1,T^2).
$$

Para $V(b)=\sum_{x\in X'}{\bf1}_{S_x}(b)$, en cualquiera de las clases permitidas,

$$
\mathbb E\big(V/P-a\big)^2\ll a^2\left(e^{-m}+\frac1{\log(2R/\epsilon)}+o_M(1)\right). \tag{7}
$$

El último término es uniforme para $\epsilon$ fijo en los rangos indicados. Para probarlo ponemos $k=\lfloor W\rfloor$. La condición $\ell_p(v)=0$ define un ideal primo de índice $p$ en $\mathbb Z[i]$. Para un producto cuadrado libre $r$ de estos primos racionales, imponerlas simultáneamente da un ideal principal de índice $r$, una copia girada y escalada por $\sqrt r$ de la cuadrícula. Hay $O(n/r)$ vectores no nulos en él de longitud $\le2M$, y ninguno si $r>4M^2$. Expandiendo $F(v)^k$ y usando $(1-1/p)^{-k}-1\ll k/p$ para $p>W$,

$$
\sum_{0<|v|\le 2M} F(v)^k\ll n\prod_p(1+O(k/p^2))\ll n,
$$

pues $k\sum_{p>W}1/p^2=O(1)$. Para cada $x$ las diferencias $x-x'$ son distintas. Por Hölder y (4),

$$
\frac1a\sum_{x'\in X',\ x'\ne x}F(x-x')\le (C n/a)^{1/k}
\le 1+O(1/\log(2R/\epsilon)).
$$

Aquí $\log(C n/a)\ll\log(2R/\epsilon)$, incluso con la pérdida $T^2$. La expansión del cuadrado en (7), junto con (6), da la afirmación. El término diagonal relativo es $O(1/(aP))=o_M(1)$ por (4), (5) y $R\le M^{1/10}$.

## 6. Centros de altura alta

Si $R\ge1/\epsilon$, probamos para algún $x\in X$ la cota más fuerte $D_x(B)\gg_\delta n/\sqrt{\log M}$. La idea es dejar sin coste los factores primos pequeños usando la separación del apartado 4.

Si $R\le M^{1/10}$, tomamos $m$ suficientemente grande en función de $\delta$, fijo. Usando (7) con $l=1$, $X'=X$ y Cauchy, para $\epsilon$ pequeño y $M$ grande se tiene

$$
\sum_{x\in X}|B\cap S_x|\ge(\delta/2)nP|X|.
$$

Para $b\ne x$ sea $t_0$ la parte de $t_x(b)$ en primos descompuestos $p\le W$ que no dividen $d$. Probaremos que

$$
\sum_{b\in S_x,\ b\ne x}\log t_0\ll nP\log W. \tag{8}
$$

En efecto, para $p^a\le M^{1/4}$, (2) y (6) en progresiones módulo $p^a$ acotan el número de términos con $p^a\mid t_x(b)$ por $O(nP(a+1)/p^a)$, pues la clase antes de la criba contiene $O(n/p^{2a})$ puntos. Para $M$ grande, $W\le M^{1/8}$. Por (3), cada valuación completa es a lo sumo 80 veces la truncada a $\lfloor\log M/(4\log p)\rfloor$. Sumando y usando la estimación de Chebyshev se obtiene (8).

Como $\log W=O(\log\log(2R))$ en este régimen, los pares con $t_0>R/100$ cuestan $o_{\epsilon\to0}(nP|X|)$ por Markov. Quitar $b=x$ cuesta a lo sumo $|X|$. Quedan $\gg_\delta nP|X|$ pares. Las distribuciones de los primos de la criba y de los divisores de $d$ están fijadas. Los primos mayores que $Y_m$ tienen suma de exponentes a lo sumo $10/\eta_m$ por (3), de modo que aportan como máximo $2^{10/\eta_m}$ elecciones. Para cada elección la parte $t_0$ se recupera sin ambigüedad por el apartado 4. Esto prueba la cota por promedio.

Si $R>M^{1/10}$ no necesitamos criba. Reemplazamos $W$ en (8) por $Z=R^\kappa$ con $0<\kappa<1/32$, usamos $S_x=G_M$ y $P=1$. La misma prueba funciona por recuento directo, ya que $Z\le M^{1/8}$. Escogiendo $\kappa$ pequeño en función de $\delta$, al menos $\delta n/2$ blancos $b\in B$ distintos de $x$ satisfacen $t_0\le R/100$ para cada $x\in X$. La suma de exponentes de primos mayores que $Z$ es a lo sumo $100/\kappa$. El mismo argumento da $\gg_\delta n$ distancias.

## 7. Altura baja. Descomposición por franjas

Nos queda $R<1/\epsilon$. En este caso $W$ está acotado en función de $\epsilon$ y

$$
\log W\asymp\log\log(1/\epsilon)=e^T,\qquad \log\log W=T+O(1).
$$

Ponemos $K=\lceil T+q_\delta\sqrt T+C_2\rceil$ con $C_2>0$ fijo que se escogerá según $\delta$. Para $p\le W$ descompuesto definimos

$$
v_{x,p}(b)=
\begin{cases}
v_p(Q(s-db)) & p\nmid d,\\
v_p(Q(b)) & p\mid d.
\end{cases}
$$

Se permite $v_p(0)=+\infty$. La segunda línea introduce una variable auxiliar para que la distribución sea uniforme entre centros, aunque esos primos no cuestan elecciones. Tomamos $J_0=2^{K+1}+1$ y escribimos

$$
Z_x(b)=\sum_{p\le W,\ p\equiv1(4)}
\log_2(1+\min(v_{x,p}(b),J_0)),\qquad
l=\prod_{p\le W,\ p\equiv1(4)}p^{J_0}.
$$

La condición $Z_x(b)\le K$ y todas las franjas siguientes quedan determinadas por $b\bmod l$. La truncación no altera ningún valor que quede por debajo o en el umbral. El módulo $l$ es fijo una vez fijados $\epsilon,\delta,R$ y las constantes del umbral. Solo hay un número finito de valores diádicos $R<1/\epsilon$, por lo que para $M$ grande se tiene $l\le M^{1/4}$ en todos ellos. Sobre los residuos uniformes la ley hasta $K$ coincide con la primera ley del apartado 2 por (2) y el teorema chino del resto.

Sea $B_*>0$ una constante fija, que podremos hacer tan grande como haga falta. Eligiendo $C_2=C_2(\delta,B_*)$ suficientemente grande, para $T$ y luego $M$ grandes, cada $x\in X$ cumple

$$
\#\{b\in G_M:Z_x(b)>K\}\le n(\delta-B_*/\sqrt T).
$$

En efecto, se aplica Berry y Esseen en $T+q_\delta\sqrt T+C_2$ y se usa la densidad normal positiva en $q_\delta$. La sustitución de residuos uniformes por la cuadrícula tiene error $O(l/M)$ en proporción. Además, para $j=0,\ldots,K$ la franja

$$
I_j=(K-j-1,K-j]
$$

contiene a lo sumo $C_3 n/\sqrt T$ valores $Z_x(b)$ por centro, con $C_3$ absoluto independiente de $B_*$. Por tanto hay al menos $B_* n |X|/\sqrt T$ pares en $X\times B$ dentro de las franjas.

### Control de la pérdida en cada franja

Para cada $j$ usamos la criba del apartado 5 con

$$
m_j=1+\lfloor j/4000\rfloor,\qquad P_j=P_{m_j}.
$$

Para $b\in G_M$, sean $a_j(b)$ el número de centros con $Z_x(b)\in I_j$ y $V_j(b)$ el número de esos mismos centros para los que además $b\in S_x^{(m_j)}$. Dentro de cada clase módulo $l$ el conjunto de centros de la franja es fijo. Si $a=a_j(b)\ge |X|/T^2$, se aplica (7) **a ese conjunto de centros dentro de la clase**. Con $y_+=\max(y,0)$ y $(a-2v)_+\le(v-a)^2/a$ para $v\ge0$,

$$
\mathbb E\big(a-2V_j/P_j\big)_+
\ll a\left(e^{-m_j}+1/\log(2R/\epsilon)+o_M(1)\right).
$$

Si $a<|X|/T^2$ usamos la cota trivial $a$. Multiplicamos por los tamaños de las clases y sumamos. Como $\sum_{b\in G_M}a_j(b)\le C_3 n|X|/\sqrt T$, resulta

$$
\sum_{b\in G_M}(a_j(b)-2V_j(b)/P_j)_+
\ll \frac{n|X|}{T^2}
+\frac{n|X|}{\sqrt T}\left(e^{-m_j}+\frac1{\log(2R/\epsilon)}+o_M(1)\right).
$$

La suma de los errores sobre $0\le j\le K$ es a lo sumo $C_4 n|X|/\sqrt T$ con constante absoluta. En efecto $K\le2T$ para $T$ grande, la suma de $e^{-m_j}$ converge y $T/\log(1/\epsilon)=o(1)$. Primero se toman $B_*,C_2$ fijos y luego $T$ suficientemente grande para que $K\le2T$. Los términos $o_M(1)$ se absorben después, para $\epsilon$ fijo. En particular $C_4$ no depende de $B_*$. Elegimos $B_*>C_4+2$. Como la pérdida se ha acotado sobre todo $G_M$, vale para cualquier $B$. Queda

$$
\sum_{j=0}^K\sum_{b\in B}V_j(b)/P_j\gg n |X|/\sqrt T. \tag{9}
$$

### Coste por radio y conclusión

No hay contribución de $b=x$, pues $Y_{m_j}>W$ y para $M$ grande hay primos de la criba, al estar $d$ acotado en función de $\epsilon$. Para cada $x$ y cada radio positivo, el número de puntos de la franja $j$ que pasan la criba es a lo sumo

$$
4\cdot 2^{K-j}\cdot 2^{10/\eta_{m_j}}.
$$

En efecto, el primer factor cuenta unidades, el segundo domina las elecciones de los primos descompuestos hasta $W$ que no dividen $d$, y el último cubre los primos mayores que $Y_{m_j}$ por (3). Los demás están fijados. La suma de $2^{-j+10/\eta_{m_j}}$ está acotada absolutamente porque $10/\eta_{m_j}=1600m_j+2400\le4000+0.4j$. De (5) y (9) se deduce

$$
\frac{n|X|}{\sqrt T}\ll
2^K\sqrt{\frac{\log M}{\log W}}\sum_{x\in X} D_x(B).
$$

Para algún centro $x$ del grupo,

$$
D_x(B)\gg_\delta
\frac{n}{\sqrt{\log M}}\,
\frac{e^{T/2}\,2^{-T-q_\delta\sqrt T}}{\sqrt T}.
$$

Esto contradice la elección de los centros excepcionales para una constante suficientemente pequeña. La cota del apartado 6 basta también, pues el factor dependiente de $T$ tiende a cero. Junto con el apartado 3 se obtiene (1).

La demostración es analítica. Los [controles finitos](verificar.py), las referencias y las limitaciones se explican en el [registro de investigación](RESEARCH.md).
