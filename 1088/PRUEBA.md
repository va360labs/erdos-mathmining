# Diez y quince distancias distintas en dimensión alta

Valentín Ayesa · 30 de diciembre de 2026 · Investigación con OpenAI Codex (GPT-6) · Resultado parcial para [Erdős 1088](https://erdosproblemaday.com/problem/1088).

## Enunciado

Sea $f_d(n)$ el menor número de puntos de $\mathbb R^d$ que garantiza que entre ellos se pueden elegir $n$ cuyas $\binom n2$ distancias son todas distintas. Para $d\ge1$ definimos

$$
 M_d(p)=\binom{d+p}{p}-\binom{d+p-2}{p-2},\qquad
 A_d(p)=\binom{d+p+1}{p}-\binom{d+p-1}{p-2}.
$$

Por convenio un binomio de índice inferior negativo vale cero. Escribamos $M=M_d(27)$ y

$$
 b=\left\lceil\frac{\log(3+45M)}{\log(45/44)}\right\rceil .
$$

**Teorema.** Se cumplen las cotas

$$
 f_d(5)\le\min\left\{4+45M,\quad
 1+A_d(27)+b M_d(22)\right\}.
$$

En particular, $f_d(5)\le A_d(27)+O(d^{22}\log(2d))$. La potencia principal de esta cota superior es 27 y su coeficiente es $1/27!$. Para productos escalares se obtiene también interpolación de todas las funciones por polinomios de grado a lo sumo 27 en cualquier conjunto finito sin cinco puntos con los diez productos escalares distintos.

El [trabajo de Kandipati, versión 2](https://doi.org/10.5281/zenodo.25771665) da grado 29 para cinco puntos. Usamos sus momentos con signo y su idea de variar dos puntos al estudiar el caso de cuatro. La identidad positiva de §3 combina tres componentes del resultante. En §5 usamos una coordenada adicional y reducimos monomios antes de cubrir el conjunto por esferas. El [apéndice general](GENERAL.md) aplica este segundo argumento a otros tamaños. Para [seis puntos](SEIS.md) un certificado entero permite tomar $h=59$ y $L=9$ en §5, lo que da $f_d(6)\le A_d(58)+O(d^{49}\log(2d))$ frente a la cota anterior de grado 59. El [informe del 21 de diciembre](https://erdosproblemaday.com/day/1088-polynomial-in-the-dimension-lean-rebuilt) explica la cota inferior de grado 9 para cinco puntos y la resolución previa de la pregunta subexponencial. El orden óptimo permanece abierto en ambos casos.

## 1. Dos clases de etiquetas

Para un punto $x$ usamos una de las dos funciones $\rho(x)=0$ o $\rho(x)=\|x\|^2/2$. Llamamos etiqueta del par a

$$
 D(a,x)=a\cdot x-\rho(a)-\rho(x).
$$

En el primer caso se trata del producto escalar. En el segundo es menos la mitad de la distancia al cuadrado. Consideramos admisible una lista de puntos distintos si las etiquetas de sus pares no se repiten.

Sea $P$ un conjunto finito sin lista admisible de longitud cinco. Consideramos el grado de polinomios en las coordenadas $(x,\rho(x))$, contando la última como variable de grado uno **antes** de sustituir su valor. Para $\rho=0$ podemos omitir esa coordenada. Escribimos

$$
 A_a(x)=a\cdot x-\rho(x).
$$

Esta es la parte de grado uno de $D(a,x)$ respecto de $x$ con $a$ fijo. Si ambos puntos son variables la parte de grado total dos es $a\cdot x$. Al variar $a$ en $A_a(x)$ con $x$ fijo, la parte de grado uno en $a$ es también $a\cdot x$.

Tomamos cualesquiera pesos reales $\lambda_x$ que anulen todos los polinomios de grado a lo sumo 27 en las coordenadas indicadas. Usamos potencias tensoriales ordinarias de las coordenadas espaciales, de modo que

$$
 \langle x^{\otimes l},z^{\otimes l}\rangle=(x\cdot z)^l,\qquad x^{\otimes0}=1 .
$$

Para un polinomio en dos puntos $x,z$ de grado total a lo sumo 56, la suma con pesos $\lambda_x\lambda_z$ depende solo del bidegrado $(28,28)$. En cualquier otro monomio alguno de los dos grados es menor que 28. No se presupone que los momentos de grado 28 sean distintos de cero.

## 2. Tres puntos fijos y dos variables

Para cada terna admisible $a,b,c\in P$, si existe, sea $B_0$ el conjunto de sus tres etiquetas. Ponemos

$$
 \widehat X=(D(a,x),D(b,x),D(c,x)),\qquad
 X=(A_a(x),A_b(x),A_c(x)).
$$

Definimos $\widehat Z,Z$ análogamente para $z$. Sean $e_i$ las funciones simétricas elementales en tres variables y $\Delta(Y)=\prod_{i<j}(Y_i-Y_j)$. Definimos

$$
\begin{aligned}
 F(Y)&=\Delta(Y)\prod_{i=1}^3\prod_{r\in B_0}(Y_i-r),\\
 R(Y,V)&=\prod_{i,j=1}^3(Y_i-V_j),\\
 E&=\prod_{r\in B_0}(D(x,z)-r)\prod_{i=1}^3
 (D(x,z)-\widehat X_i)(D(x,z)-\widehat Z_i).
\end{aligned}
$$

Para todo $x,z\in P$ se cumple

$$
 F(\widehat X) F(\widehat Z)R(\widehat X,\widehat Z)E=0 .
$$

Si los cinco puntos son distintos, los factores comprueban todas las colisiones posibles salvo las ya excluidas entre los tres puntos fijos. Si un punto variable coincide con uno fijo se anula uno de los $F$. Si $x=z$ se anula $R$.

Las partes de grado máximo de los dos $F$ son $F_0(X)$ y $F_0(Z)$, donde $F_0(X)=e_3(X)^3\Delta(X)$ tiene grado 12. Las de $R$ y $E$ son $R(X,Z)$ y $(x\cdot z)^9$, de grados totales 9 y 18.

Para $i=2,3,4$ y cualquier polinomio $G(X,Z)$ bihomogéneo de bidegrado $(7-i,i-2)$, multiplicamos la identidad por $G$ y sumamos contra los dos pesos. El grado total está acotado por $12+12+9+18+5=56$. En bidegrado $(28,28)$ solo queda la componente $R_{i,9-i}$ de $R(X,Z)$. Tenemos por tanto

$$
 \sum_{x,z}\lambda_x\lambda_z F_0(X)F_0(Z)(x\cdot z)^9
 R_{i,9-i}(X,Z)G(X,Z)=0 .
 \tag{1}
$$

## 3. Identidad de grado siete

Abreviamos $(s,p,q)=(e_1(X),e_2(X),e_3(X))$ y $(S,P',Q)=(e_1(Z),e_2(Z),e_3(Z))$. La prima distingue $P'$ del conjunto de puntos. El signo se fija por $R_{0,9}=-Q^3$. Al expandir $\prod_i(X_i^3-SX_i^2+P'X_i-Q)$ obtenemos

$$
\begin{aligned}
 R_{2,7}&=-p(P')^2Q+(2p-s^2)SQ^2,\\
 R_{3,6}&=q((P')^3-3SP'Q+3Q^2)+sp(SP'Q-3Q^2)+s^3Q^2,\\
 R_{4,5}&=sq(-S(P')^2+2S^2Q+P'Q)+p^2(-S^2Q+2P'Q)-s^2pP'Q .
\end{aligned}
$$

Tomamos los tres multiplicadores de (1) dados por

$$
 K=R_{2,7}\,q(s^2-2p)+R_{3,6}\,sqS+R_{4,5}\,qP'.
$$

Definimos $u=s^2pq$, $v=p^2q$, $w=sq^2$ y $U,V,W$ por las mismas fórmulas en $Z$. La multiplicación da

$$
 K=u(U-2V+W)+v(-U+4V-4W)+w(-U+V+3W).
$$

La parte simétrica satisface

$$
 \frac{K(X,Z)+K(Z,X)}2
 =(u-\tfrac32v)(U-\tfrac32V)+3(w-\tfrac12v)(W-\tfrac12V)+vV .
 \tag{2}
$$

El [verificador](verificar.py) expande directamente los nueve factores en seis indeterminadas y compara coeficientes. Para $g$ homogéneo de grado siete sea

$$
 T(g)=\sum_x\lambda_x F_0(X)g(X)x^{\otimes9}.
$$

En la suma de (1) se puede simetrizar $K$ intercambiando $x,z$. Por (2) resulta

$$
 0=\|T(u)-\tfrac32 T(v)\|^2+3\|T(w)-\tfrac12T(v)\|^2+\|T(v)\|^2 .
$$

En particular $T(w)=0$. Escribiendo $A=A_a(x)$, $B=A_b(x)$, $C=A_c(x)$, eso equivale a

$$
 \sum_x\lambda_x (ABC)^5(A+B+C)(A-B)(A-C)(B-C)x^{\otimes9}=0 .
 \tag{3}
$$

## 4. Eliminación sucesiva de los puntos fijos

Para $a\ne b$ fijos escribimos $r=D(a,b)$ y

$$
 H_{a,b}(c)=A_a(c)^4 A_b(c)^4(D(a,c)-r)(D(b,c)-r)(D(a,c)-D(b,c)).
$$

Tiene grado a lo sumo 11 en las coordenadas de $c$. Se anula si $c$ coincide con $a$ o $b$ o si la terna no es admisible. Contraemos (3) con $c^{\otimes9}$, multiplicamos por $\lambda_c H_{a,b}(c)$ y sumamos sobre todo $P$. En los casos no admisibles el factor $H$ anula la expresión aunque (3) no esté disponible.

La potencia máxima de $C$ en (3) es ocho, con coeficiente

$$
 J_{a,b}(x)=A_a(x)^5 A_b(x)^5(A_a(x)-A_b(x)).
$$

Como $C=c\cdot x-\rho(x)$, el grado total en las coordenadas de $c$ es a lo sumo $8+9+11=28$. Solo contribuyen la parte $(c\cdot x)^8$ de $C^8$ y la parte homogénea $J_{a,b}(c)$ de $H_{a,b}(c)$. Así

$$
 0=\sum_{x,c}\lambda_x\lambda_c J_{a,b}(x)J_{a,b}(c)(x\cdot c)^{17}
 =\left\|\sum_x\lambda_x J_{a,b}(x)x^{\otimes17}\right\|^2 .
$$

El tensor interior también se anula para $a=b$, pues $J_{a,a}=0$. Lo contraemos con $b^{\otimes17}$, multiplicamos por $\lambda_b A_a(b)^5$ y sumamos en $b$. La potencia máxima de $B$ en $J_{a,b}(x)$ es seis, con coeficiente $-A^5$. De nuevo $6+17+5=28$, de modo que se obtiene

$$
 0=-\left\|\sum_x\lambda_x A_a(x)^5 x^{\otimes23}\right\|^2 .
$$

En consecuencia, para todo $a\in P$,

$$
 \sum_x\lambda_x A_a(x)^5 x^{\otimes23}=0 .
 \tag{4}
$$


## 5. Lema de transferencia a distancias

Damos el argumento con parámetros generales para reutilizarlo. Sean $n\ge3$, $h\ge\max(3,n-1)$ y $1\le L<h$. Escribimos

$$
 p=h-1,\qquad l=h-L-1,\qquad C_n=\binom{\binom n2}{2}.
$$

Supongamos que en los dos modelos de etiquetas del §1 se ha probado para todo conjunto finito $P$ sin lista admisible de longitud $n$ y todos los pesos que anulan el grado a lo sumo $p$ la identidad

$$
 \sum_{x\in P}\lambda_x A_a(x)^L x^{\otimes(h-L)}=0
 \qquad(a\in P).
 \tag{5}
$$

Definamos

$$
 U=\max\{n-1,\ 3+C_n M_d(p)\},\qquad
 b_n=\left\lceil\frac{\log U}{\log(C_n/(C_n-1))}\right\rceil .
$$

Entonces para las distancias se tiene

$$
 f_d(n)\le1+\min\{U,\ A_d(p)+b_n M_d(l)\}.
 \tag{6}
$$

### 5.1 Momentos con la coordenada adicional

Sea $V_j=\sum_x\lambda_x\rho(x)^j x^{\otimes(h-j)}$. Afirmamos que $V_j=0$ para $0\le j\le L$. Dado $j$, contraemos (5) con $a^{\otimes(h-L)}$, multiplicamos por $\lambda_a\rho(a)^j$ y sumamos sobre $a$. Desarrollando el binomio resulta

$$
 0=\sum_{i=0}^L(-1)^i\binom Li
 \left\langle V_i,\ \sum_a\lambda_a\rho(a)^j a^{\otimes(h-i)}\right\rangle .
$$

Los términos con $i<j$ desaparecen por inducción en $j$. Para $i>j$ el segundo tensor se anula porque $j+h-i<h$. Queda $(-1)^j\binom Lj\|V_j\|^2=0$. Esto incluye el arranque en $j=0$.

Por ortogonalidad en $\mathbb R^P$, cada monomio de grado $h$ con al menos $h-L$ factores espaciales, contados con multiplicidad, coincide en $P$ con algún polinomio de grado a lo sumo $p$. En efecto, su vector de valores es ortogonal a todo vector de pesos que anula el espacio de evaluaciones de grado a lo sumo $p$. Para monomios de grado mayor y con al menos $h-L$ factores espaciales, extraemos un factor de grado $h$ que contenga tantos factores espaciales como sea posible. Al sustituirlo por el polinomio anterior el grado total baja al menos en uno. Repetimos hasta que ya no quede ningún término reducible.

En el caso $\rho=0$ todos los monomios espaciales de grado superior a $p$ se reducen. En un conjunto finito de puntos distintos, los polinomios interpolan todas las funciones. Para cada punto, el producto de formas afines que valen uno allí y se anulan una en cada uno de los demás puntos proporciona su indicatriz. Queda probada la interpolación de grado $p$ para el modelo de productos escalares.

### 5.2 Esferas y primera cota

En el caso de las distancias, la intersección de $P$ con una esfera admite interpolación de grado $p$ en las coordenadas espaciales. Al trasladar el centro al origen, las distancias al cuadrado son $2R^2-2x\cdot z$ para puntos de esa esfera de radio $R$. Podemos por tanto usar el resultado sobre productos escalares y deshacer la traslación. En la esfera el espacio de evaluaciones de grado a lo sumo $p$ tiene dimensión a lo sumo $M_d(p)$, pues los múltiplos de la ecuación de la esfera por polinomios de grado a lo sumo $p-2$ se anulan. Así cada esfera contiene a lo sumo $M_d(p)$ puntos de $P$.

Sea $Y\subseteq P$ con $N=|Y|\ge n$ y sea $m$ el máximo de puntos de $Y$ en una esfera. Muestreamos $n$ puntos distintos en orden uniforme. Para comparar dos aristas revelamos todos sus extremos salvo uno exclusivo de la primera. Condicionado a esos puntos, el extremo restante es uniforme entre al menos $N-3$ puntos. Para que las distancias coincidan ha de caer en una esfera determinada. Cuando $N\ge4$ la probabilidad es a lo sumo $m/(N-3)$. Como alguna de las $C_n$ colisiones debe ocurrir, $N\le3+C_n m$. Para $N\le3$ esta última desigualdad es inmediata. En particular $|P|\le U$.

### 5.3 Cobertura e interpolación

Mientras queden $N>h$ puntos escogemos una esfera que cubra al menos $(N-3)/C_n$ de ellos y retiramos los cubiertos. Esto es posible por §5.2 ya que $h\ge\max(3,n-1)$. La cantidad $N-3$ se multiplica a lo sumo por $1-1/C_n$. Por tanto bastan a lo sumo $b_n$ pasos para dejar a lo sumo $h$ puntos. En efecto, si se ejecutan todos esos pasos, quedan a lo sumo $3+(|P|-3)(1-1/C_n)^{b_n}<4$ puntos.

Cada esfera de centro $a$ y radio $R$ tiene una ecuación lineal en las coordenadas ampliadas,

$$
 \rho(x)-a\cdot x+\rho(a)-R^2/2=0 .
$$

Interpolamos los valores prescritos en el orden de retirada. Para corregirlos en los puntos de la esfera actual que no estaban en esferas anteriores, dividimos los errores por el producto de las ecuaciones anteriores. El producto no se anula en esos puntos. Interpolamos los cocientes en grado $p$ y sumamos al polinomio acumulado ese interpolante multiplicado por el producto. Las correcciones preservan todos los valores anteriores. Hacemos lo mismo al final con los puntos restantes, pues en a lo sumo $h$ puntos bastan polinomios de grado $h-1=p$. Así se interpola en $P$ en grado a lo sumo $p+b_n$.

Por §5.1 los monomios de grado mayor que $p$ que aún se necesitan tienen grado espacial a lo sumo $l$. Además podemos exigir que el exponente de la última coordenada espacial sea cero o uno sustituyendo

$$
 x_d^2=2\rho(x)-\sum_{i<d}x_i^2 .
$$

Esto no aumenta el grado total ni el espacial y disminuye el exponente de $x_d$. Hasta grado $p$, contar en $d+1$ variables los monomios con exponente de $x_d$ menor que dos da $A_d(p)$. En cada grado total mayor que $p$ quedan a lo sumo $M_d(l)$ opciones, pues el monomio espacial tiene grado a lo sumo $l$, el exponente de $x_d$ es menor que dos y el grado total fija el exponente de $\rho$. La dimensión de todas las funciones sobre $P$ es $|P|$. Se obtiene (6).

Para concluir el teorema tomamos $n=5$, $h=28$, $L=5$. La hipótesis (5) es exactamente (4), $C_5=45$ y $l=22$. El argumento no requiere que exista ninguna terna admisible.
