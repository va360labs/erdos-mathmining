# Transferencia a los primos con una pérdida de medio exponente logarítmico

## 1. Resultado

Sea $A$ una sucesión de Sidon de enteros positivos. Así, la igualdad de dos sumas de dos elementos implica la igualdad de las parejas sin ordenar, con repeticiones permitidas. Escribimos $A(x)$ para el número de elementos hasta $x$. Los logaritmos sin subíndice son naturales.

**Teorema.** Si $A(x)\ge x^{1/3}$ para todo $x$ suficientemente grande, existe un conjunto de Sidon $S$ de primos con

$$
 S\big(x\log x\exp(C\sqrt{\log\log x})\big)
 \gg \frac{A(x)}{(\log\log x)^3}
 \tag{1}
$$

para todo $x$ suficientemente grande. Aquí $C$ es una constante absoluta.

**Consecuencia para Erdős 1191.** Si $A(x)\gg x^\alpha/(\log x)^\beta$ con $1/3<\alpha\le1/2$ y $\beta\ge0$, el mismo $S$ satisface para todo $\varepsilon>0$

$$
 S(y)\gg_\varepsilon \frac{y^\alpha}{(\log y)^{\beta+\alpha+\varepsilon}}.
 \tag{2}
$$

En efecto, se puede tomar $x=y/(\log y\exp(C\sqrt{\log\log y}))$ en (1). Así un ejemplo para la [segunda pregunta de Erdős 1191](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1191.lean#L33-L60) con exponente logarítmico $\beta$ daría un ejemplo entre los primos con exponente $\beta+1/2+\varepsilon$. Si la primera pregunta tuviera respuesta negativa, se obtendría un ejemplo primo para todos los exponentes $1+\varepsilon$. Ninguna de estas implicaciones demuestra por sí sola la existencia de tales sucesiones.

**Antecedentes.** [Bailleul y Riblet, teorema 4.4](https://arxiv.org/pdf/2612.29225#page=16) transfieren a los primos el límite inferior del exponente $\log A(x)/\log x$. De su argumento proceden la separación de bloques por tamaño y la distinción de traslaciones por residuos. El [teorema 1.1 de AxelHu](https://github.com/AxelHu/math-research/blob/17a1817b594501c8f1ac447c3abd8bc405cebfe2/papers/sidon-transfer/paper.tex#L47-L60) para conjuntos de llegada generales ya implica que la existencia para algún exponente logarítmico es equivalente en los enteros y en los primos. Su [sección 3](https://github.com/AxelHu/math-research/blob/17a1817b594501c8f1ac447c3abd8bc405cebfe2/papers/sidon-transfer/paper.tex#L204-L243) usa la hipótesis de Riemann para una dilatación común redondeada y da en particular una pérdida de un exponente logarítmico en el caso regular. La inserción de ceros para preservar la propiedad de Sidon figura ya en [Cilleruelo y Nathanson, sección 2](https://arxiv.org/pdf/0708.2853#page=4).

La mejora cuantitativa en (1) y (2) usa una dilatación común y una traslación por grupo de muchos bloques. Con dos parámetros reales, las imágenes de dos etiquetas suficientemente separadas recorren un paralelogramo en el que basta el teorema de los números primos en intervalos cortos. Los huecos en la escritura binaria sirven para distinguir las traslaciones y dar a cada elemento unas $\log x$ opciones de imagen. Una criba de orden creciente evita que se acumulen casi todos los éxitos en una fracción demasiado pequeña de las entradas. Esta prueba prescinde del insumo métrico de la sección 3 de AxelHu.

## 2. Códigos binarios

Después de los primeros $n_h=2^{h^2}$ bits **originales**, contados desde la derecha, insertamos para cada $h\ge1$ un cero de guarda, $2h+1$ bits libres y ocho bits de identificación. Inicialmente todos estos bits son cero. El código resultante es $D(a)$. Contamos las posiciones desde cero, completando con ceros a la izquierda. Para $v\ge1$ el número de bits añadidos en los niveles $n_h\le v$ es

$$
 W(v)=m^2+11m,\qquad m=\lfloor\sqrt{\log_2 v}\rfloor .
$$

En efecto, en el nivel $h$ añadimos $2h+10$ bits. Los ocho bits de identificación comienzan en la posición $q_h=n_h+W(n_h-1)+1+(2h+1)$.

Sea $A_k=A\cap[2^k,2^{k+1})$ y $Y_k=2^{k+W(k)}$. Se omiten todos los $k$ por debajo de un umbral fijo grande. Para cada $a\in A_k$ se admiten las etiquetas

$$
 b=D(a)+u,\qquad u\in U_k,
$$

donde $U_k$ son las primeras $\lfloor k/8\rfloor$ opciones por orden numérico al variar solo los campos libres hasta el último nivel $J=J(k)$ con $n_J\le k/4$. Hay suficientes opciones porque $2^{J^2+2J}>k/8$. Tenemos

$$
 Y_k\le b<2Y_k,\qquad 0\le u<2^{k/3}
 \tag{3}
$$

para $k$ grande. El bit original de posición $k$ está en la posición $k+W(k)$ y los campos utilizados terminan antes de $\lfloor k/4\rfloor+W(\lfloor k/4\rfloor)\le k/3$. Las etiquetas son distintas para parejas distintas $(a,u)$.

Una suma de dos etiquetas permite recuperar la suma de las dos entradas. El cero de guarda absorbe el acarreo del tramo de bits originales precedente y el primer bit de identificación absorbe el de los campos libres. Leyendo cada tramo original con su guarda y volviendo a colocarlo con el peso de su posición original, se recupera la suma al añadir estos valores. Además $D(b')-D(a)\ge b'-a$ si $b'>a$ son enteros, pues insertar un campo de ceros nunca acorta una distancia.

## 3. Traslaciones y redondeo

Para $j$ suficientemente grande sean

$$
 K_j=\lfloor(65/64)^j\rfloor,\quad X_j=Y_{K_j}.
$$

El grupo $j$ consta de los bloques $K_j\le k<K_{j+1}$. Para todo bloque de este grupo, escribiendo $Y=Y_k$ y $X=X_j$, se cumple

$$
 Y^{0.97}\le X\le Y,\qquad X_{j-1}=o(X_j).
 \tag{4}
$$

Esto se sigue de $W(k)=O(\log k)$ y $64/65>0.97$. Todos los códigos de grupos anteriores son menores que $X_j$, pues el bit original de posición $K_j$ y todos los superiores son cero y sus campos libres usados están más abajo.

Usaremos un único $\lambda\in[3,5]$ y un parámetro real $s_j\in[32X_j,64X_j)$ en cada grupo. La imagen de una etiqueta del grupo $j$ será

$$
 \lfloor\lambda b+s_j\rfloor .
$$

Para identificar los grupos sea $t_j=s_j/\lambda$. Denotamos por $d_h(t)$ el residuo de $\lfloor t/2^{q_h}\rfloor$ módulo 256. Para cada par de grupos usados $i<l$ exigimos que exista un nivel $h\le J(K_i)$ para el que

$$
 \operatorname{dist}_{\mathbb Z/256\mathbb Z}(d_h(t_i),d_h(t_l))\ge4
 \tag{5}
$$

en distancia cíclica.

Bajo (5) las imágenes forman un conjunto de Sidon si se conserva una sola etiqueta por cada entrada utilizada. En efecto, cada imagen del grupo $j$ es al menos $32X_j$ y las de grupos anteriores son menores que $5X_j+64X_{j-1}<6X_j$ para grupos suficientemente tardíos. Dentro del grupo las imágenes son distintas porque $\lambda\ge3$. En una igualdad de sumas con índices de grupo $i\le j$ y $l\le m$ tenemos necesariamente $j=m$. Cancelando la traslación común antes de redondear, con un error de módulo menor que dos, y dividiendo por $\lambda$, se obtiene

$$
 |b_1+b_2-b_3-b_4+t_i-t_l|<2/\lambda .
$$

Si $i<l$, en el campo que da (5), la diferencia $t_i-t_l$ tiene distancia mayor que $3\cdot2^{q_h}$ al múltiplo más cercano de $2^{q_h+8}$. Las partes inferiores cambian la diferencia en menos de $2^{q_h}$, incluidas las partes fraccionarias. Como las etiquetas tienen ceros en ese campo, su combinación con dos signos de cada tipo está a distancia menor que $2\cdot2^{q_h}$ de un múltiplo. Esto es imposible. Lo mismo vale si $l<i$. Así $i=l$ y se obtiene una igualdad exacta de sumas de etiquetas por ser enteras. La decodificación y la propiedad de Sidon de $A$ concluyen la prueba.

Para cualquier $\lambda$ fijo y cualesquiera elecciones anteriores, al elegir $s_l$ uniformemente, la fracción prohibida por un grupo anterior $i$ es como máximo $2(7/256)^{J(K_i)}$. En efecto, los campos usados son disjuntos y la condición prohibida tiene esa proporción sin el factor dos en cada período completo de longitud $2^{q_{J(K_i)}+8}$ en $t_l$. El período es menor que $X_l$ y el intervalo tiene longitud $32X_l/\lambda$. La serie de estas fracciones converge porque $J(K_i)\gg\sqrt i$. Empezando tarde, la fracción prohibida por todos los grupos anteriores juntos es inferior a $1/4$.

## 4. Concentración del número de imágenes primas

Fijemos un bloque $k$ del grupo $j$, con $X,Y$ como en (4). Tomamos $\lambda,s=s_j$ independientes uniformes en sus intervalos. Para cada etiqueta $b$ denotemos por $P_b$ el peso $\log p$ si $p=\lfloor\lambda b+s\rfloor$ es primo, y cero en otro caso. Para todo $D_1>0$ fijo se tiene

$$
 \mathbb E P_b=1+O_{D_1}(k^{-D_1}),\qquad
 \mathbb E P_bP_{b'}=1+O_{D_1}(k^{-D_1})
       \quad\text{si }|b-b'|\ge Y^{0.62}.
 \tag{6}
$$

Justificamos la uniformidad. En todo intervalo de longitud $L=Y^{0.58}$ y altura entre $2Y$ y $80Y$ el promedio del peso de la parte entera es $1+O_{D_1}(k^{-D_1})$. En efecto, $0.58>17/30$ y se aplica el [corolario 1.3 de Guth y Maynard](https://arxiv.org/pdf/2405.20552#page=2) con margen de potencia. Reemplazar el logaritmo del comienzo por el del primo cambia el promedio en $O(Y^{-0.42}\log Y)$ como máximo, y los extremos parciales cuestan $O(\log Y/L)$. La primera estimación se sigue dividiendo el intervalo en $s$ en trozos de longitud $L$, con un resto despreciable.

Para la segunda, la imagen del rectángulo de parámetros por $(\lambda,s)\mapsto(\lambda b+s,\lambda b'+s)$ es un paralelogramo con ley uniforme, área $64X|b-b'|$ y perímetro $O(Y)$. Sus coordenadas se hallan entre $3Y$ y $74Y$. Cubrimos el interior con los cuadrados de una cuadrícula de paso $L$ contenidos enteramente en él. La parte restante tiene área $O(YL+L^2)$, por estar a distancia $O(L)$ de la frontera. Esto es una proporción $O(Y^{-0.01})$ por (4) y la separación. Incluso usando el máximo $O(k^2)$ del producto de pesos allí, la pérdida es despreciable. En cada cuadrado el promedio del producto es el producto de los promedios unidimensionales, lo que prueba (6).

Llamemos grande al bloque si $m_k=|A_k|\ge Y^{0.32}$. Hay $N_k=m_k\lfloor k/8\rfloor$ etiquetas. Entre las parejas ordenadas de etiquetas, a lo sumo

$$
 O\big(k^2(m_k+Y^{0.62})\big)
$$

tienen distancia inferior a $Y^{0.62}$. En efecto, aparte de las que proceden de una misma entrada, (3) y la monotonía de las distancias implican que la diferencia absoluta de las entradas es a lo sumo $2Y^{0.62}$. Cada diferencia positiva se utiliza a lo sumo una vez en $A$. Por tanto la proporción de parejas cercanas es $O(Y^{-0.02})$. A ellas les aplicamos la cota trivial de los pesos. Por (6) con, por ejemplo, $D_1=8$,

$$
 \mathbb E\left(\sum_b P_b-N_k\right)^2\ll N_k^2 k^{-8}.
$$

Salvo en una proporción $O(k^{-8})$ de los parámetros, la suma es al menos $N_k/2$. Como cada peso es $O(k)$, hay por lo menos $c_0m_k$ etiquetas con imagen prima, con $c_0>0$ absoluto.

## 5. Multiplicidades de las imágenes primas

Para una entrada $a\in A_k$ sea $Z_a$ el número de sus etiquetas con imagen prima. Probaremos, uniformemente para cada $\lambda$ fijo y para $s$ uniforme, que con cierta constante absoluta $C_3$ se cumple

$$
 \mathbb E_s[Z_a\,;\ Z_a>C_3(\log k)^3]\ll k^{-8}.
 \tag{7}
$$

Fijemos $r=\lfloor\log k\rfloor$ etiquetas distintas de la entrada. Sean $s=n+\theta$, con $0\le\theta<1$. Condicionado a $\theta$, el entero $n$ es uniforme en $32X$ enteros consecutivos, pues los extremos del intervalo de $s$ son enteros. Las imágenes son $n+h_i$ con $h_i=\lfloor\lambda b_i+\theta\rfloor$ distintos. Escribimos $\Delta=\prod_{i<i'}|h_i-h_{i'}|$, de modo que $1\le\Delta$ y $\log\Delta\ll kr^2$.

Damos el detalle de criba para que las constantes sean uniformes con $r$ creciente. Sea $z=\exp(k/(100(\log k)^2))$ y usemos los primos $r<p\le z$ que no dividen $\Delta$. El éxito simultáneo exige evitar los $r$ residuos prohibidos por cada primo cribado, pues las imágenes son mayores que $z$. Para $l$ primos distintos el número de residuos de la intersección es $r^l$ por el teorema chino de los restos. Su probabilidad difiere de $r^l$ dividido por el producto de esos primos en a lo sumo $r^l/(32X)$.

Truncamos inclusión y exclusión al orden par $R=2\lceil10(\log k)^2\rceil$, lo que da una cota superior por Bonferroni. Los errores de recuento suman a lo sumo $(R+1)(rz)^R/(32X)=\exp(-\Omega(k))$, pues $R\log(rz)=(1/5+o(1))k$ y $\log X\ge0.97 k\log 2$. La suma truncada de los términos principales difiere por arriba del producto completo en a lo sumo

$$
 \frac{(r\sum_{p\le z}1/p)^{R+1}}{(R+1)!}
 \le \exp(-10(\log k)^2)
$$

para $k$ grande, por Bonferroni aplicado ahora a sucesos independientes de probabilidades $r/p$ para los primos cribados, Mertens y $(R+1)!\ge((R+1)/e)^{R+1}$. En efecto $r\sum_{p\le z}1/p\le 2(\log k)^2$.

Para acotar el producto usamos $1-r/p\le(1-1/p)^r$. El producto de $(1-1/p)^{-1}$ para los primos omitidos hasta $k$ es $O(\log k)$ por Mertens. Por encima de $k$ se omiten solo divisores de $\Delta$, a lo sumo $O(kr^2/\log k)$ en número. Para acotar su producto se incluyen todos los primos hasta $k^2$ una sola vez, lo que aún da $O(\log k)$ para el producto acumulado, y los restantes aportan un factor $\exp(O(r^2/(k\log k)))$. Así la probabilidad de éxito simultáneo es a lo sumo

$$
 \left(\frac{C_1\log k}{\log z}\right)^r
 +\exp(-10(\log k)^2)+\exp(-\Omega(k))
 \le\left(\frac{C_2(\log k)^3}{k}\right)^r .
$$

La estimación es uniforme en $\theta$. Sumando sobre las listas ordenadas de $r$ etiquetas distintas se deduce $\mathbb E_s (Z_a)_r\le(C_2(\log k)^3)^r$, con $(u)_r=u(u-1)\cdots(u-r+1)$. Tomamos $C_3=2e^{10}C_2$. Para $u>B=C_3(\log k)^3$ tenemos $(u)_r\ge u(B/2)^{r-1}$. Por tanto el lado izquierdo de (7) está acotado por

$$
 (B/2)(2C_2/C_3)^r=(B/2)e^{-10r}=O(k^{-8}),
$$

pues $r=\lfloor\log k\rfloor$. Queda probado (7).

## 6. Elección simultánea y conclusión

Por (7) y Markov, salvo en una fracción $O(k^{-8})$ de los parámetros, las entradas con más de $C_3(\log k)^3$ éxitos aportan en total menos de $c_0m_k/2$ éxitos. Junto con la sección 4, para cada bloque grande quedan al menos $c_0m_k/(2C_3(\log k)^3)$ entradas con una o más opciones primas salvo en una fracción $O(k^{-8})$ de los parámetros.

Fijado $\lambda$, sea $e_j(\lambda)$ la fracción de $s_j$ con fallo en al menos un bloque grande del grupo $j$. Por la cota de unión y la convergencia de $\sum k^{-8}$ se cumple $\sum_j\int_3^5 e_j(\lambda)\,d\lambda<\infty$. Elegimos un solo $\lambda$ para el que la serie de las fracciones converge. En todo grupo suficientemente tardío $e_j(\lambda)<1/4$. Empezando más tarde si hace falta, elegimos sucesivamente un $s_j$ bueno para todos sus bloques grandes y permitido por (5) respecto de los grupos anteriores, pues otra fracción menor que $1/4$ está prohibida. Conservamos una sola etiqueta exitosa por cada entrada con éxito en los bloques grandes. Por la sección 3 el conjunto $S$ resultante es de Sidon.

Para $2^{K-1}\le x<2^K$, los bloques pequeños con $k<K$ aportan en total $O(K\,2^{0.32K+O(\sqrt K+\log K)})=o(x^{1/3})$ entradas. Los grupos iniciales descartados son fijos. Por tanto hasta el bloque $K-1$ se conservan $\gg A(x)/(\log K)^3$ entradas para $x$ grande, pues se puede contar todo el último bloque. Sus imágenes son menores que $74Y_K\le x\log x\exp(C\sqrt{\log\log x})$ por la fórmula de $W$. Esto prueba (1).
