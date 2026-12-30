# Quince distancias distintas en dimensión alta

Apéndice para [Erdős 1088](https://erdosproblemaday.com/problem/1088). Con cuatro anclas y dos puntos variables obtenemos los parámetros $(h,L)=(59,9)$ para el lema de transferencia de la [sección 5 de la nota principal](PRUEBA.md). En particular, el grado de la cota superior para $f_d(6)$ baja de 59 a 58. La demostración combina los momentos con signo de [Pardhu Kandipati, secciones 1 y 3](https://doi.org/10.5281/zenodo.25771665) con una identidad semidefinida positiva de bidegrado $(15,15)$.

El [informe del 21 de diciembre](https://erdosproblemaday.com/day/1088-polynomial-in-the-dimension-lean-rebuilt) explica la cota general anterior y la construcción de grado $\binom62-1=14$ por abajo. Se desconoce el grado óptimo. El certificado algebraico de este apéndice se verifica con enteros.

## 1. Objetivo

Para una de las dos funciones $\rho(x)=0$ o $\rho(x)=\|x\|^2/2$, ponemos

$$
 D(a,x)=a\cdot x-\rho(a)-\rho(x),\qquad A_a(x)=a\cdot x-\rho(x).
$$

Una lista es admisible si sus puntos son distintos y las etiquetas $D$ de sus pares no se repiten. Sea $P\subset\mathbb R^d$ finito sin ninguna lista admisible de longitud seis. Tomamos cualesquiera pesos reales $\lambda_x$ que anulen sobre $P$ los polinomios de grado a lo sumo 58 en las coordenadas $(x,\rho(x))$. El grado se calcula antes de sustituir la última coordenada por su valor, como en la [sección 1 de la nota principal](PRUEBA.md). Para $\rho=0$ basta usar las coordenadas de $x$.

Demostraremos para todo $a\in P$ que

$$
 \sum_{x\in P}\lambda_x A_a(x)^9 x^{\otimes 50}=0. \tag{S1}
$$

Las potencias tensoriales usan solo las coordenadas espaciales. La prueba trabaja en grado fijo 59, incluso si todos los momentos de ese grado se anulan. En una suma con pesos $\lambda_x\lambda_z$ de un polinomio de grado total a lo sumo 118 en dos puntos, solo contribuye la parte de bidegrado $(59,59)$. En cualquier otro monomio uno de los dos grados es menor que 59.

## 2. Cuatro puntos fijos y dos variables

Para cada lista admisible de cuatro anclas $a_1,\ldots,a_4$, si existe, sea $B_0$ el conjunto de sus seis etiquetas. Escribimos

$$
 \widehat X_i=D(a_i,x),\quad X_i=A_{a_i}(x),\quad
 \widehat Z_i=D(a_i,z),\quad Z_i=A_{a_i}(z).
$$

Para cualquier lista $Y$ escribimos $e_i(Y)$ para su función simétrica elemental de grado $i$, con $e_0(Y)=1$, y $\Delta(Y)=\prod_{i<k}(Y_i-Y_k)$. Definimos

$$
\begin{aligned}
 F(Y)&=\Delta(Y)\prod_{i=1}^4\prod_{r\in B_0}(Y_i-r),\\
 R(Y,V)&=\prod_{i,k=1}^4(Y_i-V_k),\\
 E&=\prod_{r\in B_0}(D(x,z)-r)\prod_{i=1}^4
 (D(x,z)-\widehat X_i)(D(x,z)-\widehat Z_i).
\end{aligned}
$$

Para todos $x,z\in P$ se cumple

$$
 F(\widehat X)F(\widehat Z)R(\widehat X,\widehat Z)E=0.
$$

Si los seis puntos son distintos, los factores comprueban todas las colisiones posibles salvo las ya excluidas entre las anclas. Si un punto variable coincide con un ancla se anula uno de los $F$. Si $x=z$ se anula $R$.

La parte de grado 30 de $F(\widehat X)$ es $F_0(X)=e_4(X)^6\Delta(X)$ y lo mismo vale para $Z$. Las partes de grado máximo de $R(\widehat X,\widehat Z)$ y de $E$ son $R(X,Z)$ y $(x\cdot z)^{14}$, de grados totales 16 y 28. En efecto, la parte de grado dos de $D(x,z)$ es $x\cdot z$.

Sea $R_{j,16-j}$ la componente de $R(X,Z)$ con grado $j$ en $X$ y $16-j$ en $Z$. Para $1\le j\le15$ multiplicamos la identidad por un polinomio $G_j(X,Z)$ bihomogéneo de bidegrado $(15-j,j-1)$. El grado total está acotado por $30+30+16+28+14=118$. Al sumar con los dos pesos y tomar el bidegrado $(59,59)$ obtenemos

$$
 \sum_{x,z}\lambda_x\lambda_z F_0(X)F_0(Z)(x\cdot z)^{14}
 R_{j,16-j}(X,Z)G_j(X,Z)=0. \tag{S2}
$$

## 3. Certificado de bidegrado quince en cada variable

Para $\alpha\in\mathbb Z_{\ge0}^4$ escribimos $b_\alpha(X)=\prod_{i=1}^4 e_i(X)^{\alpha_i}$ y $|\alpha|_*=\sum_i i\alpha_i$. Cada una de las 642 filas $[j,\alpha,\beta,c]$ de [certificado6.json](certificado6.json) aporta al polinomio $K$ el sumando

$$
 cR_{j,16-j}(X,Z)b_\alpha(X)b_\beta(Z).
$$

En cada fila se cumplen $|\alpha|_*=15-j$ y $|\beta|_*=j-1$. Por (S2) la suma ponderada correspondiente a $K$ se anula. Lo mismo vale para $K(X,Z)+K(Z,X)$ por el intercambio de $x,z$.

El control [verificar6.py](verificar6.py) se ejecuta con Python estándar mediante `python verificar6.py`. Comprueba los siguientes hechos con aritmética entera.

1. Obtiene las componentes de $R$ expandiendo el determinante de Sylvester de los dos polinomios mónicos con raíces $X_i$ y $Z_i$. La primera fila es $(1,-e_1(X),e_2(X),-e_3(X),e_4(X),0,0,0)$, seguida por sus tres traslaciones y las cuatro filas análogas para $Z$. Se tiene $R_{0,16}=e_4(Z)^4$.
2. Escribe $K(X,Z)+K(Z,X)=\sum_{\alpha,\beta}G_{\alpha,\beta}b_\alpha(X)b_\beta(Z)$ sobre los monomios de peso 15. Suprimiendo las filas y columnas idénticamente nulas, $G$ es una matriz entera simétrica de tamaño 18.
3. Verifica $Gv=0$ para el vector cuyas únicas entradas no nulas son $v_{(5,0,2,1)}=2$, $v_{(5,1,0,2)}=1$ y $v_{(4,0,1,2)}=1$.
4. Elimina la fila y la columna de $(5,0,2,1)$. La eliminación de Bareiss sin permutaciones comprueba que los 17 menores principales iniciales de la submatriz son positivos. Sus cifras decimales son $10,20,31,42,53,64,75,85,95,106,115,126,137,148,159,170,181$. Por el criterio de Sylvester esta submatriz es definida positiva.

Por tanto $G$ es semidefinida positiva y su núcleo está generado por $v$. En efecto, a cualquier vector se le puede restar un múltiplo de $v$ para anular la coordenada eliminada sin alterar su valor cuadrático. El verificador también comprueba que $\gamma=(0,0,1,3)$ permanece en el soporte de la matriz y $v_\gamma=0$.

Definimos

$$
 T_\alpha=\sum_x\lambda_x F_0(X)b_\alpha(X)x^{\otimes14}.
$$

Por (S2) y la identidad $\langle x^{\otimes14},z^{\otimes14}\rangle=(x\cdot z)^{14}$,

$$
 \sum_{\alpha,\beta}G_{\alpha,\beta}\langle T_\alpha,T_\beta\rangle=0.
$$

Cada coordenada tensorial aporta una forma cuadrática no negativa. Por tanto el vector de sus valores, indexado por $\alpha$, pertenece al núcleo de $G$. En particular $T_\gamma=0$, es decir,

$$
 \sum_x\lambda_x e_4(X)^9 e_3(X)\Delta(X)x^{\otimes14}=0. \tag{S3}
$$

## 4. Eliminación sucesiva de las anclas

Para una lista de longitud $j=1,2,3,4$ definimos

$$
 J_j(Y)=e_j(Y)^9 e_{j-1}(Y)\Delta(Y).
$$

Sus grados $d_j$ son $9,20,32,45$, respectivamente. Para $j\ge2$ el coeficiente de la potencia máxima $Y_j^{d_j-d_{j-1}}$ es $(-1)^{j-1}J_{j-1}(Y_1,\ldots,Y_{j-1})$. En efecto, $e_j^9$ aporta nueve potencias de $Y_j$, $e_{j-1}$ una y $\Delta$ otras $j-1$.

Para una lista de anclas $a_1,\ldots,a_j$ escribimos $X^{(j)}(x)=(A_{a_1}(x),\ldots,A_{a_j}(x))$. Por descenso en $j$ probamos que para toda lista admisible

$$
 \sum_x\lambda_x J_j(X^{(j)}(x))x^{\otimes(59-d_j)}=0. \tag{S4}
$$

El caso $j=4$ es (S3). Supongamos válido (S4) para $j\ge2$. Fijamos las primeras $j-1$ anclas admisibles y sumamos sobre la última, denotada por $c$. Sean $B'$ las etiquetas de las primeras $j-1$ anclas, $m=|B'|=\binom{j-1}2$, $Y_i=A_{a_i}(c)$ y $\widehat Y_i=D(a_i,c)$ para $1\le i<j$. El multiplicador

$$
 H(c)=e_{j-1}(Y)^{9-m} e_{j-2}(Y)\Delta(\widehat Y)
 \prod_{i=1}^{j-1}\prod_{r\in B'}(\widehat Y_i-r)
$$

tiene parte formal de grado $d_{j-1}$ igual a $J_{j-1}(Y)$. Se anula cuando una etiqueta nueva repite alguna anterior o dos nuevas coinciden. Para $j\ge3$ esto incluye la repetición de ancla. Para $j=2$ el tensor con $J_2$ ya se anula al repetir el ancla por su factor $\Delta$. En consecuencia podemos usar la suma sobre todo $P$ aunque (S4) se haya deducido únicamente para listas admisibles.

Contraemos (S4) con $c^{\otimes(59-d_j)}$, multiplicamos por $\lambda_c H(c)$ y sumamos. El grado en las coordenadas de $c$ está acotado por

$$
 (d_j-d_{j-1})+(59-d_j)+d_{j-1}=59.
$$

Solo contribuye la parte de grado 59. En ella $H(c)$ aporta $J_{j-1}(Y)$ y la potencia máxima de $A_c(x)=c\cdot x-\rho(x)$ aporta $(c\cdot x)^{d_j-d_{j-1}}$. Así

$$
 0=(-1)^{j-1}\left\|
 \sum_x\lambda_x J_{j-1}(X^{(j-1)}(x))x^{\otimes(59-d_{j-1})}
 \right\|^2.
$$

Esto da (S4) para $j-1$. Al llegar a $J_1(Y)=Y_1^9$ resulta (S1) para ambas elecciones de $\rho$. El argumento incluye el caso en que no existe ninguna lista admisible de cuatro anclas.

## 5. Cota resultante

En la [sección 5 de la nota principal](PRUEBA.md) aplicamos el lema de transferencia con $(h,L)=(59,9)$, $p=58$, $l=49$ y $C_6=105$. Con la notación de esa sección, sean

$$
 U=3+105M_d(58),\qquad b_6=\left\lceil\frac{\log U}{\log(105/104)}\right\rceil.
$$

Como $U\ge5$, para todo $d\ge1$ se obtiene

$$
 f_d(6)\le 1+\min\{U,\ A_d(58)+b_6 M_d(49)\}.
$$

En particular $f_d(6)\le A_d(58)+O(d^{49}\log(2d))$ y el coeficiente principal de la cota es $1/58!$.
