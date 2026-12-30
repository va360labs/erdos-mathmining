# Una coloración óptima a todas las escalas para hipergrafos de uniformidad próxima al número de vértices

Valentín Ayesa · 30 de diciembre de 2026 · Investigación con OpenAI Codex (GPT-6) · Resultado parcial para [Erdős 161](https://erdosproblemaday.com/problem/161).

## 1. Enunciado

Para una coloración roja y azul de los $t$-subconjuntos de $[n]=\{1,\ldots,n\}$, llamamos discrepancia de $X\subseteq[n]$ al valor absoluto de la diferencia entre las cantidades de $t$-subconjuntos rojos y azules de $X$. Sea $k=n-t$. Para $0\le j\le k$ definimos

$$
 C_j=\binom{n-j}{k-j},\qquad
 D_j=\begin{cases}
 0&\text{si todos los } C_0,\ldots,C_j\text{ son pares},\\
 1&\text{si } C_j\text{ es impar},\\
 2&\text{si } C_j\text{ es par y algún } C_i,\ i<j,\text{ es impar}.
 \end{cases}
$$

**Teorema.** Para cada entero fijo $k\ge1$ y todo $n$ suficientemente grande en función de $k$, existe una coloración que alcanza **simultáneamente**, para cada $j=0,\ldots,k$, discrepancia máxima exactamente $D_j$ entre los conjuntos de $n-j$ vértices. Ninguna coloración puede mejorar el máximo en ninguno de esos niveles.

Así, para todo $t\le m\le n$, el mayor número de aristas garantizado de cada color en todo conjunto de $m$ vértices es

$$
 a(n,t,m)=\frac{C_{n-m}-D_{n-m}}{2}.
$$

En particular, para $0\le\alpha<1/2$, en la convención del problema en que ambos colores deben aparecer incluso si $\alpha=0$, el umbral $F^{(t)}(n,\alpha)$ es el menor $m$ en $[t,n]$ con $a(n,t,m)>0$ y $a(n,t,m)\ge\alpha\binom mt$. Si no lo hay, el umbral es $n+1$ por vacuidad. En efecto, la cota en todos los $m$-conjuntos se transmite en proporción a todos los conjuntos mayores promediando sobre los $m$-subconjuntos. Para $k=0$ solo hay una arista y el umbral en esta convención es $n+1$.

En §6 extendemos el teorema al intervalo $1\le k\le \frac1{10}\sqrt{\log n}$ para $n$ suficientemente grande. El problema original sobre saltos de orden de crecimiento fija $t$. En particular queda abierta la cuestión de las ternas en $\alpha=0$.

## 2. Complementos y condición necesaria

Coloreamos el complemento de cada arista con su mismo color, obteniendo una familia roja de $k$-conjuntos. Para $S$ de tamaño $j$ sea $f_j(S)$ el número de miembros rojos que contienen $S$. La discrepancia de $[n]\setminus S$ es $|2f_j(S)-C_j|$. Hay una cota inferior de uno cuando $C_j$ es impar. Si todos los grados del nivel $j$ son $C_j/2$, entonces, para $i<j$ y todo $I$ de tamaño $i$,

$$
 \binom{k-i}{j-i} f_i(I)
 =\sum_{\substack{S\supseteq I\\ |S|=j}} f_j(S)
 =\binom{n-i}{j-i} C_j/2
 =\binom{k-i}{j-i} C_i/2.
$$

Luego todos los $C_i$ anteriores deben ser pares. Si falla esta condición y $C_j$ es par, alguna discrepancia es al menos dos. Esto prueba todas las cotas inferiores, sin hipótesis asintótica.

## 3. Realización de grados próximos a la mitad

Usamos un hecho sobre vectores enteros. Un octaedro de dimensión combinatoria $r$ consta de $r$ pares disjuntos de vértices, con las $2^r$ transversales que eligen un elemento de cada par. Las transversales reciben signos alternados, de modo que cambiar una elección cambia el signo. Permitimos ambas orientaciones.

**Lema de descomposición que usamos.** Para $r\ge1$ fijo, si un vector entero $J$ sobre los $r$-conjuntos de $[n]$ tiene suma cero por encima de cada $(r-1)$-conjunto, se puede escribir como suma de octaedros firmados de modo que cada $r$-conjunto aparezca, contando ambos signos y las repeticiones, a lo sumo $O_r(\|J\|_\infty)$ veces para $n$ suficientemente grande.

Esta es la especialización al complejo completo del [lema 4.9 de Keevash, versión 1, página 17](https://arxiv.org/pdf/1401.3665v1#page=17). Precisamos la versión porque las posteriores tienen otra organización. Por las definiciones 2.16, 3.4, 3.6 y 4.1–4.8 de ese texto, el complejo completo es típico con densidades uno, y la suma nula es la condición de diseño nulo. Fijamos las constantes de su lema en función de $r$ y tomamos el conjunto a evitar vacío. Si $B=\|J\|_\infty>0$, sea $N=\lceil 2B/\theta\rceil$ con $0<\theta<1$ la constante pequeña de ese lema. Las sumas de cada parte positiva y negativa por encima de una cara inferior están acotadas por $nB<\theta Nn$ y cada entrada en valor absoluto es a lo sumo $N$. El apartado de simplicidad del lema acota por $N$ los usos de cada signo, dando a lo sumo $2N$ en total. Si $J=0$ la suma vacía basta. Para $r=1$ se pueden emparejar directamente las unidades positivas y negativas.

El resto de la prueba solo necesita que la carga del lema se pueda multiplicar por una potencia fija de $\log(2n)$. Damos una [demostración independiente con esa pérdida](ALTERNATIVA.md), válida para todo tamaño y con un exponente explícito. Es la que usaremos en la extensión a $k$ variable.

**Lema de realización.** Sean $q\ge1$ y $B_0\ge1$ fijos y $w\in\{1,2\}$. Para $0\le i<q$ se prescriben enteros $b_i(I)$ en todos los $i$-conjuntos, incluido el vacío. Supongamos que

$$
 \sum_{v\notin I} b_{i+1}(I\cup\{v\})=(q-i)b_i(I)\quad(0\le i<q-1),
 \qquad
 \left|b_i(I)-\frac{w}{2}\binom{n-i}{q-i}\right|\le B_0.
 \tag{1}
$$

Para $n$ suficientemente grande existe una función $B$ sobre los $q$-conjuntos con valores en $\{0,\ldots,w\}$ que satisface $\sum_{A\supseteq I,\ |A|=q} B(A)=b_i(I)$ para todos los $i<q$. El umbral y las constantes implícitas en la prueba de este lema pueden depender de $q$ y $B_0$.

### 3.1 La elección inicial

Para $w=1$ elegimos en cada $q$-conjunto independientemente un bit justo. Para $w=2$ ponemos uno en todos. Fijamos una elección inicial con dos propiedades.

- Para toda cara $I$ de tamaño $i<q$, la diferencia del grado inicial respecto de $b_i(I)$ es $O_q(n^{q-i-1/4})$.
- Para cada octaedro orientado de $r$ pares, $0\le r<q$, hay al menos $c_q n^{q-r}$ conjuntos $Z$ de tamaño $q-r$ fuera de sus vértices con los que se puede hacer la corrección siguiente. A cada transversal $e$ le corresponde el $q$-conjunto $e\cup Z$, al que se puede sumar el signo de $e$ sin salir de $\{0,\ldots,w\}$. Para $r=0$ hay una transversal vacía con el signo elegido.

Para $w=2$ las propiedades son inmediatas. Para $w=1$ la primera sigue de la concentración de sumas de bits independientes y una unión sobre $O_q(n^{q-1})$ caras. Para la segunda, dado el octaedro, cada $Z$ funciona con probabilidad $2^{-2^r}$. Distintos $Z$ usan $q$-conjuntos distintos, pues la parte del conjunto fuera de los pares recupera $Z$. La probabilidad de que funcionen menos de la mitad del número esperado es $\exp(-\Omega_q(n^{q-r}))$ o menor por Chernoff. Hay solo $O_q(n^{2r})$ octaedros orientados de ese tamaño. Se cumplen pues simultáneamente ambas propiedades para alguna elección.

### 3.2 Corrección por niveles

El procedimiento de corregir por niveles extendiendo cada octaedro por un conjunto común tiene como antecedente el [lema 5.6 y la prueba de 5.2 en Keevash, versión 4](https://arxiv.org/pdf/1401.3665v4#page=24). Aquí precisamos conservar el intervalo de valores y evitamos toda reutilización en §3.3.

Corregimos en orden $r=0,\ldots,q-1$ y nunca usamos dos veces un mismo $q$-conjunto. En el paso $r$ la demanda residual $J(e)$ es el grado deseado menos el actual en cada $r$-conjunto $e$. Si $r\ge1$ sus sumas sobre caras de tamaño $r-1$ son cero por (1) y la corrección del nivel anterior. La descomponemos con el lema precedente. En el nivel cero usamos $|J(\varnothing)|$ copias del signo necesario.

Para cada octaedro elegimos un $Z$ como en §3.1 y aplicamos todas sus modificaciones. Esto altera el grado de una cara de tamaño a lo sumo $r$ solo cuando es una transversal completa, en cuyo caso el incremento es su signo. En efecto, si la cara no está contenida en ningún $e\cup Z$ el incremento es cero. Si lo está y omite algún par, las transversales que la contienen tras añadir $Z$ se cancelan al cambiar la elección en ese par. Si toca todos los pares tiene tamaño $r$ y es transversal. Así se preservan todos los niveles inferiores y se corrige el nivel actual.

### 3.3 Hay suficientes extensiones sin conflictos

Damos el detalle para impedir que los cambios en un nivel se concentren en una sola cara de un nivel posterior. Escribamos $\delta_r=2^{-r}/4$. Al empezar el nivel $r$ pedimos que cada $h$-conjunto, $r\le h<q$, esté contenido en $O_q(n^{q-h-\delta_r})$ conjuntos ya usados. Es cierto al principio. Por §3.1 se tiene $\|J\|_\infty=O_q(n^{q-r-\delta_r})$. Contando las transversales en toda la lista de octaedros, cada cara de tamaño $r$ aparece $O_q(n^{q-r-\delta_r}(\log(2n))^{A_q})$ veces para un exponente fijo $A_q$, que podemos tomar cero con el lema citado.

Hay que contar también los usos de caras que contienen puntos de $Z$, pues no se registran como transversales. Para $0\le i<q$ ponemos

$$
 \gamma_i=\delta_r\left(1-\frac{\min(i,r+1)}{2(r+1)}\right).
$$

En este paso llamamos saturada a una cara de tamaño $h$ con $1\le h<q$ si ya está en al menos $n^{q-h-\gamma_h}$ conjuntos usados. Antes de cada corrección descartamos todo $Z$ que dé un conjunto $e\cup Z$ ya usado, o tal que alguna cara saturada de $e\cup Z$ no esté contenida en $e$. Esta última regla se aplica por separado a cada transversal $e$.

Mientras aplicamos la regla, para cada cara $I$ de tamaño $i\le r$ el número de conjuntos usados que la contienen está acotado por

$$
 O_q\big(n^{q-i-\gamma_i}(\log(2n))^{A_q}\big).
 \tag{2}
$$

En efecto, al comienzo del nivel la cota con $\delta_r$ vale también para $i<r$, sumando sobre los $r$-conjuntos que contienen $I$. En el nivel actual, las contribuciones con $I\subseteq e$ se acotan sumando la carga de transversales sobre a lo sumo $n^{r-i}$ posibles $e$. Para $i>0$ las contribuciones con $I\not\subseteq e$ solo son posibles antes de la saturación, con un exceso de a lo sumo $2^r$ en el último paso que alcance el umbral. Para $i=0$ todas las contribuciones son del primer tipo. Esto prueba (2) para cualquier prefijo construido con la regla.

Fijemos ahora la siguiente transversal $e$ del octaedro en curso. Por (2) con $i=r$, solo $o(n^{q-r})$ elecciones de $Z$ repetirían un conjunto usado. Si una cara saturada $S$ de tamaño $h$ está contenida en $e\cup Z$ sin estar en $e$, fijamos $I=S\cap e$ con $i=|I|<h$, $i\le r$. Por (2) el número de tales caras saturadas que contienen $I$ está acotado por

$$
 O_q\left(\frac{n^{q-i-\gamma_i}(\log(2n))^{A_q}}{n^{q-h-\gamma_h}}\right)
 =o(n^{h-i}).
$$

Cada conjunto usado contiene a lo sumo $2^q$ caras y $\gamma_i>\gamma_h$ para los índices en cuestión. Cada $S$ obliga a que $Z$ contenga sus $h-i$ puntos exteriores a $e$, con a lo sumo $n^{q-r-(h-i)}$ posibilidades si caben, y ninguna en caso contrario. Sumando sobre los tamaños, las partes $I$ y las $2^r$ transversales se excluyen solo $o(n^{q-r})$ elecciones. Queda una de las $c_q n^{q-r}$ de §3.1. Los conjuntos $e\cup Z$ del mismo paso son distintos entre sí y conservan sus valores iniciales cuando los usamos.

Al terminar, para $h>r$ ninguna cara de tamaño $h$ está contenida en una transversal. Sus usos quedan acotados por el máximo entre su cuenta inicial y el umbral de saturación más $2^r$. Como $\gamma_h=\delta_{r+1}$, se mantiene la hipótesis para el nivel siguiente. La inducción termina y prueba el lema de realización.

## 4. Construcción simultánea

Construiremos de abajo arriba todos los grados rojos $f_j$ sin haber elegido aún los $k$-conjuntos rojos. Empezamos por $f_0(\varnothing)=\lfloor C_0/2\rfloor$. Mantendremos

$$
 |2f_i(I)-C_i|\le D_i,\qquad
 \sum_{v\notin I}f_{i+1}(I\cup\{v\})=(k-i)f_i(I)
 \tag{3}
$$

en los niveles ya construidos.

Supongamos dados los niveles hasta $j-1$, con $1\le j\le k$. Si $D_j=0$, todos los niveles anteriores son mitades exactas y $f_j=C_j/2$ satisface (3). Si $w=D_j$ vale uno o dos, escribimos $a=(C_j-w)/2$, que es entero no negativo. Buscamos $f_j=a+B$ con entradas de $B$ entre 0 y $w$. Aplicamos el lema de realización con $q=j$ y $B_0=2^k$ prescribiendo

$$
 b_i(I)=\binom{k-i}{j-i} f_i(I)-a\binom{n-i}{j-i}
 \qquad(0\le i<j).
$$

La compatibilidad (1) se sigue de (3) y de $(k-i)\binom{k-i-1}{j-i-1}=(j-i)\binom{k-i}{j-i}$, con la misma identidad para $n$. Además

$$
 b_i(I)-\frac w2\binom{n-i}{j-i}
 =\binom{k-i}{j-i}\left(f_i(I)-\frac{C_i}2\right),
$$

acotado en valor absoluto por $2^k$ ya que $k$ es fijo. El lema proporciona $B$. Sus grados de tamaño $j-1$ garantizan la nueva igualdad de (3) y la anchura del intervalo da la discrepancia requerida.

En el último paso $C_k=1$ y $D_k=1$. Por tanto $f_k$ toma valores cero y uno. Declaramos rojos los $k$-conjuntos de valor uno. Sus grados son los $f_i$ prescritos, pues la segunda igualdad de (3) determina cada nivel desde el superior. Solo se han usado finitos umbrales de tamaño para cada $k$ fijo. Al tomar complementos obtenemos el teorema.

## 5. Relación con los antecedentes

Para el tramo en el que todos los $C_i$ hasta cierto nivel $1\le j<k$ son pares, la existencia de una mitad exacta se obtiene también del [teorema 1.2 de Keevash, The existence of designs II](https://arxiv.org/pdf/1802.05900#page=3), con las correspondientes divisibilidades. Para el nivel cero basta partir los bloques en dos mitades si su número es par. La propuesta de esta nota es conseguir en **una misma coloración** la discrepancia mínima en todos los niveles, incluidos los que exigen uno o dos. Esto prolonga asintóticamente en la dirección de $k$ fijo los casos de [Beltran](https://erdosproblemaday.com/submission/b8jt4u) y [Ameztoy](https://erdosproblemaday.com/submission/ve1cfm). Aquellos resultados incluyen tamaños concretos que nuestro umbral no controla.

También se pueden deducir algunas clases de residuos directamente de las mitades exactas. Para $k\ge2$ sea $M$ la menor potencia de dos estrictamente mayor que $k$. Si $N\equiv k-1\pmod M$, se tiene $\binom{N-i}{k-i}$ par para todo $0\le i<k$. En efecto, por la paridad de los coeficientes binomiales, $\binom{t+d}{d}$ es impar si y solo si $t$ y $d$ no comparten ningún uno en su expansión binaria. Aquí $t=N-k\equiv-1\pmod M$ y $1\le d\le k$. La condición de paridad se ve también desarrollando $(1+x)^{t+d}$ en característica dos por las potencias de dos de $t+d$.

Partimos en $N$ grande de una coloración de los $k$-conjuntos con sumas de signos cero sobre cada cara de tamaño menor que $k$. Al eliminar un conjunto $R$ de uno o dos vértices, para una cara superviviente $I$ de tamaño $j$ su suma de signos, por inclusión y exclusión, queda en

$$
 (-1)^{k-j}\sum_{\substack{A\subseteq R\\ |A|=k-j}}\operatorname{signo}(I\cup A).
$$

Los niveles $j<k-|R|$ siguen dando cero. Con una eliminación el nivel $k-1$ da uno en valor absoluto. Con dos, el nivel $k-2$ da uno y el $k-1$ da a lo sumo dos, necesariamente dos en el máximo por la paridad del nivel anterior. Por tanto las tres clases $n\equiv k-1,k-2,k-3\pmod M$ ya se deducen así. La construcción por niveles evita restricciones de residuos.

## 6. Una diferencia que crece con el número de vértices

**Extensión uniforme.** Con $c=1/10$, para todo $n$ suficientemente grande, el teorema de §1 se cumple simultáneamente en todos los niveles para cada entero

$$
 1\le k\le c\sqrt{\log n}.
 \tag{4}
$$

En esta sección las constantes implícitas son absolutas y los logaritmos naturales. La idea es empezar con una bipartición equilibrada. Al imponer que cada par de un octaedro cruce la bipartición, una sola condición de signo en la extensión controla de golpe todas las transversales. Así evitamos el factor $2^{-2^r}$ de §3.1.

### 6.1 Parámetros

Para §4 basta el lema de realización con $q\le k$ y $B_0=2^k$. Sea $L=\log(2n)$. Usamos [§5 del apéndice](ALTERNATIVA.md), que permite descomponer un vector nulo de norma máxima a lo sumo $M$ con carga a lo sumo

$$
 2^r M+ L^{D r}
$$

con $D=400$ y $1\le r\le k$ en el rango considerado. En efecto, $L\ge\max(2,k)$ para $n$ suficientemente grande. Tomamos

$$
 P=4^k,\quad R=2^{14k},\quad u_r=n^{-1/2}R^r,\quad N_r=\frac{n^{q-r}}{(q-r)!} \quad (0\le r\le q).
$$

Para $c=1/10$ en (4) tenemos

$$
 L^{D k}\le n^{1/2},\qquad
 n^{-1/2}\le u_r\le n^{-1/3}\quad (0\le r\le q).
$$

En efecto, $D k\log L=o(\log n)$ y $k\log R=14k^2\log 2\le(14\log 2/100)\log n<(\log n)/6$. Además $2^k P=n^{o(1)}$ y $N_r\ge n$ para $r<q$, uniformemente en el rango (4).

### 6.2 Una elección inicial con muchas extensiones

Damos signos $\sigma_v$ a los vértices, con cantidades de cada signo que difieren a lo sumo en uno. Escribimos $\sigma(A)=\prod_{v\in A}\sigma_v$. Para $w=1$ comenzamos con $B(A)=(1+\sigma(A))/2$ y para $w=2$ con $B(A)=1$.

En toda cara $I$ de tamaño $i<q$, con $d=q-i$, el error respecto del grado pedido es a lo sumo $u_0 N_i$. Para verlo en el caso $w=1$, sumamos los productos de signos sobre las extensiones ordenadas por $d$ puntos, sin repetición. Dados los primeros $d-1$, la suma de signos para el último tiene módulo a lo sumo $1+i+d-1=q$. Dividiendo por $d!$ obtenemos un error respecto de la mitad de a lo sumo $q n^{d-1}/(2d!)$. Al dividir este error por $N_i$ queda a lo sumo $q/(2n)$. El error adicional de (1) dividido por $N_i$ es a lo sumo $2^k/n$, así que la suma cabe en $u_0$. El caso $w=2$ es inmediato.

Llamaremos mixto al octaedro en el que cada par tiene un vértice de cada signo. Para un octaedro mixto de orden $r<q$ con signos de corrección $\epsilon(e)$, el producto $\epsilon(e)\sigma(e)$ es constante sobre todas las transversales $e$. Para $w=1$ basta escoger $Z$ con $\sigma(Z)=-\epsilon(e)\sigma(e)$, pues entonces $B(e\cup Z)$ permite el cambio de signo prescrito. Para $w=2$ cualquier extensión sirve. El caso $r=0$ se interpreta con producto vacío uno.

Siempre hay al menos $N_r/P$ extensiones adecuadas fuera de los pares. En efecto, para cada signo objetivo podemos elegir ordenadamente $q-r-1$ vértices positivos y el último del signo requerido. Para $n\ge16k$ hay al menos $n/4$ posibilidades en cada elección, y dividimos por a lo sumo $(q-r)!$ por las ordenaciones.

### 6.3 Sustitución de pares del mismo signo

Dada una lista de octaedros de orden $1\le r<q$ con carga máxima acotada por $H\ge\log(2n)$, podemos representar su suma con octaedros mixtos y carga máxima a lo sumo $4\cdot 5^r H$.

En cada par $(a,b)$ del mismo signo elegimos un auxiliar $x$ del signo opuesto, fuera de los vértices originales del octaedro y distinto de sus otros auxiliares. La identidad de vectores

$$
 (\mathbf 1_a-\mathbf 1_b)=(\mathbf 1_a-\mathbf 1_x)+(\mathbf 1_x-\mathbf 1_b)
$$

permite sustituir el par por dos posibilidades, conservando el vector total al desarrollar el producto de las diferencias. Cada copia original da a lo sumo $2^r$ octaedros mixtos.

Para controlar la carga, tomamos los auxiliares al azar, secuencialmente y de manera uniforme entre las opciones restantes, con independencia entre copias originales. Hay al menos $n/4$ opciones en cada elección. Fijemos un $r$-conjunto $e$. Para cada copia, sea $I$ la intersección de $e$ con el conjunto de vértices de sus pares originales y sea $h=r-|I|$. Para que aparezca $e$, la parte $I$ debe ser una transversal parcial. Para un $I$ dado hay a lo sumo

$$
 H\binom{n}{h}/2^h
$$

copias de ese tipo, pues cada una tiene $2^h$ transversales originales que contienen $I$. Para que aparezca $e$, los $h$ pares que faltan deben recibir como auxiliares los $h$ puntos de $e\setminus I$, con probabilidad a lo sumo $h!(4/n)^h$. Si se logra, cada punto auxiliar permite dos elecciones de par y cada punto original solo una, luego la carga aportada es a lo sumo $2^h$. La esperanza total para $e$ se acota así por

$$
 H\sum_{h=0}^r\binom rh4^h=5^r H.
$$

Para $0\le X\le b$ se tiene $\mathbb E\exp(X/b)\le\exp(2\mathbb EX/b)$ por convexidad, también bajo condicionamiento. Aplicando esto con $b=2^r$ a las cargas por copia y usando Markov, la probabilidad de superar $4\cdot5^r H$ es a lo sumo $\exp(-2(5/2)^r H)$. La suma sobre los $n^r$ posibles conjuntos es menor que uno. Esto demuestra la sustitución.

### 6.4 Corrección sin repeticiones

Conservamos la corrección por niveles de §3.2 y damos una regla aleatoria para elegir las extensiones en lugar de la de §3.3. Al empezar el nivel $r$ exigimos que, para $r\le h<q$, cada cara de tamaño $h$ esté en a lo sumo $u_r N_h$ conjuntos usados. Vale inicialmente. Por §6.2 y los cambios ya realizados, $\|J\|_\infty\le 2u_r N_r$. Por §6.1 la carga de su descomposición está acotada por $H=2^{r+2}u_r N_r$, que supera $\log(2n)$. En el nivel cero usamos directamente las copias del signo necesario. Después de §6.3 tenemos una lista fija con carga de transversales a lo sumo

$$
 Y_r u_r N_r,\qquad Y_r=16\cdot10^r.
$$

También vale con $r=0$. Recorremos la lista y en cada paso elegimos uniformemente entre las extensiones inicialmente adecuadas que no repitan ningún conjunto usado. Detenemos el proceso si alguna cara de tamaño $r\le h<q$ supera $u_{r+1}N_h$ usos. Después de la detención contamos como cero los incrementos de los pasos restantes. Antes de esa detención siempre hay al menos $N_r/(2P)$ extensiones disponibles. En efecto, por cada transversal se excluyen a lo sumo $u_{r+1}N_r$ extensiones y $2^r u_{r+1}P\le1/2$ para $n$ grande. Dentro del paso todas las transversales dan conjuntos distintos.

Fijemos una cara $S$ de tamaño $h$ en el intervalo vigilado. Para una transversal $e$ de la lista, sea $I=S\cap e$ e $i=|I|$. Si $h-i>q-r$, la cara no cabe. En otro caso la probabilidad condicional de $S\subseteq e\cup Z$ es a lo sumo

$$
 \frac{2P}{N_r}\frac{n^{q-r-h+i}}{(q-r-h+i)!},
$$

pues $Z$ debe contener los $h-i$ puntos restantes. Para cada $I\subseteq S$ con $i\le r$ hay a lo sumo $n^{r-i}/(r-i)!$ posibles $e$ y cada uno aparece a lo sumo $Y_r u_r N_r$ veces en la lista. Su contribución conjunta al mayorante de las esperanzas condicionales es por tanto a lo sumo

$$
 2P Y_r u_r N_h \binom{q-h}{r-i}.
$$

Como hay a lo sumo $2^h$ partes $I$ y el binomio es a lo sumo $2^{q-h}$, la suma de los mayorantes deterministas de las esperanzas condicionales de los incrementos de usos de $S$ se acota por

$$
 2^{q+1}P Y_r u_r N_h\le u_{r+1} N_h/8,
$$

ya que $R\ge 2^{k+4}P Y_r$ para $0\le r<k$.

Cada incremento por octaedro está entre cero y $2^r$. Aplicando la estimación exponencial de §6.3 condicionalmente a cada paso y multiplicando por esperanza iterada, la probabilidad de que $S$ supere el umbral es a lo sumo

$$
 \exp\left(-\frac{u_{r+1} N_h}{4\cdot 2^r}\right).
$$

En efecto, la cuenta inicial es a lo sumo la mitad del umbral y la cuenta detenida incluye el paso que causaría la detención. La unión sobre a lo sumo $q n^{q-1}$ caras tiene probabilidad menor que uno, puesto que $u_{r+1}N_h\ge n^{1/2}$ y $2^k=n^{o(1)}$. Podemos fijar un recorrido completo sin detención. Esto propaga la hipótesis al nivel siguiente.

Así queda demostrado el lema de realización en el rango necesario para (4). Las aplicaciones sucesivas en §4 solo requieren la cota uniforme $2^k$ en (1). Sus grados se realizan exactamente, de modo que no se acumula ningún error entre aplicaciones. Se obtiene la extensión.
