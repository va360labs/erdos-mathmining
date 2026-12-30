# Erdős 50. Razones sucesivas de los logaritmos de los primos seleccionados

Nota del 30 de diciembre de 2026. Condición necesaria para una derivada positiva finita. La prueba usa convoluciones positivas a resoluciones sucesivas. El corte de una sola potencia y la ley de Poisson en una sola banda ya figuran en los antecedentes enlazados en la sección 6. La extensión a pares de primos de la sección 7 da las mejores constantes de esta nota.

## 1. Enunciado

Sean $B_p$ independientes con $\Pr(B_p=1)=1/p$, $a_p=\log(p/(p-1))$ y
$$
S=\sum_p B_pa_p,\qquad S_T=\sum_{p\le T} B_pa_p,\qquad
\mu=\mathcal L(S),\qquad \nu_T=\mathcal L(S_T).
$$
La distribución del cociente de Euler es la de $e^{-S}$ por el teorema chino de los restos y truncación. Para enteros uniformes hasta cualquier límite, la esperanza de la cola logarítmica es a lo sumo $\sum_{p>T}a_p/p$, que tiende a cero. Si la función de distribución del cociente tiene derivada finita positiva en $e^{-x}\in(0,1)$, entonces, para todo intervalo acotado $I$ de longitud positiva,
$$
\mu(x+hI)/h\longrightarrow D|I|,\qquad 0<D<\infty .
\tag{1}
$$
Aquí $D$ es el producto de $e^{-x}$ por esa derivada. Condicionamos por $E_T=\{S\in x+I/T\}$ y escribimos $\Pr_T$ para esta ley.

Fijemos $\lambda=30/43$ y $\lambda<t<1$. Sean $p_1>p_2>\cdots$ los primos seleccionados hasta $T$. Definimos $u_0=1$, $u_i=\log p_i/\log T$ y $r_i=u_i/u_{i-1}$ mientras existan. Conservamos las razones iniciales estrictamente mayores que $t$ y paramos al faltar un primo o aparecer una razón $\le t$. Denotamos por $K$ el número conservado.

**Ley de parada.** Para cada $k\ge0$, la distribución conjunta de $K=k$ y las $k$ razones conservadas converge débilmente, como medida de masa posiblemente menor que uno, a
$$
t\,dr_1\cdots dr_k \quad\text{en } (t,1)^k.
\tag{2}
$$
Para $k=0$ la masa es $t$. El límite se obtiene tomando uniformes independientes en $(0,1)$ hasta el primer valor $\le t$ y descartando ese último valor. En particular $\Pr_T(K=k)\longrightarrow t(1-t)^k$. Las potencias $u_i$ observadas pueden bajar de cualquier constante positiva con probabilidad límite positiva.

**Consecuencias.** Sea $L=\log T$ y sea
$$
X_T=\frac1L\sum_{p\le T} B_p\log(p-1),\qquad
W_T=\frac1L\sum_{p\le T^t} B_p\log(p-1).
$$
Entonces
$$
\liminf_{T\to\infty}\mathbb E_T X_T
\ \ge\ \frac{3529}{2749}=1.28373954\ldots .
\tag{3}
$$
Además, para todo $\varepsilon>0$,
$$
\liminf_{T\to\infty}\Pr_T(W_T>1-\varepsilon)\ge q(t),
\qquad
q(t)=1+t\log t-
\begin{cases}
\frac12-t^2-t^2\log(1/(2t^2)),&t<1/\sqrt2,\\
0,&t\ge1/\sqrt2 .
\end{cases}
\tag{4}
$$
Cuando $t$ decrece a $30/43$, el lado derecho tiende a $0.74865815\ldots$, frente a la cota $t$ que se obtiene conservando solo la banda $(T^t,T]$. Esto eleva una cota previa de entropía relativa marginal de $0.86936\ldots$ a $0.90793\ldots$ nats en el mismo límite.

## 2. Transferencia de la densidad al añadir un primo

Para $0<b<c$ escribimos
$$
\sigma_{b,c}=\sum_{T^b<p\le T^c} \frac{\delta_{a_p}}{p-1}.
$$
Supongamos que una familia de medidas positivas $\xi_T$ satisface, para cada intervalo acotado $J$,
$$
T^s\xi_T(x+T^{-s}J)=A|J|+o(1)
\quad (b\le s\le c)
\tag{5}
$$
uniformemente en $s$. Para $d$ en un compacto de $(c,b/\lambda)$ se tiene uniformemente
$$
T^d(\xi_T*\sigma_{b,c})(x+T^{-d}I)
=A|I|\log(c/b)+o(1).
\tag{6}
$$

En efecto, fijado $z$ con $\delta=x-z\in[2T^{-c},T^{-b}/2]$, la condición $a_p\in\delta+T^{-d}I$ corta en la variable $p$ un intervalo de longitud $(1+o(1))|I|T^{-d}\delta^{-2}$ a altura $P\sim1/\delta$. El margen $d<b/\lambda$ asegura que esa longitud supera $P^{17/30+\eta}$ para cierto $\eta>0$. El [corolario 1.3 de Guth y Maynard](https://arxiv.org/pdf/2405.20552#page=2) da
$$
T^d\sigma_{b,c}(\delta+T^{-d}I)
=(1+o(1))\frac{|I|}{\delta\log(1/\delta)} .
$$
Si el intervalo supera $P^{0.99}$, se subdivide en intervalos de longitud comparable a $P^{0.98}$. El error es uniforme. Las dos franjas exteriores donde puede quedar masa tienen $\delta\asymp T^{-b}$ o $\delta\asymp T^{-c}$. En ellas basta la cota superior del mismo orden, aplicada antes de recortar por la banda. Por (5) cuestan $O(1/\log T)$ tras integrar. En la franja interior se integra por partes usando
$$
\xi_T([x-v,x])=Av+o(v)
\quad (T^{-c}\le v\le T^{-b})
$$
uniformemente. La integral principal de $dv/(v\log(1/v))$ vale $\log(c/b)+o(1)$. Esto prueba (6).

## 3. El corte inicial, con uniformidad

Se necesita el resultado ya conocido de que
$$
R\,\nu_{R^\alpha}(x+I/R)=D|I|+o(1)
\tag{7}
$$
uniformemente en compactos de $\lambda<\alpha<1$. Incluimos la justificación para no depender de una uniformidad implícita.

Primero, $\nu_R(x+vJ)/v$ tiende a $D|J|$ si $v\to0$ y $v\ge1/R$. En efecto, la cola $Z=S-S_R$ es independiente de $S_R$ y tiene esperanza $O(1/(R\log R))$ por sumación parcial. Como $\Pr(Z\le v)\ge1-o(1)$, la positividad da $\nu_R([x-v,x+v])\ll v$ para todo $v\ge1/R$, usando (1) cerca de cero y la masa total para $v$ grande. El aporte a $\mu(x+vJ)$ de $Z>\epsilon v$ es
$$
\ll_J\int_{z>\epsilon v}(v+z)\,d\Pr(Z\le z)=o_\epsilon(v).
$$
El resto se controla ampliando o contrayendo $J$ por $\epsilon$ en los extremos y luego haciendo tender $\epsilon$ a cero. El mismo argumento da
$$
\Pr\big(E_R\mathbin{\triangle}\{S_R\in x+I/R\}\big)=o(1/R).
\tag{8}
$$

Sea $w_p=1/(p-1)$ y $M(R)=\prod_{p\le R}(1-1/p)$. La inversa de cada $\delta_0+w_p\delta_{a_p}$ en convolución es su serie geométrica alternada. Por tanto
$$
\nu_{R^\alpha}=\frac{M(R^\alpha)}{M(R)}
\sum_{j\ge0}(-1)^j
\sum_{R^\alpha<p_1\le\cdots\le p_j\le R}
\Big(\prod_i w_{p_i}\Big)
\nu_R*\delta_{\sum_i a_{p_i}} .
\tag{9}
$$
Para $j$ fijo, la suma interior en $x+I/R$, multiplicada por $R$, tiende a
$$
D|I|\,\frac{(\log(1/\alpha))^j}{j!}.
\tag{10}
$$
En efecto, en cajas de exponentes $\alpha<b_1<c_1<\cdots<b_j<c_j<1$ se aplica (6) sucesivamente con parámetro $R$ en lugar de $T$, empezando por la banda de menor exponente. Las condiciones se cumplen porque todos los exponentes son mayores que $\lambda$ y el final es $1$. El límite tiene densidad $D|I|\prod_i ds_i/s_i$ en el símplex ordenado.

Para justificar las fronteras y la suma infinita, agrupamos el menor primo $p_1$ en $[P,2P)$ diádico y fijamos los demás primos, todos mayores o iguales a $P$. Al fijar también el argumento de $\nu_R$, el intervalo admisible para $p_1$ tiene longitud $O_I(P^2/R)$ dentro de ese bloque. La misma estimación de primos da peso $\ll_I P/(R\log P)$, ampliando a esa longitud si el intervalo se ha recortado. El argumento de $\nu_R$ debe estar a distancia $O_I(j/P)$ de $x$, lo que cuesta $\ll_I j/P$. Así el término de orden $j\ge1$, multiplicado por $R$, queda acotado por
$$
C_I j\sum_{P}\frac1{\log P}
\left(\sum_{R^\alpha<p\le R}w_p\right)^{j-1}
\ll_I j\,\beta^{j-1}
$$
para una constante $\beta<1$, pues $\log(1/\lambda)<1$. La suma en $P$ recorre los bloques que cortan la banda. Con $j$ fijo, restringir el primer exponente a una franja de anchura $\epsilon$ cuesta $O_j(\epsilon+1/\log R)$ por el número de bloques. Para otro exponente se usa la suma de $w_p$ en esa franja, también $O_j(\epsilon+1/\log R)$ por la cota superior de primos en bloques diádicos. Esto cubre las diagonales estrechas fijando antes uno de los exponentes, o el bloque de $p_1$ cuando la diagonal lo incluye. Las mismas cotas permiten mover $\alpha$ a lo largo de una sucesión convergente dentro del compacto. Se sigue (10) con uniformidad. Finalmente, por Mertens, el prefactor de (9) es $(1+o(1))/\alpha$ y la serie límite aporta $\alpha$. Queda probado (7).

## 4. Demostración de la ley de parada

Por (8) se puede condicionar por $S_T\in x+I/T$ con un error $o(1)$ en variación total. Para $k\ge1$ tomemos una caja
$$
1>b_1>a_1>b_2>a_2>\cdots>b_k>a_k>0,
\qquad a_i>t b_{i-1},\quad b_0=1.
$$
En esta sección $a_i,b_i$ son extremos de cajas de exponentes. Pongamos $c=t a_k$ y exijamos además $c>\lambda b_k$, condición que siempre se cumple en cajas suficientemente pequeñas alrededor de un punto interior.

Consideremos el suceso de que haya exactamente un primo seleccionado en cada banda $(T^{a_i},T^{b_i}]$ y ninguno más por encima de $T^c$ hasta $T$. Este suceso implica $K=k$, pues la siguiente razón, si existe, es a lo sumo $c/u_k\le t$. Antes de condicionar, su probabilidad conjunta con la ventana de $S_T$ es exactamente
$$
\frac{M(T)}{M(T^c)}
\left(\nu_{T^c}*\sigma_{a_k,b_k}*\cdots*\sigma_{a_1,b_1}\right)(x+I/T).
\tag{11}
$$
Aplicando (7) con $R=T^s$ y $\alpha=c/s$, la medida inicial tiene pendiente $D$ para $a_k\le s\le b_k$. La transferencia (6) lleva esa pendiente a la banda inmediatamente superior, multiplicada por $\log(b_k/a_k)$. Iteramos hasta la resolución $1/T$. Por Mertens, (11) dividida por la probabilidad de la ventana tiende a
$$
t a_k\prod_{i=1}^k\log(b_i/a_i).
$$
Sumando cajas disjuntas y refinando su malla, se obtiene en cada abierto interior la cota inferior de medida
$$
t u_k\prod_{i=1}^k\frac{du_i}{u_i}
=t\prod_{i=1}^k dr_i .
$$
La igualdad usa $u_i=r_1\cdots r_i$. Para $k=0$ la probabilidad de no elegir ningún primo de $(T^t,T]$ tiende a $t$ por (7) y Mertens. Las cotas inferiores suman $\sum_{k\ge0}t(1-t)^k=1$. Por tanto no queda masa en fronteras ni en longitudes que escapen a infinito. Aplicando las cotas a los complementos se obtiene (2).

Así se evita suponer una estimación de primos en intervalos de longitud $T^{-1}p_i^2$ para todos los $i$. Tras integrar una banda, la siguiente usa una resolución mayor.

## 5. Coste del producto y mejora de la cota de entropía

En la ventana de $S_T$, después de retirar los $k$ primos conservados queda una suma a distancia $O_{I,k}(T^{-u_k})$ de $x$, también para $k=0$ con $u_0=1$. Si $Q$ es el producto de los $p-1$ correspondientes a los primos seleccionados restantes, ese patrón exacto de bits hasta $T$ tiene probabilidad $M(T)/Q$. La cota lineal de $\nu_T$ en la sección 3 implica
$$
\log Q/L\ge u_k-O_{I,k}(\log L/L).
\tag{12}
$$
Por (2) basta considerar $k$ acotado y luego hacer crecer la cota. Las contribuciones retiradas son $u_i+o(1)$ a esta escala. En consecuencia $X_T$ domina en el límite al estadístico
$$
H=u_1+\cdots+u_K+u_K,
$$
con $H=1$ cuando $K=0$. En particular, aplicando truncación y (8), $\liminf\mathbb E_T X_T\ge\mathbb E H$. En el modelo límite la primera uniforme vale a lo sumo $t$ con probabilidad $t$ y en otro caso $H=r_1(1+H')$, con $H'$ una copia independiente. Por tanto
$$
\mathbb E H=t+\frac{1-t^2}{2}(1+\mathbb E H)
=\frac{1+2t-t^2}{1+t^2}.
$$
Haciendo decrecer $t$ a $\lambda$ resulta (3).

Para (4), en el proceso límite sea $U$ el último exponente estrictamente mayor que $t$, tomando $U=1$ si no hubo ninguno. Todo primo con exponente mayor que $t$ se conserva. Hay masa $t$ en $U=1$ y densidad $t/u^2$ en $t<u<1$. En efecto, para $t\le u<1$, la probabilidad de no tener punto en $(t,u]$ es $t/u$, bien por el proceso de Poisson en la banda o directamente porque las sumas sucesivas de $-\log r_i$ antes de descender por debajo de $t$ son las llegadas de un proceso de Poisson de intensidad uno en $[0,-\log t)$. En este cálculo auxiliar se pueden generar todas las uniformes, incluidas las posteriores a la parada. Para determinar $U$ solo hacen falta las razones conservadas y saber cuándo se ha parado.

Si $U=1$, (12) ya da $W_T\ge1-o(1)$ en la ventana de $S_T$. En el modelo auxiliar de uniformes, dado $U=u<1$, el exponente siguiente $v$ es uniforme en $(0,t)$, por la falta de memoria exponencial o por condicionar la siguiente razón a $r\le t/u$. En el modelo aritmético solo usaremos los casos en que ese paso se conserva y el dato de si hay otro paso conservado. La ley (2) no identifica el exponente del primer primo rechazado. Si $v>tu$, el primo se conserva. Entonces el coste inferior para $W_T$ es al menos $2v$, porque cada paso adicional sustituye el término residual $v$ por al menos $2tv>v$. Si $v<1/2$ pero hay un paso conservado más, el coste es al menos $v(1+2t)>t^2(1+2t)>1$. Estas afirmaciones sobre el límite se transfieren con margen $\varepsilon$ por (2), (8) y (12), primero para longitudes acotadas.

La probabilidad de tener $U=1$ o de conservar al menos un punto por debajo de $t$ es
$$
t+\int_t^1 \frac{t}{u^2}(1-u)\,du=1+t\log t.
$$
Solo hay que descontar, cuando $t^2<1/2$, el caso $tu<v<1/2$ sin un paso conservado más. Su probabilidad es
$$
\int_t^{1/(2t)}\frac{t}{u^2}\frac{1/2-tu}{t}\,t\,du
=\frac12-t^2-t^2\log(1/(2t^2)).
$$
Esto demuestra (4). En todos los casos (12) da asimismo $W_T\ge t-o(1)$ en probabilidad condicional, pues el coste residual tras el último primo de la banda alta empieza en $U\ge t$ y cada paso conservado lo aumenta.

Sea $P_T$ la ley de $W_T$ sin condicionar y $Q_T$ la ley condicional. Por el límite de Dickman, $W_T/t$ sin condicionar converge a una ley con densidad $w=e^{-\gamma}$ en $[0,1]$ y $w(1-\log z)$ en $[1,2]$. Con $b=1/t$ sean
$$
p_1=w(2b-b\log b-2),\qquad p_2=1-w-p_1.
$$
Usando los tres intervalos delimitados por $t-\varepsilon$ y $1-\varepsilon$, la desigualdad de procesamiento de datos para entropía relativa, y luego $\varepsilon\downarrow0$, resulta para $t$ suficientemente cerca de $\lambda$ por arriba
$$
\liminf_{T\to\infty}D_{\rm KL}(Q_T\Vert P_T)
\ge (1-q(t))\log\frac{1-q(t)}{p_1}
+q(t)\log\frac{q(t)}{p_2}.
$$
En efecto, la masa condicional del primer intervalo tiende a cero y la expresión binaria es creciente a partir de $p_2/(p_1+p_2)<q(t)$. La cota tiende a $0.90793205\ldots$ nats al decrecer $t$ a $\lambda$.

## 6. Comparación y alcance

- [Cassidy, deconvolución a corte fijo](https://github.com/eliottcassidy2000/math/blob/658f559f34a9140d199ad2ad4a994df0489dd101/05-knowledge/results/erdos50_power_cutoff_signed_deconvolution_short_prime_intervals_20261210.md), [Davis y colaboradores, proceso en una banda](https://github.com/1337isnot1337/solved-conjectures/blob/a809bf44204ecdcafbf39cf6c5ad6028a9250141/research/bounty-continuation-2026-11-21/erdos50/PRIME-BANDS.md) y [Zhu, nota corregida](https://github.com/vzhu08/math-results/blob/main/results/totient-tangents/README.md) tratan el corte a potencia fija. Zhu explica el problema de iterar con la resolución final congelada. La sección 4 cambia de resolución en cada paso.
- [Barrera de información para Dickman](https://github.com/eliottcassidy2000/math/blob/640545c54d36d614de8cd9e38ff4c3ebcdde60e1/05-knowledge/results/ramanujan_erdos50_dickman_information_gap_at_positive_derivative_20261211.md) obtiene $0.86936187\ldots$ nats a partir de la sola condición $W\ge U$ y justifica el límite de Dickman utilizado. [El análisis de la dependencia óptima](https://github.com/eliottcassidy2000/math/blob/main/research/erdos50-dickman-optimal-marginal-dependence.md) muestra que alcanzar aquel mínimo marginal exigiría masa exactamente $t$ a partir de $1$. La fórmula (4) excluye ese mínimo en el problema aritmético.
- Zhu compara su coste medio con $1+t\log(1/t)$, que tiende a $1.25116469\ldots$ en este rango. La expresión (3) utiliza la posibilidad de varios saltos conservados por debajo del corte inicial.

## 7. Extensión a dos primos consecutivos

Se puede continuar más allá de algunas razones pequeñas usando el [corolario 1.4 de Guth y Maynard](https://arxiv.org/pdf/2405.20552#page=3). El muestreo de los intervalos excepcionales por el salto anterior aparece en [la renovación a dos pasos de Cassidy](https://github.com/eliottcassidy2000/math/blob/main/05-knowledge/results/erdos50_two_step_almost_all_prime_renewal_20261211.md), aplicada allí a una cota inferior uniforme de masa. Aquí lo usamos para la distribución condicional de las primeras marcas. Usaremos una estimación bilateral para poder transportar esta ley a los sucesos de salida en [la prueba principal](SALIDAS.md).

### 7.1. Transferencia para dos bandas

Escribamos $\theta=15/28$. Tomemos
$$
d/2<f<g<b<c<\lambda d,\qquad b>\theta d.
$$
Si (5) vale para $\xi_T$ en la banda $[f,g]$ con densidad $A$, entonces
$$
T^d(\xi_T*\sigma_{f,g}*\sigma_{b,c})(x+T^{-d}I)
= A|I|\log(g/f)\log(c/b)+o(1).
\tag{13}
$$
La cota es uniforme al variar $d$ en un compacto con las desigualdades estrictas. Se entiende que $I$ es fijo y de longitud positiva.

En (13), la medida $\eta_T=\xi_T*\sigma_{f,g}$ cumple (5) con densidad $A\log(g/f)$ para exponentes entre $b$ y $c$ por (6). En efecto, $\lambda c<\lambda^2 d<d/2<f$. La transferencia de $\eta_T$ por la segunda banda se reduce como en la sección 2 a contar primos $p$ cerca de $P\asymp1/\delta$, con $\delta=x-z-a_q$, donde $z$ se integra contra $\xi_T$ y $T^f<q\le T^g$. La longitud a contar es $H\asymp P^2/T^d$. Para algún $\kappa>0$ tenemos
$$
P^{2/15+\kappa}\le H\le P^{0.99},
$$
pues $b>\theta d$ y $c<\lambda d$. La cota superior uniforme $O(H/\log P)$ se sigue de [Brun y Titchmarsh para módulo uno](https://dms.umontreal.ca/~andrew/PDF/Pretentious010611.pdf#page=45). En el interior de la banda necesitamos el término principal fuera de un conjunto despreciable respecto de $\eta_T$.

Fijemos $z$ y bloques diádicos $P,Q$ para el origen del intervalo en $p$ y para $q$. La función inversa de $a_p$ es $G(w)=(1-e^{-w})^{-1}$. Los orígenes $G(x-z-a_q+T^{-d}\sup I)$ están separados por $\gg\Delta=P^2/Q^2$ al recorrer los enteros $q$ del bloque, por derivación. Se tiene $1\ll\Delta=o(H)$ con márgenes de potencia, pues $g<b$ y $2f>d$.

Para un $\epsilon>0$ fijo tomemos una malla multiplicativa de razón $1+\epsilon$ de longitudes comparables con $P^2/T^d$, extendida por un factor dos a ambos lados. El corolario 1.4 aplicado a cada longitud deja $\ll_\epsilon P\exp(-c_0(\log P)^{1/4})$ orígenes enteros excepcionales en el bloque y sus vecinos. A cada lado de cada origen real tomemos un intervalo de longitud $c_1\Delta$, con $c_1$ pequeño para hacerlos disjuntos. Un entero bueno a la derecha y una longitud de la malla inmediatamente inferior al espacio restante dan al menos $(1-O(\epsilon)-o(1))H/\log P$ primos, con $H$ ahora la longitud exacta. Un entero bueno a la izquierda y la longitud de la malla inmediatamente superior a la distancia hasta el extremo final dan a lo sumo $(1+O(\epsilon)+o(1))H/\log P$. Usamos un entero bueno para todas las longitudes de la malla, cuyo número es acotado en función de $\epsilon$ y de los intervalos fijos. Los posibles extremos abiertos cuestan a lo sumo dos primos. Por disjunción quedan
$$
\ll_\epsilon (P/\Delta)\exp(-c_0(\log P)^{1/4})
$$
valores de $q$ sin entero bueno en alguno de los dos lados. Su peso en $\eta_T$, para ese bloque, es
$$
\ll_\epsilon \frac{P}{Q\Delta}\exp(-c_0(\log P)^{1/4})
\,\xi_T([x-C/Q,x+C/Q])
\ll_\epsilon \frac1P\exp(-c_0(\log P)^{1/4}).
$$
El argumento $z$ está en el intervalo indicado porque $Q\ll P$. Incluso al multiplicar por $O(P)$, cota trivial de la función de conteo ponderada y normalizada, la pérdida sumada en los $O((\log T)^2)$ pares de bloques es $o(1)$. Procediendo como en (6) y haciendo $\epsilon$ pequeño resulta (13).

### 7.2. Prefijos formados por pasos simples o dobles

Dado un exponente actual $z$, inicialmente $1$, admitimos dos tipos de continuación, que usan los primos seleccionados inmediatamente siguientes en orden descendente.

- Un paso simple tiene exponente $zr$ con $t<r<1$. Su medida límite de referencia es $dr$.
- Un paso doble tiene exponentes $zr,zs$ con
$$
B=\{(r,s)\colon \theta<r<\lambda,\quad 1/2<s<r\}.
$$
  Su medida de referencia es $dr\,ds/r$.

Se continúa desde el último exponente encontrado. Para cada patrón finito de pasos simples y dobles, la ley condicional de los parámetros del prefijo converge contra funciones continuas de soporte compacto en el dominio abierto a la medida producto indicada. Se incluye el suceso de que exista ese prefijo, sin exigir que el paso siguiente sea admisible. En efecto, las cajas suficientemente pequeñas en los exponentes absolutos cumplen (6) o (13) según el paso, trabajando desde los exponentes menores hasta los mayores. Exigimos un único primo seleccionado en cada banda y ninguno más por encima de $T^{c_*}$, con $\lambda b_k<c_*<a_k$ para la última caja $[a_k,b_k]$. La condición basta para que sean los primeros $k$ primos, sin prescribir la parada. En (11) se obtiene como cota inferior en el límite $c_*\prod_i\log(b_i/a_i)$ usando (6) o (13) según el paso. Aquí $k$ cuenta primos y las cajas tienen el orden de la sección 4, con las desigualdades propias de cada tipo de paso.

Para la cota superior, sustituimos en (11) el corte $c$ por $b_k$, dejando todas las bandas en la convolución. Este producto sobrecuenta el suceso de que los primeros $k$ primos estén en las bandas prescritas. En efecto, a cada configuración favorable le retiramos los $k$ primos marcados. El resto está por debajo de $T^{b_k}$. Su peso, multiplicado por el cociente de productos de Mertens y los $k$ factores $1/(p_i-1)$, recupera exactamente la probabilidad de esa configuración. Otros términos de la convolución, incluso repeticiones de un primo, solo suman cantidades positivas. Ahora la medida inicial $\nu_{T^{b_k}}$ tiene pendiente $D$ a resoluciones $T^{-s}$ para $a_k\le s\le b_k$ por el primer párrafo de la prueba de la sección 3, con $R=T^{b_k}$. Aplicando nuevamente las transferencias, la cota superior límite es $b_k\prod_i\log(b_i/a_i)$.

Refinamos una partición en cajas semiabiertas sobre un compacto interior y tomamos $c_*$ arbitrariamente cercano a $a_k$. Ambas sumas convergen a la integral para $u_k\prod_i du_i/u_i$. En las razones ordinarias $r_i=u_i/u_{i-1}$ esta medida es $\prod_i dr_i$. En un paso doble son $r,s/r$, lo que da $dr\,ds/r$. Esto prueba la convergencia anunciada y por aproximación interior da la cota inferior en cada abierto sin restricciones de compacidad.

### 7.3. Suma de incrementos positivos

En (12) cada paso simple añade como mínimo al coste estimado $z(2r-1)$ y cada paso doble añade $z(r+2s-1)$, ambos positivos. Esto se entiende tomando el coste de los exponentes ya conservados más el último exponente como cota para el coste total. Se parte de $1$ y la suma telescópica hasta cualquier número fijo de pasos es una cota inferior salvo $o(1)$ por (12). El evento de cada prefijo describe una continuación única porque los dos tipos de paso tienen dominios disjuntos para $r$.

Definamos
$$
m=\lambda-\theta-\tfrac12\log(\lambda/\theta),\qquad
l=\tfrac12(\lambda^2-\theta^2)-\tfrac12(\lambda-\theta),\qquad
j=\tfrac14(\lambda^2-\theta^2)-\tfrac18\log(\lambda/\theta).
$$
Son las integrales de $1,r,s$, respectivamente, sobre $B$ con peso $dr\,ds/r$. Sea $b_t=(1-t^2)/2$. Para el paso número $n+1$ la cota inferior del incremento medio es
$$
(b_t+j)^n\left(\int_t^1(2r-1)\,dr+l+2j-m\right)
$$
por la cota de prefijos y aproximación por funciones simples en cajas interiores. Se suman primero un número finito de términos, se toma el límite inferior y después se deja crecer el número de términos. Al hacer $t$ decrecer a $\lambda$ se obtiene
$$
\liminf\mathbb E_T X_T
\ge \frac{\lambda-m+b_\lambda+l+j}{1-b_\lambda-j}
=1.3218130580\ldots .
\tag{14}
$$

### 7.4. Mejora para la cabeza

Al suceso contado favorablemente en (4) se puede añadir el caso de que, tras los primos de exponente superior a $t$, el primer paso inferior sea doble en $B$. Exigimos al menos un primo alto, de modo que el último exponente alto sea $u\in(t,1)$. El primer exponente del par es menor que $t$ y su razón es menor que $t$, por lo que este caso no se contaba antes. La cabeza tiene coste al menos
$$
u(r+2s)-o(1)>t(\theta+1)-o(1)>1-o(1).
$$
La medida de referencia de los prefijos de uno o más pasos simples que terminan en $u>t$, sin imponer nada sobre la marca siguiente, sumada en todas las longitudes, es $du/u$. En efecto, $\prod dr_i$ es la ley de uniformes y los tiempos $-\log u_i$ son llegadas de Poisson de intensidad uno hasta $-\log t$. Al concatenar el par obtenemos probabilidad inferior límite al menos $m\log(1/t)$. Los sucesos para longitudes distintas son disjuntos porque el par ya está por debajo de $t$.

En consecuencia, se puede reemplazar $q(t)$ en (4) y en la cota de entropía por
$$
q_*(t)=q(t)+m\log(1/t).
$$
Cuando $t$ decrece a $\lambda$, las cotas respectivas tienden a $0.75941660\ldots$ y $0.91778055\ldots$ nats.

## 8. Límite del argumento

No se ha encontrado una contradicción. La ley (2) identifica los primos hasta la primera razón pequeña. El argumento de dos bandas recupera parte de los casos restantes. Si los dos exponentes relativos son inferiores a $1/2$, el intervalo en la variable prima puede ser más corto que la unidad y el muestreo del conjunto excepcional deja de ser válido. Las cotas no excluyen que el resto del producto se concentre precisamente en esas configuraciones.
