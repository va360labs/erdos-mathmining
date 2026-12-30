# Una barrera óptima de multiplicidad para la vía cuadrática de Ramsey diagonal

**Resultado parcial sobre el problema 1029 de Erdős.** El objeto que optimizamos es la probabilidad media de una camarilla monocromática en una familia de coloraciones aleatorias. Deducimos los umbrales de dos criterios suficientes para evitar todas las camarillas. Sigue abierta la divergencia de $R(k,k)/(k2^{k/2})$.

## Modelo

Sean $n=k-1$, $m=\binom k2$, $p_k=2^{1-m}$ y $r$ un entero positivo. Suponemos

$$
\frac{2r-n}{k^{5/6}\sqrt{\log k}}\longrightarrow\infty .
\tag{A}
$$

Esto admite, por ejemplo, dimensión $2r$ equivalente a $1.1k$, o $2r=n+\lceil k^{0.9}\rceil$ ajustando la paridad. Sea $Q$ cualquier forma cuadrática sobre $\mathbb F_2^{2r}$ con polar no degenerada. En cada vértice se sortea una etiqueta $X_i$ uniforme independiente y se genera el bit de cada pareja mediante

$$
b_{ij}=Q(X_i+X_j).
$$

Permitimos datos auxiliares independientes de esas etiquetas. Usamos cualquiera de estas dos versiones.

* **Muestreo independiente.** Cada vértice tiene un tipo adicional i.i.d. en un espacio de probabilidad. Los datos de cada pareja se calculan por una misma función medible simétrica de los dos tipos.
* **Tabla finita.** En $L=L(k)$ vértices, con $L/k^2$ tendiendo a infinito, se da una tabla determinista arbitraria de datos por pareja. Se evalúa una muestra uniforme de $k$ vértices distintos.

Los datos son dos probabilidades $s_0,s_1$ de pintar rojo según el valor del bit. Se usan monedas independientes por pareja dadas las etiquetas y los datos. Sea $\beta=s_0+s_1-1$, el doble de la desviación respecto de un medio si el bit se alimenta con una moneda justa. Se admite cualquiera de estas condiciones.

1. $\beta$ tiene el mismo signo débil para todas las parejas, salvo conjuntos de medida nula. No hay restricción sobre su magnitud.
2. El signo puede variar y la familia $m|\beta|$ es uniformemente integrable para una pareja aleatoria. Es decir,

$$
\lim_{A\to\infty}\limsup_{k\to\infty}
\mathbb E\big[m|\beta|\ \mathbf 1_{\{m|\beta|>A\}}\big]=0.
\tag{B}
$$

En particular se admiten sesgos de ambos signos acotados en valor absoluto por $C/m$. Las distribuciones y las reglas pueden cambiar con $k$. La primera condición incluye sumar módulo dos cualquier grafo fijo en $L$ vértices y aplicar después una misma transición binaria estocástica en todas las aristas. La suma previa intercambia las entradas y conserva el sesgo.

**Teorema.** En ambas versiones y bajo cualquiera de las dos condiciones, si $D_k$ es la probabilidad de monocromaticidad en la muestra dividida por $p_k$, entonces

$$
\liminf_{k\to\infty} D_k\ \ge\ \gamma
=\min_{x\ge0}\frac12\left(e^{-x}+\sum_{j\ge0} Z(j)\frac{x^j}{j!}\right)
=0.7430320220\ldots ,
\tag{C}
$$

donde

$$
Z(u)=\sum_{j\ge0}(-1)^j2^{-uj-\binom j2}
\prod_{i=1}^{\lfloor j/2\rfloor}(1-4^{-i})^{-1}.
$$

El ínfimo de los límites inferiores sobre todas las sucesiones admisibles es el indicado. La construcción que lo alcanza es anterior. No se afirma que cada dimensión por separado lo alcance.

La optimización en (C) va más allá de la barrera de López Sanz con $(n-r)_+=o(n)$ y una transición común. Incluye la zona intermedia de dimensiones y transiciones que dependen de la pareja. Aquí se usa que los patrones proceden de una población grande. No se propone (C) para una plantilla arbitraria sobre exactamente $k$ posiciones. En [RESEARCH.md](RESEARCH.md) se compara también con Mitchell y Shanahan.

## Consecuencia directa para dos criterios de Ramsey

En la tabla finita escribamos $P_S$ para la probabilidad de monocromaticidad en el $k$-conjunto $S$. En el modelo de tipos generamos $L$ vértices y usamos probabilidades incondicionales. En ambos casos la media de $P_S$ es $p_kD_k$.

* El criterio de primer momento $\sum_S P_S<1$ exige

$$
\binom Lk p_k\le \gamma^{-1}+o(1).
$$

* En el criterio simétrico del lema local, un suceso por conjunto y dependencia cuando dos conjuntos se cortan, el número de vecinos más uno es $J=\binom Lk-\binom{L-k}k$. La condición $eJ\max_S P_S\le1$ exige

$$
eJp_k\le\gamma^{-1}+o(1).
$$

Son umbrales asintóticamente ajustados para esos criterios. En la construcción de igualdad todos los $P_S$ son iguales, así que cualquier margen constante por debajo de $\gamma^{-1}$ basta. Para el segundo criterio se usa que cada suceso es independiente del conjunto de sucesos sobre conjuntos disjuntos del suyo, por las variables de vértice y de pareja que lo generan.

En términos del número de vértices, como $L/k^2$ diverge, $\binom Lk=(1+o(1))L^k/k!$ y $J=(1+o(1))kL^{k-1}/(k-1)!$ por inclusión y exclusión hasta pares. Respecto de las escalas $(k!/p_k)^{1/k}$ y $((k-1)!/(ekp_k))^{1/(k-1)}$ de esos dos criterios con aristas justas, la mayor razón posible es en ambos casos

$$
1+\frac{\log(1/\gamma)+o(1)}{k}.
$$

Para la alcanzabilidad se puede tomar primero cualquier margen constante y después hacerlo tender a cero. Redondear $L$ es despreciable a estas escalas. Esto descarta obtener la divergencia de 1029 por dichos criterios dentro del modelo. No da una cota superior para $R(k,k)$, ni restringe métodos que aprovechen más información que esas probabilidades.

## Reducción a marcas y pesos

En cada pareja escogemos un bit auxiliar $H$ de tal modo que al sumar $H$ al bit inicial y luego forzar con probabilidad $|\beta|$ el color favorecido se recuperen $s_0,s_1$. El bit cero representa el rojo. Si $0\le\beta<1$, el color forzado es rojo y la probabilidad de $H=1$ es $\theta=(s_1-\beta)/(1-\beta)=(1-s_0)/(1-\beta)$. Así las dos probabilidades resultantes son $\beta+(1-\beta)(1-\theta)=s_0$ y $\beta+(1-\beta)\theta=s_1$. Si $-1<\beta<0$ el color forzado es azul y la probabilidad de $H=1$ es $\theta=s_1/(1+\beta)$, dando $(1+\beta)(1-\theta)=s_0$ y $(1+\beta)\theta=s_1$. En ambos casos $\theta$ está en el intervalo unidad. Si $|\beta|=1$ se ignora la entrada y se puede tomar $H=0$. Usamos monedas independientes para $H$ y para la marca de color forzado, condicionando en los datos. Denotamos por $T$ el grafo de las parejas marcadas. Para la primera condición, intercambiamos los nombres de los colores si hace falta, de manera que solo se fuerce rojo.

Para un grafo $G$ sobre $k$ vértices sea $W(G)=2^m\Pr((b_{ij})=G)$, identificando un grafo con los bits de sus aristas. Llamemos $a=a(G)$ a la mitad del rango de la matriz de adyacencia restringida como forma bilineal al espacio de paridad par. Ponemos $d=n-r$, $u=a-d$, $z=Z(0)$ y $\delta=Z(1)-z$. Usamos las estimaciones del [manuscrito 14 de López Sanz, secciones 3 y 4](https://github.com/llopez-s/erdos-1029-ramsey/blob/0f53eecc6f95b9eece1d5ebbc8dc652e84241ec2/multiplicity.pdf). En particular, uniformemente en el patrón,

$$
W(G)\ge z-o(1),\qquad
W(G)\ge Z(j)-o(1)\quad(u\ge j,\ j\ge0\ \text{fijo}).
\tag{D}
$$

Si $u\ne0$, se tiene $W(G)\ge z+\delta-o(1)$. Para $u=-1$ véase la identidad $Z(-1)=Z(1)$ en [canal.md](canal.md). En particular para todo entero fijo $u$ la cota inferior es $\min(1,Z(u))-o(1)$.

Necesitamos también una cota uniforme cuando $u$ es negativo grande. La deducimos aquí de las fórmulas exactas de esa misma sección. Existen constantes absolutas $c_1,c_2>0$ tales que, para $k$ suficientemente grande,

$$
W(G)\ge c_1\exp\big(c_2(d-a)^2\big)\qquad (a\le d).
\tag{E}
$$

En efecto, para la forma de patrón $q(v)=\sum_{ij\in G}v_i v_j$ sobre el espacio par, separamos sus $a$ planos no degenerados y ponemos $f=r-a$, $t=n-2a$. Así $f\ge r-n/2$ diverge uniformemente y $t-f=d-a$. Tras prescribir los planos, los factores que preceden al peso residual en la fórmula exacta están acotados inferiormente por una constante positiva. Esto se sigue del producto de $(1-4^{-i})$ y de los factores $1\pm2^{-f}$ o $1-4^{-f}$. Quedan dos casos.

* Si $q$ se anula en el radical, queda el peso $U_{\pm,f}(t)$ de $t$ vectores singulares ortogonales dos a dos en dimensión $2f$, normalizado por $2^{t(t+1)/2}$. Partimos de $U_{\pm,f}(f)$, acotado por debajo por una constante positiva por (D) aplicada con $n=r=f$ y patrón cero. Después de $j$ vectores, su subespacio tiene dimensión $l\le f$. Para la siguiente elección el factor normalizado es $2^{j-l}(1\pm2^{-(f-l)})$, por el cociente ortogonal. En signo negativo se tiene $l\le f-1$. En ambos signos el factor es al menos $2^{j-f}$.
* Si la restricción de $q$ al radical es lineal no nula, queda el peso $I_{f-1}(t-1)$ de $t-1$ vectores ortogonales dos a dos en dimensión simpléctica $2(f-1)$, normalizado por $2^{\binom{t-1}2}$. Al extender $j$ vectores el factor es $2^{j-l}$ con $l\le\min(j,f-1)$, al menos $2^{\max(0,j-f+1)}$.

En cada caso el peso residual es al menos una constante por $2^{\binom{d-a}2}$, lo que prueba (E) ajustando las constantes.

En una sucesión de $D_k$ acotados, $2D_k$ domina $\mathbb E[\mathbf 1_{\{T=\varnothing\}}(W(H)+W(\bar H))]$. Por (E) se cumple la hipótesis (3) de [rangos.md](rangos.md). Además $\mathbb E|T|=O(1)$ por (B) en el caso de ambos signos. Con un solo signo se sigue de $2D_k\ge(z-o(1))\mathbb E2^{|T|}$, sumando los posibles patrones en las aristas forzadas. Por tanto se aplican los dos lemas de [rangos.md](rangos.md) bajo (A).

## Conclusión

[La prueba para un solo signo](canal.md) usa los dos lemas, pivotes en las aristas marcadas y una estimación del coste de los patrones de rango bajo. [La extensión](extension.md) demuestra la segunda condición y justifica el paso a tablas finitas en ambas pruebas. Basta considerar sucesiones acotadas de $D_k$ al probar la cota inferior, pues las que tengan límite inferior finito admiten una subsucesión convergente a él.

Para alcanzar la constante se toma $r=n$, $Q$ de signo negativo, $H=0$, y se fuerza rojo en cada pareja con probabilidad $x_*/m$, siendo $x_*$ el minimizador de (C). Por ejemplo se puede usar $Q(v,w)=v\cdot w+v_1+w_1$ en dos bloques de $n$ coordenadas. El cálculo de López Sanz en la sección 5 del mismo manuscrito da $D_k=F(x_*)+o(1)$. En efecto, para $p=x_*/m$ la expansión exacta es

$$
2D_k=(1-p)^m W(K_k)+\sum_J p^{|J|}W(J).
$$

Aquí $J$ es el conjunto de aristas azules previas que es necesario forzar para obtener rojo. A cada nivel fijo $|J|=j$ predominan los emparejamientos, cuyo peso tiende a $Z(j)$. El patrón completo tiene peso tendente a uno y los pesos están acotados en esta dimensión, lo que permite tomar el límite en la serie. Esta construcción satisface las dos condiciones y vale en las dos versiones del modelo.
