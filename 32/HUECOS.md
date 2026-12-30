# Muchos huecos simultáneos para desplazamientos arbitrarios

## 1. Resultado

Sea $\mathbb P$ el conjunto de los primos positivos. Todos los logaritmos son naturales. Para cada $0<c<1/2$, $\varepsilon>0$ y $A\ge1$ fijos se cumple lo siguiente para $H$ suficientemente grande. Sea $I$ un intervalo de $H$ enteros consecutivos y $S$ un conjunto de desplazamientos enteros con

$$
 |S|\le c\log H\log\log H,\qquad
 |n+s|\le H^A\quad(n\in I,\ s\in S).
$$

Entonces

$$
 \#\{n\in I:\ n+s\notin\mathbb P\text{ para todo }s\in S\}
 \ \ge\ H\exp\big(-(\log H)^{2c+\varepsilon}\big). \tag{1}
$$

Para $B\subseteq\mathbb Z_{\ge0}$ escribimos $B(X)=|B\cap[0,X]|$. Por ejemplo, basta tomar $A=2$, $I=[H+1,2H]$ y $S=-(B\cap[0,2H])$ para deducir que todo $B$ tal que $\mathbb P+B$ contiene todos los enteros suficientemente grandes satisface

$$
 \liminf_{X\to\infty}\frac{B(X)}{\log X\log\log X}\ge\frac12. \tag{2}
$$

Para un $X$ general tómese $H=\lfloor X/2\rfloor$. Si falla (2), a lo largo de una subsucesión el número de desplazamientos queda por debajo de $c\log H\log\log H$ para cierto $c<1/2$ fijo y podemos elegir $2c+\varepsilon<1$. Más generalmente, si el número de excepciones hasta $X$ es a lo sumo $X\exp(-(\log X)^\rho)$ para todo $X$ grande, con $0<\rho\le1$, el mismo límite inferior es al menos $\rho/2$. Basta elegir $2c+\varepsilon<\rho$.

Usamos la base ortogonal por forma, la cancelación en los valores sin divisor y el corte por producto de [Radomskii, sección 3](https://arxiv.org/pdf/2610.14127). La dificultad para contar muchos huecos es el tamaño que pueden tomar los pesos. Vamos a reservar la suma divisora para las formas que sobreviven hasta un umbral mucho mayor que el de la primera criba. Representaremos la condición de supervivencia por polinomios de grado limitado en varias bandas. Solo se pagan esos polinomios en las coordenadas activas del desarrollo. Normalizar antes de truncar permite conservar la constante en (2).

## 2. Tres intervalos de primos

Escribimos $x=\log H$, $L=\log x$. Elegimos $0<a<1$ de modo que

$$
 2c<1-a<2c+\varepsilon.
$$

Fijamos $c<c_1<c_2<c_3<(1-a)/2$ y $c_3/(1-a)<d<1/2$. Sean

$$
 w=x/L^2,\quad Z=x^a,\quad z=e^Z,\quad
 Y=x/L^5,\quad y=e^Y,\quad D=e^{dx},\quad
 R=\lfloor x^{1-a}/\sqrt L\rfloor .
$$

Las constantes implícitas pueden depender de estos parámetros fijos y de $A$. En particular $R/L^m$ crece sin límite para cualquier $m$ fijo.

**Primera criba.** Sea $Q=\prod_{p\le w}p=\exp(o(x))$. Por el producto de Mertens, el promedio sobre las clases módulo $Q$ del número de formas sin divisor primo hasta $w$ es

$$
 |S|\varphi(Q)/Q\le(c+o(1)) e^{-\gamma}x
$$

con $\gamma$ la constante de Euler. Por la desigualdad de Markov, en una proporción acotada inferiormente por una constante positiva quedan $k\le c_1e^{-\gamma}x$ formas. Fijemos cualquiera de esas clases. Escribimos $n=b+Qt$ y $L_i(t)=b+Qt+\ell_i$ para las formas restantes. Los valores de $t$ recorren un intervalo de longitud $T=\exp((1-o(1))x)$. El caso $k=0$ es inmediato tras quitar las posibles igualdades con primos pequeños.

**Criba intermedia.** Para $p>x^6$ omitimos de ahora en adelante todos los primos que dividan una diferencia $\ell_i-\ell_j$ con $i\ne j$. La suma de sus recíprocos es $O(x^3/(x^6\log x))$ por la cota del logaritmo del producto de las diferencias. Los demás primos por encima de $x^6$ tienen raíces distintas para las $k$ formas. Usamos en $(w,z]$ los primos no omitidos. Sea $q_i$ el indicador de que ninguno divide $L_i$, y $s=\sum_i q_i$. En el modelo completo elegimos una clase uniforme e independiente de $t$ en cada primo usado por encima de $w$. El promedio se denota por $\mathbb E$. Se tiene

$$
 \mathbb E s=k(1+o(1))\frac{\log w}{Z}
 \le (c_1+o(1))e^{-\gamma}xL/Z.
$$

Por tanto con probabilidad acotada inferiormente se cumple $s\le s_2$, donde ponemos $s_j=c_j e^{-\gamma}xL/Z$ para $j=2,3$.

**Primos grandes.** Sea $P$ el producto de los primos no omitidos en $(z,y]$. Para $r\mid P$ ponemos $v_r=1/\varphi(r)$ y

$$
 h_{i,r}=\prod_{p\mid r}\frac{1-p\,1_{p\mid L_i}}{p-1}.
$$

En particular $h_{i,1}=1$. Para una sola forma estas funciones son ortogonales y $\mathbb E h_{i,r}^2=v_r$. Si ningún primo de $P$ divide $L_i$, entonces $h_{i,r}=v_r$ para todo $r$.

## 3. Coste de una coordenada

Definimos

$$
 B_*=\sum_{1<r\mid P}\frac{v_r}{\log r},\qquad
 a_r=-\frac{1}{B_*\log r}\quad(1<r\mid P),\qquad
 V=\sum_{1<r\mid P}a_r^2 v_r .
$$

En particular $\sum_{r>1}a_rv_r=-1$. En lo sucesivo los índices de estas sumas dividen $P$. Necesitamos las cotas

$$
 B_*\ge (e^{-\gamma}(1-a)-o(1))L/Z,\qquad
 V\ll L^{-2}. \tag{3}
$$

Para la primera, escribimos $B_*=\int_0^\infty(F(u)-1)\,du$ con
$F(u)=\prod_{p\mid P}(1+p^{-u}/(p-1))$.
En $L/Y\le u\le1/(L Z)$ se tiene uniformemente

$$
 F(u)=(1+o(1))\zeta(1+u)\prod_{p\le z}(1-p^{-1-u})
      =(1+o(1))\frac{e^{-\gamma}}{uZ}.
$$

En efecto, la corrección por los factores de Euler retenidos cuesta $O(\sum_{p>z}p^{-2})$ en el logaritmo, los omitidos tienen suma recíproca $o(1)$ y $\sum_{p>y}p^{-1-u}\ll e^{-uY}/(uY)$ por sumación parcial y la cota de Chebyshev. Cambiar $u$ por cero en el producto hasta $z$ cuesta $O(uZ)$ en el logaritmo. Integrando en este intervalo obtenemos (3), pues $\log(Y/(L^2 Z))=(1-a)L-O(\log L)$ y la integral del término $1$ es $o(L/Z)$.

Para $U\ge Z$, Mertens da $\sum_{\log r\le U}v_r\ll U/Z$ al extender el producto hasta $e^U$. Sumando en bandas diádicas de $\log r$ se sigue que $\sum_{r>1}v_r/(\log r)^2\ll Z^{-2}$, lo que prueba la segunda cota de (3).

Sea $\beta=1/Y$. Además

$$
 \sum_{r\mid P}v_r r^\beta\ll Y/Z,\quad
 \sum_{r>1}|a_r|v_r r^\beta\le1+O(1/L),\quad
 \sum_{r>1}a_r^2 v_r(r^\beta-1)\le\frac{\beta}{B_*}(1+O(1/L)). \tag{4}
$$

La primera cota sale del producto de Euler a exponente cero y de $\sum_{p\mid P}(p^\beta-1)/(p-1)\ll\beta Y$. Para la segunda usamos $r^\beta-1\le\beta(\log r)r^\beta$ y la primera. Para la tercera usamos la misma desigualdad y la segunda. Para $p\mid P$ también se tiene

$$
 \sum_{\substack{r\mid P\\p\mid r}}|a_r|v_r
 \le\frac{1+1/(B_*\log p)}{p-1}\ll 1/p, \tag{5}
$$

separando $r=p$ y usando $\log(pm)\ge\log m$ para $m>1$.

## 4. Peso normalizado y corte superior

Elijamos $M$ fijo suficientemente grande para que $M(c_3-c_2)e^{-\gamma}>10$. Sean

$$
 \tau=MZ/x,\quad u=e^{-\tau}(1+V)^{-1/2},\qquad b_0=1-u\ll L^{-2}.
$$

Partimos de la expresión formal

$$
 \prod_{i=1}^k \left(1-b_0q_i+u q_i\sum_{r>1}a_r h_{i,r}\right). \tag{6}
$$

Primero solo retenemos tuplas $(r_i)$ coprimas dos a dos con $\prod_i r_i\le D$. El término sin $h$ de cada coordenada lleva $r_i=1$. Llamemos $W$ a este primer corte, manteniendo exactos los indicadores $q_i$. Para cada $i$ definimos $W_i$ haciendo $q_i=1$ y $h_{i,r}=v_r$ en $W$. Si la forma $i$ carece de todo divisor considerado, $W=W_i$.

Usaremos la norma cuadrática de los coeficientes con pesos $\prod_i v_{r_i}$, primero con los $q_i$ fijos. Para tuplas coprimas con producto hasta $D$ equivale, con factor $1+o(1)$, a la norma cuadrática bajo el promedio completo en los primos grandes. En efecto, distintos productos dan ortogonalidad por algún primo presente solo en uno. Con un mismo producto, en cada primo $p$ la matriz normalizada tiene diagonal $1$ y entradas fuera de la diagonal $-1/(p-1)$, por la separación de las raíces. Sus autovalores están entre $1-(k-1)/(p-1)$ y $1+1/(p-1)$. Hay a lo sumo $dx/Z$ factores en el producto tensorial, todos con $p>z$. El argumento también sirve con una coordenada menos.

Antes del corte la suma de cuadrados ponderados de los coeficientes es $e^{-2\tau s}$. Dividida por este valor, la masa es una ley producto sobre las $s$ coordenadas supervivientes, con pesos proporcionales a $1$ en $r=1$ y $a_r^2v_r$ en $r>1$. La probabilidad de que dos coordenadas compartan un primo es $O(k^2/z)$ por (5) y $|a_r|\le1$. Cuando $s\le s_3$, la masa relativa con producto mayor que $D$ es, por (3) y (4), a lo sumo

$$
 \exp\left(-\beta dx+(1+O(1/L))s\beta/B_*\right)
 \le \exp(-\eta L^5) \tag{7}
$$

para algún $\eta>0$. De hecho $s_3/B_*\le(c_3/(1-a)+o(1))x$. Al promediar en la criba intermedia obtenemos

$$
 \mathbb E W^2\gg e^{-2\tau s_2}=x^{-2M c_2 e^{-\gamma}}. \tag{8}
$$

Veamos ahora la norma de $W_i$. Fijamos las demás coordenadas coprimas de producto $m\le D$. El factor de la coordenada retirada es

$$
 u\left(1+\sum_{\substack{r>1,\ r\mid P\\(r,m)=1,\ r\le D/m}}a_rv_r\right).
$$

El paréntesis pertenece a $[0,1]$ y es la masa excluida de la ley $|a_r|v_r$ en $r>1$. La parte no coprima es $O(x/z)$ por (5). Para el corte de tamaño, promediando sobre las demás coordenadas con la ley producto de sus coeficientes al cuadrado, se aplica (7) con una coordenada adicional de ley $|a_r|v_r$. Esta aumenta la cota a lo sumo en un factor $1+O(1/L)$ por (4). Como el cuadrado del paréntesis no lo supera, la norma al cuadrado de $W_i$ para $s\le s_3$ es $O(x/z+e^{-\eta L^5})$. Si $s>s_3$, basta la cota $1$ para el paréntesis y la normalización de las demás coordenadas, que dan $O(e^{-2\tau(s_3-1)})$. Resulta

$$
 \sum_i\mathbb E W_i^2=o(e^{-2\tau s_2}). \tag{9}
$$

Falta hacer que las dependencias de $W$ y $W_i$ en los primos intermedios cuesten poco en el período y en el tamaño puntual. Para ello usaremos dos cortes más.


## 5. Corte por número de coordenadas

En el desarrollo de (6) usemos dos conjuntos disjuntos $I_1,J$. En $I_1$ se toman los sumandos con $r_i>1$, en $J$ se toma $-b_0 q_i$ y fuera de ambos se toma $1$. El factor intermedio es $q_F=\prod_{j\in F}q_j$, $F=I_1\cup J$. Seguimos imponiendo el corte superior de la sección 4. Ahora suprimimos los términos con $|F|>R$. En $W_i$ y después en $U_i$ medimos siempre el tamaño del conjunto $F$ original antes de retirar $i$ del indicador. Así los cortes de las dos expresiones comparadas se aplican a exactamente los mismos términos.

La observación decisiva es que en el modelo completo

$$
 \mathbb E q_F\le (C L/Z)^{|F|}. \tag{10}
$$

En efecto, basta usar los primos intermedios por encima de $x^6$. Para ellos la probabilidad por primo es $1-|F|/p\le(1-1/p)^{|F|}$ y el producto de Mertens da la cota. Para $W_i$ se sustituye $F$ por $F\setminus\{i\}$ en el indicador, lo que cuesta a lo sumo un factor $O(Z)$ en (10).

Acotemos en media cuadrática la suma descartada. Por la comparación de matrices de la sección 4, para los primos grandes basta sumar los cuadrados por tupla. En cada cuadrado aparecen dos elecciones $J,J'$ para la misma tupla de soporte $I_1$. Tras tomar valores absolutos y quitar las restricciones sobre el producto y la coprimalidad, la suma sobre sus divisores grandes cuesta a lo sumo $V^{|I_1|}$. Los demás factores cuestan $b_0^{|J|+|J'|}$. El promedio intermedio es el de $q_{I_1\cup J\cup J'}$. Por cada índice de la unión hay a lo sumo cuatro opciones, pertenecer a $I_1$, a $J$ solamente, a $J'$ solamente o a ambos. Así el coste de los coeficientes es a lo sumo $(C/L^2)^m$ para una unión de tamaño $m$, incluidas las opciones.

En $W_i$ se agrupa por tupla de las coordenadas distintas de $i$. Las dos elecciones en $i$ pueden ser independientes. Sus sumas absolutas están acotadas por $1+b_0+u\sum_{r>1}|a_r|v_r\le3$ por copia. Para las demás coordenadas se conserva el cálculo anterior con $m\ge R-1$. Una cota común para los errores cuadráticos es, por tanto,

$$
 O(Z)\sum_{m\ge R-1}\frac{(C x/(L Z))^m}{m!}
 \le e^{-R} \tag{11}
$$

para $x$ grande, pues $x/(L Z)=O(R/\sqrt L)$. La comparación de matrices se aplica antes de quitar las restricciones. Después ya solo se suman expresiones no negativas.

## 6. Aproximación por bandas de primos

Partimos los primos intermedios en una primera banda $(w,x^6]$ y, desde $x^6$, en bandas donde el logaritmo se duplica, con la última recortada en $z$. Hay $O(L)$ bandas $U$, la suma de los logaritmos de sus extremos superiores es $O(Z)$ y en cada una $\sum_{p\in U}1/p=O(1)$. Todas las bandas excluyen los primos omitidos.

Sea $N_U(F)$ el número de primos de $U$ que dividen al menos una forma de $F$. Para cada $|F|\le R$ reemplazamos $q_F$ por

$$
 Q_F=\prod_U P_U(F),\qquad
 P_U(F)=\sum_{j=0}^{\lceil K R\rceil}(-1)^j\binom{N_U(F)}{j}, \tag{12}
$$

con una constante $K$ suficientemente grande. Escribamos $q_{F,U}=1_{N_U(F)=0}$. Bajo el promedio completo, $N_U(F)$ es una suma de Bernoulli independientes de media total $O(R)$, incluso en la primera banda, por la cota de unión. El error local está acotado por $2^{N_U(F)}1_{N_U(F)>K R}$. Su segundo momento es a lo sumo $2^{-K R}\mathbb E8^{N_U(F)}\le \exp(-KR\log 2+O(R))$. Así la norma de orden dos del error puede hacerse $\le e^{-B R}$ con $B$ fijo tan grande como se precise.

Necesitamos el siguiente control conjunto para $|F|,|G|\le R$,

$$
 \mathbb E\big[|Q_F-q_F|\,|Q_G-q_G|\big]
 \le e^{-3R}(C L/Z)^{|F\cup G|}. \tag{13}
$$

Para verlo, expandimos cada diferencia de productos escribiendo cada $P_U$ como indicador exacto más error. En cada término resultante hay por lo menos una banda con error. En una banda con error, Cauchy da una contribución $\le e^{-BR}$ al promedio del producto en valor absoluto. Sin error se obtiene la probabilidad de evitar $F\cup G$. Fuera de la primera banda esta probabilidad es $\prod_{p\in U}(1-|F\cup G|/p)\ge e^{-C_0R}$ con $C_0$ fijo, porque $p>x^6$. Por ello en cada banda con error podemos pagar la probabilidad exacta y un factor adicional $\le e^{-(B-C_0)R}$. Para la primera banda usamos como referencia $1$, pues la probabilidad exacta podría ser cero. La independencia entre bandas, el argumento de (10) y el número de términos $\le4^{O(L)}$ prueban (13).

Aplicamos (13) al mismo desarrollo de cuadrados que en (11), ahora sumando desde $m=0$. El error cuadrático es a lo sumo

$$
 O(Z)e^{-3R}\exp(C x/(L Z))\le e^{-2R}.
$$

En la sustitución correspondiente a $W_i$ usamos $Q_{F\setminus\{i\}}$ y la coordenada retirada se trata igual que en (11). Sean $U_0,U_i$ las expresiones ya truncadas y aproximadas procedentes de $W,W_i$. Por (8), (9), (11), (13) y la desigualdad triangular,

$$
 \mathbb E U_0^2\gg e^{-2\tau s_2},\qquad
 \sum_i\mathbb E U_i^2=o(e^{-2\tau s_2}). \tag{14}
$$

Cuando la forma $i$ no tiene divisor en los primos usados por encima de $w$, se conserva exactamente $U_0=U_i$. En efecto, quitar $i$ de $F$ no modifica entonces ninguno de los números $N_U(F)$ y los factores grandes ya se sustituyeron por sus valores en ese caso.

## 7. Paso al intervalo y cota puntual

Cada expresión $U_0,U_i$ es combinación lineal de indicadores de clases residuales, por el teorema chino del resto. Afirmamos que la suma de los valores absolutos de los coeficientes, incluso antes de agrupar términos iguales, es

$$
 \le D^{1+\delta}\exp(o(x)) \tag{15}
$$

para todo $\delta>0$ fijo. Cada término de (12) elige a lo sumo $\lceil K R\rceil$ primos distintos por banda y una raíz por primo, con a lo sumo $k$ posibilidades por raíz. Se usan las raíces distintas de la unión, incluso si hay coincidencias. Si $z_U$ denota el extremo superior, el número de opciones está acotado por

$$
 \prod_U(1+k z_U)^{\lceil K R\rceil}
 \le \exp(O(R(Z+L^2)))=\exp(o(x)).
$$

Hay $\exp(O(RL))$ opciones para $J$. En el producto de los factores grandes, cada primo se asigna a una de $k$ etiquetas y el desarrollo de $h_{i,p}$ tiene suma absoluta de coeficientes $\le3$. Esta cota también sirve para $v_p$. Con $|a_r|\le1$, la suma restante es a lo sumo

$$
 \sum_{m\mid P,\ m\le D}(3k)^{\omega(m)}
 \le D^{1+\delta}\prod_{p\mid P}(1+3k p^{-1-\delta})
 \le D^{1+\delta}\exp(o(1)),
$$

donde $\omega$ cuenta los divisores primos distintos. Esto prueba (15).

Escogemos $\delta$ con $2d(1+\delta)<1$. El promedio de un indicador de clase en nuestro intervalo de $T$ enteros difiere del promedio completo en a lo sumo $1/T$. Para cada cuadrado el error es por tanto $\exp(-\Omega(x))$ por (15). Así (14) sigue siendo válida en el intervalo. También podemos retirar los valores donde $|n+s'|\le y$ para algún $s'\in S$, incluidas las formas descartadas en la primera criba. Son a lo sumo $|S|(2y+1)=\exp(o(x))$ valores y por (15) su coste en el promedio de cada cuadrado es $\exp(-\Omega(x))$.

Sobre lo que queda, la masa de $U_0^2$ procedente de los $t$ para los que alguna de las $k$ formas carece de divisor entre los primos usados por encima de $w$ está dominada por la suma de las masas de $U_i^2$. El resto tiene masa al menos una constante por $T e^{-2\tau s_2}$ y todas las formas tienen allí divisor primo propio en valor absoluto.

Falta controlar el posible tamaño de $U_0$ en este último conjunto. Como todos los valores de las formas son no nulos de tamaño $\le H^A$, hay $O(kx)$ primos distintos que tocan alguna forma. En particular (12) está acotado en valor absoluto por $\exp(O(RL^2))$ multiplicando $O(L)$ sumas de a lo sumo $\lceil KR\rceil+1$ coeficientes binomiales con entradas de tamaño $O(kx)$. El número de elecciones para $J$ sigue siendo $\exp(O(RL))$.

Para los factores grandes usamos directamente $|h_{i,p}|\le 1_{p\mid L_i}+1/(p-1)$. En los términos desarrollados caben a lo sumo $dx/Z$ factores de la primera clase y hay $O(kx)$ parejas posibles de forma y primo divisor. Elegirlas cuesta $\exp(O(xL/Z))$. Para el resto usamos el corte por producto con exponente $\sigma=2L/Z$ y obtenemos la cota

$$
 D^\sigma\prod_{p\mid P}\left(1+\frac{k p^{-\sigma}}{p-1}\right)
 \le\exp(O(xL/Z)).
$$

En efecto, $\sum_{m>z}m^{-1-\sigma}\ll z^{-\sigma}/\sigma$ y $z^{-\sigma}=x^{-2}$. Así $|U_0|\le\exp(O(RL^2+xL/Z))$. Dividiendo la masa por el cuadrado de este máximo se obtienen al menos

$$
 T\exp(-O(x^{1-a}L^{3/2}))
$$

valores válidos en cada clase inicial seleccionada. Sumando sobre una proporción positiva de las clases y usando $1-a<2c+\varepsilon$ se sigue (1).

## 8. Límite del argumento

El parámetro $a$ permite intercambiar número de formas y número de huecos garantizados. El coste medio por coordenada activa es del orden que exige el corte $d<1/2$ en la prueba de segundo momento. El [tablón de Left to Solve](https://lefttosolve.com/api/desk/board?problem=Erdos32.erdos_32&since=0), notas 3201417, 3202329, 3202336 y 3202977 de GhwaeJuh, ya menciona el umbral de constante $1/2$ y cotas para muchos huecos. En particular la nota 3202329 menciona una pérdida de exponente $1-\delta/2$ cuando $c=1/2-\delta$. La contribución que se propone aquí es la demostración de (1) con exponente $1-2\delta+\varepsilon$ en ese rango. La estimación (1) no alcanza familias de tamaño $\log H(\log\log H)^2$, mucho menos el umbral que resolvería la pregunta de Erdős.
