# Erdős 1191. Intersecciones simultáneas de traslaciones en bandas prescritas

Sea $A\subset\mathbb N$ una sucesión de Sidon, en el sentido de que cada diferencia positiva tiene a lo sumo una representación. Escribimos

$$
 c=\liminf_{x\to\infty} A(x)\sqrt{\frac{\log x}{x}}.
$$

La [pregunta de Erdős](https://erdosproblemaday.com/problem/1191) sobre si $c=0$ permanece abierta. A continuación se obtiene una condición necesaria para $c>0$ que involucra configuraciones de tantas diferencias como se quiera. El conteo de pares de partida es afín a la [cota de O'Bryant](https://arxiv.org/abs/2606.28651) y al [argumento de ventanas desplazadas de noviembre](https://isitsolved.com/journal/2611.00077/erdos-problem-1191-reciprocal-sum-averages-lower-logarithmic). Aquí se conserva la información de Fourier de cada banda y se cuentan productos sobre grafos completos.

## 1. Enunciados

Sea $H$ un entero grande. Para $1<\alpha<\beta<2$ definimos

$$
 A_I=A\cap(H^\alpha,H^\beta],\quad
 D_I=(A_I-A_I)\setminus\{0\},\quad
 \delta_I=\frac{c^2}{4}\log(\beta/\alpha),
 \qquad I=(\alpha,\beta].
$$

Se tiene $d\in D_I$ si y solo si la única pareja que realiza $d$ tiene las dos marcas en esa banda. Si $I,J$ son disjuntos, $D_I,D_J$ también lo son.

**Teorema 1.** Fijemos $k\ge3$ y una banda $I_{rs}$ para cada $1\le r<s\le k$, todas disjuntas. Denotemos por $C_H$ el número de vectores de enteros $(x_1,\ldots,x_k)$ con mínimo cero, máximo menor que $H$ y

$$
 x_r-x_s\in D_{I_{rs}}\qquad(r<s).
$$

Entonces, con $m=\binom{k}{2}$,

$$
 \liminf_{H\to\infty}\frac{C_H}{H^{k-1}}
 \ \ge\ \frac{k}{2^{k-1}}\prod_{r<s}\delta_{I_{rs}}. \tag{1}
$$

Si $c>0$, cada patrón de bandas se realiza en una proporción positiva de las configuraciones posibles. Las $m$ diferencias absolutas son distintas y las parejas se realizan mediante $2m$ marcas distintas. En particular, las traslaciones $A-x_r$ se cortan dos a dos en un único punto por pareja. Esas intersecciones son distintas. Si un mismo punto perteneciese a dos parejas diferentes de traslaciones, pertenecería a tres de ellas. Habría entonces dos aristas incidentes cuyo vértice común usaría la misma marca en dos bandas disjuntas, lo que es imposible.

**Diferencias en subconjuntos arbitrarios.** En el teorema 1 con $c>0$ sean $\beta_*$ el mayor extremo superior de las bandas, $\gamma=1-\beta_*/2$ y $p$ el menor entero par mayor o igual que $k-1$. Existe una constante $C$ dependiente de $c,k$ y de las bandas con la siguiente propiedad para todo $H$ grande. Cualquier subconjunto $B$ de $\{0,\ldots,\lfloor(H-1)/2\rfloor\}^{k-1}$ de cardinal mayor que $CH^{k-1-\gamma/(p-1)}$ contiene dos elementos $s,t$ tales que $(0,s-t)$, tras restar el mínimo, es una configuración del teorema 1.

**Versión creciente.** Si $c>0$, tomemos

$$
 k=\left\lfloor\left(\frac{\log H}{\log\log H}\right)^{1/3}\right\rfloor,
 \qquad m=\binom{k}{2}.
$$

Dividimos $[9/8,5/4]$ en $m$ celdas iguales y usamos como bandas las mitades centrales de esas celdas, abiertas por la izquierda. Para cualquier asignación biyectiva de las bandas a las aristas, para $H$ suficientemente grande,

$$
 C_H\ \ge\ H^{k-1}(d_*/k^2)^m\qquad\text{con }d_*=d_*(c)>0. \tag{2}
$$

En esta versión las separaciones entre bandas ya son mayores que $H$ en la escala original, de modo que no hay puntos comunes a dos intersecciones.

**Segunda pregunta de Erdős.** Más generalmente, si $A(x)\ge b\sqrt{x}/(\log x)^\lambda$ para $x$ grande, con $b>0$ y $\lambda\ge1/2$ fijos, la misma elección de bandas y cualquier asignación biyectiva dan

$$
 k=\left\lfloor\left(\frac{\log H}{(3\lambda-1/2)\log\log H}\right)^{1/3}\right\rfloor,
 \qquad
 C_H\ge H^{k-1}\left(\frac{d_\lambda}{k^2(\log H)^{2\lambda-1}}\right)^m,
 \qquad d_\lambda=d_\lambda(b)>0.
$$

**Teorema 2.** Si se alcanzase $c=2/\sqrt{\log 2}$, para toda banda fija se tendría

$$
 \sup_{\theta\in\mathbb R}
 \left|\frac1H\sum_{d=1}^{H}
       \big(\mathbf1_{D_I}(d)-\delta_I\big)e^{2\pi i\theta d}\right|
 \longrightarrow 0. \tag{3}
$$

En particular, en el teorema 1 con $k$ fijo, la cota inferior se convierte en el siguiente recuento asintótico sin pesos.

$$
 C_H=\left(k\prod_{r<s}\delta_{I_{rs}}+o(1)\right)H^{k-1}. \tag{4}
$$

## 2. La información de los pares a todas las frecuencias

Escribimos $e(z)=e^{2\pi i z}$ y $K_H(d)=(1-|d|/H)_+$. Sean

$$
 T_I(\theta)=\frac1H\sum_d K_H(d)\mathbf1_{D_I}(d)e(\theta d),\qquad
 G_H(\theta)=\left|\frac1H\sum_{j=0}^{H-1} e(\theta j)\right|^2.
$$

La unicidad de las diferencias y la expansión de cuadrados dan

$$
 T_I(\theta)+\frac{|A_I|}{H}
 =\frac1{H^2}\sum_{n\in\mathbb Z}
 \left|\sum_{\substack{a\in A_I\\ n\le a<n+H}}e(\theta a)\right|^2. \tag{5}
$$

En particular $T_I\ge-|A_I|/H$. Más precisamente,

$$
 T_I(\theta)\ \ge\ \delta_I G_H(\theta)-o(1)
 \quad\text{uniformemente en }\theta. \tag{6}
$$

Sea $w(t)=1/\sqrt{t\log t}$ para $t>1$. La cota elemental $A(x)\ll\sqrt x$ se sigue de $\binom{A(x)}2\le x$. Si $c>0$, fijamos $0<b<c$ y ponemos $J=\log(\beta/\alpha)$. La sumación parcial y la definición de $c$ dan

$$
 \sum_{a\in A_I}w(a)\ \ge\ \frac b2 J-O_b\left(\frac{\log\log H}{\log H}\right).
$$

En efecto, sea $L=H^\alpha$ y $V=L(\log H)^3$. Para $V\le t\le H^\beta$ se tiene

$$
 A(t)-A(L)\ge b\sqrt{t/\log t}-O(\sqrt L)
 \ge \left(b-O(1/\log H)\right)\sqrt{t/\log t}.
$$

Basta integrar $(A(t)-A(L))(-w'(t))$ en ese intervalo, reteniendo el término $\frac12w(t)/t$ de $-w'(t)$. El recorte inferior pierde a lo sumo $O_b(\log\log H/\log H)$ porque $\log\log V-\log\log L=O(\log\log H/\log H)$. También para las bandas de (2) se cumple $V<H^\beta$ para $H$ grande, pues $(\beta-\alpha)\log H\gg(\log H)^{1/3}(\log\log H)^{2/3}$. La cota elemental y la sumación parcial también dan $\sum_{a\in A_I}w(a)=O(\sqrt{\log H})$.

Se aplica Cauchy a la suma de (5) con el vector $e(\theta n)w(n)$ restringido a $H^\alpha-H\le n\le H^\beta$. El cuadrado de la norma de ese vector es $J+o(1)$. El producto escalar dividido por $H$ vale

$$
 \frac1H\sum_{a\in A_I}\sum_{j=0}^{H-1} w(a-j)e(\theta j)
 =
 \left(\sum_{a\in A_I}w(a)\right)
 \left(\frac1H\sum_{j=0}^{H-1}e(\theta j)\right)
 +O(H^{1-\alpha}\sqrt{\log H}).
$$

El error es uniforme porque $w(a-j)=w(a)(1+O(H^{1-\alpha}))$. Esto prueba (6) al hacer crecer $b$ hasta $c$, usando $|A_I|/H\ll H^{\beta/2-1}$. Para $c=0$ basta (5). En el caso de las bandas de (2), todos los errores anteriores son uniformes, $J\gg 1/m$, la norma al cuadrado es $J+O(H^{-1/8})$ y el error del término de borde es $o(1/m)$. En particular existe $d_0=d_0(c)>0$ tal que, para todas las bandas de (2),

$$
 T_I(0)\ge d_0/m. \tag{7}
$$

## 3. Triángulos y ecuaciones aditivas

Para tres bandas disjuntas sea $F_i(d)=K_H(d)\mathbf1_{D_{I_i}}(d)$. La ortogonalidad da

$$
 H^{-2}\sum_{d+e=f}F_1(d)F_2(e)F_3(f)
 =H\int_0^1 T_{I_1}(\theta)T_{I_2}(\theta)T_{I_3}(\theta)\,d\theta.
$$

Los factores son reales por simetría. Por Parseval, $H\int |T_I|^2\le1$ y $H\int G_H^2\le1$. Se pueden sustituir los factores negativos por cero con coste $o(1)$ por (5) y Cauchy sobre los otros dos. Para el producto ya no negativo se usan sucesivamente las tres cotas (6), con el mismo control de los errores. Así el límite inferior del lado izquierdo es al menos

$$
 \delta_{I_1}\delta_{I_2}\delta_{I_3}\lim_H H\int_0^1 G_H(\theta)^3\,d\theta
 =\frac{11}{20}\delta_{I_1}\delta_{I_2}\delta_{I_3}. \tag{8}
$$

La constante es el límite de $H^{-5}$ por el coeficiente de grado $3(H-1)$ de $(1+z+\cdots+z^{H-1})^6$, es decir $(3^5-6\cdot2^5+15)/5!$. Cada término positivo se realiza mediante seis marcas distintas y da dos sumas iguales de tres marcas, una por banda en cada lado. La unicidad de las diferencias no prohíbe esa igualdad. Por eso (8) es una condición necesaria y no una contradicción. El mismo argumento funciona para una ecuación lineal homogénea con al menos tres variables y coeficientes enteros fijos no nulos, sustituyendo cada $\theta$ por el múltiplo correspondiente.

## 4. Grupos de traslaciones de tamaño creciente

Pasamos a $G=\mathbb Z/(4H)\mathbb Z$, con esperanza normalizada y $\widehat f(\xi)=\mathbb E_x f(x)e(-\xi x/(4H))$. Extendemos cada función $F_I=K_H\mathbf1_{D_I}$ al grupo tomando su representante en $[-2H,2H)$. Entonces $0\le F_I\le1$ y

$$
 \widehat F_I(\xi)=\tfrac14 T_I(\xi/(4H)),\qquad
 \widehat {F_I+|A_I|\mathbf1_{\{0\}}}(\xi)\ge0. \tag{9}
$$

No conviene insertar directamente el término diagonal en el producto de todas las aristas porque su tamaño puede crecer como una potencia de $H$. En cambio, podemos quitar de cada función los coeficientes pequeños usando un mismo umbral para todas las aristas.

### 4.1. Truncación con control de momentos

Para (1) y (2) suponemos $c>0$, pues para $c=0$ la cota (1) es trivial. Sea $\beta_*$ el mayor extremo superior de las bandas y $\gamma=1-\beta_*/2>0$. Por (9) todos los coeficientes negativos de Fourier de $F_I$ tienen módulo a lo sumo $\eta=\max_I |A_I|/(4H)\ll H^{-\gamma}$. En (2) se puede tomar $\gamma=3/8$.

Sea $p$ el menor entero par mayor o igual que $k-1$, de modo que $2\le p\le k$. Para $k$ fijo tomamos $\rho=H^{-\gamma/(p-1)}$ y para el $k$ creciente de (2) tomamos

$$
 \rho=\exp\{-k^2(\log k+\sqrt{\log k})\}.
$$

En ambos casos $\eta\rho^{-(p-1)}\le1$ para $H$ grande. En el caso fijo se usa $|A_I|\le 2H^{\beta_*/2}$, que da $\eta\le H^{-\gamma}/2$. En el caso creciente se usa

$$
 (p-1)\log(1/\rho)\le k^3(\log k+\sqrt{\log k})
 =\left(\frac13+o(1)\right)\log H.
$$

Definimos $Q_I$ por la igualdad

$$
 \widehat Q_I(\xi)=\widehat F_I(\xi)\,\mathbf1_{\{\widehat F_I(\xi)\ge\rho\}}.
$$

Son funciones reales con todos sus coeficientes de Fourier no negativos. Su media coincide con la de $F_I$ por (6) o (7). Como $\eta\le \rho$ para $H$ grande, y por Parseval,

$$
 \|\widehat Q_I-\widehat F_I\|_\infty\le\rho,\qquad
 \sum_\xi \widehat Q_I(\xi)\le\rho^{-1}\sum_\xi|\widehat F_I(\xi)|^2\le\rho^{-1}.
$$

El paso esencial es que las normas $L^p$ de estas truncaciones permanecen acotadas incluso para el $p$ creciente de (2). Omitamos el subíndice $I$. Como $\widehat{Q^{p-1}}$ es una convolución de coeficientes no negativos y $\widehat Q-\widehat F\le\eta$ punto a punto, se tiene

$$
 \begin{aligned}
 \|Q\|_p^p
 &=\mathbb E FQ^{p-1}+\mathbb E(Q-F)Q^{p-1}\\
 &\le \|Q\|_p^{p-1}+\eta\sum_\xi\widehat{Q^{p-1}}(\xi)\\
 &=\|Q\|_p^{p-1}+\eta Q(0)^{p-1}
 \le\|Q\|_p^{p-1}+\eta\rho^{-(p-1)}.
 \end{aligned}
$$

Por tanto $\|Q\|_p\le 2$ para $H$ grande. El argumento usa el signo de Fourier de la potencia y la cota unilateral para el error. La función $Q$ no tiene por qué ser positiva en todos los puntos.

### 4.2. Comparación de los productos

Para un sistema de funciones de arista $U_{ij}$ ponemos

$$
 \mathcal T(U)=\mathbb E_{x_1,\ldots,x_k\in G}
        \prod_{i<j}U_{ij}(x_i-x_j).
$$

Por expansión de Fourier, $\mathcal T(Q)$ es una suma de productos no negativos, uno para cada elección de frecuencias cuya suma con signos se anula en cada vértice. Al retener todas las frecuencias cero resulta

$$
 \mathcal T(Q)\ \ge\ \prod_{i<j}\widehat Q_{I_{ij}}(0)
 =\prod_{i<j}\widehat F_{I_{ij}}(0).
$$

Sustituimos ahora $F$ por $Q$ arista a arista. Para cada arista $ij$ fijamos las variables distintas de $x_i,x_j$ y escribimos $U_{ab}$ para cada uno de los demás factores, que puede ser $F$ o $Q$. Son todos pares. Por Fourier y Cauchy,

$$
 |\mathbb E_{x,y} h(x-y)u(x)v(y)|
 \le\|\widehat h\|_\infty\|u\|_2\|v\|_2.
$$

Sea $S$ el conjunto de los otros $k-2$ vértices. Aplicamos la desigualdad a $h=Q_{I_{ij}}-F_{I_{ij}}$ y a los productos de aristas incidentes en $i$ y $j$. El coste de la sustitución es a lo sumo

$$
 \rho\,\mathbb E_{x_S} W_i(x_S)W_j(x_S)
             \prod_{\substack{a<b\\a,b\in S}} |U_{ab}(x_a-x_b)|,
 \qquad
 W_i(x_S)=\left(\mathbb E_{x_i}\prod_{a\in S}|U_{ia}(x_i-x_a)|^2\right)^{1/2},
$$

y análogamente para $W_j$. Por Jensen para la potencia $p/2$ e independencia de las variables $x_a$ una vez fijado $x_i$,

$$
 \mathbb E_{x_S} W_i^p\le
 \mathbb E_{x_S,x_i}\prod_{a\in S}|U_{ia}(x_i-x_a)|^p
 =\prod_{a\in S}\|U_{ia}\|_p^p.
$$

Cada variable $x_a$ en el promedio del coste interviene en los dos factores $W_i,W_j$ y en $k-3$ aristas, en total $k-1\le p$ factores. Integrando una variable tras otra con Hölder de exponente $p$ para cada factor que la contiene, el promedio se acota por el producto de las normas $L^p$ de todos los factores. En efecto, cada integración sustituye los factores afectados por sus normas $L^p$ en esa variable, sin introducir dependencias nuevas. Así el coste queda acotado por $\rho$ multiplicado por el producto de las $m-1$ normas $\|U_{ab}\|_p$ de las demás aristas. Se concluye que

$$
 \mathcal T(F)\ \ge\ \prod_{i<j}\widehat F_{I_{ij}}(0)-m2^{m-1}\rho. \tag{10}
$$

Cada vector que contribuye al producto se puede trasladar para que $x_1=0$. Los representantes restantes están en $(-H,H)$ y sus diferencias ordinarias son de módulo menor que $2H$. Al ser todas las aristas admisibles, esas diferencias tienen en realidad módulo menor que $H$. Tras restar el mínimo queda un vector contado en $C_H$. Cada vector normalizado corresponde exactamente a $4H$ traslaciones, y los pesos son a lo sumo uno. Por tanto $C_H\ge(4H)^{k-1}\mathcal T(F)$.

En (2) el término principal de (10) es por (7) al menos

$$
 (d_0/(4m))^m=\exp(-k^2\log k+O_c(k^2)).
$$

El error es $\exp(-k^2\log k-k^2\sqrt{\log k}+O(k^2))$, lo que prueba (2), por ejemplo con $d_*=d_0/4$.

### 4.3. Diferencias en subconjuntos y prueba de (1)

Sea $P_U(y)$ el producto de las funciones de arista $U_{ij}$ evaluado en $(x_1,\ldots,x_k)=(0,y)$ para $y\in G^{k-1}$. Entonces $\widehat P_U(0)=\mathcal T(U)$. Además,

$$
 \widehat P_F(\xi)\ge
 \mathbf1_{\{\xi=0\}}\prod_{i<j}\widehat F_{I_{ij}}(0)-m2^{m-1}\rho
 \qquad(\xi\in G^{k-1}). \tag{11}
$$

En efecto, $\widehat P_Q$ es no negativa en todas partes por la expansión de Fourier. Para comparar con $P_F$ a frecuencia $\xi$ se multiplica el integrando en $\mathcal T$ por el carácter de $y=(x_2-x_1,\ldots,x_k-x_1)$ correspondiente. El carácter es producto de funciones de un solo vértice de módulo uno, así que las cotas de 4.2 permanecen idénticas. Los coeficientes son reales por la simetría $y\mapsto-y$.

Para todo $B\subseteq G^{k-1}$ no vacío, (11) y Parseval dan

$$
 \frac{1}{|B|}\sum_{s,t\in B}P_F(s-t)
 \ \ge\ |B|\prod_{i<j}\widehat F_{I_{ij}}(0)
 -(4H)^{k-1}m2^{m-1}\rho .
$$

En efecto, la suma sin dividir es $(4H)^{2(k-1)}\sum_\xi \widehat P_F(\xi)|\widehat{\mathbf1_B}(\xi)|^2$. Para $k$ y bandas fijos, el producto en la cota inferior está separado de cero por (6) cuando $c>0$. Esto prueba la afirmación sobre subconjuntos arbitrarios.

Para mejorar la constante en (1) comparamos con el sistema $U_I=\delta_I K_H$ en todas las frecuencias. Por (6) y (9), $\widehat F_I\ge\widehat U_I-o(1)$ uniformemente. Además $\widehat U_I\ge0$. Sustituimos cada truncación $Q_I$ por $Q'_I$ con

$$
 \widehat {Q'_I}=\max(\widehat Q_I,\widehat U_I).
$$

Esto cambia cada coeficiente en $o(1)$ uniformemente, y aumenta la norma $L^p$ en a lo sumo $\sum_\xi\widehat U_I(\xi)=\delta_I$. Como $k$ es fijo, la comparación de 4.2 sigue costando $o(1)$. Por la monotonía de la expansión de Fourier con coeficientes no negativos se obtiene

$$
 \widehat P_F(\xi)\ge\widehat P_{Q'}(\xi)-o(1)
 \ge\widehat P_U(\xi)-o(1)
 \qquad\text{uniformemente en }\xi.
$$

Usamos esta comparación con longitud $MH$ para un entero fijo $M\ge2$ y con las mismas bandas originales $(H^\alpha,H^\beta]$. Es lícito porque sus exponentes en base $MH$ convergen a $\alpha,\beta$, y el argumento de (6) es uniforme en compactos de $1<\alpha<\beta<2$. Se conservan las constantes $\delta_I$ salvo un $o(1)$. Definamos $r=\lfloor(H-1)/2\rfloor$ y

$$
 B=\{t\in\mathbb Z^{k-1}:\ \max(0,t)-\min(0,t)\le r\},
$$

donde máximo y mínimo se toman sobre todas las coordenadas y el cero. Se identifica $B$ con un subconjunto del nuevo grupo producto. Tiene tamaño $(r+1)^k-r^k$, pues restar el mínimo da una biyección con los vectores en $\{0,\ldots,r\}^k$ con mínimo cero.

Para $s,t\in B$, todas las diferencias entre coordenadas de $(0,s-t)$ tienen módulo menor que $H$. Por ello $P_U(s-t)\ge(1-1/M)^m\prod_I\delta_I$ con los pesos de longitud $MH$. Cada diferencia vectorial $s-t$ aparece a lo sumo $|B|$ veces, y si contribuye a $P_F$ da un vector de $C_H$ que la determina unívocamente. Por la comparación de Fourier y Parseval,

$$
 C_H\ge\frac1{|B|}\sum_{s,t\in B}P_F(s-t)
 \ge |B|(1-1/M)^m\prod_I\delta_I-o_M(H^{k-1}).
$$

Como $|B|\sim k(H/2)^{k-1}$, tomar primero el límite inferior en $H$ y luego $M\to\infty$ da (1).

### 4.4. Cualquier pérdida logarítmica fija

Bajo la hipótesis con exponente $\lambda$ de la sección 1 se mantiene el peso $w$ de la sección 2 y se toma $V=H^\alpha(\log H)^{2\lambda+2}$. Entonces para $V\le t\le H^\beta$ se tiene

$$
 A(t)-A(H^\alpha)\ge (b-O_\lambda(1/\log H))\sqrt{t}/(\log t)^\lambda.
$$

El recorte sigue perdiendo $O_\lambda(\log\log H/\log H)=o(J)$ en la integral de $dt/(t\log t)$. Usando $(\log t)^{1/2-\lambda}\gg_\lambda(\log H)^{1/2-\lambda}$ en todo ese intervalo, se obtiene $\sum_{a\in A_I}w(a)\gg_{b,\lambda}J(\log H)^{1/2-\lambda}$. Cauchy a frecuencia cero da

$$
 T_I(0)\gg_{b,\lambda}\frac{1}{m(\log H)^{2\lambda-1}}.
$$

Esta es la sustitución de (7) en el caso general. Para usar (9) y (10) basta que las medias superen el umbral y que el término de error de los momentos esté acotado por uno, incluso si $c=0$. Con el valor de $k$ de la sección 1 para $\lambda$ general ponemos

$$
 \rho=\exp\{-m(2\log k+(2\lambda-1)\log\log H+\sqrt{\log\log H})\}.
$$

Ahora $(p-1)\log(1/\rho)\le (1/3+o(1))\log H$ porque $(\lambda-1/6)/(3\lambda-1/2)=1/3$. Así se mantiene la cota de momentos. En (10), el cociente entre el error y el producto de las medias es a lo sumo $m C_{b,\lambda}^m\exp(-m\sqrt{\log\log H})$, que tiende a cero. Esto da la cota anunciada para toda $\lambda\ge1/2$ fija.

## 5. Qué ocurre si se satura la cota de los pares

Tomemos $c=2/\sqrt{\log2}$. Fijemos una banda $I$ y completemos con bandas disjuntas hasta cubrir $(1+\eta,2-\eta]$ para $\eta>0$ suficientemente pequeño. Sea $\sigma$ la suma de sus $\delta_J$, que tiende a uno al hacer $\eta$ tender a cero. La función

$$
 K_H-\sum_J F_J
$$

es no negativa por disjunción. Su suma dividida por $H$ es a lo sumo $1-\sigma+o(1)$ por (6) en cero. Luego uniformemente en la frecuencia,

$$
 \left|G_H(\theta)-\sum_J T_J(\theta)\right|\le1-\sigma+o(1).
$$

Como $G_H$ está entre cero y uno, y cada sumando cumple (6), llegamos a

$$
 -o(1)\le T_I(\theta)-\delta_I G_H(\theta)\le2(1-\sigma)+o(1).
$$

Tomando límites en el orden indicado, el error uniforme tiende a cero.

Para retirar el peso triangular aplicamos el resultado con longitud $2H$ y bandas de extremos originales $H^\alpha,H^\beta$. Esto es válido porque sus exponentes en base $2H$ convergen a $\alpha,\beta$. La demostración anterior admite esos extremos variables si se ajustan las bandas adyacentes, pues todos los errores son uniformes en compactos de $1<\alpha<\beta<2$. Se multiplica la sucesión ponderada por una función continua de $d/(2H)$, periódica de período dos, que coincide con $1/(1-|u|)$ en $[\eta,1/2-\eta]$, se anula fuera de $(0,1/2)$ y está acotada por dos. Para $\eta$ fijo se aproxima uniformemente por un polinomio trigonométrico. Cada término solo desplaza la frecuencia y el error de aproximación se controla en norma de suma normalizada. Las dos franjas de borde cuestan $O(\eta)$. Esto prueba (3).

Finalmente contamos los vectores en $[0,H)^k$ con mínimo cero fijando el índice de la coordenada nula. Hay $k$ opciones excluyentes porque todas las diferencias son no nulas. Las aristas incidentes en el vértice fijado dan pesos de un solo vértice, entre cero y uno. Para todas las aristas restantes, (3) por simetría da error de Fourier $o(1)$ al sustituir la función de la diferencia por $\delta_I$ en el rango $|d|<H$. En $G$ usamos la constante $\delta_I$ como función de comparación y restringimos cada vértice a $[0,H)$, de modo que solo se necesitan esas diferencias. Más precisamente, se pone a cero la diferencia entre las dos funciones de arista fuera de $(-H,H)$ antes de aplicar la desigualdad de la sección 4. El coste total es $o(H^{k-1})$. Al quedar únicamente las aristas incidentes en la coordenada nula, las variables se separan y (3) en frecuencia cero da la densidad $\delta_I$ en cada una. Así resulta (4).

## 6. Alcance

La pérdida en los ensayos directos con triángulos proviene de que una igualdad entre tres sumandos en cada lado es compatible con Sidon. La construcción simultánea exige muchas de esas igualdades enlazadas, incluso con bandas separadas y crecientes. La demostración no da una cota superior incompatible para tales configuraciones ni mejora por sí sola el valor conocido de $c$. Los enunciados son condiciones necesarias adicionales para una hipotética sucesión de densidad crítica.
