# Qué dimensión exigen los productos por bloques en prefijos crecientes

El exponente $c=\sqrt2-1$ de la [construcción de Sidon](capas.md) también aparece como techo en un modelo de codificación. Damos una restricción para productos con muchos bloques independientes y una construcción que determina el óptimo de la parte combinatoria en dimensión uno. La restricción no se impone a un conjunto de Sidon arbitrario.

## 1. Una desigualdad de grados

Sea un grafo simple con vértices $1,\ldots,N$. Cada arista tiene un color $a$. Para cada color fijamos un perfil no decreciente de enteros $r_a(n)$, con $r_a(0)=0$. Suponemos que en el subgrafo inducido por los $n$ primeros vértices cada vértice tiene grado de color $a$ a lo sumo $r_a(n)$, para cada $n\le N$. Solo se necesitan finitos colores. Escribamos

$$
w(n)=\sum_a r_a(n),\quad d_a=r_a(N),\quad
b_{a,j}=\min\{n:r_a(n)\ge j\}\quad(1\le j\le d_a),\qquad
H_d=\sum_{j=1}^d\frac1{2j-1}.
$$

Quitamos los colores de grado permitido cero en todo el intervalo. Permitimos repeticiones de las fechas $b_{a,j}$. Para $t\ge1$ fijo y $x,y>0$ ponemos

$$
p_t(x,y)=\min(x^{-2},t^2 y^{-2}).
$$

**Lema.** Si el grafo es completo, entonces

$$
2t\log N-O_t(1)
\le
\sum_a\left[1+t^2\left(1-\frac{1}{2H_{d_a}}\right)\right]
\sum_{j=1}^{d_a}\frac1{b_{a,j}} . \tag{1}
$$

Si faltan aristas, basta restar del lado izquierdo la suma de $2t^2/\max(i,j)^2$ sobre las aristas ausentes.

**Prueba.** Reemplazamos cada vértice $i$ por el intervalo $[i,i+1)$. Por cada arista $ij$ integramos $p_t$ en los dos rectángulos de las orientaciones $(i,j)$ y $(j,i)$. En el grafo completo la suma es la integral en $[1,N+1)^2$ salvo cuadrados diagonales, de masa total acotada. Para $y\ge t$,

$$
\int_0^y(p_t(x,y)+p_t(y,x))\,dx=2t/y .
$$

Quitar la parte $0<x<1$ cuesta $O_t(y^{-2})$. Esto da el lado izquierdo. La contribución total de una arista está acotada por $2t^2/\max(i,j)^2$.

Fijamos un color y omitimos $a$. Para cada $x\in[i,i+1)$ ordenamos por índice los vecinos de ese color de $i$. Si el vecino número $j$ es $k$ y $y\in[k,k+1)$, se tiene $\max(i,k)\ge b_j$, pues el prefijo hasta $\max(i,k)$ ya contiene esos $j$ vecinos. Para $x\ge b_j$ usamos solo $p_t(x,y)\le x^{-2}$. La suma de esas contribuciones es a lo sumo $\sum_j1/b_j$.

En $0\le x<b_j$ tomamos una unidad de masa por $dx$ para el puesto $j$. Si existe el vecino correspondiente, la repartimos uniformemente en su intervalo de longitud uno, necesariamente en $y\ge b_j$. En caso contrario, incluido $x<1$, asignamos la masa a $y=\infty$ con peso cero. Hay $b_j$ unidades en total para ese puesto. La densidad de masa que llega a cada $y<\infty$ es a lo sumo

$$
r(y)=\#\{j:b_j\le y\}.
$$

En efecto, para $y\in[k,k+1)$ toda llegada procede de un vértice $i<b_j\le k$, y la arista se usa en esta dirección una sola vez. Basta acotar el grado en el prefijo hasta $k$.

Escribimos $S(u)=\sum_j(u-b_j)_+$ y $M=\sup_{u>0}S(u)/u^2$. Sea $Q(u)$ la masa de los puestos con $b_j\le u$ que tiene destino $y>u$, contando el destino infinito. La masa ya recibida hasta $u$ no supera $\int_0^u r(y)\,dy=S(u)$. Luego

$$
Q(u)\ge \sum_{b_j\le u} b_j-S(u)=u r(u)-2S(u).
$$

En el cálculo con $p_t(x,y)\le t^2/y^2$ perdemos respecto a asignar a cada masa su fecha inicial. Al dividir esa pérdida de los pesos $t^2/y^2$ por $t^2$, se obtiene

$$
\int_0^\infty \frac{2 Q(u)}{u^3}\,du\ \ge\ 2M .
$$

En efecto se integra $b_j^{-2}-y^{-2}$ a lo largo de cada asignación. Para la desigualdad basta integrar hasta cualquier $v>0$, pues $(S(u)/u^2)'=(ur(u)-2S(u))/u^3$ casi en todas partes y $Q$ es no negativa.

Por otro lado, $\sum_{j=1}^i b_j\ge i^2/(4M)$, maximizando $iu-Mu^2$ a partir de $iu-\sum_{j=1}^i b_j\le S(u)$. Si $e_j=(2j-1)/(4M)$, se sigue que

$$
S(u)=\max_{0\le i\le d}\left(iu-\sum_{j=1}^i b_j\right)\le\sum_{j=1}^d (u-e_j)_+.
$$

Integrar con peso $2/u^3$ da $\sum 1/b_j\le4M H_d$. Por tanto la suma para $x<b_j$ está acotada por

$$
t^2\left(\sum_j1/b_j-2M\right)
\le t^2\left(1-\frac1{2H_d}\right)\sum_j1/b_j .
$$

Sumando por colores se obtiene (1). La integral por intervalos unitarios evita errores que dependan del número de bloques o de sus dimensiones.

## 2. Productos y grafos de Sidon

Supongamos que en toda la sucesión de prefijos $d_a\le d$, con $d$ fijo. Sea

$$
\lambda_d=\left(1-\frac1{2H_d}\right)^{-1/2}.
$$

En (1) usamos $t=\lambda_d$, de modo que el coeficiente de cada suma es a lo sumo dos. Como

$$
\sum_{a,j}1/b_{a,j}=\frac{w(N)}N+\sum_{n<N}\frac{w(n)}{n(n+1)},
$$

resulta

$$
\limsup_{n\to\infty}\frac{w(n)}n\ge\lambda_d. \tag{2}
$$

En efecto una cota eventualmente menor en una constante daría un coeficiente de $\log N$ insuficiente. Se permite que falten $o(n^2)$ aristas en cada prefijo, ya que el coste acumulado de las ausencias es $o(\log N)$ por sumación parcial. No se precisa un ritmo de crecimiento de cada color.

Para la aplicación, sea $V$ un espacio de base numerable $e_1,e_2,\ldots$ sobre $\mathbb F_p$, con $p$ primo impar, y $V_n$ el subespacio de los primeros $n$ vectores. Sea $B$ un producto bilineal simétrico con valores en un espacio $W$ y tal que $B(x,y)\ne0$ si ambos argumentos son no nulos. El conjunto de parejas $(x,B(x,x))$ es Sidon. Dos pares con igual suma de primeras componentes tendrían primeras componentes $z\pm x$ y $z\pm y$. La igualdad de segundas componentes obliga a $B(x-y,x+y)=0$, esto es, $x=\pm y$.

Supongamos que hay subespacios $W_a\subset W$ en suma directa de dimensiones a lo sumo $d$ y que $B(e_i,e_j)$ pertenece a uno de ellos para $i<j$, salvo quizá $o(n^2)$ excepciones entre los primeros $n$. Coloreamos las aristas no excepcionales por ese índice. Tomamos por $r_a(n)$ la dimensión generada por sus valores del color $a$ hasta $n$. En una fila de la tabla los vectores son linealmente independientes, por inyectividad de $B(e_i,\cdot)$. Esto comprueba la hipótesis de grados. La suma directa da

$$
w(n)\le\dim\operatorname{span} B(V_n,V_n)=:m(n).
$$

La dimensión afín del grafo sobre $V_n$ es $n+m(n)$, pues contiene el origen y separa componentes usando $x,-x$ y polarización. Luego por (2)

$$
\limsup_n \frac{n+m(n)}{n}\ge 1+\lambda_d.
$$

Por ejemplo, si las primeras $p^n$ marcas de un conjunto de Sidon de enteros en orden creciente codifican esos grafos con coste $\log_p a_{p^n}\ge n+m(n)-o(n)$, se tiene

$$
\liminf_{X\to\infty}\frac{\log A(X)}{\log X}\le\frac{1}{1+\lambda_d}<\frac12. \tag{3}
$$

Basta tomar $X=a_{p^n}$. Para $d=1$, cada producto fuera de las excepciones es múltiplo de un solo elemento de una base común de salida. Entonces $\lambda_1=\sqrt2$ y (3) da $1/(1+\sqrt2)=\sqrt2-1$. Para $d$ grande la separación de $\lambda_d$ respecto a uno es de orden $1/\log d$.

El coste es una **hipótesis** del modelo. Tampoco se presupone que cualquier base de entrada adaptada admita una descomposición así ni que cualquier conjunto de Sidon proceda de un producto. La [cota anterior para productos generales](https://github.com/1337isnot1337/solved-conjectures/issues/1350#issuecomment-7632748748) estudia todos los productos no singulares, sin la restricción por bloques. El trabajo para [parábolas con prefijos arbitrarios](https://erdosproblemaday.com/submission/5qeprg) trata también dominios dispersos sobre un cuerpo. Las hipótesis son diferentes.

## 3. La constante exacta en el problema de coloración

Consideremos solo coloraciones propias de las aristas del grafo completo sobre los enteros positivos. Escribimos $w(n)$ para el número de colores vistos entre los primeros $n$ vértices. Tomando $r_a(n)$ igual a uno desde la primera aparición del color, (2) da $\limsup w(n)/n\ge\sqrt2$. Vamos a construir una coloración con

$$
w(n)\le\sqrt2\,n+O(\sqrt n\log(2n)). \tag{4}
$$

Esto determina el mínimo del límite superior en el problema de coloración. No se afirma que la coloración dé un producto bilineal no singular.

Pongamos $L=\sqrt2$. Para $1\le i<j$ asignamos una fecha real $b=b(i,j)$ como sigue.

* Si $j<Li$, tomamos $b=(Li-j)/(2(L-1))$.
* Si $L^{k+1}i\le j<L^{k+2}i$, con $k\ge0$, tomamos $b=(1+L)L^k i-j/L$.

Se tiene $0<b\le j$. Para cada entero $s\ge1$ consideramos las aristas con fechas en el lote $I_s=((s-1)^2,s^2]$. En cada vértice $x$ el grado de este lote es a lo sumo

$$
L|I_s|+O(\log(2s)). \tag{5}
$$

Para verificarlo, dejamos variar primero el otro extremo en los reales. En la primera regla, los vecinos menores y mayores recorren cada uno la banda de fechas de cero a $x/2$ con densidades $2(L-1)/L$ y $2(L-1)$, cuya suma es $L$. En la segunda regla con $j=x$ fijo, cada $k$ da fechas entre $x/2$ y $x$ con densidad $1/((1+L)L^k)$. La suma de las densidades es $L$. Con $i=x$ fijo, cada $k$ recorre la banda entre $L^k x$ y $L^{k+1}x$ con densidad $L$.

Al pasar a enteros se suma a lo sumo una unidad por rama que pueda contener un vecino entero en el lote. Para la primera regla hay a lo sumo dos ramas. En la segunda con $j=x$, se precisa $x\le2s^2$ y $L^{k+1}\le x$ si hay algún vecino entero. Con $i=x$, se precisa $L^k x\le s^2$. Se obtienen a lo sumo $3+4\lceil\log_2(2s^2)\rceil$ ramas. Esto prueba (5).

Usamos paletas disjuntas para los lotes. Por el [teorema de Vizing](https://mathworld.wolfram.com/VizingsTheorem.html) basta el grado máximo más uno en cada lote. El paso al grafo numerable se obtiene tomando coloraciones de subgrafos finitos crecientes y extrayendo una subsucesión diagonal con color fijo en cada arista. Como todo prefijo hasta $n$ usa solo lotes hasta $\lceil\sqrt n\rceil$, la suma de (5) y los colores adicionales da (4).

[El control exacto de fechas y grados](colores.py) reproduce las fórmulas en prefijos finitos. La construcción infinita se justifica por el argumento precedente.
