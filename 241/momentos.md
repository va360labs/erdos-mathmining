# Qué detectan las sumas de cuadrados de grado seis en el problema 241

Esta nota complementa el [cálculo exacto de la relajación](continuo.md). Usamos la ley de momentos propuesta en el [trabajo de CobybAI, teoremas iniciales y paso al límite](https://github.com/cobybAI/erdos-241-autoconvolution/blob/70bdabadae4f68a93487c831921d021bf4167cd9/erdos_241_revised_paper.tex#L405-L447). Distinguimos el funcional lineal truncado de la existencia de un proceso con esos momentos. El cálculo de positividad se prueba aquí sin suponer la existencia del proceso.

## 1. Definición y enunciado

Sea $\mu$ una probabilidad sobre $I=[-1/2,1/2]$. Suponemos que las leyes $r_3\,ds$ y $r_1\,ds$ de

$$
S_3=x+y+z,\qquad S_1=x+y-z
$$

bajo $\mu^{\otimes3}$ tienen densidades acotadas. Esto incluye todas las medidas admisibles de masa positiva de la relajación tras normalizarlas. Sea $a>0$.

Introducimos variables formales $Z(f)$ lineales en $f\in L^2(\mu)$ y sus conjugadas. Para evaluarlas en un conjunto finito de funciones basta usar una base ortonormal de su espacio y variables complejas con sus conjugadas. Sean $\mathbb E_G$ los momentos de la gaussiana compleja circular centrada, con

$$
\mathbb E_G Z(f)\overline{Z(h)}=\int f\bar h\,d\mu,\qquad
\mathbb E_G Z(f)Z(h)=0.
$$

Para un polinomio $P$ de grado total a lo sumo seis definimos

$$
\mathcal L_a(P)=\mathbb E_G P
-a\int_{\mathbb R}
  \int_0^1 P_6\big(Z(f)=e^{2\pi i u}\Phi_f(t)\big)\,du\,dt,\qquad
\Phi_f(t)=\int e^{2\pi i tx} f(x)\,d\mu(x),                  \tag{1}
$$

donde $P_6$ es la parte homogénea de grado seis y se sustituyen también las conjugadas. La integral converge absolutamente por el argumento de Plancherel del apartado 2. La media en $u$ conserva solo los términos de tres factores de cada tipo. Para $f(x)=e^{2\pi i sx}$ se obtiene la variable de tiempo $s$. La ley de igualdad de CobybAI corresponde a $\mu=g\,dx$ y $a=2/\beta$ con la notación de [continuo.md](continuo.md). Sus momentos equilibrados coinciden con (1). Los otros se fijan en cero mediante una única fase uniforme independiente, que preserva la estacionariedad y los módulos. Véase [CobybAI, ley de momentos y fase](https://github.com/cobybAI/erdos-241-autoconvolution/blob/70bdabadae4f68a93487c831921d021bf4167cd9/Erdos241.md#L241-L265). En particular, el parámetro $a$ es el cubo de la masa en aquella relajación.

**Teorema.** Fijemos $C=2+\sqrt 2$. Son equivalentes

1. $a r_3\le6$ y $a r_1\le2$ casi por doquier.
2. $\mathcal L_a(|P|^2)\ge0$ para todo $P$ de grado total a lo sumo tres.
3. Para $j=0,1,2,3$, $\|f_i\|_{L^2(\mu)}=1$ y $\deg P\le 3-j$, se cumple

$$
\mathcal L_a\left(|P|^2\prod_{i=1}^j(C-|Z(f_i)|^2)\right)\ge0 .          \tag{2}
$$

La equivalencia vale también para cualquier constante mayor, en particular para $4$. En el segundo punto basta incluso probar los polinomios en tiempos reales, permitiendo cualquier número finito de tiempos. Por tanto **todas** las pruebas de positividad de (2), incluidas las combinaciones con pesos positivos, admiten el valor $a=2/\beta$ y el perfil óptimo. No se restringen las distancias entre tiempos. Esto no establece positividad para cualquier polinomio no negativo en el polidisco. Tampoco se presupone que cualquier filtro de norma uno de un proceso verdadero esté acotado por dos. Los filtros de tiempo sí son de norma uno.

## 2. Descomposición ortogonal

Para un núcleo $K\in L^2(\mu^{\otimes3})$ y $S=S_i$ escribamos $B_i K$ para la densidad de la imagen de $K\,d\mu^{\otimes3}$ por $S_i$. En términos de la media condicional $b(s)=\mathbb E[K\mid S_i=s]$,

$$
B_iK(s)=r_i(s)b(s),\qquad
\|B_iK\|_2^2\le\|r_i\|_\infty\|K\|_2^2 .                         \tag{3}
$$

En efecto, $\int r_i |b|^2\le\|K\|_2^2$ por Jensen. Para un monomio cúbico con tres factores sin conjugar, la sustitución en (1) sin la fase común da la transformada con signo positivo de $B_3K$ con $K=f\otimes h\otimes l$. Con dos factores sin conjugar y uno conjugado se obtiene la de $B_1K$ con $K=f\otimes h\otimes\bar l$. Las otras dos posibilidades son las conjugadas. En particular los cuatro tipos se transforman en funciones de $L^2(dt)$ por Plancherel. El producto de dos de estas funciones es integrable, como requería (1).

Agrupamos los monomios según su carga, el número de factores sin conjugar menos el número de conjugados. Cargas distintas son ortogonales tanto en el producto gaussiano como en el término restado de (1), por la rotación global. Para carga tres se simetriza $K$ en las tres variables. Para carga uno se simetriza en las dos primeras y se reemplaza cada monomio por

$$
Z(f)Z(h)\overline{Z(l)}
-\langle f,l\rangle Z(h)-\langle h,l\rangle Z(f),\qquad
\langle f,l\rangle=\int f\bar l\,d\mu,
$$

pasando los términos lineales sobrantes al grado inferior. Así el cúbico corregido es ortogonal a los lineales. En la otra mitad de las cargas se conjuga esta construcción. Para cada uno de los dos tipos positivos, la norma gaussiana al cuadrado de la parte cúbica corregida es $c_i\|K\|_2^2$, donde $c_3=6$, $c_1=2$. Para verlo, en la regla de emparejamientos de la gaussiana circular las contracciones internas se cancelan por la resta anterior. Quedan las $3!$ biyecciones en el primer caso y las $2!\,1!$ en el segundo, iguales tras simetrizar. La propia regla se obtiene expandiendo en coordenadas independientes de la base ortonormal, ya que una coordenada $W$ cumple $\mathbb E_G W^j\bar W^k=\mathbf1_{j=k}j!$.

En $\mathcal L_a(|P|^2)$ la parte de grado inferior conserva su norma gaussiana al cuadrado. Cada bloque cúbico contribuye exactamente

$$
\begin{aligned}
c_i\|K\|_2^2-a\|B_iK\|_2^2
 &=c_i\|K-b(S_i)\|_2^2\\
 &\quad+\int r_i(s)\big(c_i-a r_i(s)\big)|b(s)|^2\,ds .
\end{aligned}                                                    \tag{4}
$$

Esto demuestra que el primer punto implica el segundo. Recíprocamente, los núcleos de rango finito son densos, incluso los obtenidos de exponenciales, por Stone y Weierstrass en $I^3$ y simetrización. Los correctores lineales de esos núcleos siguen siendo combinaciones de las mismas variables de tiempo. Por (3) se puede pasar al límite en (4). Si $a r_i>c_i$ en un conjunto de medida positiva, se toma por $K$ el indicador de su preimagen por $S_i$, que respeta las simetrías. Se obtiene una cantidad estrictamente negativa, lo que demuestra la necesidad.

## 3. Restricciones de radio

Para un factor y una coordenada de tiempo, [CobybAI, ecuación (10)](https://github.com/cobybAI/erdos-241-autoconvolution/blob/70bdabadae4f68a93487c831921d021bf4167cd9/Erdos241.md#L241-L265) ya obtiene el margen $2-\sqrt2$ respecto de $4$ mediante el cálculo gaussiano siguiente. Lo reproducimos para distinguir su papel del argumento para varios factores y de la optimalidad sobre todos los filtros.

Para $j=1$ en (2) solo queda acotar $\mathcal L_a(|Z(f)P|^2)$ por $C\mathbb E_G|P|^2$. Basta hacerlo con $\mathbb E_G$ en ambas expresiones, pues en el miembro que hay que acotar la corrección se resta y es no negativa antes de restar. En una base que empieza por $f$, fijamos las demás coordenadas y escribimos $W=Z(f)$, $u=|W|^2$. El peso $u$ no mezcla cargas en la coordenada $W$. En los grados hasta dos, las cargas $\pm1,\pm2$ dan cocientes de Rayleigh $2,3$ por los momentos factoriales. En carga cero, la base ortonormal $1,u-1$ da la matriz de multiplicación comprimida

$$
\begin{pmatrix}1&1\\1&3\end{pmatrix}.
$$

Su mayor autovalor es $2+\sqrt 2<4$. Integrando las otras coordenadas se obtiene la cota, y para polinomios de grado a lo sumo uno basta la constante $2$.

Para $j=2$ ponemos $Z_i=Z(f_i)$. Podemos tratar por separado cada carga de $P$, pues el peso es invariante por rotación. Para constantes basta $C^2-2C>0$ y la positividad del término final. Para las partes lineales, por homogeneidad y conjugación podemos suponer $P=Z(h)$ con $\|h\|_2=1$. Sean $G$ la matriz de Gram de $f_1,f_2,h$ y

$$
t=|\langle f_1,h\rangle|^2+|\langle f_2,h\rangle|^2,\qquad
u=|\langle f_1,f_2\rangle|^2 .
$$

Las contribuciones de grado menor que seis suman $C^2-C(2+t)$. Para el término restante, el valor gaussiano es el permanente de $G$, por emparejamientos. Su diferencia con el determinante es $2(t+u)$ por las tres transposiciones. La resta de (1) es

$$
a\int|\Phi_{f_1}\Phi_{f_2}\Phi_h|^2
=a\|B_1(f_1\otimes f_2\otimes\bar h)\|_2^2\le2
$$

por (3) y el primer punto del teorema. Aquí se puede conjugar el tercer factor dentro del módulo, lo que permite usar $r_1$ incluso si el producto original tiene carga tres. En total queda al menos

$$
C^2-C(2+t)+2t+2u-2=(C-2)(2-t)+2u\ge0.
$$

La desigualdad es estricta para esta parte lineal, pues $t=2$ implica $u=1$.

Para $j=3$ basta $P=1$. Los términos dobles tienen media gaussiana $1+|\langle f_i,f_l\rangle|^2\ge1$, y $\mathcal L_a(|Z_1 Z_2 Z_3|^2)\le\mathbb E_G|Z_1 Z_2 Z_3|^2\le 6$ por Hölder y $\mathbb E_G|Z_i|^6=6$. La cota inferior es $C^3-3C^2+3C-6>0$. Así se obtiene el tercer punto, que contiene el segundo al tomar $j=0$. El paso a una constante mayor se sigue desarrollando cada factor como el original más una constante positiva.

**Optimalidad para filtros arbitrarios.** Incluso con $\mu=g\,dx$ y $a=2/\beta$ no se puede disminuir $C$ en (2). En la prueba con un factor tomamos $P$ asociado a un autovector unitario superior en la base $1,|Z(f)|^2-1$. Su coeficiente $\alpha$ en el segundo vector es no nulo. Con un valor candidato $C'<C$ el resultado es

$$
C'-C+a|\alpha|^2\int|\Phi_f|^6.
$$

Tomamos $f=\mathbf1_J/\sqrt{\mu(J)}$ con $J$ intervalos de longitud decreciente a cero en un compacto del interior de $I$. Entonces $\|\Phi_f\|_\infty\le\sqrt{\mu(J)}$ y $\|\Phi_f\|_2^2=\int |f|^2g^2$ está acotada por Plancherel y la acotación local de $g$. El término integral tiende a cero. Esto no demuestra optimalidad al restringir los filtros a coordenadas de tiempo.

## 4. Qué anula la forma cuadrática

Para $\mu=g\,dx$ y $a=2/\beta$, las dos densidades son $r=g^{*3}$. El [descenso estricto demostrado en la nota continua](continuo.md) da $a r=2$ exactamente en $I$ y $a r<2$ fuera. En la completación de los núcleos en norma gaussiana, (4) muestra que todos los vectores nulos son sumas de los cúbicos corregidos de carga uno con

$$
K(x,y,z)=b(x+y-z),\qquad b\in L^2(r\,ds),\qquad
b=0\text{ fuera de }I\text{ casi por doquier para }r\,ds,
$$

y sus análogos de carga negativa. No hay bloque de carga tres ni componente de grado inferior en esta descomposición ortogonal. En términos de la variable de tiempo $X(t)$ el bloque de carga uno procede de filtrar $(|X(t)|^2-2)X(t)$ por la frecuencia total. Esta descripción agota las anulaciones de la forma de grado tres. La extensión a momentos superiores o a una ley de probabilidad sigue siendo una condición adicional.


**Positividad estricta en dimensión finita.** En el óptimo y para $C=4$, (2) es estricta para todo polinomio no nulo tras identificar las dependencias lineales de los filtros. Para $j=1,2,3$ se ve en las cotas del apartado 3 y en el margen de pasar de $2+\sqrt2$ a $4$. Para $j=0$, ningún núcleo no nulo de la forma anterior puede ser suma finita de tensores simples. En efecto, extiéndase $b$ por cero fuera de $I$. Las secciones $b(x+y-z)$ como funciones de $(x,y)$ pertenecerían para casi todo $z$ a un mismo espacio de dimensión finita. Pero $g*g$ tiene densidad positiva casi por doquier en $(-1,1)$, y para $z$ interiores distintos las traslaciones $b(s-z)$ son linealmente independientes en $L^2((g*g)(s)\,ds)$ cuando las secciones pertenecen a ese espacio. Sus soportes esenciales están en $[-1,1]$ y los extremos derechos son distintos. En toda combinación finita se aísla sucesivamente el extremo más a la derecha. Hay arbitrariamente muchos valores admisibles de $z$ porque $\mu$ es una probabilidad sin átomos. Esto contradice el rango finito.
