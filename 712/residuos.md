# El coste adicional de las congruencias en dos clases pares

## 1. Enunciado y separación de los términos

Con la notación de [la cota uniforme](enlaces.md) probamos además

$$
 \liminf_{\substack{r\to\infty\\r\equiv 2,4\pmod6}}
 r^3\left(t(r+1,r)-1/r\right)\ \ge\ 6. \tag{9}
$$

Los dos residuos se entienden en disyunción. De hecho obtendremos $t(r+1,r)\ge 1/r+6/r^3-O(r^{-7/2})$ en ambas clases. El argumento de congruencias utiliza un recuento en ternas, como el de [Eriksson para el residuo 2](https://airr.science/papers/ARR-2026-4VWV24SCDF84AVKX/). El objetivo es separar la parte del coste que ese tipo de obstrucción obliga a pagar cerca de los extremos de la que exige la intersección de dos enlaces. Se requiere otro argumento para el residuo 4.

Basta trabajar con los $r$ de estas clases para los que $0\le p-1/r\le 6/r^3$, pues para los demás la afirmación con error es inmediata por la primera nota. Conservamos las convenciones de la primera nota. Todas las probabilidades en muestras de tamaño acotado en función de $r$ se toman primero en el límite del orden de la cubierta para $r$ fijo. Si es preciso se refina la subsucesión para que existan los límites de las probabilidades de todas las configuraciones finitas usadas. En las cuentas combinatorias trabajamos con muestras de vértices distintos. En las integraciones con nuevos vértices independientes, los errores de coincidencia tienden a cero en el primer límite.

Por (2) y (3) de la primera nota, $D=O(r^{-2})$, $\sigma^2=O(r^{-3})$ y $W=O(r^{-3})$. A partir de (8), con $T\le\sqrt H+p\sigma=O(r^{-2})$ en la notación allí empleada, obtenemos

$$
 p^4-O(r^{-9/2})\le\mathbb E Z^2\le pW_{00}+O(r^{-9/2}).
$$

En efecto, la primera desigualdad sigue de (5), pues $p\sigma=O(r^{-5/2})$. En la segunda, $4p^2W=O(r^{-5})$ y $3p\sigma T=O(r^{-9/2})$. Por ello $W_{00}\ge 1/r^3-O(r^{-7/2})$.

Pongamos $x=M-1$ y $h=\lfloor\sqrt r\rfloor$. Dividimos $D=\mathbb E[x(r-x)]/(r+1)$ en $D_{\rm ext}$, con $\min(x,r-x)\le h$, y $D_{\rm int}$, con el resto. En la cuenta de $W_{00}$ de (3), el multiplicador $M(r-M)$ solo es $O(r(h+1))$ en los extremos. Cuando $M=r+1$ el producto original se anula. Así

$$
 W_{00}\le O(h/r^2) D_{\rm ext}+ A D_{\rm int},
 \qquad D_{\rm int}\ge4/r^2-O(r^{-5/2}). \tag{10}
$$

Queda demostrar $D_{\rm ext}\ge2/r^2-O(r^{-5/2})$.

## 2. Muestra de tamaño $r+3$

Tomamos una muestra uniforme $Y$ de $r+3$ puntos. En ella formamos un hipergrafo de ternas $\mathcal F$ cuyas ternas tienen como complemento en $Y$ una arista de la cubierta. Para un par $ij$ el número de ternas que lo contienen es $1+x_{ij}$, donde $x_{ij}=M(Y\setminus\{i,j\})-1$. Escribimos

$$
 b_{ij}=\min(x_{ij},r-x_{ij}),\quad
 Q=\sum_{i<j}b_{ij},\quad Q_*=\sum_{i<j:\,b_{ij}\le h}b_{ij},\quad
 J=\sum_{i<j}x_{ij}.
$$

Llamamos altos a los pares con $x_{ij}\ge r-h$, bajos a los de $x_{ij}\le h$ e intermedios a los demás. Escribimos $N$ para el número de altos y $I$ para el de intermedios. Para $r$ grande estos tipos no se solapan. Por promediación,

$$
 \mathbb E J=\binom{r+3}2((r+1)p-1)=r/2+O(1),\qquad
 \mathbb E\sum_{i<j}x_{ij}(r-x_{ij})=\binom{r+3}2(r+1)D=O(r).
$$

Como $x_{ij}(r-x_{ij})\ge rb_{ij}/2$, resulta $\mathbb E Q=O(1)$, $\mathbb E I=O(r^{-1/2})$ y $\mathbb E N=1/2+O(r^{-1/2})$ por $|J-rN|\le Q+r I$. Además

$$
 J=3|\mathcal F|-\binom{r+3}2,\qquad
 \sum_{j\ne i} b_{ij}\equiv\sum_{j\ne i} x_{ij}\equiv0\pmod2. \tag{11}
$$

La paridad se debe a que $r$ es par y los grados en el enlace gráfico de $i$ son $1+x_{ij}$ en $r+2$ vértices.

Basta probar $\mathbb E Q_*\ge1-O(r^{-1/2})$, pues entonces

$$
 D_{\rm ext}\ge \frac{(r-h)\mathbb E Q_*}{(r+1)\binom{r+3}2}\ge\frac2{r^2}-O(r^{-5/2}). \tag{12}
$$

Si $r\equiv2\pmod6$, con probabilidad al menos $1/2-O(r^{-1/2})$ no hay altos ni intermedios, por la cota de las esperanzas. En ese caso $Q_*=J$ y por (11) se tiene $J\equiv2\pmod3$, luego $Q_*\ge2$. Esto da (12).

## 3. Pares altos que comparten un extremo

Para el resto suponemos $r\equiv4\pmod6$. Un par alto es aislado cuando no comparte extremo con otro alto. Demostraremos que el número esperado de altos no aislados es $O(1/r)$.

Sea $k_i$ el número de altos incidentes en $i$. En el grafo enlace de $i$ tales vértices tienen grado al menos $r+1-h$, así que cada uno carece de a lo sumo $h$ vecinos entre los otros vértices. Separemos los enlaces con al menos $r/4$ vértices que cumplen $x_{ij}>7r/8$. En los enlaces restantes, si $k_i\ge2$ entonces $k_i<r/4$ para $r$ grande. Hacia los $k_i$ vértices altos faltan a lo sumo $k_i h$ adyacencias desde los demás. Así, salvo a lo sumo $4h$ excepciones, los vértices con $x_{ij}\le 7r/8$ tienen al menos $3k_i/4$ de esos vecinos. Para cada uno se tiene $x_{ij}\ge3k_i/4-1\ge k_i/4$ y $r-x_{ij}\ge r/8$. Hay al menos $r/2$ de ellos para $r$ grande, luego

$$
 \sum_{j\ne i} b_{ij}\ge r k_i/8.
$$

Sumando y usando $\mathbb E Q=O(1)$, la esperanza de la suma de $k_i$ sobre estos enlaces con $k_i\ge2$ es $O(1/r)$.

En los enlaces separados al principio hay $\Omega(r^3)$ triángulos. En efecto, entre los al menos $r/4$ vértices señalados cada uno carece de a lo sumo $r/8$ vecinos, de modo que hay $\Omega(r^2)$ aristas entre ellos y cada una tiene al menos $3r/4$ vecinos comunes en el enlace entero. Cada triángulo se cuenta a lo sumo tres veces. Para un triángulo dado en ese enlace, las tres aristas correspondientes de la cubierta comparten los $r-1$ puntos del complemento de $i$ y de los tres vértices del triángulo. La probabilidad es $\mathbb E d^3$ en el primer límite. Por $0\le d\le1$ y por la varianza, $\mathbb E d^3\le p^3+(3p+1)\sigma^2=O(r^{-3})$. La esperanza del total de triángulos sumada sobre los enlaces es entonces $(r+3)\binom{r+2}3 O(r^{-3})=O(r)$. Como $k_i\le r+2$, la esperanza de la suma de $k_i$ sobre los enlaces separados al principio es $O(1/r)$. Esto prueba la afirmación.

Sea $F$ el número de altos aislados. Hemos probado $\mathbb E F=1/2+O(r^{-1/2})$. Los $F$ pares son disjuntos.

## 4. Coste de los pares aislados

Para dos altos aislados $uv,ab$ consideremos las cuatro ternas $uva,uvb,abu,abv$. Cada ausencia contribuye una unidad al defecto del alto correspondiente. Si las cuatro están presentes, los cuatro pares cruzados tienen grado al menos dos. Si falta exactamente una terna, al menos dos pares cruzados tienen grado al menos dos. Estos pares no son altos. Así se obtienen al menos dos unidades por cada pareja de altos aislados, descontando una unidad por cada cruce intermedio cuando se cuenta $Q_*$. Los cargos por ternas ausentes en un mismo alto utilizan terceros vértices distintos para compañeros distintos, y cada par cruzado se usa a lo sumo una vez. Por tanto

$$
 Q_*\ge 2\binom F2-I.
$$

Para $F\ge3$ esto basta para obtener $Q_*\ge2F-I$. Para $F=1,2$ cuesta $O(r^{-1/2})$ en esperanza descartar las muestras con algún intermedio o algún alto no aislado, ya que el objetivo $2F$ está acotado en estos dos casos.

En las muestras restantes $Q_*=Q$. Si $F=1$, entonces $Q=0$ implicaría $J=r\equiv1\pmod3$, imposible por (11) pues ahora $J\equiv0\pmod3$. Tampoco puede ser $Q=1$ por la paridad de (11). Luego $Q\ge2$.

Si $F=2$, examinemos las únicas posibilidades con $Q<4$.

* Si no falta ninguna de las cuatro ternas, ya hay cuatro unidades en los cruces.
* Si falta una, digamos $uva$, los cruces $ub,vb$ cuestan al menos una unidad cada uno. Como $Q<4$, solo hay esas dos unidades y el defecto de $uv$. En particular $ab$ tiene grado pleno $r+1$, y $va$ tiene grado uno.
* Si faltan al menos dos, hay al menos dos unidades en los dos altos. Una en cada uno dejaría cuatro vértices de grado impar en el multigrafo de multiplicidades $b_{ij}$ sin suficientes unidades para repararlos. Con dos en un mismo alto no se puede añadir una unidad más, por paridad. Tampoco son posibles tres unidades repartidas solo entre los dos altos disjuntos. Quedan exactamente dos en el mismo alto $uv$, correspondientes a $uva,uvb$ ausentes. De nuevo $ab$ tiene grado pleno y $va$ tiene grado uno.

## 5. Los dos casos de coste menor que cuatro son raros

En cada caso excepcional del apartado anterior hay un par $uv$ con defecto uno o dos. Orientémoslo por el orden de las posiciones en la muestra. Puesto $B_0=Y\setminus\{u,v\}$, elijamos $a$ como la primera omisión ausente de $B_0$, es decir, $B_0\setminus\{a\}$ no es arista de la cubierta. En el caso de dos ausencias cualquiera sirve. Dado $B_0,u$, el conjunto $(B_0\setminus\{a\})\cup\{u\}=Y\setminus\{v,a\}$ tiene una única omisión presente porque $va$ tiene grado uno. Esa omisión es $b$ por la terna $vab$ del par pleno. Por tanto se conoce $b$ antes de muestrear $v$.

En cada cubierta finita y para un $r$-conjunto $A_0$, sea $q_n(A_0)$ la probabilidad de que al añadir un punto uniforme fuera de $A_0$ se obtenga un conjunto de $r+1$ con $M\ge r+1-h$. En las muestras excepcionales, $A_0=(B_0\setminus\{a,b\})\cup\{u\}$ y $C_0=A_0\cup\{v\}=Y\setminus\{a,b\}$ es pleno, es decir, $M(C_0)=r+1$. Excluir además del muestreo un número acotado en función de $r$ de puntos ya usados cambia las probabilidades en $O_r(1/n)$.

Tomamos $\varepsilon=r^{-1/2}$. Las siguientes cotas de los dos casos se entienden como límites superiores en $n$ a $r$ fijo. Para contar los casos con $q_n(A_0)\le\varepsilon$ sumamos sobre las posiciones del par $uv$, revelamos $B_0,u$ y aplicamos la regla anterior para descubrir $a,b$ si es posible. Al integrar $v$ la probabilidad de conseguir $C_0$ pleno es a lo sumo $\varepsilon$ salvo errores que desaparecen en el primer límite. El número esperado de candidatos a $B_0$ con defecto uno o dos es $O(1)$ por $\mathbb E Q=O(1)$. Así la probabilidad de estos casos es $O(\varepsilon)$.

Para $q_n(A_0)>\varepsilon$ añadimos dos puntos independientes $w,z$. Con probabilidad al menos $\varepsilon$ el conjunto $A_0\cup\{w\}$ da un valor alto. En la nueva muestra $C_0\cup\{w,z\}$ los pares $wz$ y $vz$ son entonces altos, por lo que $wz$ no es aislado. Para acotar por arriba esta probabilidad sumamos ahora sobre las posiciones del par pleno $ab$ de la muestra original. Para cada elección fija, $C_0$ es una muestra uniforme de $r+1$ puntos. Podemos olvidar las demás condiciones y pedir solamente que $wz$ sea alto no aislado en $C_0\cup\{w,z\}$. Si $E_>$ denota el caso excepcional con $q_n(A_0)>\varepsilon$, la desigualdad es

$$
 \varepsilon\Pr(E_>)\le
 \sum_{a<b}\Pr\bigl(wz\text{ alto no aislado en }(Y\setminus\{a,b\})\cup\{w,z\}\bigr)+O_r(1/n).
$$

Aquí $ab$ es el único par pleno en la excepción original. No hace falta sumar sobre $v$, pues basta la existencia de otro alto incidente en $z$. Por simetría, al multiplicar por $\binom{r+3}2$ se obtiene la esperanza del número de altos no aislados, que es $O(1/r)$ por el apartado 3. La probabilidad de los casos con $q_n(A_0)>\varepsilon$ es por tanto $O(1/(r\varepsilon))$.

Sumando ambas cotas, los casos excepcionales tienen probabilidad $O(r^{-1/2})$. En consecuencia $\mathbb E Q_*\ge2\mathbb E F-O(r^{-1/2})\ge1-O(r^{-1/2})$. Esto da (12) en la segunda clase de residuos y, por (10) y (2) de la primera nota,

$$
 (1-p)(rp-1)\ge D_{\rm int}+D_{\rm ext}\ge6/r^2-O(r^{-5/2}).
$$

Esto da la estimación con error y en particular (9).

## 6. Por qué hay que remuestrear

Las dos excepciones del apartado 4 existen en muestras aisladas de tamaño $r+3$ para infinitos $r\equiv4\pmod6$. Sea $r=3^k+1$, $k\ge2$. Tomamos como puntos los de $\mathbb F_3^k$ junto a $u,v,a,b$. Sean las ternas de $\mathcal F$ las rectas afines del espacio y todas las ternas que contienen $uv$ o $ab$. Quitamos $uva$ o bien quitamos $uva$ y $uvb$.

Cada pareja del espacio está en una única recta. Cada pareja formada por un punto especial y uno del espacio está en una única terna. Las cuatro parejas cruzadas entre $uv$ y $ab$ tenían grado dos antes de quitar ternas. Al quitar solo $uva$, dos cruzadas conservan grado dos y el defecto de $uv$ es uno. Al quitar además $uvb$, las cuatro tienen grado uno y el defecto de $uv$ es dos. El par $ab$ sigue pleno. En ambos casos todos los grados son positivos, que es exactamente la condición de cubierta en esta muestra. Tenemos así $Q=3$ y $Q=2$ respectivamente. El apartado 5 controla su frecuencia en una cubierta grande.
