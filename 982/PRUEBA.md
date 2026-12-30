# Rigidez de los empates de distancia en el problema 982 de Erdős

Valentín Ayesa · 30 de diciembre de 2026 · Investigación con OpenAI Codex (GPT-6). [Antecedentes, revisión y experimentos](RESEARCH.md).

**Resultado parcial.** Para cada punto $p$ de un conjunto $P$ de $n$ puntos del plano, sea $D_p$ el número de distancias positivas distintas desde $p$ a los demás. La [pregunta 982](https://erdosproblemaday.com/problem/982) pide probar que en posición estrictamente convexa algún $D_p$ alcanza $\lfloor n/2\rfloor$.

Esta nota prueba que un contraejemplo tendría muy pocos parámetros independientes. El resultado vale incluso sin convexidad, siempre que no haya tres puntos alineados. La demostración no supone que las coordenadas estén en un cuerpo específico.

## Teorema

Supongamos que $P$ no tiene tres puntos alineados, $n\ge4$ y que $D_p<\lfloor n/2\rfloor$ para todo $p$. Escribamos $h=\lfloor n/4\rfloor$, $H_j=\sum_{s=1}^j 1/s$ y $H_0=0$.

1. El espacio de velocidades de los puntos que conservan en primer orden todos los empates de distancia tiene dimensión a lo sumo

$$
B(n)=24\left(2+2H_{h-1}+\frac{n-2h}{h}\right).
$$

En particular, el grado de trascendencia sobre $\mathbb Q$ del cuerpo generado por las $2n$ coordenadas es a lo sumo $B(n)=O(\log n)$.

2. Todas las coordenadas pertenecen al cuerpo generado sobre $\mathbb Q$ por las coordenadas de a lo sumo $60\sqrt n$ puntos de $P$. En esta segunda afirmación basta usar operaciones racionales.

Por contraposición, en todo conjunto de $n\ge4$ puntos del plano sin tres alineados con más de $B(n)$ coordenadas algebraicamente independientes sobre $\mathbb Q$, algún punto determina al menos $\lfloor n/2\rfloor$ distancias distintas. Por ejemplo, para $n=10000$ bastan 500 coordenadas independientes. La conclusión sobre las velocidades también se puede aplicar a configuraciones algebraicas.

## 1. El sistema lineal

En cada centro $p$ agrupamos los $n-1$ puntos restantes según su distancia a $p$. Dentro de cada grupo elegimos un orden y unimos los puntos consecutivos de ese orden formando un camino. Cada arista $\{x,y\}$ da una fila

$$
(y-x)\cdot v_p+(x-p)\cdot v_x+(p-y)\cdot v_y=0. \tag{1}
$$

Es la derivada de la igualdad $|p-x|^2=|p-y|^2$, dividida por dos. Al sumar filas con los signos adecuados a lo largo de un camino recuperamos la ecuación de cualquier par de su grupo. Denotamos por $J$ la matriz de todas las filas, con dos columnas por punto. La dimensión buscada es $2n-\operatorname{rank}J$.

Cada punto actúa como centro de $R_p=n-1-D_p\ge n/2$ filas. Dos bloques de columnas distintos coinciden en a lo sumo seis filas. En efecto, cada uno puede ser centro con el otro como objetivo en a lo sumo dos filas, por el grado del camino. Si ambos son objetivos, el centro está sobre su mediatriz, que contiene a lo sumo dos puntos de $P$.

Sea $k_p$ el máximo número de pares disjuntos de filas cuyos dos vectores en el bloque $p$ son linealmente independientes. La disjunción se exige dentro de cada bloque. Si hay $N_p$ vectores no nulos, con multiplicidad máxima $M_p$ en una misma dirección sin orientar, tenemos

$$
k_p=\min\{\lfloor N_p/2\rfloor,N_p-M_p\}. \tag{2}
$$

Ambas cotas son necesarias. Si la dirección más frecuente ocupa la mitad o más de los puestos, se empareja cada vector de las demás direcciones con uno de ella. En caso contrario, se ordenan los vectores agrupando direcciones iguales y se empareja el puesto $i$ con $i+\lfloor N_p/2\rfloor$ para $1\le i\le\lfloor N_p/2\rfloor$.

Siempre $k_p\ge1$. En efecto, todas las filas centradas en $p$ con la misma dirección corresponden a pares reflejados en la misma recta por $p$. Son pares disjuntos y hay como máximo $\lfloor(n-1)/2\rfloor<R_p$.

## 2. Pocos bloques pueden tener pocos pares independientes

Para todo entero $1\le k\le h$ afirmamos que

$$
|\{p:k_p<k\}|\le 2k. \tag{3}
$$

Llamemos $S$ al conjunto de la izquierda y $s=|S|$. Para $p\in S$, fijamos una dirección de multiplicidad $M_p$. Denotamos por $r_p$ el número de filas centradas en $p$ con otra dirección en su bloque, y por $t_p$ el número total de filas con $p$ como objetivo. De estas últimas, a lo sumo dos tienen en el bloque $p$ la dirección elegida. En efecto, el centro ha de estar sobre la recta por $p$ con esa dirección. Hay como máximo un centro así y el grado en su camino no excede de dos.

Como $\lfloor N_p/2\rfloor\ge h$, (2) da $r_p+\max(0,t_p-2)\le k-1$. En particular,

$$
2r_p+t_p\le 2k.
$$

Las $R_p-r_p$ filas centradas en $p$ con la dirección elegida usan $2(R_p-r_p)\ge n-2r_p$ objetivos distintos, por la reflexión. Al menos $s-2r_p$ de ellos pertenecen a $S$. Contando las apariciones como objetivo dentro de $S$ resulta

$$
\sum_{p\in S}t_p\ge s^2-2\sum_{p\in S}r_p.
$$

Por tanto $s^2\le2ks$, como queríamos. Ordenando los $k_p$ de menor a mayor, el de índice $j$ es al menos $\max(1,\min(h,\lfloor(j-1)/2\rfloor))$. Así

$$
\sum_p\frac1{k_p}\le 2+2H_{h-1}+\frac{n-2h}{h}. \tag{4}
$$

## 3. Lema de rango con números de pares variables

Adaptamos el método de escalado por bloques de [Dvir, Garg, Oliveira y Solymosi](https://arxiv.org/abs/1610.08923). Damos los detalles porque el número de pares puede variar entre bloques.

**Lema.** Si una matriz real $J$ con $n$ bloques de dos columnas tiene a lo sumo tres bloques no nulos por fila, dos bloques cualesquiera coinciden en a lo sumo seis filas, y el bloque $p$ admite $k_p\ge1$ pares disjuntos como en (2), entonces

$$
2n-\operatorname{rank} J\le24\sum_p 1/k_p.
$$

**Demostración.** Para cada bloque elegimos sus pares y copiamos las dos filas completas de cada par. En la matriz resultante $C$, cada fila está asignada a un único bloque, cada fila original se copió como mucho tres veces y dos bloques coinciden en como mucho 18 filas. Además $\operatorname{rank} C\le\operatorname{rank} J$.

Para cada bloque $p$ elegimos una matriz invertible real $2\times2$ llamada $T_p$. Si $C_{ip}$ es el vector fila del bloque $p$ en la fila $i$, consideramos

$$
F(T)=\sum_i\log\left(\sum_p\|C_{ip}T_p\|^2\right)-2\sum_p k_p\log|\det T_p|.
$$

Esta función está acotada inferiormente. Para cada par de filas $i,j$ asignado a $p$, el producto de sus dos sumas dentro de los logaritmos es al menos

$$
\|C_{ip}T_p\|^2\|C_{jp}T_p\|^2
\ \ge\ \det\begin{pmatrix} C_{ip}\\ C_{jp}\end{pmatrix}^{\!2}\,(\det T_p)^2,
$$

y el primer determinante no es cero. Al multiplicar se cancelan los factores variables con el segundo término de $F$.

Tomamos una sucesión $T$ con $F(T)$ tendiendo al ínfimo. Normalizamos cada fila transformada a longitud uno y llamamos $U_{ip}$ a sus bloques. Entonces

$$
\lim\sum_i U_{ip}^{\mathsf T}U_{ip}= k_p I_2. \tag{5}
$$

Para comprobarlo, fijamos $p$ y una matriz simétrica $H$. Variamos solo $T_p$, multiplicándola a la derecha por $\exp(tH)$. La derivada de $F$ en cero vale

$$
2\operatorname{tr}\left[H\left(\sum_i U_{ip}^{\mathsf T}U_{ip}-k_p I_2\right)\right].
$$

En una base ortonormal de autovectores de $H$, cada logaritmo de fila es el logaritmo de una suma de exponenciales con coeficientes no negativos y exponentes lineales de pendientes $0,2\lambda_1,2\lambda_2$. Su segunda derivada es la varianza ponderada de esas pendientes, acotada por $4\max_j|\lambda_j|^2$. El término del determinante es afín en $t$. La cota de la segunda derivada es así uniforme en $T$ para esta matriz fija. Por Taylor, si la derivada en cero se mantuviera en valor absoluto por encima de alguna constante positiva en una subsucesión, un paso de magnitud fija y signo contrario rebajaría $F$ por una cantidad fija, imposible cerca del ínfimo. La derivada tiende a cero. Tomar una base de las matrices simétricas prueba (5).

Dividimos el bloque $p$ de $U$ por $\sqrt{k_p}$, obteniendo $V$, y ponemos $G=V^{\mathsf T}V$. Por (5) los bloques diagonales de $G$ tienden a $I_2$. Para $p\ne q$, la desigualdad de Cauchy y las 18 coincidencias dan, con $\alpha_{ip}=\|U_{ip}\|^2$,

$$
\|G_{pq}\|_F^2\le18\sum_i\frac{\alpha_{ip}\alpha_{iq}}{k_pk_q}.
$$

En cada fila $\sum_p\alpha_{ip}=1$ y hay a lo sumo tres términos no nulos. Para $z_p=\alpha_{ip}/k_p$ se cumple

$$
\sum_{p\ne q} z_pz_q
=\left(\sum_p z_p\right)^2-\sum_p z_p^2
\le\frac23\left(\sum_p z_p\right)^2
\le\frac23\sum_p \alpha_{ip}/k_p^2 .
$$

La última desigualdad es Cauchy con pesos $\alpha_{ip}$. Sumando y usando $\lim\sum_i\alpha_{ip}=2k_p$ por (5) se obtiene

$$
\limsup\|G-I_{2n}\|_F^2\le24\sum_p 1/k_p.
$$

Cada autovalor cero de $G$ aporta uno a esa norma al cuadrado. Como $\operatorname{rank}G=\operatorname{rank}C\le\operatorname{rank}J$, el lema queda demostrado.

## 4. De velocidades a coordenadas independientes

El lema y (4) dan la primera cota. Para la afirmación algebraica, tomemos una base de trascendencia de las coordenadas sobre $\mathbb Q$ elegida entre ellas. Por cada elemento de esa base derivamos respecto de él, fijando los demás. Estas derivaciones del cuerpo de funciones racionales se extienden al cuerpo generado por todas las coordenadas. En efecto, al adjuntar un elemento algebraico $u$ de polinomio mínimo $f$, la única elección es $\partial u=-(\partial f)(u)/f'(u)$, con $\partial f$ aplicado a los coeficientes. El denominador no es cero en característica cero. Esta elección anula la relación $f(u)=0$ y sus múltiplos, por lo que la derivación queda bien definida en el cociente. Repetimos con los restantes generadores.

Aplicando cada derivación a todas las coordenadas obtenemos un vector real que satisface (1). Sobre las coordenadas de la base estos vectores forman la identidad, así que son linealmente independientes. Esto prueba la cota para el grado de trascendencia.

## 5. Reconstrucción con operaciones racionales

Probamos ahora la segunda afirmación de manera independiente. Empezamos con $K=\mathbb Q$. En cada paso ponemos $A=P\cap K^2$, $B=P\setminus A$ y $b=|B|$. Si $b>0$, añadiremos a $K$ las coordenadas de $c$ puntos, con una ganancia $g>0$ de puntos que pasan de $B$ a $A$. Probaremos que se puede elegir

$$
c\le30g/\sqrt b. \tag{6}
$$

Si $b<64$ basta tomar los $b$ puntos. Supongamos $b\ge64$.

Desde cada $p\in B$, un radio contiene como máximo dos puntos de $A$. En efecto, el circuncentro de tres puntos no alineados de $K^2$ pertenece a $K^2$, resolviendo dos ecuaciones lineales independientes. Al menos $|A|/2$ radios en $p$ contienen objetivos de $A$.

Para cada radio en $p$ ordenamos sus objetivos de $B$ y unimos los consecutivos. Cuando también hay objetivos de $A$, añadimos uno solo de ellos al inicio del camino. Si no había objetivos de $B$, este radio no aporta aristas. Sumando, el número de aristas es $b-1$ menos el número de radios que solo contienen objetivos de $B$, por tanto al menos

$$
b-1-(D_p-|A|/2)\ge b/2.
$$

Cada arista tiene su mediatriz por $p$. Las aristas de una misma mediatriz son disjuntas, pues son parejas intercambiadas por su reflexión. Llamaremos dominante a una mediatriz que figure en al menos $3b/8$ aristas del camino o caminos de un mismo $p$.

### Caso A. Al menos la mitad de los puntos de B no tienen mediatriz dominante

Para un punto así, agrupamos las aristas por mediatriz. Podemos formar dos familias con mediatrices disjuntas, cada una de al menos $b/16$ aristas. En efecto, añadimos grupos completos a la primera hasta alcanzar $b/16$, quedando su tamaño por debajo de $7b/16$ y dejando al menos $b/16$ aristas fuera. De cada familia tomamos un emparejamiento de al menos $b/32$ aristas, alternando las aristas de cada tramo de camino.

Seleccionamos independientemente cada punto de $B$ con probabilidad $7/\sqrt b$. Todos los puntos de $A$ están disponibles. Una arista de un emparejamiento tiene sus dos extremos disponibles con probabilidad al menos $49/b$, y dentro del emparejamiento estos sucesos son independientes. La probabilidad de no disponer de ninguna arista completa en una familia es a lo sumo

$$
(1-49/b)^{b/32}\le e^{-49/32}<1/4 .
$$

Con probabilidad superior a $1/2$ tenemos dos mediatrices distintas por $p$ con extremos conocidos. Su intersección da $p$ mediante operaciones racionales. Así, $\mathbb E[g]> b/4$ mientras que $\mathbb E[c]=7\sqrt b$. En particular $\mathbb E[30g-c\sqrt b]>0$, lo que garantiza una elección con ganancia positiva y (6).

### Caso B. Más de la mitad de los puntos de B tienen mediatriz dominante

Hay al menos $\lceil b/4\rceil$ mediatrices dominantes distintas, pues cada recta contiene a lo sumo dos puntos de $P$. Elegimos $\ell=\lceil2\sqrt b\rceil\le\lceil b/4\rceil$ de ellas. Para cada una fijamos un centro para el cual es dominante y conservamos **todas** las aristas de ese centro que tienen esa mediatriz, al menos $3b/8$ por recta. De cada familia escogemos una única arista testigo y añadimos al cuerpo las coordenadas de sus dos extremos. Esto cuesta a lo sumo $2\ell$ puntos y determina las reflexiones mediante operaciones racionales.

Para el grafo y el recuento usamos las familias completas. Formamos un grafo en $B$ con todas sus aristas cuyos dos extremos están en $B$. Marcamos como conocidos los extremos en $B$ de las aristas mixtas, pues se recuperan reflejando su extremo en $A$. En cada componente con un punto conocido se recuperan todos siguiendo caminos. Añadimos además un representante de cada componente aún desconocida de tamaño al menos $\ell/8$. El coste total es a lo sumo

$$
c\le2\ell+8b/\ell\le 8\sqrt b+2\le(33/4)\sqrt b .
$$

Contemos incidencias de puntos de $B$ con las $\ell$ reflexiones que los emparejan por las aristas fijadas. Cada reflexión aporta al menos $3b/8$ incidencias, porque las aristas son disjuntas y cada una toca $B$. Cada punto aporta a lo sumo $\ell$. Los puntos no recuperados pertenecen a componentes de tamaño inferior a $\ell/8$ y no tienen aristas mixtas. Por tanto aportan menos de $\ell/8$ cada uno, ya que cada pareja de puntos tiene una sola mediatriz. Así

$$
3b\ell/8\le g\ell+(b-g)\ell/8,\qquad g\ge2b/7 .
$$

Esto da (6) también en el segundo caso.

En cada paso $g/\sqrt b\le2(\sqrt b-\sqrt{b-g})$. La suma telescópica de los costes de (6) es a lo sumo $60\sqrt n$. Al final las coordenadas de todos los puntos pertenecen al cuerpo generado por los seleccionados.

## 6. Una aplicación puramente algebraica

Sea $P$ un conjunto de $n\ge4$ puntos del plano sin tres alineados y sea $L$ el cuerpo generado sobre $\mathbb Q$ por todas sus coordenadas. Supongamos que las dos coordenadas de cada punto, tomadas juntas, generan sobre $\mathbb Q$ una extensión de grado a lo sumo $d$. Si

$$
[L:\mathbb Q]>d^{\lfloor60\sqrt n\rfloor},
$$

algún punto determina al menos $\lfloor n/2\rfloor$ distancias distintas. En efecto, cada punto usado en la reconstrucción multiplica el grado por un factor a lo sumo $d$. Esta aplicación funciona aunque todas las coordenadas sean algebraicas.

Por ejemplo, fijemos $n=2r>14400$ y un polígono estrictamente convexo de vértices racionales $(x_j,y_j)$, $1\le j\le n$. Elijamos primos distintos $q_1,\ldots,q_r$ y reemplacemos cada abscisa por

$$
x_j+\delta\sqrt{q_{\lceil j/2\rceil}},
$$

con $\delta$ racional no nulo y suficientemente pequeño. La convexidad estricta se conserva por continuidad de las orientaciones de las ternas. Cada vértice tiene grado dos y el grado conjunto es $2^r$ por independencia de las clases cuadradas de primos distintos. Para verlo por inducción, en el campo de las primeras $s$ raíces los productos de subconjuntos forman una base con cambios independientes de signo. Si la raíz siguiente estuviese allí, al cuadrar daría un racional, por lo que cada cambio de signo la enviaría a ella o a su opuesta. Debería ser un múltiplo racional de un solo producto de la base, ya que cada producto tiene un patrón distinto de signos. La factorización única de enteros excluye esa posibilidad. Cada nueva extensión duplica el grado y permite elegir el nuevo signo libremente, lo que prueba la inducción.

Como $r>60\sqrt n$, el criterio se aplica. En este ejemplo suprimir cualquier vértice conserva el cuerpo conjunto, dado que la misma raíz aparece en otro vértice. La variante con una raíz distinta por vértice satisface el criterio desde $n>3600$, pero admite además un argumento directo para cualquier tamaño. Cada vértice omitido está fuera del cuerpo generado por los restantes, por lo que no puede ser el circuncentro de tres de ellos.

También el ejemplo por parejas permite una prueba directa para todo $n$ par con $n\ge4$. Desde el grupo $i$, el cuadrado de la distancia a otro grupo $j$ contiene el término $-2\delta^2\sqrt{q_i q_j}$, que no aparece al tomar objetivos en otros grupos. Por independencia de la base anterior, cada radio contiene a lo sumo dos objetivos. Los umbrales de tamaño ilustran el criterio general, sin pretensión de ser óptimos para estos ejemplos.

## Alcance

La demostración usa la ausencia de tres puntos alineados. En particular, también es una restricción para conjuntos no convexos que incumplan la conclusión sobre un único vértice. No resuelve el problema para polígonos de pequeño grado de trascendencia. Un conjunto algebraico puede tener grado de trascendencia cero y un espacio de velocidades de dimensión pequeña. La cota de reconstrucción es existencial y se refiere al cuerpo de las coordenadas. No asegura reconstrucción única sin los datos de las igualdades y de las elecciones en cada paso.
