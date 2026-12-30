# Una cota inferior uniforme para los sistemas de Turán de salto uno

## 1. Resultado

Sea $t(r+1,r)$ la densidad límite mínima de una familia de $r$-conjuntos en la que todo conjunto de $r+1$ puntos contiene al menos un miembro. Existe el límite por promediación sobre subconjuntos. Su complemento es la densidad de Turán $\pi(K_{r+1}^{(r)})$.

**Teorema.** Para todo entero $r\ge 3$, sean

$$
 A=\frac{\lfloor r^2/4\rfloor}{r(r-1)(r-2)},\qquad
 B=\frac4{r-1}+\frac{14}r.
$$

Entonces, escribiendo $p=t(r+1,r)$,

$$
 rp-1\ \ge\ \frac{p^3(1-p)}{A+Bp},\qquad
 p\ \ge\ \frac1r+\frac{r-1}{r^5(A+B/r)}. \tag{1}
$$

En particular

$$
 \liminf_{r\to\infty} r^3\left(t(r+1,r)-\frac1r\right)\ge4.
$$

El régimen de interés es el de $r$ par. Para $r$ impar se conoce ya un término adicional de orden $r^{-2}$ por Chung y Lu. Esta nota no determina el valor exacto para ningún par de parámetros.

Usaremos dos enlaces sobre una base común de $r-3$ puntos. Buscamos extensiones simultáneas de dos parejas, con una tercera pareja que no se extiende. La primera estimación cuenta estas configuraciones. Al tomar el segundo momento, dos extensiones distintas fuerzan una contribución de cuatro caras especificadas, dos presentes y dos ausentes, salvo términos que controlamos mediante tres caras y la varianza de los grados. El requisito de ausencia de la tercera extensión interviene en ese control.

## 2. Convención de muestreo y momentos de las caras

Fijamos $r$. En cada orden $n$ elegimos una cubierta mínima. Muestreamos vértices independientes y uniformes **con reemplazo**, declarando que una tupla con repeticiones no es una arista. Las esperanzas se calculan primero en esas estructuras finitas. Podemos tomar una subsucesión en $n$ para la que converjan simultáneamente todas las cantidades escalares acotadas que usaremos. Escribiremos las desigualdades entre esperanzas en el límite. Las definiciones condicionales y los argumentos de independencia se entienden en cada estructura finita. Las únicas correcciones necesarias, al usar la propiedad de cubierta, tienen tamaño $O_r(1/n)$ por la probabilidad de repetición en una muestra de $r+1$ puntos. Se toma este límite antes de variar $r$.

Sea $d$ la probabilidad de que un nuevo vértice complete una tupla aleatoria de $r-1$ vértices a una arista, condicionada a la tupla. Escribimos $\mathbb E d=p$ en el límite y $\sigma^2=\lim\operatorname{Var}(d)$. Sea $M$ el número de caras presentes entre las $r+1$ omisiones unitarias de una muestra de tamaño $r+1$. Con $(m)_i=m(m-1)\cdots(m-i+1)$ se tiene

$$
 \mathbb E M=(r+1)p,\qquad
 \mathbb E(M)_2=(r+1)r(p^2+\sigma^2).
$$

En efecto, para la segunda identidad las dos caras comparten $r-1$ puntos y los dos vértices restantes son independientes. De aquí

$$
 D:=\frac{\mathbb E[(M-1)(r+1-M)]}{r+1}
    =(1-p)(rp-1)-r\sigma^2\ge0. \tag{2}
$$

La parte negativa solo puede aparecer con repeticiones y desaparece en el límite. Esto recupera $p\ge 1/r$.

Sean $W$ la probabilidad de dos caras determinadas presentes y una tercera determinada ausente, y $W_{00}$ la probabilidad de dos determinadas presentes y otras dos determinadas ausentes. Por simetría,

$$
 W=\frac{\mathbb E[(M)_2(r+1-M)]}{(r+1)_3}
 \le \frac D{r-1},\qquad
 W_{00}=\frac{\mathbb E[(M)_2(r+1-M)_2]}{(r+1)_4}
 \le A D. \tag{3}
$$

Basta multiplicar la parte positiva de $(M-1)(r+1-M)$ por $M\le r$ en el primer caso y por $M(r-M)\le\lfloor r^2/4\rfloor$ en el segundo, en el rango donde los numeradores no son cero.

## 3. Pesos y una extensión simultánea

Muestreamos una base $S$ de $r-3$ puntos y escribimos $L(abc)$ para el indicador de la arista formada por $S$ y los tres vértices $a,b,c$. Todas las letras de vértices distintas representan muestras independientes, que solo se condicionan cuando se indica. Sea

$$
 d_{ax}=\mathbb E_c L(acx),\qquad
 w_{ax}=\min(1,p/d_{ax}),
$$

con peso uno si $d_{ax}=0$. La base $S$ está implícita. Usamos el valor límite $p$ como constante en todas las cubiertas finitas. La distribución de $d_{ax}$ es la de $d$. Para $S,x$ fijos definimos

$$ K_x(a,c)=w_{ax}w_{cx}L(acx),\qquad g_x=\mathbb E_{a,c}K_x(a,c). $$

Es un núcleo simétrico con valores entre cero y uno. Cada fila tiene masa a lo sumo $p$, puesto que $w_{ax} d_{ax}\le p$. Además

$$
 \mathbb E g_x\ge p-2\mathbb E(d-p)_+
 =p-\mathbb E|d-p|\ge p-\sigma. \tag{4}
$$

En efecto, la pérdida por cada extremo cuesta a lo sumo $\mathbb E[(1-w_{ax})d_{ax}]$, y $\mathbb E(d-p)$ se anula en el límite.

Dados $S,a,b,c,e$, definimos

$$
 Z=\mathbb E_x\left[K_x(a,c)K_x(b,e)(1-L(abx))\right].
$$

Sin el factor de ausencia, la esperanza es $\mathbb E g_x^2$. El coste de exigir la ausencia es a lo sumo $p^3$, integrando primero $c,e$ y usando dos cotas de fila, seguidas de $\mathbb E L(abx)=p$. Por (4) y la desigualdad $u^2\ge 2pu-p^2$,

$$
 p^2(1-p)\le \mathbb E Z+2p\sigma
 \le \sqrt{\mathbb E Z^2}+2p\sigma. \tag{5}
$$

## 4. Dos testigos y cuatro caras

En el desarrollo de $Z^2$ aparecen dos testigos $x,y$. Fijamos $S,x,y$ y ponemos

$$
 J(a,c)=K_x(a,c)K_y(a,c),\qquad h(a)=L(axy),\qquad d_{xy}=\mathbb E_a h(a).
$$

Cada fila de $J$ tiene masa a lo sumo $p$. Escribimos $U_{ij}$ para la integral de $J(a,c)$ sobre las parejas con $h(a)=i$ y $h(c)=j$. Pongamos

$$
 u=U_{00},\qquad v=U_{01}=U_{10},\qquad R=u+v,\qquad P=v+U_{11}.
$$

Entonces

$$
 R\le p(1-d_{xy}),\qquad v\le P\le p d_{xy},
 \qquad \mathbb E R\le W,\qquad \mathbb E u\le W_{00}. \tag{6}
$$

Las dos últimas desigualdades usan las caras de $S,a,c,x,y$. En $R$ se exigen $L(acx)=L(acy)=1$ y $L(axy)=0$. En $u$ falta además $L(cxy)$.

Clasificamos los términos de $\mathbb E Z^2$ por $h(a),h(b)$. Si al menos uno es cero, al descartar los factores de ausencia de $abx,aby$ la integral condicional correspondiente vale en total $R^2+2RP$. Si ambos son uno, conservamos el factor $1-L(abx)$. Integrar $c,e$ cuesta a lo sumo $p^2$. Las caras $axy,bxy,abx$ sobre $S$ dan la probabilidad $W$ después de promediar. Por ello

$$
 \mathbb E Z^2\le\mathbb E(R^2+2RP)+p^2 W. \tag{7}
$$

El término con dos ceros admite un refinamiento. De (6),

$$
 R^2=uR+vR\le p u+p d_{xy}R.
$$

Sea $T=\sqrt{\mathbb E R^2}$. La variable $d_{xy}$ tiene varianza límite $\sigma^2$. Sin suponer independencia, por Cauchy y (6),

$$
 \mathbb E[d_{xy}R]\le pW+\sigma T.
$$

Obtenemos, usando también (7),

$$
 T^2\le pW_{00}+p^2W+p\sigma T,\qquad
 \mathbb E Z^2\le p W_{00}+4p^2W+3p\sigma T. \tag{8}
$$

## 5. Absorción de la varianza

Pongamos $C=pA+4p^2/(r-1)$, $H=CD$ y $z=p\sigma$. Por (3) y (8),

$$
 T^2\le H+zT,\qquad \mathbb E Z^2\le H+3zT.
$$

De la primera desigualdad $T\le\sqrt H+z$. Sustituyendo en la segunda,

$$
 \mathbb E Z^2\le H+3z\sqrt H+3z^2\le(\sqrt H+\sqrt3\, z)^2.
$$

Por (5) y Cauchy en dos coordenadas,

$$
 \begin{aligned}
 p^4(1-p)^2
 &\le \left(\sqrt C\sqrt D+(2+\sqrt3)p\sigma\right)^2\\
 &\le \left(C+\frac{14p^2}{r}\right)(D+r\sigma^2)\\
 &=(pA+p^2B)(1-p)(rp-1).
 \end{aligned}
$$

Hemos usado $(2+\sqrt3)^2<14$ y (2). Para $p<1$ se cancela $p(1-p)$ y se obtiene la primera parte de (1). Si $p=1$ es inmediata.

Finalmente $x^3(1-x)/(A+Bx)$ es creciente para $0<x\le1/2$, pues $x^2(1-x)$ y $x/(A+Bx)$ lo son allí. Para $p\le1/2$ basta sustituir $1/r$ en el lado derecho de la primera desigualdad de (1) y dividir por $r$. Para $p>1/2$ la cota explícita se cumple también, pues $B\ge14/r$ hace que el sumando adicional sea menor que $1/(14r^2)$. Como $A=1/(4r)+O(1/r^2)$ y $B=O(1/r)$, el sumando es $4/r^3+O(1/r^4)$. Esto concluye la demostración.
