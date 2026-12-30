# Una familia de números de Ramsey para un ciclo de cuatro vértices frente a una estrella

**Erdős 552(i) · Resultado parcial para revisión**

Valentín Ayesa · 30 de diciembre de 2026 · Investigación con OpenAI Codex (GPT-6).

Sea $f(n)=R(C_4,K_{1,n})$. Es el menor número de vértices que fuerza un ciclo de longitud cuatro en un grafo simple o una estrella de $n$ hojas en su complemento. Estudiamos el [problema 552](https://erdosproblemaday.com/problem/552).

## Teorema

Sea $q$ una potencia de un primo $p>11$, con $q\equiv 1\pmod 8$, tal que $2$ sea una cuarta potencia en $\mathbb F_q$. Si $t=(q+7)/2$, entonces

$$
f\big(q(q-1)-t\big)=q^2-t.
$$

Por ejemplo, $f(53936)=54169$ para $q=233$, $f(65660)=65917$ para $q=257$ y $f(78536)=78817$ para $q=281$. La hipótesis incluye $q=p^{4j}$ para **todo** primo $p>11$ y entero $j\ge 1$. En efecto, $8$ divide $q-1$ y $4$ divide $1+p+\cdots+p^{4j-1}$, como se ve agrupando de cuatro en cuatro. Así, $2^{(q-1)/4}=1$ por el pequeño teorema de Fermat y basta usar la ciclicidad del grupo multiplicativo del cuerpo finito.

La contribución propuesta es una fórmula uniforme de construcción. [Juan Beltran](https://erdosproblemaday.com/submission/exzh01) ya obtuvo el mismo valor para varias bases concretas y sus extensiones mediante la eliminación de puntos en dos rectas polares. Se conserva esa idea. Aquí las rectas y las dos listas de excepciones vienen dadas por expresiones algebraicas válidas en características no acotadas. No se requiere encontrar una configuración inicial por búsqueda para cada característica. Esta familia no cubre todos los $n$ ni resuelve la cuestión asintótica de Erdős.

## 1. La cota superior conocida

Pongamos $M=q^2-t$ y $n=M-q$. En un grafo sin $C_4$ con $M$ vértices cuyo complemento evita $K_{1,n}$, el grado mínimo es al menos $q$. Para cualquier vértice $v$, los conjuntos $N(u)\setminus\{v\}$ correspondientes a sus distintos vecinos $u$ son disjuntos dos a dos, pues un solapamiento da un $C_4$. Luego

$$
\deg(v)(q-1)\le M-1<(q+1)(q-1).
$$

El grafo sería regular de grado $q$. Pero $t$ es par y tanto $M$ como $q$ son impares. La suma de grados sería impar, imposible. Este recuento conocido se incluye para que la prueba sea autocontenida.

## 2. El grafo y las dos rectas

Trabajamos en el plano proyectivo sobre $F=\mathbb F_q$. Sus $q^2+q+1$ puntos son los vectores no nulos de $F^3$ módulo escala. Unimos dos puntos **distintos** cuando son ortogonales para la forma bilineal

$$
B((X,Y,Z),(X',Y',Z'))=2ZZ'-XY'-X'Y.
$$

La forma es no degenerada. La polar $P^\perp$ de un punto $P$ es una recta con $q+1$ puntos. Dos polares distintas se cortan en exactamente un punto, así que dos vértices distintos tienen como máximo un vecino común. No hay $C_4$. Los puntos absolutos, que satisfacen $Z^2=XY$, tienen grado $q$ al excluir el lazo. Los demás tienen grado $q+1$.

Elijamos $i^2=-1$ y $d^2=1/2$. Tanto $i$ como $d$ son cuadrados no nulos por las hipótesis sobre $q$ y $2$. Escribamos $c=id$ y $r=d+c$. Entonces

$$
c^2=-1/2,\qquad r^{-1}=d-c,\qquad r^2=i,\qquad (r+r^{-1})/2=d.
$$

Para $a=1,r$ tomamos el polo $P_a=(-a^2,1,0)$ y su polar $L_a$ de ecuación $X=a^2Y$. Tienen la parametrización

$$
L_a=\{Z_0\}\cup\{U_a(u)=(a^2,1,au):u\in F\},
\qquad Z_0=(0,0,1).
$$

La intersección es $Z_0$. Ambos polos quedan fuera de la unión de las rectas, pues $1+i\ne0$ y la característica es impar. En cada recta los únicos absolutos son $U_a(\pm1)$.

## 3. Selección explícita de los puntos que se conservan

Sea $H$ el conjunto de $v\in F$ para los que $v^2-1$ es un cuadrado no nulo. Su tamaño es $(q-3)/2$. En efecto, $w\mapsto(w+w^{-1})/2$ sobre $F^\times\setminus\{1,-1\}$ toma exactamente esos valores, con dos preimágenes por valor.

Definimos

$$
T=\{\pm d,\ \pm 2d,\ \pm i\}, \qquad
E_1=\{0\}\cup\{\pm1\pm c\},\qquad E_r=H\setminus T.
$$

Los signos de $E_1$ son independientes. Sus cinco valores son distintos y ninguno es $\pm1$, pues $c^2=-1/2$ y $p>11$. Los seis elementos de $T$ son distintos, ya que sus cuadrados son $1/2,2,-1$. Están en $H$, pues al restar uno de esos cuadrados se obtiene, respectivamente, $c^2,1,-2$, y $-2=(2c)^2$. Además, la inversión preserva $H\setminus\{0\}$ porque $v^{-2}-1=-(v^2-1)/v^2$, y permuta $T$.

Eliminamos los dos polos y toda la unión de las rectas, salvo los puntos $U_1(u)$ para $u\in E_1$ y $U_r(v)$ para $v\in E_r$. En particular se elimina $Z_0$. Se conservan en las rectas $5+(q-3)/2-6=(q-5)/2$ puntos. El número total de eliminados es

$$
2+(2q+1)-(q-5)/2=(3q+11)/2.
$$

Quedan $q^2-t-1=M-1$ vértices. Demostraremos que todos tienen grado al menos $q-1$.

## 4. Grados fuera de las rectas

Un punto superviviente fuera de las dos rectas no es vecino de los polos. Su polar corta cada recta en un punto. Pierde como máximo dos vecinos, lo que basta si no es absoluto.

Los absolutos $(0,1,0)$ y $(1,0,0)$ tienen polares que cortan ambas rectas en $Z_0$, de modo que pierden a lo sumo un vecino cada uno. Todo otro absoluto exterior a las rectas es $(w^2,1,w)$, con $w\ne0,\pm1,\pm r$. Su polar corta las rectas en $U_1(u)$ y $U_r(v)$, donde

$$
u=(w+w^{-1})/2,\qquad v=(w/r+r/w)/2.
$$

Tenemos $v\in H$. Si $v\notin T$, se conserva $U_r(v)$. Si $v\in T$, la identidad

$$
(u-dv)^2=c^2(v^2-1)
$$

se obtiene escribiendo $w=r z$ y $u=dv+c(z-z^{-1})/2$. Para $v=\pm d$ da $u\in\{0,\pm1\}$ y los dos últimos valores quedan excluidos por $w\ne\pm1$. Para $v=\pm 2d$ da $u\in\{\pm1\pm c\}$. Para $v=\pm i$ da el mismo conjunto de posibilidades. En todos los casos $u\in E_1$, por lo que también aquí se pierde a lo sumo un vecino.

## 5. Grados en las rectas

Los supervivientes en las rectas son no absolutos. Cada uno pierde el polo de su recta y no es vecino del otro polo. Si su parámetro es cero, su polar corta ambas rectas en el mismo $Z_0$ y la pérdida total es dos.

Para un parámetro no nulo $u$, la polar de $U_a(u)$ corta la propia recta en el parámetro $1/u$ y la otra en el parámetro $d/u$. Esto se deduce de $B(U_a(u),U_b(v))=2abuv-a^2-b^2$ para $a,b\in\{1,r\}$. En $L_r$ se conserva el vecino con parámetro $1/u$ por la estabilidad de $E_r\setminus\{0\}$ bajo inversión.

En $L_1$, escribamos $u=\pm1\pm c$. Entonces

$$
(d/u)^2-1=(d^2-u^2)/u^2=\pm 2c/u^2.
$$

Esto es un cuadrado no nulo porque $-1,2,i,d$ son cuadrados y $c=id$. Por tanto $d/u\in H$. Si estuviera en $T$, tendríamos $u\in\{\pm1,\pm1/2,\pm c\}$. La igualdad de algún $\pm1\pm c$ con esos valores exigiría $c=0$ o $c^2\in\{4,1/4,9/4\}$, incompatible con $c^2=-1/2$ en característica mayor que 11. Luego $d/u\in E_r$. Así se conserva el vecino de la otra recta.

La pérdida total en las rectas tampoco supera dos. Esto concluye la verificación del grado mínimo. El complemento del grafo construido tiene grado máximo a lo sumo $(M-2)-(q-1)=n-1$, y el grafo no contiene $C_4$. Por tanto $f(n)>M-1$. Junto con la sección 1 se obtiene el valor anunciado.

## Referencias y alcance

- [Enunciado de Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/552.lean) y [ficha de Erdős Problem a Day](https://erdosproblemaday.com/problem/552).
- [Zhang, Chen y Cheng, 2017](https://doi.org/10.1016/j.ffa.2016.11.012). El parámetro de esta nota excede $2\lceil q/4\rceil$ en dos unidades. Véanse el [teorema 2.6 de Chen, Zhang y Zhang](https://ccj.pku.edu.cn/Article/DownLoad?id=679227200979013&type=ArticleFile#page=5) y los antecedentes en [Dou, Li, Lin y Peng](https://arxiv.org/abs/2506.10477).
- [Beltran, nota y datos](https://github.com/Mandrilsquad1441/erdos-resultados/tree/0b4a07e8967769b2d708b4bfb48f7a6a6585fbcd/erdos552) y [evaluación de la entrega](https://erdosproblemaday.com/submission/exzh01). Los casos $73,89,113$ ya aparecen allí.
- [Ameztoy, evaluación de su resultado sobre dos polares](https://erdosproblemaday.com/submission/1rhdoe). La construcción alcanza el techo de $(3q+11)/2$ puntos eliminados para ese tipo de configuración. No se necesita ese techo para la prueba.
