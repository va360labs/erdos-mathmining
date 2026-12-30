# Por qué una familia de restricciones de cifras no alcanza el nuevo calibre factorial

Apéndice a [Dilataciones excepcionales](ESCALAS.md). La prueba principal produce compactos de medida casi plena con pocas dilataciones admisibles. Aquí se muestra que para la sucesión factorial una familia amplia de construcciones mediante cifras obliga a tener muchas dilataciones, medidas con un mismo calibre de la prueba principal.

## 1. Resultado

Sean $d_n(z)=\lfloor n!z\rfloor\bmod n$ para $z\in[0,1)$, $n\ge2$. Estas son las cifras de la expansión factorial $z=\sum_{n\ge2}d_n(z)/n!$, con la convención terminante en las ambigüedades. En la posición $n$ y para cada prefijo $(d_2,\ldots,d_{n-1})$ se elige un conjunto arbitrario de a lo sumo $r_n$ cifras prohibidas entre $0,\ldots,n-1$. Sea $F$ el conjunto de números que respetan todos los vetos. Supongamos $F\ne\varnothing$ y, para algún $0<\delta\le1$,

$$
 \sum_{n\ge2} r_n/n<\infty,\qquad
 r_n/n\le n^{-\delta}\quad\text{para }n\text{ grande}. \tag{1}
$$

Para $A=\{1/k!:k\ge1\}$ sea $D_F(A)$ el conjunto de $t\ne0$ con $x+tA\subset F$ para algún $x$. Para toda constante $a>0$ consideremos el calibre

$$
 h_a(v)=v\exp(a S/\ln S),\qquad S=\ln(1/v)
$$

cerca de cero, prolongado por una constante. **Para todo entero $N$ suficientemente grande** se cumple

$$
 \mathcal H^{h_a}\big(D_F(A)\cap[1/(4N!),1/(2N!)]\big)=\infty . \tag{2}
$$

La conclusión (2) vale incluso si solo contamos las dilataciones que admiten un centro en $F$. Aquí $\Psi_{h_a}(S)\sim aS/\ln S$, dentro del régimen factorial de la nota principal. En particular tampoco un compacto que contenga tal $F$ puede dar la conclusión de la nota principal para $h_a$. El régimen (1) incluye, por ejemplo, un veto de una sola cifra en cada posición cuadrada grande, elegida libremente según **todo** el prefijo, sin vetos en el resto. La medida del ejemplo es positiva por el producto de las proporciones admisibles.

Una condición sobre el peor prefijo en cada posición es esencial para el argumento. No se afirma que cualquier conjunto de medida positiva contenga un subconjunto no vacío de este tipo.

## 2. Intercalar las cifras con las decisiones sobre la dilatación

Desde ahora escribimos $\log$ en base dos. Tomamos $N$ grande y

$$
 \lambda=\frac1{4N!},\qquad t=\lambda(1+u),\quad 0\le u\le1,\qquad
 J_n=\lfloor n^{\delta/2}\rfloor,\quad \beta=\delta/4.
$$

Fijamos para $x$ un prefijo hasta $N-1$ de algún elemento de $F$. Para $n\ge N$ elegiremos $d_n(x)<n/2$. Así $\{n!x\}\le 1/2+1/(n+1)<3/4$ para $n\ge N-1$. Como $(N-1)!t\le1/(2N)$, todos los $x+t/k!$ están en $[0,1)$ y conservan el prefijo inicial.

En el árbol de intervalos diádicos cerrados de $u$ asignamos una cifra $d_n(x)$ a cada nodo del nivel $J_n$. Cada elección se mantiene en toda la descendencia. Procedemos por orden creciente de $n$, incluso si hay empates de nivel. Un extremo diádico puede tener dos ramas, de las que bastará una.

En unidades de la posición $n$, el desplazamiento del punto $k$ es $R(1+u)$, con $R=R_{n,k}=\lambda n!/k!$. La suma que determina el nuevo prefijo hasta $n$ es

$$
 \lfloor n!x\rfloor+\lfloor\{n!x\}+R(1+u)\rfloor .
$$

Si $R<1/8$ este prefijo queda intacto. Si la variación de $R(1+u)$ en un intervalo es a lo sumo uno, incluso dejando variar $\{n!x\}$ en $[0,1]$ hay a lo sumo tres incrementos enteros posibles. Para cada incremento, al variar la cifra $d_n(x)$ con su prefijo anterior fijado se permutan las cifras módulo $n$ y resultan a lo sumo dos prefijos desplazados hasta $n-1$. Por tanto a lo sumo $6r_n$ elecciones de cifra pueden infringir algún veto en $n$ para ese $k$ en ese intervalo. Si el cálculo con colas artificiales sale del intervalo unidad, prolongamos allí los vetos por el conjunto vacío.

En cada nodo de nivel $J_n$ descartamos los vetos para $x$ y las opciones anteriores para cada $k$ con $1/8\le R\le2^{J_n}$. Son a lo sumo $J_n+4$ índices por el cociente mínimo dos entre desplazamientos sucesivos. Quedan al menos $n/3$ cifras posibles de la mitad inferior, pues $(J_n+4)r_n=o(n)$.

Cada par $(n,k)$ con $n\ge N$ y $R>2^{J_n}$ queda pendiente para el nivel

$$
 i=i(n,k)=\lceil\log R\rceil>J_n.
$$

Allí marcamos cada nodo donde pueda infringirse el veto en $n$ para ese par, con las cifras ya elegidas hasta $n$, cualquier $u$ del intervalo cerrado y cualquier cola en $[0,1]$ en unidades de $1/n!$. Son finitos los pares de cada nivel porque $J_n<i$. La construcción de cifras se hace en todos los nodos, incluso los marcados.

## 3. Cotas condicionales de las marcas

Escribimos $d=\lceil\log n\rceil$, $j=\max(J_n,i-d)$. Afirmamos que se puede elegir la cifra entre las posibilidades de la sección 2 de forma que, para cada par pendiente, en **cada** nodo de nivel $j$ la fracción de descendientes de nivel $i$ marcados por ese par sea a lo sumo

$$
 w_{n,k}=C_\delta\frac{r_n}n
 \begin{cases}
 1 & k\ge n^\beta,\\
 (1+\log n)^2 & k<n^\beta .
 \end{cases} \tag{3}
$$

En efecto, si $i-J_n\ge d$, en un nodo de nivel $i-d$ la variación de $R(1+u)$ está entre $n/2$ y $2n$. Los posibles prefijos desplazados hasta $n$ están en a lo sumo cinco bloques de $n$ enteros consecutivos alineados con los múltiplos de $n$. En cada bloque hay a lo sumo $r_n$ valores prohibidos. Para cada valor, al incluir todas las colas, el tramo de $R(1+u)$ que puede producirlo tiene longitud a lo sumo dos. Toca a lo sumo seis celdas de nivel $i$ porque la variación en cada una es mayor que $1/2$. La fracción es a lo sumo $30r_n/n$ para cualquier elección de cifra.

En los casos $0<i-J_n<d$, promediamos en un nodo de nivel $J_n$ sobre las al menos $n/3$ cifras posibles. En cada descendiente de nivel $i$ la variación es a lo sumo uno. Por la sección 2, la media de la fracción marcada por cada par es a lo sumo $18r_n/n$. Hay a lo sumo $d$ de estos pares para el mismo $n$, de los cuales a lo sumo $1+2/\beta$ tienen $k\ge n^\beta$ por el espaciado de sus logaritmos. Para $r_n>0$ la media de la suma de las fracciones divididas por sus respectivos límites (3) es a lo sumo

$$
 \frac{18}{C_\delta}\left(1+2/\beta+\frac{d}{(1+\log n)^2}\right)<1
$$

con $C_\delta=200(1+2/\beta)$. Existe una cifra para la que se cumplen simultáneamente todas las cotas. Si $r_n=0$ no hay marcas.

## 4. Peso en niveles contiguos y peso acumulado

Sea $A_i$ la suma de los $w_{n,k}$ de los pares pendientes en el nivel $i$. Demostraremos dos hechos. Primero, para cada par pendiente en ese nivel,

$$
 \sum_{q=\max(1,i-\lceil\log n\rceil)}^i A_q\le 1/8 \tag{4}
$$

si $N$ es suficientemente grande, uniformemente en $i$. Segundo, para cada tal $N$ fijo,

$$
 \sum_{q\le i} A_q=o(i/\log i)\qquad(i\longrightarrow\infty). \tag{5}
$$

Para (4), pongamos $D=\lceil\log n\rceil$. De $i>J_n$ resulta $D=O_\delta(\log i)$ e $i-D-1>i/2$ para $N$ grande. Todo par $(m,l)$ que contribuya cumple

$$
 i-D-1<\log(\lambda m!/l!)\le i .
$$

Luego $m\log m\ge i/2$ y $\log m\ge(\log i)/2$ para $i$ grande. Para un mismo $m$ los logaritmos correspondientes a $l\ge m^\beta$ están separados por al menos $\beta\log m$. Hay $O_\delta(1)$ de ellos en la ventana. Su peso total se acota por $O_\delta(\sum_{m\ge N}r_m/m)=o(1)$ cuando crece $N$.

Para $l<m^\beta$ sea $m_0$ el menor entero con $\log(\lambda m_0!)>i-D-1$. Se cumple $m_0\ge N$. Cada índice de este tipo tiene $m\ge m_0$ y

$$
 \log(m!/m_0!)\le D+1+m^\beta\log m.
$$

El lado derecho es $o(m\log m)$ uniformemente, de modo que $m<2m_0$ para $N$ grande, pues en caso contrario bastarían los últimos $\lfloor m/2\rfloor$ factores para contradecirlo. Usando ahora que el lado izquierdo es al menos $(m-m_0)\log m_0$ obtenemos $m-m_0=O_\delta(m_0^\beta)$. Por cada uno de esos $m$ hay a lo sumo $D+1=O_\delta(\log m_0)$ pares. Por (1) y (3) su peso es $O_\delta(m_0^{\beta-\delta}(1+\log m_0)^3)=o(1)$. Esto prueba (4).

Para (5), entre los $k\ge n^\beta$ el número de pares pendientes de un mismo $n$ hasta el nivel $i$ es a lo sumo $\min(n,1+i/(\beta\log n))$, pues $R>1$ implica $k<n$. Esta cota es $O_\delta(i/\log i)$ uniformemente en $n$, separando $n<\sqrt i$ del resto. Para $n$ fijo es $O(n)$. Dividiendo por $i/\log i$ y aplicando convergencia dominada a la serie de (1) vemos que su contribución es $o(i/\log i)$.

Si $k<n^\beta$ y el par contribuye, entonces $\log(n!)-n^\beta\log n\le i-\log\lambda$, lo que obliga a $n=O_N(i/\log i)$. Cada $n$ de esta clase aporta a lo sumo $C_\delta n^{\beta-\delta}(1+\log n)^2=o(1)$ al crecer $n$. La suma es $o(i/\log i)$ por promediado. Queda probado (5).

## 5. Ramas supervivientes frente a una cubierta arbitraria

Pongamos $P_0=1$, $P_i=\prod_{q=1}^i(1-2A_q)$. La cota (4) da $A_i\le1/8$ en todos los niveles, incluidos los vacíos. Por (5),

$$
 1/P_i=\exp(o(i/\log i)).
$$

Admitamos marcas adicionales que afectan a una fracción $\mu_i$ de todas las celdas de nivel $i$. Si

$$
 \sum_{i\ge1}\mu_i/P_i<1/4, \tag{6}
$$

queda una rama infinita sin marcas. En efecto, mantenemos tras cada nivel masa total

$$
 v_i=P_i\left(1-\sum_{q=1}^i\mu_q/P_q\right),\qquad v_0=1.
$$

Cada nodo reparte su masa por mitades entre sus dos hijos. Se eliminan los marcados y se permite reducir proporcionalmente la masa restante. En el nodo de nivel $j$ de (3), ningún descendiente de nivel $i$ puede tener antes de la poda más de $2^{j-i}$ veces la masa conservada en ese nodo. Así un par $(n,k)$ de nivel $i$ elimina a lo sumo $w_{n,k}v_j$ en todo el árbol. Por (4) y (6),

$$
 \frac{v_j}{v_{i-1}}\le (4/3)^2<2.
$$

Las marcas de los pares eliminan a lo sumo $2A_i v_{i-1}$. Las adicionales eliminan a lo sumo $\mu_i$, pues cada peso está acotado por $2^{-i}$. Queda masa al menos $(1-2A_i)v_{i-1}-\mu_i=v_i$, lo que permite la reducción prometida. La ramificación finita garantiza la rama infinita.

Los intervalos cerrados de la rama dan un punto común $u$ y las cifras elegidas dan un $x$ sin cola maximal. Todos los vetos se cumplen para $x$ y para todos los $x+\lambda(1+u)/k!$ por las decisiones tempranas o la ausencia de marcas. Para terminar, podemos sustituir los conjuntos no vacíos de una cubierta de Hausdorff por sus intervalos cerrados envolventes. Si se admiten conjuntos de diámetro cero, sustituimos el de orden $l$ entre ellos por un intervalo de diámetro positivo bajo el mismo tope y coste a lo sumo $2^{-l}$, lo que añade como máximo uno al coste total. Consideremos una cubierta numerable de las dilataciones de (2) por intervalos de diámetros positivos $s$ pequeños. Cada intervalo, pasado a la coordenada $u$, tiene longitud $s/\lambda$. Elegimos $i$ con $2^{-i-1}<s/\lambda\le2^{-i}$ y marcamos en ese nivel las a lo sumo tres celdas cerradas que toca. El coste en (6) por intervalo es a lo sumo

$$
 3\cdot 2^{-i}/P_i\le(6s/\lambda)\exp(o(i/\log i))=o(h_a(s)),
$$

para $N$ y $a$ fijos, porque $\ln(1/s)=i\ln 2+O_N(1)$. Si existieran cubiertas de diámetros tendentes a cero y coste total acotado para $h_a$, la suma de (6) sería menor que $1/4$ para una de ellas. La rama resultante daría una dilatación fuera de la cubierta. Esto prueba (2).
