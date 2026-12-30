# Erdős 159. Una barrera en la construcción por celdas y rectas

Nota de 30 de diciembre de 2026. El [preprint de Mubayi y Verstraëte, §§2–3 y 11](https://hexagonmath.org/pdf/2612.11300v1) anuncia $R(C_4,K_t)\ge t^{5/3-o(1)}$ mediante una construcción de $N=Q^2r^3$ vértices, con $Q=r/5$. Aquí se prueba una cota en la otra dirección para esa familia. El argumento es determinista y también sirve al tomar muestras arbitrarias de al menos $5\sqrt N$ vértices. El problema general queda abierto.

## 1. Enunciado

Sea $G$ un grafo sin $C_4$ con los siguientes datos, donde $r\ge2$ y $d\ge1$.

* Los vértices se dividen en celdas, subdivididas en fibras de tamaño a lo sumo $r$. Cada vértice tiene vecinos en a lo sumo $r$ fibras distintas de la propia dentro de su celda.
* Hay rectas de celdas. Dos rectas diferentes coinciden a lo sumo en una celda y cada celda está en a lo sumo $d$ rectas. Toda arista exterior, es decir, entre celdas distintas, está sobre una recta.
* Las aristas exteriores sobre cada recta forman un grafo bipartito. En cualquier conjunto de $M$ vértices sobre esa recta el número de dichas aristas es a lo sumo $(rM+M^2/r^2)/2$.

Entonces para todo subgrafo $H$ de $n\ge1$ vértices,

$$
\alpha(H)\gg \frac{n\log(2+r)}{D},
\qquad D=d\left(r+\sqrt{n/r}\right).
\tag{1}
$$

Se entiende la cota con una constante absoluta. En particular, si $r^{5/2}\le n\le r^5$,

$$
\alpha(H)\gg \frac{n^{3/5}\log n}{d}.
\tag{2}
$$

En el preprint $d=3\lceil(\log r)^3\rceil$. Por tanto, para estas muestras, $\alpha(H)\gg n^{3/5}/(\log n)^2$. Con ese valor de $d$, o más generalmente con $d=n^{o(1)}$, el exponente $5/3$ no se puede mejorar dentro de estas hipótesis y este rango mediante la elección de las aristas, de los parámetros aleatorios, del grafo recursivo dentro de las fibras ni de un subconjunto adversario de vértices.

## 2. Comprobación de las hipótesis en el preprint

En una celda, las fibras exteriores a la propia que puede tocar $x$ están indexadas por puntos de $\ell_x$, que tiene $r$ puntos. Las celdas están indexadas en un plano afín con $d$ direcciones. En cada recta una arista exterior exige una etiqueta común $e$ y bits $b_e(C)$ distintos. El bit de cada vértice para su etiqueta en esa dirección proporciona la bipartición.

Fijada una recta, las coordenadas $(a,V)$ de sus vértices en $K^2$, $K=\mathbb F_{r^2}$, son inyectivas. En el tipo I, el coeficiente de $\theta$ en $a$ da $x_C$, distinto para las celdas de la recta. Esto determina la celda y luego $z$. De $V$ se recuperan $X$ y $B_0$, y la biyección de parámetros determina el vértice. En los tipos II y III, $a=x_C(\theta+t)$ determina la celda y $t$. Entonces $V-e_Ca$ determina la fibra porque $\Phi_i$ es invertible.

La matriz simétrica $A$ de la relación $V+W=au$ en $K^2$, incluidos los lazos, tiene suma de filas $r^2$ y satisface

$$
A^2=r^2 I+J-\bigoplus_{a\in K} J_{r^2}.
$$

En efecto, para dos primeras coordenadas distintas hay una solución común única de las dos ecuaciones lineales y para primeras coordenadas iguales las vecindades son iguales o disjuntas. En el complemento de las constantes se deduce $\|A\|\le r$. Para cualquier indicador $f$ de $M$ puntos, la descomposición respecto de las constantes da $f^\top A f\le M^2/r^2+rM$. Quitar los lazos e imponer restricciones adicionales solo puede disminuir la cuenta de aristas. Esto verifica la última hipótesis y, en particular, no presupone la validez de los cálculos probabilísticos del preprint.

## 3. Estimación interna y rectas de mucha masa

Trabajamos directamente en $H$. En una celda con $m$ vértices de $H$ escribamos $d_F(x)$ para el número de vecinos de $x$ en la fibra $F$, poniendo cero cuando $x\in F$. La hipótesis de las fibras y la unicidad del vecino común de dos vértices dan

$$
\sum_{x,F}d_F(x)
\le rm+\sum_F\sum_x\binom{d_F(x)}2
\le rm+\sum_F\binom{|F|}2
\le \tfrac32rm.
$$

El primer paso usa $j\le {\bf1}_{j>0}+\binom j2$ para $j\ge0$. Las aristas dentro de fibras aportan a lo sumo $rm$ más al grado total. Por tanto el grado medio interno de cualquier parte de una celda es a lo sumo $3r$.

Pongamos $T=\sqrt{nr^3}$. Las rectas con más de $T$ vértices en $H$ se llamarán pesadas. Sean $L$ su número y $h_C$ el número de rectas pesadas que pasan por la celda $C$. Contando incidencias se obtiene $L\le dn/T$. Las demás rectas se llamarán ligeras. Sus aristas exteriores suman a lo sumo

$$
\frac{dn}2(r+T/r^2)=\frac{nD}{2}.
\tag{3}
$$

**Primer caso.** Si al menos $n/2$ vértices están en celdas con $h_C\le1$, se retienen esos vértices. Como estas celdas no son compartidas por dos rectas pesadas, la unión de sus aristas exteriores pesadas es bipartita. Tomamos el lado más grande de cada componente y todos los aislados. Quedan al menos $n/4$ vértices, sin aristas exteriores pesadas y con grado medio $O(D)$ por (3) y la estimación interna.

**Segundo caso.** En caso contrario, se retienen las celdas con $h_C\ge2$. Dos de ellas están en conflicto si comparten una recta pesada. Las ordenamos por $h_C$ creciente, con desempate arbitrario. Cada celda $C$ tiene a lo sumo $2L$ conflictos posteriores. En efecto, por cada recta pesada $\lambda$ de $C$,

$$
\sum_{C'\in\lambda,\ C'\ne C}(h_{C'}-1)\le L-1,
$$

donde solo se suman celdas retenidas. Cada otra recta pesada corta $\lambda$ a lo sumo una vez. Las celdas posteriores aportan al menos $h_C-1$ cada una. Sumando sobre las $h_C$ rectas se obtiene $h_C(L-1)/(h_C-1)\le2L$. Ordenar las celdas evita perder otro factor $d$.

Marcamos las celdas de manera independiente con probabilidad $p=1/(4L)$. Guardamos las marcadas sin conflicto posterior marcado. No hay conflictos entre las guardadas, la probabilidad individual de guardar una celda es al menos $p/2$ por la cota de la unión y la probabilidad conjunta para dos celdas es a lo sumo $p^2$. Si $X$ es el número de vértices guardados e $Y$ el de aristas exteriores guardadas, entonces

$$
\mathbb EX\ge pn/4,\qquad
\mathbb EY\le p^2nD/2.
$$

En particular, existe una realización con $X-Y/(4pD)\ge pn/8$. Cumple $X\ge pn/8$ e $Y\le4pDX$. El grado medio total en ella es a lo sumo $3r+8pD$. Además

$$
\frac rp=4rL\le4rdn/T=4d\sqrt{n/r}\le4D.
$$

En consecuencia, el grado medio es $O(pD)$ y $pD\ge r/4$.

## 4. Conclusión y límites

En grafos sin $C_4$ cada vecindad induce un emparejamiento con posibles aislados. En particular la cota de independencia para grafos con pocos triángulos da $\alpha\gg m\log(2+b)/(1+b)$ en $m$ vértices de grado medio a lo sumo $b$. Se puede deducir directamente del [teorema de Shearer para grafos sin triángulos](https://doi.org/10.1016/0012-365X(83)90273-X). Al tomar cada vértice con probabilidad $(1+b)^{-1/2}$, el número esperado de triángulos, a lo sumo $mb/6$ antes del muestreo, es después menor que un cuarto del orden esperado. Restando además el número de aristas dividido por $4\sqrt{1+b}$ al potencial de vértices menos triángulos, se obtiene una realización en la que borrar un vértice por triángulo deja $\gg m/\sqrt{1+b}$ vértices y grado medio $O(\sqrt{1+b})$. Aplicar Shearer da la afirmación para $b$ grande. Para $b$ acotado basta Turán.

En el primer caso se obtiene (1) directamente. En el segundo se obtiene

$$
\alpha(H)\gg \frac{n\log(2+pD)}{D}.
$$

Como $pD\ge r/4$, se sigue (1). En el rango de (2) se tiene $r\le n^{2/5}$ y $\sqrt{n/r}\le n^{2/5}$, lo que concluye la demostración.

En el modelo concreto hay una segunda cota que evita pérdidas logarítmicas para el conjunto completo de vértices. Si existe una dirección no utilizada en la cuadrícula, una de sus $Q$ rectas reúne al menos $n/Q$ vértices y ninguna arista exterior. La estimación interna da

$$
\alpha(H)\gg\frac{n\log(2+r)}{Qr}.
$$

En particular, para $Q=r/5$ y $n=N$ se obtiene $\alpha(G)\gg N^{3/5}\log N$. En las fórmulas concretas del lema 3.2 todos los desplazamientos tienen primera coordenada no nula, así que se pueden usar las rectas verticales.

## 5. Pérdida subexponencial de los desplazamientos concretos

En la prueba del lema 3.2, con la notación de los autores, $a=\log_5 Q$, $b_1=\lceil a^{4/5}\rceil$, $p_1=\lfloor a/b_1\rfloor$, $L_1=\lceil\log_2 d\rceil$. Las diferencias de primeras coordenadas de las celdas que se conectan están en $U$, el conjunto de polinomios no nulos en $\gamma$ de grado menor que $b_1(p_1-L_1)$. Así $U_0=U\cup\{0\}$ es un subespacio aditivo de tamaño $5^{b_1(p_1-L_1)}$. Las verticales de dos clases distintas módulo $U_0$ no pueden estar unidas.

En cada clase de primeras coordenadas elegimos la vertical con más vértices de $H$. La unión de las elegidas conserva al menos $n/|U_0|$ vértices sin aristas exteriores. La prueba interna da

$$
\alpha(H)\gg\frac{n\log(2+r)}{Qr}\,5^{a-b_1(p_1-L_1)}
\ge \frac{c n\log(2+r)}{Qr}\,5^{b_1 L_1}.
$$

Por tanto, si $n\asymp N$ en la construcción del preprint,

$$
\alpha(H)\ge n^{3/5}\exp\left(c'(\log n)^{4/5}\log\log n\right)
$$

para cierta constante absoluta positiva cuando, por ejemplo, $N/2\le n\le N$ y $n$ es grande. Combinando ambos argumentos se conserva la forma de esta cota para todas las muestras con $r^3\le n\le N$, cambiando $c'$. En efecto, escribamos $P=5^{b_1L_1}$ y $u=n/r^5$. En ese rango $r\le\sqrt{n/r}$, así que (1) y las verticales juntas implican

$$
\frac{\alpha(H)}{n^{3/5}}\gg
\log(2+r)\max\left(\frac{u^{-1/10}}d,\ P u^{2/5}\right)
\ge\log(2+r)\,\frac{P^{1/5}}{d^{4/5}},
$$

donde la última desigualdad usa la media geométrica con pesos $4/5$ y $1/5$. Como $d=3\lceil(\log r)^3\rceil$, el factor ganado sigue siendo $\exp(\Omega((\log n)^{4/5}\log\log n))$. Esto descarta incluso una pérdida solo polilogarítmica al usar esos desplazamientos y cualquier muestra de este rango. No contradice el término $o(1)$ del teorema 1.1.

## 6. Variante sin información espectral

Se puede omitir la cota $(rM+M^2/r^2)/2$ de la última hipótesis y conservar la bipartición en cada recta. Para cualquier sistema de rectas con las intersecciones indicadas se obtiene entonces

$$
\alpha(H)\gg \frac{n\log(2+r)}{d(r+(rn)^{1/3})}.
\tag{4}
$$

En efecto, un grafo sin $C_4$ con $M$ vértices y grado medio $b$ cumple $Mb(b-1)\le M(M-1)$ por Cauchy y el recuento de vecinos comunes. Así $b\le2\sqrt M$. En la prueba anterior se toma $T=(nr)^{2/3}$ y $D_0=2d(r+(nr)^{1/3})$. En lugar de (3) se obtiene que las aristas exteriores ligeras suman a lo sumo $dn\sqrt T\le nD_0/2$. En el segundo caso, la misma ordenación de celdas da $p=1/(4L)$ y

$$
\frac rp\le4rdn/T=4d(rn)^{1/3}\le 2D_0.
$$

Los demás pasos son idénticos. En particular para $n\asymp r^5$ y $d=n^{o(1)}$ ya basta la disposición de celdas, las fibras y la bipartición sobre cada recta para forzar $\alpha(H)\ge n^{3/5-o(1)}$. La estimación espectral de (1) reduce el denominador de (4) cuando $n<r^5$ porque $\sqrt{n/r}<(nr)^{1/3}$ en ese rango. La ganancia es de orden si $r^2=o(n)$ y $n=o(r^5)$.

Ambas pruebas admiten hasta $E$ aristas exteriores adicionales arbitrarias, manteniendo el grafo sin $C_4$. Basta sumar $2E/n$ a $D$ o a $D_0$. Se cuentan las aristas adicionales junto con las ligeras, ya que cada una une celdas distintas y la probabilidad conjunta de conservarlas sigue siendo a lo sumo $p^2$ en el segundo caso. Esta extensión se refiere a (1), (2) y (4). En (2) el denominador ajustado es $d+E/n^{7/5}$ salvo constante absoluta. El argumento especial de las verticales no trata esas aristas.

Para muestras de tamaño $n<r^{5/2}$ la estimación (1) sola puede dar menos que $n^{3/5}$. Una cota válida para todo $n$ y toda elección de las fibras sería muy fuerte, pues una única fibra admite un grafo arbitrario sin $C_4$. Tampoco se ha tratado una familia con varias rectas que comparten muchas celdas.
