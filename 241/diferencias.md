# Erdős 241. Diferencias en clases y error lineal en grupos cíclicos

Nota del 30 de diciembre de 2026. Sea $A$ un conjunto $B_3$ de $k$ elementos, con repeticiones admitidas en las sumas. Los resultados son una restricción de ocupación en intervalos y una mejora del término de error para grupos cíclicos. Queda abierta la cota sin hipótesis en intervalos.

## 1. Clases con tres o más marcas

Sean $A\subseteq[1,N]$, $q$ un entero positivo, $r_i=|A\cap(i+q\mathbb Z)|$, $s=|A\bmod q|$ y $L=\lceil N/q\rceil$. Uniformemente cuando $L$ tiende a infinito,
$$
\sum_{i:r_i\ge3}r_i^2\ll L\exp(-c\log^* L)
\tag{1}
$$
para una constante absoluta $c>0$. Aquí $\log^*$ cuenta iteraciones del logaritmo en base dos hasta bajar a uno. En particular
$$
k\le s+\min(s,L/2)+O(1+L\exp(-c\log^* L)).
\tag{2}
$$
El argumento solo requiere conocer la escala en que viven las diferencias divididas por $q$.

**Prueba.** Por la propiedad $B_3$ también hay unicidad para sumas de dos elementos. Así, cada diferencia positiva tiene una única representación. Sean
$$
D=\{(a-b)/q: a,b\in A,\ a>b,\ a\equiv b\pmod q\}\subseteq [1,L].
$$
Cada solución $x+y=z$ en $D$ procede de un triángulo dentro de una clase. En efecto, los tres pares ordenados de diferencia $qx,qy,-qz$ forman tres arcos dirigidos sin lazos. La suma de sus extremos de salida iguala la de sus extremos de llegada. Por $B_3$, los multiconjuntos de esos extremos son idénticos. Un grafo dirigido equilibrado de tres arcos sin lazos es un ciclo de longitud tres. Por tanto las tres marcas son distintas y congruentes módulo $q$.

Hay exactamente $2\sum_i\binom{r_i}{3}$ soluciones ordenadas. Como $\sum_i\binom{r_i}{2}=|D|\le L$ y $\max r_i\ll L^{1/3}$ por contar las sumas triples dentro de cada clase después de dividir por $q$, su número es $O(L^{4/3})$.

Aplicamos la eliminación aritmética de triángulos en $\mathbb Z/(3L+1)\mathbb Z$ a $D,D,-D$. No hay soluciones modulares adicionales. Por [Fox, teorema 1 y sección 5](https://arxiv.org/pdf/1006.1300), basta eliminar $O(L\exp(-c\log^* L))$ etiquetas de $D$, tomando la unión de las eliminaciones en los tres lugares, para que no quede ninguna solución. Para explicitar la dependencia, se puede usar el grafo tripartito con una copia del grupo de orden $M=3L+1$ en cada parte. Las aristas de las tres partes consecutivas tienen diferencias en $D,D,-D$, respectivamente. Cada solución produce $M$ triángulos disjuntos en aristas para esa solución, por traslación. En total hay $O(M^{7/3})$ triángulos. La cota de Fox para la inversa del umbral es una torre de altura $O(\log(1/\epsilon))$. Con $\epsilon=\exp(-c\log^* M)$ y $c$ suficientemente pequeño, la altura es a lo sumo $\tfrac12\log^*M$ para $M$ grande, y esa torre es $o(M^{2/3})$. Tras borrar $O(\epsilon M^2)$ aristas, se marcan las etiquetas en cada posición que perdieron al menos $M/3$ aristas. Son $O(\epsilon M)$ y alcanzan todas las soluciones.

En cada clase de tamaño $r_i$ las diferencias etiquetan las aristas de un grafo completo. Las etiquetas que quedan forman un grafo sin triángulos, luego por Mantel se han eliminado al menos
$$
\binom{r_i}2-\lfloor r_i^2/4\rfloor\ \ge\ r_i^2/9
\qquad (r_i\ge3).
$$
Para $r_i=3$ hay igualdad y para $r_i\ge4$ basta $r_i^2/4-r_i/2\ge r_i^2/9$. Las etiquetas de todas las clases son distintas. Esto prueba (1).

Las clases de tamaño exactamente dos aportan una etiqueta cada una. Ese conjunto de etiquetas $D_2$ es libre de $x+y=z$ desde el principio, por el argumento del ciclo. Tiene a lo sumo $\lceil L/2\rceil$ elementos, pues si $u=\max D_2$, los conjuntos $D_2$ y $u-D_2$ son disjuntos y están en $[0,u]$. Sumando las marcas de todas las clases se obtiene (2).

**Consecuencia para el intervalo.** Si $q=q(N)$ satisface
$$
q\ge N^{2/3}\exp(c'\log^* N)^{-1}
$$
con $0<c'<c$ suficientemente pequeño, entonces
$$
k\le 2|A\bmod q|+o(N^{1/3}).
\tag{3}
$$
En efecto, para $L\le N^{1/4}$ basta la cota elemental $k-s\le L$. Cuando $L>N^{1/4}$ se tiene $\log^* L\ge\log^*N-O(1)$ y se aplica (2). Así, si $s\le(1/2+o(1))N^{1/3}$ se cumple la cota con constante uno del problema. Para $q$ comparable a $N^{2/3}$, casi todas las marcas, salvo $o(N^{1/3})$, pertenecen a clases de tamaño uno o dos. También se obtiene una mejora de orden en el régimen $q\sim N^{2/3}/\log^* N$, donde (3) permite $s/\sqrt q$ no acotado bajo la condición suficiente indicada. Los [resultados modulares recogidos en aiXiv](https://aixiv.online/problems/erdos-241) dan umbrales de ocupación del orden de $\sqrt q$ cuando $qk/N$ tiende a cero. No se afirma que esos umbrales sean las únicas restricciones anteriores.

**Variante en grupos.** Si $A$ está en un grupo abeliano finito $G$ y $H\le G$ tiene orden $L$, usamos las clases de $G/H$ y todas las diferencias orientadas no nulas pertenecientes a $H$. El argumento del ciclo no necesita un orden. Ahora hay $12\sum_i\binom{r_i}3$ soluciones de $x+y=z$ en esas diferencias, pues cada triángulo admite dos orientaciones y seis asignaciones de sus arcos a $x,y,-z$. Además $\max_i r_i\ll L^{1/3}$. Al eliminar una etiqueta orientada, se retira la arista sin orientar que le corresponde. Se obtiene (1) con las mismas convenciones. Las etiquetas orientadas de las clases dobles forman un conjunto libre de sumas en $H$, por lo que su tamaño no supera $L/2$ al comparar con un trasladado por uno de sus elementos. En particular
$$
|(A-A)\cap H|\le L/2+o(L).
\tag{4}
$$

## 2. La energía de un cociente cuando $2|G|\le k^3$

En esta sección $G$ es abeliano de orden $v$, $H$ un subgrupo de índice $q$, y $r_i$ las ocupaciones del cociente $Q=G/H$. Ponemos
$$
C_s=\sum_{i\in Q}r_i r_{i-s},\quad E=\sum_{s\in Q} C_s^2,\quad
V=C_0-k^2/q.
$$
Si $2v\le k^3$, entonces para $q>1$
$$
\frac q{q-1}V^2\le(2k-1)(k^2/q+V).
\tag{5}
$$
En efecto, separar $s=0$ y aplicar Cauchy al resto da $E\ge k^4/q+qV^2/(q-1)$. Por otro lado, $E$ cuenta las cuádruplas $a+b-c\equiv d\bmod H$. Para un $d$ fijo hay $2k-1$ elecciones de la terna por cada posible valor de $a+b-c$ en $A\cap(d+H)$ que resultan de cancelar $c=a$ o $c=b$. Entre las ternas sin cancelación cada valor aparece a lo sumo dos veces, porque la igualdad de los dos valores da igualdad de sumas de tres términos. Así
$$
E\le 2vk/q+(2k-1)C_0.
$$
Esto demuestra (5). Como las diferencias no nulas son únicas, $|(A-A)\cap H|=1+C_0-k$. Multiplicando por $q$ y resolviendo la cuadrática con $2k$ en lugar de $2k-1$ resulta
$$
q|(A-A)\cap H|
\le k^2-k+q+k\sqrt{(q-1)(q-1+2k)}.
\tag{6}
$$
Para $q=1$ la fórmula es una igualdad.

## 3. Recuento de los parámetros excepcionales

La idea de contar los desplazamientos por parejas de sumas procede de [Latour, sección 3](https://arxiv.org/pdf/2612.20231) y la extensión a conjuntos imperfectos de [Ameztoy, dictamen de 28 de diciembre](https://erdosproblemaday.com/submission/iol4ls). Reproducimos la cuenta distinguiendo el defecto cero del defecto uno.

Escribimos $D=A-A$, $W=2A-A$, $U=G\setminus W$. Por unicidad de las palabras reducidas,
$$
|D|=k^2-k+1,\qquad
|W|=k+k\binom{k}{2}=(k^3-k^2+2k)/2.
$$
Para $t\notin D$, una fila es una pareja de multiconjuntos $P,Q'$ de tamaño dos en $A$ con $\sigma(P)-\sigma(Q')=t$, siendo $\sigma$ la suma. En cada fila los dos soportes son disjuntos. Filas distintas no comparten ninguna marca del lado positivo ni ninguna del negativo, pues cancelar una marca común da una igualdad de sumas de tres términos. En sentido inverso, toda fila con soportes disjuntos tiene desplazamiento fuera de $D$, también por $B_3$.

Sean $m_t$ el número de filas, $f_t$ el número de filas que repiten la marca positiva y $h_t=|\{a\in A:a+t\in U\}|$. Cada marca que no aparece en el lado negativo se cuenta en $h_t$, y recíprocamente, pues $a+t\in W$ equivale a la existencia de una fila con $a$ en ese lado. Resulta
$$
2m_t=k-h_{-t}+f_t=k-h_t+f_{-t}.
$$
Definimos $e_t=f_t+h_t=f_{-t}+h_{-t}$. Sumamos las filas y restamos formalmente una copia de cada marca en ambos lados. Las marcas ausentes en un lado pasan al opuesto y las duplicadas aportan una copia adicional. Así $m_t t\in e_t A-e_t A$, con $0A=\{0\}$. Si $e_t=0$, necesariamente $k$ es par y $(k/2)t=0$. Si $e_t=1$, entonces $k-1\le 2m_t\le k+1$ y $m_t t\in D$.

La suma de los $f_t$ es $k\binom{k}{2}$ eligiendo la marca doble y una pareja con repetición del resto. La suma de los $h_t$ es $k|U|$, pues $t\in D$ implica $A+t\subseteq W$. En consecuencia
$$
\sum_{t\notin D}(2-e_t)=\frac{k-2}{2}(k^3-k+2-2v).
\tag{7}
$$
Para cada entero $m$ con $k-1\le2m\le k+1$ pongamos $q_m=[G:mG]=|\ker(m)|$. Por lo anterior
$$
\frac{k-2}{2}(k^3-k+2-2v)
\le \mathbf1_{2\mid k}\,q_{k/2}
+\sum_{m:\,k-1\le2m\le k+1}q_m|D\cap mG|.
\tag{8}
$$
El primer término se interpreta como cero cuando $k$ es impar. Cada caso $e_t=0$ se cuenta dos veces a la derecha porque $0\in D$. Los términos con $e_t\ge2$ no aportan nada positivo.

## 4. Grupos cíclicos

Sea $k\ge3$. En un grupo cíclico $q_m=\gcd(m,v)\le(k+1)/2$. Para $2v\le k^3$ la cota (6) es a lo sumo $(1+\sqrt5/2)k^2$ por multiplicador, ya que $q_m-1\le k/2$. En el caso par la suma del primer término de (8) y la contribución de $m=k/2$ sigue siendo a lo sumo $(1+\sqrt5/2)k^2$, gracias al término $-k+q_m$ de (6). Por ello para $k\ge3$ se cumple
$$
k^3-2v\le
\begin{cases}
k-2+(2+\sqrt5)k^2/(k-2),&k\text{ par},\\
k-2+(4+2\sqrt5)k^2/(k-2),&k\text{ impar}.
\end{cases}
\tag{9}
$$
Si $2v>k^3$ es automático. En particular $k^3\le 2v+O(k)$, mejorando el error $12k^{3/2}$ del resultado cíclico de Ameztoy para $k\ge6$. El argumento usa de forma esencial que el núcleo del multiplicador tiene orden $O(k)$, condición que también basta en grupos no cíclicos.

### Refinamiento para $k$ grande

Seguimos bajo la hipótesis $2v\le k^3$. Se puede retener que los valores de la forma $2a-b$ con $a\ne b$ solo contribuyen una vez al recuento de ternas reducidas. Sea
$$
T=\sum_{i\in Q} r_i(r*r)_{2i}
$$
con convolución en el cociente cíclico. Al contar con peso $r_i$, las ternas simples restan $T-C_0$ a la cota de energía, de modo que
$$
E\le 2vk/q+2k C_0-T.
$$
Para $q\le(k+1)/2$, (5) da $C_0\ll k^2/q$ y $E-k^4/q\ll k^3/q$. Además
$$
|T-k^3/q|\le\sqrt{2 C_0(E-k^4/q)}\ll k^{5/2}/q,
$$
pues el mapa $i\mapsto2i$ tiene fibras de tamaño a lo sumo dos y $\sum_s(r*r)_s^2=E$. Resolviendo como en (6), ahora con esta mejora, obtenemos
$$
q|D\cap H|
\le k^2-k+q+k\sqrt{(q-1)(q-1+k+O(\sqrt k))}.
\tag{10}
$$
Para $q=1$ se mantiene directamente. Definamos $d=k^3-2v$. Si $d\le k$ no hay nada que mejorar. Si $d>k$, entonces $2q_m\mid d-k$, porque $2q_m\mid k^3-k$ y $q_m\mid v$. Cuando $k$ es impar los dos $q_m$ son coprimos, y su producto divide $d-k=O(k)$ por (9). Por tanto el menor es $O(\sqrt k)$ y en (10) su contribución es a lo sumo $(1+o(1))k^2$.

Sea $q$ el índice mayor o el único. Es de la forma $(k+\delta)/(2j)$ con $j\ge1$ entero y $\delta=0$ para $k$ par o $\delta=\pm1$ para $k$ impar. Por (8) y (10),
$$
\frac{d-k}{k}\le
2+2\mathbf1_{2\nmid k}+2\sqrt{\frac1{2j}\left(1+\frac1{2j}\right)}+o(1).
$$
Cuando $j\ge3$ el último radical con su factor dos vale a lo sumo $\sqrt7/3<1$. Si $j=1$ vale $\sqrt3<2$ y $(d-k)/(k+\delta)$ es entero. Si $j=2$ vale $\sqrt5/2<3/2$ y $(d-k)/(k+\delta)$ es múltiplo de $1/2$. En los tres casos se sigue para todo $k$ suficientemente grande
$$
k^3-2v\le
\begin{cases}
4k,& k\text{ par},\\
6k+5,& k\text{ impar}.
\end{cases}
$$

## 5. Grupos de núcleo más grande

Si $|mG|$ tiende a infinito para cada uno de los multiplicadores pertinentes, la combinación de (4) y (8) da
$$
k^3-2v\le (1/2+o(1))k^2 .
$$
En efecto, de nuevo basta el caso $2v\le k^3$. Entonces $v\sim k^3/2$ por el recuento de $W$. El núcleo, en el caso par, tiene orden $o(v)$. En el caso impar los dos índices son coprimos porque los multiplicadores lo son y cada núcleo tiene orden con factores primos que dividen al correspondiente multiplicador. El menor índice es a lo sumo $\sqrt v$ y su término en (8) es $O(k^2+k\sqrt v)=o(v)$ por (6). El único término restante en ambos casos es a lo sumo $(1/2+o(1))v$ por (4). Esto da la cota anunciada, frente a la cota elemental $k^3-2v\le k^2-2k$.

La estimación cíclica no mejora por sí sola el término principal del problema de intervalos. Para trasladar sin pérdida de unicidad un conjunto de $[1,N]$ a un grupo cíclico por reducción directa se dispone del módulo $3N-2$, demasiado grande para obtener la constante uno.
