# Rangos de patrones que proceden de una muestra de vértices

## Notación y dos lemas

Los pares de bits $(H_{ij},T_{ij})$ se obtienen a partir de tipos i.i.d. en los vértices y monedas independientes por pareja, con la misma regla simétrica en todas las parejas. Se permite dependencia entre los dos bits. La regla y la distribución de los tipos pueden cambiar con $k$. Tomamos tantas muestras como sea preciso con la misma ley de este $k$. Usamos un subíndice $s$ para la restricción a los primeros $s$ vértices y lo omitimos para $s=k$. Escribimos $T=\varnothing$ cuando no hay ninguna arista marcada.

Sea $r$ un entero positivo. Ponemos $n=k-1$, $d=n-r$, $B=\min(\lfloor k^{11/12}\rfloor,2r-n)$ y suponemos

$$
\frac{B}{k^{5/6}\sqrt{\log k}}\longrightarrow\infty.
\tag{1}
$$

Si $G$ es un grafo de $s$ vértices, $a(G)$ es la mitad del rango sobre $\mathbb F_2$ de la forma bilineal de su matriz de adyacencia $A(G)$ restringida al espacio de paridad par. Equivalentemente,

$$
2a(G)+2=\operatorname{rk} M(G),\qquad
M(G)=\begin{pmatrix}0&\mathbf 1^t\\\mathbf 1&A(G)\end{pmatrix}.
$$

En efecto, se separa el plano no degenerado dado por la coordenada auxiliar y un vértice. Su complemento ortogonal se proyecta isomórficamente sobre el espacio de paridad par, donde la forma inducida es la indicada. Añadir un vértice aumenta el semirrango en cero o uno.

**Lema 1.** Para todo $t$ entero positivo fijo se cumple

$$
\Pr\big(a(H_{k-t})<d\le a(H_k)\big)=o(1).
\tag{2}
$$

**Lema 2.** Supongamos además que $\mathbb E |T|=O(1)$ y que, para $G=H$ y $G=\bar H$, uniformemente para enteros $u\ge 1$,

$$
\Pr\big(T=\varnothing,\ a(G)\le d-u\big)\le C_0 \exp(-c_0 u^2)
\tag{3}
$$

con constantes positivas. Entonces para cada $C$ fijo

$$
\Pr\big(T=\varnothing,\ a(H)\le d+C,\ a(\bar H)\le d+C\big)=o(1).
\tag{4}
$$

Importa aquí la existencia de las muestras mayores y, para el lema 2, la independencia de los tipos. Una plantilla elegida únicamente sobre los $k$ vértices puede presentar a la vez dos rangos bajos.

## Coordenadas que se pueden omitir

Sea $\ell=\lfloor B/100\rfloor$, $N=k+\ell$, $q=B/(4k)$ y $h=\lfloor q\ell/16\rfloor$. Condicionamos en una matriz fija $M=M(G_N)$ y llamamos $K$ a su núcleo. Para $1\le i\le N$ sea $f_i$ la evaluación de la coordenada $i$ en $K$. Generan $K^*$ ya que un vector del núcleo nulo en todos los vértices también es nulo en la coordenada auxiliar.

Escogemos $s$ uniformemente entre $2\ell$ y $3\ell$ y luego un conjunto uniforme $S$ de $s$ vértices. Llamemos libres a los $i\in S$ para los que $f_i$ no pertenece al espacio generado por los demás $f_j$ de $S$. Si conservamos el exterior de $S$, el rango de la matriz principal resultante es independiente de cuáles de los índices libres estén presentes. En efecto, para cada índice libre hay un vector del núcleo cuya restricción a $S$ es el vector unidad correspondiente. Al eliminar otros índices de $S$ conserva esta relación entre filas. Por simetría también hay relación entre columnas, de modo que añadir o quitar ese índice no cambia el rango. La coordenada auxiliar se conserva siempre.

Si $\dim K\ge B/2$, entonces, uniformemente en la matriz,

$$
\Pr\big(\text{hay al menos }qs/4\text{ índices libres en }S\big)=1-o(1).
\tag{5}
$$

Para probarlo tomemos el prefijo de longitud $s$ de una permutación uniforme. Sea $p_i$ la probabilidad de que el funcional en la posición $i$ aumente la dimensión generada por sus predecesores. Es decreciente en sentido amplio, pues equivale a preguntar si un índice uniforme escapa al espacio generado por otros $i-1$ índices uniformes. En cada paso hasta $3\ell$ la probabilidad condicional de aumentar la dimensión es al menos $(B/2-3\ell)/N\ge q$, por el número de dimensiones que faltan.

En las últimas $L=\lfloor\sqrt{k}\rfloor$ posiciones del prefijo hay al menos $qL/2$ aumentos con probabilidad $1-o(1)$, por dominación de una binomial y $qL$ divergente. Para $i\le s$ la probabilidad de que la posición $i$ sea libre en el prefijo completo es $p_s$ por simetría. Todo índice libre dio un aumento. Así, promediando en $s$, el número esperado de aumentos en esas últimas $L$ posiciones que no son libres es a lo sumo

$$
\frac{L}{\ell+1}\sum_{s=2\ell}^{3\ell}(p_{s-L}-p_s)
\le \frac{L^2}{\ell+1}=o(qL)
$$

por (1). Por Markov, con probabilidad $1-o(1)$ hay más de $qL/3$ libres en las últimas $L$ posiciones. Condicionados $s,S$, esas posiciones son una muestra uniforme sin reemplazo. Si hubiese menos de $qs/4$ libres en $S$, la probabilidad de superar $qL/3$ sería $o(1)$ por la varianza hipergeométrica, a lo sumo la media. Esto prueba (5).

## Demostración del lema 1

Podemos calcular ambas probabilidades marginales de rango inferior a $d$ empezando por $N$ vértices y suprimiendo respectivamente $\ell+t$ o $\ell$ índices uniformes de $S$. Las muestras resultantes son uniformes por simetría. La diferencia de las probabilidades es el lado izquierdo de (2), por monotonía en el acoplamiento original. Si alguna submatriz de tamaño $k-t$ tiene $a<d$, entonces

$$
\dim K\ge N+1-2d-2(\ell+t)\ge B/2
$$

para $k$ grande. En caso contrario ambas probabilidades son cero. Por (5) podemos suponer que hay $F\ge qs/4$ índices libres.

El suceso de rango bajo solo depende de cuáles de los $s-F$ índices restantes se suprimen. Al suprimir $v$ índices uniformes de $S$, la probabilidad de un subconjunto prescrito de $j$ supresiones entre esos $s-F$, con libertad en los $F$ índices, es

$$
P_v(J)=\binom{F}{v-j}\big/\binom{s}{v}.
$$

Para $\ell\le v<\ell+t$ y $P_v(J)>0$ el cociente $P_{v+1}(J)/P_v(J)$ es

$$
\frac{F-(v-j)}{v-j+1}\frac{v+1}{s-v}.
$$

Bajo $P_v$, el número $v-j$ es hipergeométrico de media $Fv/s$ y varianza a lo sumo $F$. Como $F$ diverge y $v/s$ queda separado de cero y uno, el cociente converge en probabilidad a uno, uniformemente. La distancia de variación total es la esperanza bajo $P_v$ de la parte positiva de uno menos el cociente y por tanto es $o(1)$. Sumando $t$ pasos se obtiene (2).

## Demostración del lema 2

Sea $A$ el suceso de (4). Usamos los primeros $k-h$ vértices como base y conservamos una muestra de $N$ vértices. Podemos, con un error $o(1)$, exigir sobre $A$ que toda esta muestra esté libre de marcas. Como $\ell=o(k)$, el número esperado de marcas en las parejas con al menos un extremo fuera de los primeros $k$ vértices es $O(\ell/k)=o(1)$.

Para cada una de las dos matrices completas $M(G_N)$, en $A$ se tiene

$$
\dim K\ge N+1-2(d+C)-2-2\ell\ge B/2
$$

para $k$ suficientemente grande. Afirmamos que, salvo probabilidad $o(1)$, la base se puede ampliar hasta $k$ vértices sin aumentar su rango, por separado para cada matriz. Para verlo generamos la base suprimiendo de un conjunto $S$ como antes un subconjunto uniforme de $\ell+h$ índices. La base tiene la ley de una muestra uniforme de $k-h$ vértices del total. Por (5) y la concentración hipergeométrica, entre los suprimidos hay al menos $h$ libres con probabilidad $1-o(1)$, pues la media condicional es al menos $q(\ell+h)/4$. Reincorporar $h$ de ellos sirve. El argumento acota la probabilidad de fallo **junto con** la condición sobre la dimensión del núcleo. No condicionamos la uniformidad de la base al suceso $A$. Por intercambiabilidad vale la misma cota para la base original.

Hay a lo sumo $\binom{\ell+h}{h}\le N^h$ ampliaciones de la base. Por (3) y una unión sobre ellas, tomando $u=\lceil C_1\sqrt{h\log k}\rceil$ con $C_1$ suficientemente grande, se obtiene, en $A$ salvo error $o(1)$,

$$
a(G_{k-h})>d-u\qquad(G=H,\bar H).
$$

En efecto, de fallar la desigualdad alguna ampliación sin marcas conservaría ese rango bajo. Por tanto desde la base hasta los primeros $k$ vértices ambos semirrangos aumentan a lo sumo $u+C$.

Para cada matriz, entre los últimos $h$ vértices podemos escoger a lo sumo $2(u+C)$ que, unidos a la base, alcanzan el rango de la muestra de tamaño $k$. En una matriz alternante se puede separar un bloque principal invertible de orden igual al rango pivotando de dos en dos sobre una entrada no nula y tomando el complemento de Schur. Hágase esto primero en la base. El complemento de Schur completo tiene rango a lo sumo $2(u+C)$. Basta separar en él un bloque principal invertible cuyo orden sea ese rango y conservar sus coordenadas nuevas. La base ya incluye las antiguas. Unimos los dos conjuntos obtenidos en $P$. La monotonía del rango principal asegura que la base ampliada por $P$ alcanza ambos rangos.

Acotamos la probabilidad para cada conjunto determinista, sin condicionar en $A$, en la ausencia de marcas ni en el resultado de la elección anterior. Fijamos una elección de $P$ con $|P|\le 4(u+C)$, y revelamos los tipos y los bits internos de la base ampliada. Elegimos bloques principales invertibles de rango máximo $D_1,D_2$ de sus dos matrices, de forma determinista. Para cada vértice restante $i$ sean $y_i,z_i$ sus columnas hacia esos bloques. Condicionalmente los vectores $w_i=(y_i,z_i)$ son i.i.d. Si no hay aumento de ninguno de los rangos, ambos complementos de Schur son nulos y, sumando los dos bits complementarios en cada pareja, necesariamente

$$
w_i^t\,\operatorname{diag}(D_1^{-1},D_2^{-1})\,w_j=1
\qquad(i\ne j).
\tag{6}
$$

Las inversas son alternantes por congruencia. El grafo de compatibilidad (6) no tiene lazos y su número de clique es a lo sumo $R=2(k+1)+1$. En efecto, la matriz de emparejamientos de $b$ vectores compatibles es la de unos fuera de la diagonal y ceros en ella, de rango al menos $b-1$, en un espacio de dimensión a lo sumo $2(k+1)$.

La probabilidad de que $p=h-|P|$ muestras i.i.d. satisfagan (6) es a lo sumo

$$
\frac{R(R-1)\cdots(R-p+1)}{R^p}
\le \exp\big(-p(p-1)/(2R)\big).
$$

Para verlo, en el espacio finito de vectores, la probabilidad es lineal en las masas de dos vértices incompatibles cuando su suma se fija. Se puede concentrar su masa en uno sin disminuirla, hasta quedar sobre una clique. En una clique la media de dos masas a suma fija no disminuye la probabilidad, por la desigualdad del producto. La distribución uniforme en $R$ posiciones, completando con posiciones de masa cero si hace falta, da la cota.

Finalmente $h$ es de orden $B^2/k$ y (1) implica

$$
u\log k=O\big(\sqrt h(\log k)^{3/2}\big)=o(h^2/k).
$$

En particular $u=o(h)$ y $h^2/k$ diverge. El coste de la unión sobre todos los posibles $P$ es $\exp(O(u\log k))$ y queda absorbido por la cota exponencial anterior. Esto prueba (4).
