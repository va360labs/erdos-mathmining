# Cuántos grafos alcanzan o rozan el mínimo del problema 614 de Erdős

Valentín Ayesa · 30 de diciembre de 2026 · Investigación con OpenAI Codex (GPT-6). [Antecedentes, revisión y experimentos](RESEARCH.md).

**Resultado parcial.** Para $k\ge500$ y $k+2\le n\le 3k-2$ contamos los grafos simples sobre un conjunto fijo de $n$ vértices etiquetados que cumplen la condición del problema y tienen exactamente $j$ aristas más que el mínimo. El intervalo de $j$ llega al menos hasta $\lfloor k/2\rfloor$. La tercera banda incluye una configuración con tres caminos que comparten extremos. Las condiciones sobre sus aristas dependen unas de otras.

## Enunciado y antecedentes

[Problema 614](https://erdosproblemaday.com/problem/614). Determinar el número mínimo $f(n,k)$ de aristas de un grafo $G$ de orden $n$ en el que todo conjunto de $k+2$ vértices induce un subgrafo de grado máximo al menos $k$. En el complemento $H$ se prohíbe un conjunto de ese tamaño cuyo subgrafo inducido tenga grado mínimo al menos dos. Llamaremos buenos a los conjuntos no vacíos que inducen grado mínimo al menos dos, y admisibles a los complementos que cumplen la prohibición.

La reducción al complemento figura en [Tang y Ma](https://github.com/QuanyuTang/erdos-614-turan-reduction). Los valores del mínimo en todo el intervalo tratado aquí ya aparecen en [Ovul, teoremas A, B y C](https://github.com/tunaovul/erdos614-certified-values/blob/f9ce18b7a65b09dfc3e0f7888fcddf9df623ad56/THRESHOLDS.md). [Aperezlillo](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/c447d3023d1ad1cdf0d69aadf9fa83eb3beef380/PROOF.md) probó la estabilidad y contó los minimizadores en las dos primeras bandas. Nuestra prueba de estabilidad adapta su argumento de muestreo y contracción, con otras constantes, y lo prolonga hasta incluir la tercera banda. La contribución propuesta es la clasificación en esa banda y el recuento conjunto para todas las desviaciones indicadas, incluidas las configuraciones desconectadas y los núcleos incompletos. No resolvemos el problema para parámetros arbitrarios.

## Teorema

Sean $k\ge500$, $p=k+1$, $n=p+q$, $1\le q\le 2k-3$ y

$$
B=\binom p2+q,\qquad
b=\mathbf1_{q\ge k}+\mathbf1_{q\ge\lceil 3k/2\rceil-1}.
$$

Entonces $f(n,k)=\binom n2-B-b$. Para cada $0\le j\le \lfloor k/2\rfloor+b$ la fórmula de la sección 3 cuenta exactamente todos los grafos $G$ pedidos con $f(n,k)+j$ aristas.

Más precisamente, si $e(H)\ge B-\lfloor k/2\rfloor$, la admisibilidad equivale a la siguiente descripción.

1. Hay un conjunto $W$ de $p$ vértices que carece de $\mu\le\lfloor k/2\rfloor+2$ de sus posibles aristas. Al contraerlo a una raíz $z$ y quitar las aristas internas, se obtiene un grafo simple $R$. Cada arista en $z$ lleva como etiqueta su extremo original de $W$.
2. Las aristas de $R$ que pertenecen a algún ciclo forman el conjunto vacío, un único ciclo o un grafo theta, es decir, tres caminos de longitudes positivas entre los mismos dos extremos, disjuntos salvo en esos extremos.
3. Todo ciclo que evite $z$ tiene longitud al menos $k$ y distinta de $k+2$. Todo ciclo por $z$ tiene longitud al menos $k+1$. Si mide $k+1$, las dos etiquetas de sus aristas en $z$ coinciden o son vértices no adyacentes de $H[W]$. Si mide $k+2$, las dos etiquetas son distintas.

El conjunto $W$ es único.

## 1. Estabilidad hasta $3k-2$ vértices

Supongamos que $H$ es admisible. Pongamos $D=\lfloor k/11\rfloor\ge45$. Eliminemos sucesivamente vértices de grado inferior a $D$ y llamemos $W$ al resto, de tamaño $w$. El proceso respeta cualquier subgrafo inducido de grado mínimo al menos $D$, por lo que su resultado es único.

Si $w\ge p+1$, muestreemos uniformemente $p+1$ vértices de $W$. Dada la inclusión de un vértice, entre $D$ vecinos fijados de antemano se deben omitir al menos $D-1$ para que tenga grado inferior a dos en la muestra. Para cada elección de esos $D-1$ vecinos la probabilidad es a lo sumo $((w-1-p)/(w-1))^{D-1}\le(2/3)^{D-1}$. El número esperado de vértices de grado inferior a dos es a lo sumo

$$
(p+1)D(2/3)^{D-1}\le12D^2(2/3)^{D-1}<1.
$$

La última cantidad es inferior a uno en $D=45$ y decrece desde ahí. Habría un conjunto bueno de tamaño $p+1$, imposible. Por otra parte,

$$
k^2/2\le e(H)\le w^2/2+(3k-w)k/11.
$$

La cota superior es convexa y estrictamente inferior a $k^2/2$ en $w=0$ y en $w=3k/4$. Así $3k/4<w\le p$.

Partimos de $S=W$. Mientras al contraer $S$ quede algún ciclo de longitud a lo sumo $D-2$, incorporamos a $S$ todos los vértices de ese ciclo salvo la raíz. Aquí dos aristas paralelas cuentan como un ciclo de longitud dos. Cada vértice incorporado recibe dos vecinos de apoyo por las aristas originales del ciclo. Si alguno de esos apoyos está en $W$, se marca para no retirarlo. Como mucho se marcan dos vértices por paso.

No se puede superar $p$. En la primera superación habrían ocurrido a lo sumo $p-w+1$ pasos, y para volver a $p+1$ sobrarían como mucho $D-3$ vértices. Quedarían más de $k/4-4\ge D$ vértices de $W$ sin marcar, pues $w-2(p-w+1)> k/4-4$. Retirando de ellos el exceso, los demás de $W$ conservarían al menos tres vecinos internos y los incorporados conservarían sus dos apoyos. Resultaría un conjunto prohibido.

La contracción final $J$ es simple y sus ciclos miden al menos $D-1$. Su grado medio es inferior a $12/5$. En efecto, en caso contrario retiramos vértices de grado a lo sumo uno sin disminuir la media. En el resto de orden $N$ y media $a\ge12/5$ se elige una arista orientada uniforme y se prolonga el paseo uniformemente sin retroceso inmediato hasta una longitud $h=\lfloor(D-2)/2\rfloor$. Cada arista orientada del paseo es uniforme, ya que cada continuación hacia una arista concreta tiene $d-1$ predecesoras posibles con probabilidad de transición $1/(d-1)$, siendo $d$ el grado del vértice de transición. El paseo es simple y lo determinan sus extremos, pues dos paseos diferentes producirían un ciclo de longitud a lo sumo $2h<D-1$.

La esperanza del logaritmo del inverso de la probabilidad del paseo está acotada superiormente por $\log(N^2)$, por la concavidad del logaritmo. A su vez es

$$
\log(Na)+(h-1)\frac{\sum_v d(v)\log(d(v)-1)}{Na}
\ \ge\ \log(Na)+(h-1)\log(a-1),
$$

por convexidad de $x\log(x-1)$ para $x\ge2$. Por tanto $N\ge(12/5)(7/5)^{h-1}>33(D+1)>3k$. La desigualdad estricta central se comprueba en $D=45,46$ y, al subir dos unidades, la izquierda se multiplica por $7/5$ y la derecha por menos. Esto contradice $N\le n$.

Sea $d=p-w$. Las aristas en $S$ se acotan por $\binom w2+(|S|-w)D$ usando el orden original de eliminación. Las restantes se cuentan en $J$. Se deduce

$$
e(H)\le B-d\big((p+w-1)/2-D\big)+(q+d)/5+6/5.
$$

Si $d\ge2$ el factor de pérdida por vértice supera $(7/8-1/11)k$, mientras que $q+d<9k/4$. Si $d=1$, la pérdida es al menos $10k/11$ y el término agregado es a lo sumo $2k/5+4/5$. En ambos casos se contradice $e(H)\ge B-k/2$. Luego $w=p$ y $S=W$. Ahora $R=J$ y $\mu\le k/2+q/5+6/5<k-2$.

## 2. Ciclos, estructura y valor del mínimo

En $W$ dos vértices cualesquiera tienen un vecino común, pues faltan menos de $p-2$ aristas. Hay triángulos por cada vértice. Cualquier subconjunto de tamaño $3\le u<p$ puede crecer en un vértice con dos vecinos en él, ya que de otra manera faltarían al menos $(u-1)(p-u)\ge p-2$ aristas.

Si un ciclo contiene $s\le k-1$ vértices exteriores a $W$, se le añaden $p+1-s$ vértices de $W$. Para un ciclo sin raíz se parte de un triángulo cualquiera. Si pasa por la raíz y las dos etiquetas coinciden, se parte de un triángulo que contenga esa etiqueta. Si son distintas se parte de ambas y un vecino común, pues cada etiqueta también tiene un vecino en el ciclo exterior. Aplicar el crecimiento anterior da un conjunto prohibido. Esto demuestra las cotas inferiores de longitud. Un ciclo sin raíz de longitud $k+2$ está directamente prohibido. En los ciclos por la raíz, si la longitud es $k+1$ y las etiquetas son distintas y adyacentes, se cierra el recorrido con la arista entre ellas. Si la longitud es $k+2$ y coinciden, basta identificar los extremos del recorrido. Ambos casos producirían un conjunto prohibido.

Como $|V(R)|=q+1\le2k-2$, dos ciclos distintos no pueden ser disjuntos ni coincidir en un solo vértice. Si hay dos, se obtiene un theta al tomar en el segundo un tramo fuera del primero entre visitas sucesivas al primero. La suma de las longitudes de sus tres caminos es al menos $\lceil3k/2\rceil$, sumando las cotas de los tres ciclos. El theta tiene al menos $\lceil3k/2\rceil-1>k+2$ vértices.

No puede haber una arista cíclica fuera de ese theta. Un ciclo que la use debe cortar al theta en al menos dos vértices por la misma cota de orden. Por tanto hay un camino adicional entre dos vértices distintos del theta, con interior fuera de él y aristas nuevas. La unión de las cuatro rutas tiene $L$ aristas y $L-2$ vértices, luego $L\le2k$.

- Si los extremos del camino adicional están en una misma ruta del theta, el tramo entre ellos y el nuevo camino dan un ciclo disjunto en aristas del formado por las otras dos rutas. Así $L\ge2k$. En la igualdad las aristas quedan cubiertas por esos dos ciclos.
- En otro caso los extremos son interiores a rutas diferentes. La unión es una subdivisión de $K_4$. Los cuatro ciclos correspondientes a sus triángulos cubren cada arista dos veces y dan $2L\ge4k$.

En ambos casos la igualdad fuerza que estén presentes todos los vértices de $R$, incluida la raíz, y que todos los ciclos usados midan exactamente $k$. Alguno pasa por la raíz, imposible.

Sea $r=0,1,2$ según no haya parte cíclica, haya un ciclo o haya un theta. Si $c$ es el número de componentes de $R$, entonces $e(R)=q+1-c+r$ y $e(H)=B+1-c+r-\mu$. Esto da la cota prometida $\mu\le\lfloor k/2\rfloor+2$. En toda descripción como la del teorema, $H[W]$ tiene grado mínimo al menos $k-\mu\ge D$. Por ello $W$ sobrevive a las eliminaciones y, una vez comprobada la admisibilidad, la cota $w\le p$ prueba la unicidad.

**Suficiencia.** Proyectemos un hipotético conjunto prohibido al contraer $W$. Todo vértice seleccionado fuera de $W$ conserva al menos dos vecinos en la proyección, ya que $R$ es simple. Hay al menos uno y por tanto hay un ciclo. No hay dos, pues se necesitaría todo el theta y hay a lo sumo $k+2$ vértices. Si el ciclo evita la raíz, quedan a lo sumo dos vértices de $W$ seleccionados. Sin ninguno la proyección sería exactamente un ciclo de longitud $k+2$. Con uno o dos, el grado de la raíz en la proyección es a lo sumo uno, ya que de otro modo todos los grados serían al menos dos y un grafo con un solo ciclo y esa propiedad es el ciclo mismo. Una sola incidencia exterior no basta para completar los grados de los vértices de $W$. Si el ciclo pasa por la raíz la proyección es exactamente el ciclo. Para longitud $k+1$ habría que usar dos etiquetas distintas adyacentes, y para $k+2$ una misma etiqueta en las dos incidencias. Las longitudes mayores no caben. Esto prueba la equivalencia.

**Óptimo.** Para $r\ge1$ hacen falta $q\ge k$ vértices exteriores. Para $r=2$, si el theta evita la raíz, hacen falta $q\ge\lceil3k/2\rceil-1$. Si la contiene, al menos dos de sus ciclos miden al menos $k+1$, de manera que la suma de las longitudes de los caminos es al menos $\lceil3k/2\rceil+1$ y se obtiene la misma cota sobre $q$. Así $r\le b$. El máximo $B+b$ se alcanza con $W$ completo y $R$ conexo. Para $b=0$ basta un árbol. Para $b=1$ se usa un ciclo exterior de longitud $k$ unido a la raíz por una arista. Para $b=2$ se usa un theta exterior de longitudes $\lfloor k/2\rfloor,\lceil k/2\rceil,\lceil k/2\rceil$ unido a la raíz por una arista. Los sobrantes se añaden como hojas. Esto prueba la fórmula de $f$.

## 3. Recuento de los grafos etiquetados

Fijemos $s=b-j$ y $W$. Daremos la suma exacta por cada $W$. Se multiplica al final por $\binom np$. Para una parte cíclica de rango $r$ y $c\ge1$ componentes en $R$, el número de aristas que faltan en $W$ es

$$
\mu=r+1-s-c.
$$

Se omite el sumando si $\mu<0$. Usamos $(a)_h=a!/(a-h)!$ y tomamos coeficientes binomiales imposibles iguales a cero. Cada sumando es el producto de los tres factores siguientes.

### A. Posiciones exteriores de la parte cíclica

Sea $u$ el número de sus vértices distintos de $z$.

- Si $r=0$, el factor es uno y $u=0$.
- Si $r=1$, se suman longitudes $k\le t\le q+1$. Para cada una se considera el ciclo sin raíz, con $u=t$, y el ciclo que incluye la raíz, con $u=t-1$. El factor es $\binom qu(t-1)!/2$ en ambos casos.
- Si $r=2$, se suman ternas ordenadas de longitudes positivas $a_1,a_2,a_3$. Escribimos $L=a_1+a_2+a_3\le q+2$. Cada par de longitudes suma al menos $k$. El theta con sus dos extremos ordenados y sus caminos numerados tiene $t=L-1$ posiciones. Se considera la raíz fuera del theta, con $u=t$, o bien se elige cualquiera de las $t$ posiciones para la raíz, con $u=t-1$. El factor por elección es $(q)_u/12$. En efecto, cada theta etiquetado tiene dos elecciones del primer extremo y seis numeraciones de sus rutas, incluso cuando algunas longitudes coinciden. Dos rutas de longitud uno son imposibles.

Se omite toda elección que no respete las restricciones de longitud del teorema o tenga $u>q$.

### B. Etiquetas en los ciclos y aristas ausentes en el núcleo

Consideremos solo las incidencias de la raíz en la parte cíclica. Hay cero, dos o tres. Para cada partición de estas incidencias en $d$ bloques se asignan las mismas etiquetas exactamente dentro de cada bloque. Si en un ciclo de longitud $k+2$ las dos incidencias de la raíz están en el mismo bloque se descarta la partición. Para cada ciclo por la raíz de longitud $k+1$ que usa bloques distintos, se exige la ausencia de la arista entre sus dos etiquetas en $W$. Sea $h$ el número de pares diferentes de bloques a los que se impone esa ausencia. El segundo factor es la suma sobre particiones permitidas de

$$
(p)_d\binom{\binom p2-h}{\mu-h}.
$$

La partición vacía aporta $\binom{\binom p2}{\mu}$. Esta forma de contar incorpora todas las restricciones simultáneas. En particular, si las mismas dos incidencias pertenecen a ciclos de longitudes $k+1$ y $k+2$, deben llevar etiquetas distintas y no adyacentes.

### C. Bosques y etiquetas restantes

Al contraer toda la parte cíclica a un solo vértice, quedan exactamente bosques de $c$ componentes. Levantar una arista de esos bosques permite elegir libremente su extremo en la parte contraída. Cada vértice exterior de la parte contraída aporta una opción y la raíz aporta $p$ opciones por sus etiquetas. Por tanto a cada arista del bosque se le asigna el producto de los pesos de sus extremos. Las expansiones no crean ciclos adicionales porque cada arista del bosque es un puente.

Hay $a=q-u$ vértices ordinarios de peso uno. Si $r=0$ queda un vértice especial de peso $p$. Si la parte cíclica contiene la raíz queda uno especial de peso $p+u$. En otro caso, para $r>0$, quedan dos especiales de pesos $p,u$. La suma de los pesos siempre es $n$.

Para $i\ge0$ y $\epsilon=0,1$ definimos

$$
C_\epsilon(a,i)=\frac{a!}{i!}[t^a] e^{nt}(t-t^2/2)^i(1-t)^\epsilon,
$$

con valor cero si $i<0$. El tercer factor es

$$
\begin{cases}
C_1(a,c-1),&\text{un especial},\\
pu\,C_0(a,c-1)+C_1(a,c-2),&\text{dos especiales}.
\end{cases}
$$

Para verificarlo, sea $T=T(x)=x\exp(T)$ la serie generadora exponencial de árboles etiquetados con raíz, obtenida separando los hijos de la raíz. La de árboles sin raíz es $U=T-T^2/2$, pues $xU'=T$ marca un vértice y $T'=T/(x(1-T))$. Un árbol con un vértice especial de peso $v$ tiene serie $e^{vT}$ en los vértices ordinarios, al elegir sus ramas. Para dos especiales juntos en un árbol se obtiene $pu\,e^{(p+u)T}/(1-T)$, separando las ramas de los extremos y la sucesión de árboles con raíz a lo largo del camino entre ellos. En componentes distintas se obtiene $e^{(p+u)T}$. Las $i$ componentes sin vértices especiales aportan $U^i/i!$.

El cambio de variable $x=t e^{-t}$ en la extracción del coeficiente da

$$
[x^a]F(T(x))=[t^a]F(t)(1-t)e^{at},
$$

por sustitución en el residuo formal $F(T(x))\,dx/x^{a+1}$. Aplicarlo a los productos anteriores demuestra el tercer factor. El código calcula los coeficientes con enteros mediante las identidades que resultan de derivar la serie y después multiplicarla por $1-t$,

$$
C_0(a,i)=n C_0(a-1,i)+C_1(a-1,i-1),\qquad
C_1(a,i)=C_0(a,i)-a C_0(a-1,i),
$$

para $a\ge1$, con $C_\epsilon(0,i)=\mathbf1_{i=0}$.

Estos tres factores agotan las elecciones por la unicidad de $W$, de la parte cíclica y de los puentes. Se suman para cada $c$ posible y cada plantilla del apartado A, y se multiplica por $\binom np$, como se indicó al inicio. El paso al complemento preserva el número de grafos etiquetados.

### Agrupación usada en el programa

Para evitar recorrer cada terna, a suma $L$ fija se toman los excesos $x_i=L-a_i-k$. Son no negativos y suman $2L-3k$. Recíprocamente, toda terna no negativa con esa suma sirve para las cotas básicas de longitud, pues $L\le2k-1$ implica $x_i\le2L-3k<L-k$ y por ello $a_i\ge1$. Las reglas de ciclos solo distinguen entre $0,1,2$ y al menos $3$. En cada una de las $4^3$ clases se resta el mínimo de cada coordenada y se distribuye el resto entre las coordenadas libres por composición débil. Por simetría, cada coordenada libre recibe la misma suma total de incrementos.

Esto basta incluso para una raíz interior a una ruta. En la primera hay $a_1-1=L-k-1-x_1$ huecos. Multiplicamos su contribución global por tres al sumar todas las ternas ordenadas. Los ciclos por la raíz tienen excesos $x_2,x_3$ y el otro tiene exceso $x_1$. Si la raíz es un extremo hay dos posiciones y cada uno de los tres ciclos pasa por ella. Los cálculos usan solo enteros y el divisor 12 se aplica a la suma total.
