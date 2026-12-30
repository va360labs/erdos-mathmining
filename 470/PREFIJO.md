# Un prefijo casi perfecto sin hipótesis de tamaño

Sea $N$ un entero extraño. Es decir, $\sigma(N)>2N$ y ninguna suma de divisores propios distintos vale $N$. Escribimos $P$ para su menor factor primo, $I(v)=\sigma(v)/v$, $S(v)=\sigma(v)-v$ y $E(v)=\sigma(v)-2v$. Un prefijo toma las potencias exactas de los primeros primos de $N$, en orden creciente. Todos los logaritmos son naturales.

**Teorema 1.** Para $P$ suficientemente grande existe un prefijo $m$ con $\log m\ge(1-o(1))P^2$ tal que, para $F(t)=\exp((\log t)^{1/10})$,

$$
 0<|E(m)|\le F(m)^4,\qquad
 0\le \log I(N/m)\le F(m)^4/m.
 \tag{1}
$$

Si $m<N$, su siguiente primo supera $m/(4F(m))$. En particular

$$
 \log\gcd(m,\sigma(m))\le4(\log m)^{1/10},
 \qquad 0<I(N)-2\le 6 F(m)^4/m.
 \tag{2}
$$

No hay límite sobre los exponentes, el número de primos ni el mayor primo. El prefijo puede ser deficiente. El exponente $1/10$ se puede sustituir por cualquier constante fija en $(0,1)$, variando el umbral.

El punto de partida es el [descenso de Regnier, Run 237](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/run237.md), que da $|E(m)|<60m^{0.668}$ en un prefijo y permite que cambie el extremo perdido al reiniciar. Su [Run 232](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/bound232.md) establece $I(N)-2<\exp(-P^2/500000)$ desde un umbral explícito. El antecedente más próximo es su [Run 245 sobre un divisor maximal](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/squarefree245.md). Allí el subproducto puede omitir primos intermedios. Para $H=\log m\le P^3$ su defecto polinómico en $H$ es más fuerte. Usamos sus bloques densos y su recuperación por complementos. La variante aquí exige siempre un prefijo y permite el mismo control $\exp(O(H^{1/10}))$ incluso si $H>P^3$. Para ello conservamos los primos intermedios y tratamos los bloques de densidad menor mediante parejas de capas completas. Se aprovechan las **diferencias** entre los primos incluso si los primos mismos exceden la suma de todos los pesos anteriores. Los umbrales de esta nota son asintóticos.

## 1. Intervalos de sumas

Para un conjunto de pesos enteros positivos con suma $A$, llamamos ventana de radio entero $B\ge1$ a la cobertura por sumas de subconjuntos de todo el intervalo entero $[B,A-B]$, que exigimos no vacío. La amplitud es $A-2B$. El hueco entre sumas consecutivas es a lo sumo $B$, al disponer también de $0$ y $A$. Cualquier peso de tamaño a lo sumo la amplitud más uno se puede añadir conservando el radio. Lo mismo vale para una familia disjunta si los huecos de sus sumas son a lo sumo esa cantidad, pues las traslaciones del intervalo se solapan o son adyacentes. La amplitud aumenta en la suma de los pesos añadidos.

En un divisor $v$ de $N$ usamos como pesos los divisores propios positivos de $v$. Una representación de $v$ se escalaría a una de $N$, así que $E(v)\ne0$. Si existe una ventana de radio $B\le v$, se cumple $E(v)<B$. De lo contrario el intervalo contendría $E(v)=S(v)-v$, y el complemento sumaría $v$.

Si $S(v)\ge v/2$, $B\le v/8$ y $p$ es un primo nuevo con $5\le p\le v/(4B)$, se conserva la ventana al pasar a $vp^a$ para cualquier $a\ge1$. En efecto, se añaden las capas de divisores propios de $v$ multiplicados por $p^j$, para $1\le j\le a$. Antes de cada una hay amplitud al menos $p^{j-1}(S(v)-2B)\ge p^j B$, que paga sus huecos. Los pesos restantes $vp^j$, $0\le j<a$, caben porque ya hay amplitud al menos $p^a v/4$.

## 2. Bloques densos y cortes

Incluimos los detalles de una versión asintótica del argumento de [Regnier, Run 234](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/eight234.md). Supongamos que todos los primos de $v$ son menores que $2X$ y que $h\ge X^{4/5}$ de ellos pertenecen a $[X,2X)$. Tomamos $X$ suficientemente grande. Se puede obtener una ventana para todos los divisores propios de $v$ con radio $L\le X^3$, o bien llegar a un primer peso que no cabe, $v/u$ con

$$
 1<u<\sqrt X,\qquad
 \sum_{d\mid v,\ d>u}1/d\le A/v<2/u,
 \tag{3}
$$

donde $A$ es la suma de los pesos ya utilizados. La ventana parcial en ese momento sigue teniendo radio $L$.

**Construcción inicial.** Reservamos un primo $b$ del bloque. En los demás hacemos parejas disjuntas consecutivas. Como sus diferencias suman a lo sumo $X$, hay $\gg X^{4/5}$ de diferencia $O(X^{1/5})$. Alguna diferencia $d\ll X^{1/5}$ se repite $\gg X^{3/5}$ veces. Elegimos $\lceil X^{1/2}\rceil$ de esas parejas. Escoger un miembro de cada una produce una progresión de paso $d$ y amplitud $W=d\lceil X^{1/2}\rceil$.

Mientras $W<4dX$, ponemos $H=\min(W,X)$ y agrupamos los primos libres por residuo módulo $d$ y por intervalos de longitud $H$. Quedando al menos $h/2$ primos, uno de los $O(dX/H)$ grupos tiene $\gg H/(dX^{1/5})$ miembros. Esta cantidad tiende a infinito desde el inicio. La diferencia entre los extremos es múltiplo de $d$, a lo sumo $W$ y al menos una constante positiva por $H/X^{1/5}$, por el espaciado dentro de la clase. Usamos esa pareja para prolongar la progresión en dicha diferencia. Hasta $W\ge X$ bastan $O(X^{1/5}\log X)$ pasos de crecimiento multiplicativo. Después bastan $O(dX^{1/5})$ pasos. El consumo total es $o(h)$, lo que valida la reserva.

Si la progresión empieza en $a$, los pesos emparejados suman $2a+W$. Tomamos $d-1$ primos libres de suma $J\le 2dX$. Sus sumas cubren todos los residuos módulo $d$, pues cada primo genera el grupo aditivo y unir un conjunto propio no vacío a su traslado por un generador aumenta su tamaño. Se cubre por tanto $[a+J,a+W]$, de amplitud al menos $2dX$. Se añaden los demás primos salvo $b$. La pérdida en cada extremo es $a+J=o(hX)$ y la amplitud es al menos la mitad de la masa para $X$ grande. Añadimos una copia disjunta de todos esos primos multiplicada por $b$, usando el intervalo central de cada familia. La amplitud original excede $b$, así que se obtiene una ventana de radio $L=(1+b)(a+J)\le X^3$ para el conjunto combinado, con amplitud superior a $4X^2$ y al menos la mitad de su masa. Todos los pesos son divisores propios.

**Continuación.** Añadimos los divisores propios restantes en orden creciente. La amplitud sigue siendo al menos la mitad de la masa ya usada. Un peso $z\ge4X^2$ con $u=v/z\ge X$ tiene suficientes divisores de $v$ menores que él, como se ve por intercambio.

* Si faltan en $z$ al menos $h/2$ primos del bloque, multiplicamos factores de $z$ hasta el primer producto $t\ge4X^2$. Así $t<8X^3$. Sustituimos $t$ por dos primos distintos del bloque que no dividen a $z$. Cada nuevo divisor es menor que $z$ y al menos $z/(8X)$.
* Si están presentes al menos $h/2$, tomamos en $u$ el primer producto $t\ge X$, de modo que $t<2X^2$. Si $t<X^2$, sustituimos dos primos presentes distintos por $t$. En caso contrario sustituimos tres. Los nuevos divisores dividen a $v$ porque $t\mid u$, son menores que $z$ y valen al menos $z/(8X)$.

En ambos casos se obtienen $\gg h^2$ divisores distintos y anteriores, que suman más de $2z$ pues $h^2/X$ tiende a infinito. Cada uno cuenta una sola vez, incluidos los usados al inicio. Por tanto el primer fallo requiere $1<u<X$. Los $h$ pesos $v/p$ para primos del bloque ya se han usado. Se cumple

$$
 vh/(2X)\le A<v/u+2L.
$$

Como $v\ge X^h$, resulta $u<3X/h<\sqrt X$, y $A/v<2/u$. Todo complemento de un divisor superior a $u$ ha entrado ya, lo que prueba (3).

## 3. Existencia de un primer prefijo

En la rejilla $X=P\,2^j$, $j\ge0$, tomemos el último bloque con $h\ge X^{4/5}$ y descartemos las potencias de los primos desde $2X$ en adelante. Si no queda bloque así, se descarta todo. El coste total de estas eliminaciones de bloques poco densos, medido en $\log I$, es $O(P^{-1/5})$. En efecto, cada intervalo descartado se cobra a lo sumo una vez y cada primo cuesta a lo sumo $2/p$.

En el prefijo retenido $v$ aplicamos la sección 2. En caso de fallo retenemos solo las potencias de primos hasta $u$ y repetimos. El coste en $\log I$ de ese corte es menor que $2/u$ por (3), pues $I(v)=\sum_{d\mid v}1/d$ y todo divisor perdido supera $u$. Los $u$ sucesivos son al menos $P$ y cada uno es menor que la raíz del anterior. El coste de los cortes es $O(1/P)$, sumando en orden inverso. El proceso termina porque cada descarte no vacío o corte reduce el soporte y una ventana detiene la búsqueda. No se puede acabar en 1, pues $\log I(N)>\log 2$ y el coste total tiende a cero.

Obtenemos un prefijo $v$ con $I(v)\ge 2\exp(-O(P^{-1/5}))$ y ventana de radio $L\le X^3\le F(v)$, por $v\ge X^{X^{4/5}}$. Además

$$
 \log v\ge(1-o(1))P^2.
 \tag{4}
$$

En efecto, para cualquier $0<c<1$ fijo, si $\log v<cP^2$ entonces sus primos distintos no pueden ser más numerosos que los primos de $[P,c'P^2]$ para $c<c'<1$ fijo, por el teorema de los números primos aplicado a la suma de logaritmos. El índice se maximiza como cota superior tomando los primos más pequeños y saturando los exponentes. El producto de Mertens con error $o(1/\log P)$ da

$$
 I(v)\le\prod_{P\le p\le c'P^2}(1-1/p)^{-1}
 =2+\frac{\log c'}{\log P}+o(1/\log P),
$$

contradicción. Aquí y en lo que sigue basta la forma clásica del teorema de los números primos con error $O(x/\log^3 x)$ para la suma de logaritmos, por sumación parcial.

## 4. Capas emparejadas

Sea $m$ el prefijo más largo que prolonga al de la sección 3, permitiendo ese mismo prefijo, y tiene ventana de radio $B\le F=F(m)$. Se cumple $S=S(m)\ge m/2$ y $S< m+B$ por la sección 1. Si existe un primo siguiente $q$, la misma sección da $q>m/(4F)$.

En la rejilla $X=q\,2^j$, $j\ge0$, ningún bloque con $X\le m^6$ puede tener

$$
 h\ge F^2(1+X/m)
 \tag{5}
$$

primos de $N$. Supongamos lo contrario. Sea $mz$ el prefijo con todos los primos menores que $2X$. Se tiene $z\ge X^h$ y $(m,z)=1$. Denotemos por $D$ los divisores propios de $m$. Usaremos primero las capas $tD$ para $t\mid z$, que son disjuntas, y al final los divisores $mt$ con $t\mid z$, $t<z$.

Reservemos exactamente $\lceil h/2\rceil$ primos del bloque. Con los otros hacemos parejas consecutivas disjuntas. Al menos $h/10$ parejas tienen diferencia $g\le 16X/h$ para $m$ grande, ya que las diferencias suman a lo sumo $X$. Para una de ellas $p,p+g$, usamos simultáneamente ambas capas. Se alcanzan las sumas

$$
 p(S-a)+(p+g)a=pS+ga,\qquad B\le a\le S-B.
$$

La progresión está centrada en la mitad del total de las dos capas. Cada extremo pierde $pS+gB$ y la amplitud aportada es $g(S-2B)$. Su paso satisface $g\le16m/F^2<S-2B$. Empezando por la capa $D$, podemos por ello combinar todas las parejas elegidas mediante intervalos solapados, siempre centrados. La amplitud alcanza al menos

$$
 (S-2B)h/10\ge mh/30>2XB.
$$

El radio entero $L$ de la ventana así obtenida es a lo sumo la suma de los pesos usados, de orden $O(mXh)$. Puede ser bastante mayor que el radio antiguo. Como $X\le m^6$, $h\le 2X$ y $\log(mz)\ge h\log X\ge F^2\log X$, se tiene $L\le F(mz)$. En efecto, $\log L\le13\log m+O(1)$ mientras que $\log F(mz)\ge (F^2\log X)^{1/10}$ y $\log X\ge(1-o(1))\log m$.

Añadimos las demás capas $tD$ con $t\le2X$ sin repetir las anteriores. Sus huecos son a lo sumo $2XB$. En particular los primos reservados aportan amplitud al menos $hmX/4$. En adelante la amplitud es al menos $1/20$ de la masa usada, ya que al terminar esta etapa la pérdida $2L$ es a lo sumo $(1+2Xh)S$ y la aportación reservada es al menos $hXS/2$.

Para un divisor $t>2X$ de $z$, en orden creciente, tenemos

$$
 \sum_{r\mid z,\ r<t}r\ \ge\ ht/(8X).
 \tag{6}
$$

Si al menos la mitad de los primos del bloque dividen a $t$, dividimos por cada uno. Si faltan al menos la mitad, multiplicamos factores de $t$ hasta alcanzar por primera vez $2X$, con producto menor que $4X^2$. Lo sustituimos por un primo del bloque ausente de $t$. Cada nuevo divisor vale al menos $t/(4X)$ y es menor que $t$. Así se prueba (6), incluso con factores repetidos y primos intermedios anteriores al bloque.

La amplitud previa es al menos $Sht/(160X)>tB$ por (5), suficiente para añadir $tD$. Al terminar, la amplitud es al menos $Sz/20\ge mz/40$. Todos los pesos restantes $mt$ caben por $t\le z/q$ y $q>40$. Esto da la ventana para $mz$ y contradice la maximalidad, probando la exclusión de (5).

## 5. Cola sin límite superior

En la misma rejilla de la sección 4, los intervalos con $X\le m^6$ cuestan juntos en $\log I$

$$
 \ll\sum_X F^2(1/X+1/m)\ll F^2(1/q+(\log m)/m)\ll F^3/m.
 \tag{7}
$$

Queda tratar los bloques con $X>m^6$. Repetimos el descenso de la sección 3 solo sobre estos bloques, partiendo de $N$. Los descartes de bloques poco densos cuestan en total $O(m^{-6/5})$. Cada bloque denso retenido da un prefijo $v=mz$ con $z\ge X^{X^{4/5}}$. Una ventana completa de la sección 2 tendría $L\le F(v)$, imposible por maximalidad. En un corte (3) con $u\ge q$ seguimos como antes. La suma de los costes de esos cortes es $O(1/q)$.

Si hay fallo con $u<q$, usamos la recuperación de Regnier. Todos los pesos ajenos a la capa $zD$ han entrado ya, pues sus complementos tienen un primo de $z$. Su masa es $K=\sigma(m)(\sigma(z)-z)$. Sea $J$ la masa de los pesos de $zD$ que también han entrado. La parte restante de $zD$ tiene huecos a lo sumo $zB+J$. En efecto, dadas dos sumas consecutivas $a<b$ de la parte restante, la suma inmediatamente anterior a $b$ en la capa completa es al menos $b-zB$. Al quitar los pesos ya utilizados queda una suma menor que $b$ y al menos $b-zB-J$, lo que obliga a $a\ge b-zB-J$.

Si $K\ge 2zB$, como $2L<z$ la amplitud disponible $K+J-2L$ permite añadir toda la parte restante conservando $L$, de nuevo imposible. Por tanto $I(z)-1<2B/\sigma(m)$ y se puede descartar de una vez todo lo que queda después de $m$ con coste $O(F/m)$. Si no aparece este caso, al acabarse los bloques altos solo queda aplicar (7) al tramo bajo que sobreviva. Esto demuestra

$$
 \log I(N/m)\ll F^3/m.
$$

Por abundancia, $I(m)>2\exp(-\log I(N/m))$, luego $2m-\sigma(m)\ll F^3$ cuando ese entero es positivo. Cuando es negativo usamos $E(m)<B$. La igualdad está excluida. Estas cotas implican (1) y (2) pues $F$ tiende a infinito y el máximo común divisor divide a $E(m)$. Si $m=N$, las mismas conclusiones se obtienen directamente de la ventana. Esto termina la prueba.
