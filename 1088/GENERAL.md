# Apéndice. Eliminación de anclas para distancias

Adaptamos la selección por momentos y el argumento de cuatro puntos de [Pardhu Kandipati, secciones 1 y 3](https://github.com/pk2008uno-jpg/erdos-1088-polynomial-bound/blob/main/paper/Erdos-1088.tex) a los puntos elevados $(x,\rho(x))$. Trabajamos directamente con las distancias, sin exigir que los puntos pertenezcan a una esfera.

Sea $P\subset\mathbb R^d$ finito y $n\ge3$. Usamos las dos etiquetas de la nota principal,

$$
D(a,x)=a\cdot x-\rho(a)-\rho(x),\qquad
A_a(x)=a\cdot x-\rho(x).
$$

Con $\rho(x)=\tfrac12\|x\|^2$ resulta $D(a,x)=-\tfrac12\|a-x\|^2$. Con $\rho=0$ obtenemos el producto escalar. En cada caso suponemos que $P$ carece de $n$ puntos distintos con todas sus etiquetas por parejas distintas.

Cada coordenada elevada tiene grado uno. Tomamos las partes homogéneas antes de sustituir la última coordenada por $\rho(x)$ y la omitimos si $\rho=0$. Con $a$ fijo, la parte de grado uno de $D(a,x)$ es $A_a(x)$. Si varían $x,z$, la de grado dos de $D(x,z)$ es $x\cdot z$.

Sean $\lambda_x$ pesos reales que anulan en $P$ todos los polinomios en las coordenadas elevadas de grado menor que $h$. Trabajamos en el grado exacto $h$, aunque también se anulen sus momentos. Probaremos para cada $a\in P$ la identidad

$$
\sum_{x\in P}\lambda_x A_a(x)^L x^{\otimes(h-L)}=0. \tag{A}
$$

Las potencias tensoriales usan solo las coordenadas espaciales, con $x^{\otimes0}=1$. La identidad (A) en ambos modelos es la hipótesis del [lema de transferencia de la sección 5](PRUEBA.md#5-lema-de-transferencia-a-distancias).

## Número arbitrario de puntos

Tomamos $L=\binom{n-1}{2}$, $h=nL$ y $k_j=jL+\binom j2$. Para una lista ordenada $Y$ de $j$ anclas distintas con etiquetas distintas, $1\le j\le n-1$, sea $B_Y$ el conjunto de sus valores de $D$ por parejas. Si $Y=(a)$ ponemos $B_Y=\{D(a,a)\}$. Definimos

$$
F_Y(x)=
\prod_{a\in Y}\left[D(a,x)^{L-|B_Y|}\prod_{r\in B_Y}(D(a,x)-r)\right]
\prod_{a\prec b}\big(D(a,x)-D(b,x)\big),
$$

donde $a\prec b$ indica el orden en $Y$. Si $F_Y(x)\ne0$, anteponer $x$ a $Y$ conserva las dos condiciones. En particular, repetir un ancla anula el producto, también para una lista de longitud uno. La parte de grado $k_j$ y su tensor asociado son

$$
W_Y(x)=\prod_{a\in Y}A_a(x)^L\prod_{a\prec b}\big(A_a(x)-A_b(x)\big),
\qquad T_Y=\sum_x\lambda_x W_Y(x)x^{\otimes(h-k_j)}.
$$

Probamos $T_Y=0$ por descenso en $j$. Para $j=n-1$ tenemos $k_j=h$ y $F_Y$ se anula en $P$, de modo que su suma ponderada es $T_Y=0$. En el paso de descenso ponemos $q=h-k_{j+1}$. Para todo $z$, o bien $F_Y(z)=0$ o bien $T_{(z,Y)}=0$ por inducción. La fórmula del tensor también se puede evaluar con anclas repetidas. Así,

$$
\begin{aligned}
0&=\sum_z\lambda_z F_Y(z)\langle T_{(z,Y)},z^{\otimes q}\rangle\\
&=\sum_{x,z}\lambda_x\lambda_z W_Y(x)F_Y(z)(x\cdot z)^q
A_z(x)^L\prod_{a\in Y}\big(A_z(x)-A_a(x)\big)\\
&=\sum_{x,z}\lambda_x\lambda_z W_Y(x)W_Y(z)(x\cdot z)^{h-k_j}
=\|T_Y\|^2.
\end{aligned}
$$

En efecto, para $x$ fijo el grado en las coordenadas elevadas de $z$ es a lo sumo $k_j+q+L+j=h$. Solo queda la parte de grado $h$. En ella $F_Y(z)$ aporta $W_Y(z)$ y cada aparición de $A_z(x)=z\cdot x-\rho(x)$ aporta $z\cdot x$. Al llegar a $j=1$ obtenemos (A) con pesos que anulan los grados hasta $h-1$.

## Cuatro puntos y momentos hasta grado diez

Ahora $n=4$, $h=11$ y $L=2$. Para $a\ne b$ en $P$ ponemos $C(y)=(D(a,y),D(b,y))$, $r=D(a,b)$ y $u=D(x,z)$. Escribimos $A=A_a$ y $B=A_b$. Definimos

$$
\begin{aligned}
F(y)&=(C_1(y)-r)(C_2(y)-r)(C_1(y)-C_2(y)),\\
R(x,z)&=\prod_{i,j=1}^2(C_i(x)-C_j(z)),\\
E(x,z)&=(u-r)\prod_{i=1}^2(u-C_i(x))(u-C_i(z)).
\end{aligned}
$$

El producto $F(x)F(z)RE$ se anula en $P^2$. Sus factores detectan cualquier igualdad entre los seis valores de $D$ y también la repetición de un punto. Multiplicamos por $A(z)B(z)$ y sumamos contra $\lambda_x\lambda_z$. El grado total es a lo sumo $3+3+4+10+2=22$, por lo que solo contribuye el bidegrado $(11,11)$. Usamos $AB(A-B)$ para cada $F$, $(x\cdot z)^5$ para $E$ y, para $R$, la componente de bidegrado $(3,1)$,

$$
-A(x)B(x)(A(x)+B(x))(A(z)+B(z)).
$$

Con $J_{a,b}=A^2B^2(A^2-B^2)$ resulta

$$
0=-\left\|\sum_x\lambda_x J_{a,b}(x)x^{\otimes5}\right\|^2.
$$

El tensor se anula también si $b=a$. Lo contraemos con $b^{\otimes5}$ y sumamos con pesos $\lambda_b A(b)^2$. El grado en $b$ es a lo sumo $5+2+4=11$. De $J_{a,b}(x)$ solo queda $-A(x)^2(b\cdot x)^4$, pues $B(x)=b\cdot x-\rho(x)$. Así,

$$
0=-\sum_{x,b}\lambda_x\lambda_b A(x)^2 A(b)^2(x\cdot b)^9
=-\left\|\sum_x\lambda_x A(x)^2 x^{\otimes9}\right\|^2.
$$

Esto da (A) con $(h,L)=(11,2)$, como requiere la misma transferencia.
