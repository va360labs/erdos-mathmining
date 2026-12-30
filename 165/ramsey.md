# Grafos de Ramsey sin triángulos con grados prescritos y error cuantitativo

## 1. Resultado

Todos los logaritmos son naturales. Para cada entero $n$ suficientemente grande escribimos

$$L=\log n,\qquad d=\sqrt{nL},\qquad \gamma=\frac{\log L}{L}.$$

**Teorema.** Sobre los mismos $n$ vértices hay dos grafos simples $F\subseteq G$, con $G$ sin triángulos, tales que se cumplen simultáneamente las propiedades siguientes.

1. Para toda lista de enteros $b_v$ de suma par con $|b_v-d|\le \gamma d/8$, existe $F\subseteq H\subseteq G$ con grado $b_v$ en cada vértice $v$.
2. Sean $k$ entero y $\eta=k/d-1$. Para ciertas constantes absolutas $A,c>0$, para todo

$$ A\frac{\log L}{L}\le\eta\le\frac{1}{200}, $$

cada conjunto de $k$ vértices induce en $F$ al menos

$$ c\,\frac{\eta^2}{\log(1/\eta)}\, k L $$

aristas. En particular todos los grafos intermedios tienen independencia a lo sumo $(1+O(\log L/L))d$.

La primera propiedad permite tomar, por ejemplo, el entero par más próximo a $d$ como grado común. Para cada $k$ en el rango, con $\eta=k/d-1$, la segunda propiedad sigue prohibiendo conjuntos independientes de tamaño $k$ después de eliminar en cada vértice menos de $c\,\eta^2 L/\log(1/\eta)$ aristas. La suma de los grados eliminados sobre el conjunto acota el doble del número de aristas internas eliminadas.

El orden $\log n$ de este presupuesto por vértice, para $\eta$ acotado inferiormente por una constante positiva, es el mayor posible salvo constantes en los grafos $H$ de la primera propiedad. En un conjunto uniforme de $k$ vértices, el número de vecinos de cada vértice dado tiene ley hipergeométrica y media a lo sumo $2L$. La probabilidad de tener al menos $\lceil20L\rceil$ vecinos allí es a lo sumo $(e/10)^{20L}=o(1/n)$. Por la unión sobre los vértices existe un conjunto así con grado interno máximo a lo sumo $20L$, y basta borrar sus aristas internas.

Sea $M_{\rm reg}(t)$ el máximo orden de un grafo regular sin triángulos de independencia menor que $t$. Como consecuencia, para alguna constante absoluta $C>0$ y $t$ suficientemente grande,

$$ R(3,t)>M_{\rm reg}(t)\ge \left\lfloor\frac{t^2}{2\log t+C\log\log t}\right\rfloor. $$

En efecto, para el orden de la derecha, $L=2\log t-\log\log t+O(1)$. Entonces $d/t=1-((C+1)/4+o(1))\log\log t/\log t$. Tomando $C>2A$, incluso el primer $k$ admisible es menor que $t$. La constante principal $1/2$ en la cota inferior ordinaria es de Hefty, Horn, King y Pfender. La cota superior asintótica de Erdős 165 sigue pendiente.

## 2. Modelo y etapas de la prueba

Partimos de la construcción de [Hefty, Horn, King y Pfender, en adelante HHKP, §§2–4](https://arxiv.org/abs/2510.19718v3). Se mantiene su regla de supresión de triángulos. Aumentamos el tamaño medio de las fibras a una potencia fija mayor de $L$, marcamos una reserva de aristas y contamos aparte los vértices ya contenidos en grandes vecindades. El último paso reduce el error de entropía precisamente cuando dos vecindades casi llenan el conjunto candidato. Incluimos la prueba de las estimaciones del modelo que usamos, con parámetros que varían con $n$.

Pongamos

$$ s=L^{32},\quad m=\lfloor n/s\rfloor,\quad p=\frac{(1+\gamma/2)d}{2n},\qquad q=p(1-\gamma). $$

Sea $\pi$ una inyección uniforme de los $n$ vértices en $[m]\times[m]$. Escribimos $\pi_R,\pi_B$ para las dos coordenadas. Independientemente de $\pi$ tomamos dos grafos de Erdős y Rényi de parámetros $m,p$, uno por color. Cada arista de cada grafo se marca con probabilidad $\gamma$, independientemente de las demás. El estado de una pareja de coordenadas de un color es ausente, presente marcada o presente sin marca. La probabilidad del último estado es $q$.

Una arista del grafo de coordenadas de color $C$ da todas las aristas de ese color entre las dos fibras correspondientes. Puede haber dos copias de una arista, una por color. Se evalúan todos los triángulos en este multigrafo inicial, con sus colores. Para cada triángulo monocromático se borra la arista cuyos extremos tienen las dos coordenadas mayores en su color. Para cada triángulo de dos colores se borra la arista del color que aparece una vez. Se toma la unión de todos los borrados. En $G$ se conservan los pares con alguna copia superviviente y en $F$ los que tienen alguna copia superviviente sin marca. En particular $G$ es simple y sin triángulos. La reserva es $J=G\setminus F$, donde la diferencia se refiere solo a las aristas.

Primero demostraremos la propiedad 2 y después completaremos los grados en $J$. En toda la prueba un suceso de alta probabilidad tiene probabilidad $1-o(1)$ al crecer $n$. Los errores de las estimaciones siguientes son uniformes para los enteros $k$ del rango, en particular $d\le k\le 2d$. Solo se emplean cotas de concentración elementales y el teorema de factores de Tutte.

## 3. Vecindades grandes y pequeñas

Un centro es un índice $x\in[m]$ de un color $C$. Escribimos $N_x$ para los vértices con coordenada $C$ adyacente a $x$ en el grafo de coordenadas de ese color. Incluimos el color en el índice de los centros. Para un candidato $I$ de $k$ vértices ponemos $X_x=I\cap N_x$. Se dice que el centro es grande para $I$ si $|X_x|>k/L^{10}$.

**Estimaciones simultáneas.** Con alta probabilidad se cumplen las siguientes propiedades.

- Todas las fibras tienen tamaño a lo sumo $2s$. Todos los grados de los grafos de coordenadas son a lo sumo $2pm$ y todas las vecindades $N_x$ tienen tamaño $(1+O(L^{-10}))pn$.
- Dos centros distintos del mismo color tienen a lo sumo $L$ vecinos comunes en el grafo de coordenadas. Sus vecindades levantadas se cortan en a lo sumo $2sL$ puntos. Para centros de colores distintos el corte tiene tamaño a lo sumo $L^3$.
- Para todo $I$ hay a lo sumo $3L^{10}$ centros grandes. En cada color, para los centros que no son grandes, se tiene

$$ \left|\bigcup_{x\ {\rm no\ grande}}\binom{X_x}{2}\right|=O(k^2/L^{10}).\tag{1} $$

Aquí y en lo que sigue un par es un subconjunto de dos puntos distintos.

**Demostración.** Las fibras tienen distribución hipergeométrica con media $n/m=(1+o(1))s$. Para los grados proyectados se aplica Chernoff con media $(m-1)p$. Condicionando a las fibras de tamaño a lo sumo $2s$, cada grado levantado es suma de indicadores independientes de parámetro $p$ con pesos a lo sumo $2s$ y media $p(n-O(s))$. Para desviación relativa $L^{-10}$ el exponente de concentración es de orden al menos $pn/(sL^{20})\gg L$. El número de vecinos comunes en una misma capa es binomial de media a lo sumo $mp^2=O(L^{-31})$. Para colores distintos, fijados los dos grafos proyectados con los grados acotados, la intersección se obtiene muestreando sin reemplazo un rectángulo de proporción a lo sumo $4p^2$ en la cuadrícula. La media es $O(L)$. Las cotas indicadas se siguen por unión sobre a lo sumo $O(n^2)$ sucesos.

Probamos (1) para un color. Para las estimaciones probabilísticas siguientes fijamos solo $\pi$ con las fibras acotadas. Sean $Y=\pi_C(I)$, $w_y=|I\cap\pi_C^{-1}(y)|$ y $A_{xy}$ los indicadores de adyacencia de ese color, con $A_{xx}=0$. Escribimos $D_x=\sum_y A_{xy} w_y=|X_x|$. Los pares de una misma fibra suman a lo sumo $ks$ al contarlos una sola vez. Para $D_x\le t=n^{1/8}$ contamos los pares de fibras distintas mediante

$$ W_x=\mathbf 1_{\{D_x\le t\}}\sum_{y\ne z}A_{xy}A_{xz}w_yw_z. $$

Los $x\in Y$ aportan a lo sumo $kt^2$. Los demás $W_x$ son independientes, están entre 0 y $t^2$ y la suma de sus esperanzas es a lo sumo $mp^2 k^2=O(k^2/L^{31})$. Aplicando Chernoff a las variables divididas por $t^2$, la probabilidad de superar $k^2/L^{11}$ es a lo sumo $\exp(-\Omega(k^2/(t^2 L^{11})))$. Esto permite la unión sobre los a lo sumo $n^k$ conjuntos y todos los $k$.

Para $t<D_x\le k/s^2$ tomamos niveles diádicos $(u,2u]$ que empiezan en $t$, truncando el último. Si hay $b=\lceil 200sk/u\rceil$ centros en un nivel, entre ellos y $Y$ hay al menos $bu/(4s)$ aristas distintas pues un peso es a lo sumo $2s$ y cada arista se usa a lo sumo dos veces. Para un conjunto de centros fijado hay a lo sumo $bk$ posibles aristas. La probabilidad es a lo sumo

$$ (4e s k p/u)^{bu/(4s)}\le n^{-bu/(36s)}. $$

En efecto $4e s k p/u\le n^{-1/9}$ para $n$ suficientemente grande. Como $b=o(k)$, esto permite la unión sobre $n^{k+b}$ elecciones y sobre los niveles. En ausencia del exceso, la contribución a la suma de cuadrados es $O(\sum_u s k u)=O(k^2/s)$.

Para $D_x>k/s^2$ se usa el control de intersecciones anterior. No puede haber $\lceil 2s^2\rceil$ centros así en los dos colores juntos, pues la suma de sus tamaños superaría $2k$, y la suma de intersecciones dos a dos es $O(s^5L)=o(k)$. Por la misma cuenta la suma de todos estos tamaños es a lo sumo $k+o(k)$. Los que no son grandes aportan a la suma de cuadrados $O(k^2/L^{10})$ y hay a lo sumo $3L^{10}$ centros grandes. Esto concluye la prueba.

## 4. Contar tras separar las grandes vecindades

Enumeramos una lista fija de a lo sumo $3L^{10}$ centros que serán candidatos a ser exactamente los grandes. Se permiten dos designaciones adicionales, una por color presente en la lista, para señalar un centro de tamaño asignado máximo en ese color. Para todos los pasos hay a lo sumo $\exp(O(L^{11}))$ elecciones. Revelamos primero los estados de todas las parejas proyectadas incidentes en la lista en su propio color. Las vecindades correspondientes son franjas de la cuadrícula. Revelamos qué etiquetas de los $n$ vértices caen en su unión y sus imágenes. Los vértices restantes conservan una inyección uniforme en el producto de los complementos de las dos familias de coordenadas. No se condiciona a que la lista sea correcta ni a las estimaciones simultáneas.

Sea $S$ la parte de $I$ elegida en la unión de franjas. Asignamos cada elemento de $S$ al primer centro de la lista que lo cubre. Denotamos por $a_i k$ los tamaños asignados y por $z_C$ la suma de los $a_i$ del color $C$. Escribimos $b_C$ para el mayor $a_i$ de ese color, o cero si no hay ninguno. Definimos

$$ w=1-z_R-z_B,\qquad r=z_R-b_R+z_B-b_B,\qquad v=w+r=1-b_R-b_B. $$

Trabajamos únicamente con datos que puedan cumplir las cotas del §3. Entonces $b_C\le(1+O(L^{-10}))pn/k$, de donde $v\ge 1-(1+O(L^{-10}))(1+\gamma/2)/(1+\eta)\ge\eta/2\ge1/L$ para $n$ grande y $A$ suficientemente grande. Hay a lo sumo $O(kL^{10})$ vértices en las franjas. Las dos franjas designadas contienen juntas a lo sumo $k$ vértices por la misma cota para $pn$. Para elegir sus partes asignadas se pueden considerar las dos franjas como copias disjuntas, de tamaño total a lo sumo $k$. Se omiten a lo sumo $vk$ posiciones. Fuera de las partes designadas se escogen $rk\le vk$ vértices entre $O(kL^{10})$. El orden fijo recupera sus asignaciones. Para tamaños fijados, el número de posibilidades para $S$ es a lo sumo

$$ \exp(20vk\log L) \tag{2} $$

para $n$ grande, por $\binom{a}{b}\le(ea/b)^b$, la monotonía de $b\log(ea/b)$ para $b\le a$ y $v\ge1/L$. Si hay un solo color o ninguno se omiten las franjas ausentes. Los valores enteros de todos los tamaños utilizados aquí y más adelante se pueden enumerar a coste $\exp(O(L^{11}))$.

Quedan por elegir $wk$ etiquetas fuera de las franjas. Hay a lo sumo $\binom n{wk}$ posibilidades, cuyo logaritmo está acotado por

$$ \tfrac12 wk L + 3vk\log L. $$

En efecto $n/k\le\sqrt n$ y $w\log(e/w)\le v\log(e/v)$. Para una elección fija revelamos sus imágenes sucesivamente. Sea $e_C k$ el número de veces que se repite una coordenada $C$, contando como vistas desde el principio las de $S$. En cada paso hay a lo sumo $k$ valores vistos por coordenada. Cada dimensión del producto restante tiene tamaño al menos $m/2$ porque cada centro usa a lo sumo $2pm$ coordenadas. La probabilidad condicional de repetir una coordenada indicada es a lo sumo $8k/m$ y la de repetir ambas a lo sumo $(8k/m)^2$, aun descontando los puntos de la cuadrícula ya asignados. Por unión sobre a lo sumo $4^{wk}$ patrones, el logaritmo de la probabilidad de los recuentos indicados es a lo sumo

$$ -\tfrac12 (e_R+e_B) k L + 72vk\log L, $$

ya que $8k/m\le n^{-1/2}L^{35}$ y $e_R+e_B\le2w$. Con $u=w-e_R-e_B$, la combinación con (2) da como cota para el número esperado de candidatos, para los datos enumerados,

$$ \exp\left(\tfrac12 ukL+100vk\log L\right). \tag{3} $$

El número de candidatos es aleatorio. Esta cota se usará multiplicada por una cota uniforme de la probabilidad condicional en el resto de la exposición. En (3) se permiten repeticiones. Para contar los ensayos usaremos ahora que hay muy pocas dentro de las franjas en la coordenada opuesta.

Tras completar $\pi$, las $z_B k$ etiquetas asignadas a centros azules están en la unión de franjas azules. Necesitamos que sus coordenadas rojas sean distintas salvo pocas repeticiones. Para tenerlo simultáneamente, condicionemos **solo para demostrar esta propiedad** a los dos grafos proyectados con grados acotados. Para cada lista fija, la unión de franjas azules usa a lo sumo $6L^{10}pm$ columnas. Su intersección con la muestra tiene tamaño $O(kL^{10})$ en el suceso del §3. Condicionando al número de puntos en esas columnas, sus imágenes son una muestra uniforme sin reemplazo en el rectángulo. Si son $b=O(kL^{10})$, en cada paso la probabilidad de repetir fila es a lo sumo $2b/m$ para $n$ grande. La probabilidad de al menos $L^{60}$ repeticiones es a lo sumo

$$ \left(\frac{2e b^2}{m L^{60}}\right)^{L^{60}}=\exp(-\Omega(L^{60}\log L)) $$

como cota superior, pues $b^2/m=O(L^{53})$. Se entiende redondeado el umbral. Esta cota permite la unión sobre todas las listas y ambos colores. Incorporamos la propiedad a los sucesos simultáneos de alta probabilidad. Por tanto, para los candidatos que interesan,

$$ \ell_C=|\pi_C(I)|\ge (z_{\bar C}+w-e_C)k-O(L^{60})=(1-z_C-e_C)k-O(L^{60}), \tag{4} $$

donde $\bar C$ denota el otro color. La pérdida de coordenadas propias de una franja queda así permitida en su totalidad.


## 5. Exposición de parejas proyectadas

Fijados los datos revelados y toda la inyección, quedan independientes los estados de las parejas proyectadas no incidentes en la lista. Para cada color $C$ consideramos las $\binom{\ell_C}{2}$ parejas de coordenadas de $I$. Haremos ensayos con las siguientes exclusiones.

- Excluimos las parejas incidentes en centros de la lista en ese color. Son $O(kL^{10})$.
- En ambos colores excluimos las proyecciones de todos los pares de vértices de $I$ que estén juntos en alguna de las franjas de la lista. Estos pares están determinados. En el color propio de cada franja, la exclusión cuesta a lo sumo $\binom{\lfloor 2pm\rfloor}{2}$ parejas. En el opuesto cuesta a lo sumo $\binom{|X_i|}{2}$ para el centro $i$. Las intersecciones del §3 implican que $\sum_i(|X_i|-a_i k)$ está acotada por una potencia fija de $L$, de modo que el coste en los dos colores juntos es a lo sumo $\tfrac12 k^2\sum_i a_i^2 + O(k^2/L^{10})$. Usamos $pm=O(k/L^{32})$ en el color propio.
- Revelamos todas las parejas de la capa cuyo estado aún se desconoce, incluso las excluidas de los ensayos y las externas a la proyección de $I$, en orden lexicográfico por el menor extremo y después por el mayor. Una pareja candidata $y<z$ no excluida cuenta como ensayo salvo si ya se ven aristas del mismo color $xy,xz$ para algún $x<y$. Las dos preceden a $yz$ o ya se revelaron con la lista. La decisión de realizar el ensayo es por tanto anterior a ver su estado. Las parejas omitidas por esta regla desde centros ajenos a la lista son a lo sumo $O(k^2/L^{10})$ en el suceso favorable, por (1).

En las proyecciones de pares ignoramos las imágenes con las dos coordenadas iguales. Se entiende que la lista es la correcta y se cumplen las estimaciones simultáneas solo al deducir las cotas sobre resultados de la exposición. El procedimiento, incluidas sus exclusiones por lista, puede ejecutarse para cualquier resultado.

Sea $M$ el total de ensayos de las dos capas. Por (4) y las exclusiones,

$$
 M/k^2\ge \Phi-O(L^{-10}),\qquad
 \Phi=\tfrac12\sum_{C=R,B}(1-z_C-e_C)^2-\tfrac12\sum_i a_i^2.
 \tag{5}
$$

Un éxito es una arista proyectada presente sin marca. La componente monocromática de la regla de borrado no puede destruir las copias de un éxito, pues se habría omitido su ensayo. Tampoco puede borrarse una de esas copias dentro de $I$ por un centro de la lista del color opuesto, por la segunda exclusión.

Para manejar la dependencia de los demás borrados, expongamos primero el azul y después el rojo, completando cada capa. Llamemos excepcionales a los ensayos rojos cuya pareja de coordenadas aparece entre las proyecciones rojas de pares en algún $X_x$ con $x$ azul ajeno a la lista. Antes de empezar la capa roja ya se sabe qué parejas pueden ser excepcionales. El número de estos ensayos está acotado por $O(k^2/L^{10})$ en el suceso favorable por (1). Todo éxito rojo no excepcional da una arista de $F[I]$ porque sobrevive en cada par de $I$ que lo realiza. Éxitos rojos distintos dan aristas distintas.

Sean $U_R,U_B$ los números de éxitos de las dos capas y $Y_R$ el de éxitos rojos no excepcionales. El criterio de ensayo en cada color depende solo de su propio orden y de la información inicial, de modo que $U_R,U_B$ no cambian al invertir el orden de las capas. Para el caso $U_R\ge U_B$ asignamos a cada éxito rojo excepcional un factor $\exp(t)$, y a cualquier otro éxito un factor $\exp(-t)$, con $t>0$. Los fracasos y las parejas no ensayadas llevan factor uno. Dividimos cada factor por su esperanza condicional inmediatamente anterior, que para los ensayos vale $1-q+q\exp(\pm t)$. El producto normalizado tiene esperanza uno por esperanza iterada, incluso con las decisiones adaptativas. El producto sin normalizar es

$$ \exp(t(U_R-U_B-2Y_R)). $$

En el evento $U_R\ge U_B$ y $e(F[I])\le y$ este último es al menos $\exp(-2ty)$. Por $\log(1+x)\le x$, el logaritmo del producto de normalizadores en el suceso favorable es a lo sumo

$$ -q(1-e^{-t}) M+O(q e^t k^2/L^{10}). $$

Por Markov y (5), incluyendo el caso simétrico que expone primero el rojo, la probabilidad condicional de tener la lista correcta, las estimaciones favorables y $e(F[I])\le y$ es a lo sumo

$$
 2\exp\left(-q k^2\Phi + O\big(q k^2 (e^{-t}+ e^t/L^{10})\big)+2ty\right). \tag{6}
$$

Más precisamente, en (6) el coeficiente de $qk^2e^{-t}$ puede tomarse uno, ya que $\Phi\le1$. En ningún paso dividimos por la probabilidad de tener la lista correcta o una realización favorable.

## 6. Ganancia en el exponente

Sea $A_C=z_C+e_C$. Entonces $0\le A_C\le1$, $A_R+A_B=1-u$ y

$$
 \Phi=u+\tfrac12\sum_C\left(A_C^2-\sum_{i\text{ de color }C}a_i^2\right)
 \ge u+\tfrac12\sum_C A_C(A_C-b_C).
$$

En particular, para $\kappa=k/d=1+\eta$,

$$ \kappa\Phi-u\ \ge\ \eta v/4. \tag{7} $$

En efecto, si $u>1/4$ basta $\Phi\ge u$ y $v\le1$. Si $u\le1/4$ y ambos $A_C\ge1/8$, la suma de corrección con el factor $1/2$ es al menos $(e_R+e_B+r)/16$. Si uno es menor que $1/8$, el otro es mayor que $5/8$ y su $b_C$ es a lo sumo $0.51$. Entonces la corrección supera $0.03$ y $e_R+e_B+r\le2$. Así, en ambos casos con $u\le1/4$ se tiene

$$
 \kappa\Phi-u\ge \eta u+(e_R+e_B+r)/100
 =\eta w+(1/100-\eta)(e_R+e_B)+r/100\ge\eta v.
$$

Esta estimación vale incluso para $u$ negativo. Necesitamos además que la pérdida por separar la reserva sea pequeña también cuando $v$ es pequeño. Se tiene $-v\le -w\le u\le\Phi$ y

$$
 \Phi\le u+\tfrac12\sum_C(A_C^2-b_C^2)
 \le u+\sum_C(A_C-b_C)=v,
$$

pues $0\le b_C\le A_C\le1$.

Tomamos $t=4\log(1/\eta)$ e $y=10^{-5}\eta^2 kL/\log(1/\eta)$. Multiplicamos (3) por (6) y sumamos sobre las listas y parámetros. El logaritmo de la cota, para cada $k$ y tomando el peor conjunto de parámetros, es a lo sumo

$$
 -\tfrac12 kL(\kappa\Phi-u)+100vk\log L+
 kL\left(\eta^4+8\cdot10^{-5}\eta^2+\gamma v+O(\eta^{-4}L^{-10})\right)
 +O(L^{11}). \tag{8}
$$

Aquí $q k^2=(1-\gamma/2-\gamma^2/2)\kappa kL/2$, $\kappa\le1.005$ y $|\Phi|\le v$. La primera cantidad es a lo sumo $-\eta v kL/8$. Tenemos $v\ge\eta/2$, $\gamma\le\eta/A$ y $\eta\ge A\log L/L$. Al dividir por $\eta v kL$, los términos positivos se acotan por $101/A+2\eta^2+1.6\cdot10^{-4}+o(1)$, pues $\eta^{-6} L^{-10}=o(1)$. Así para $A=10^5$, por ejemplo, (8) es a lo sumo $-\eta v kL/16$ para $n$ suficientemente grande, uniformemente en el rango. Su exponencial es sumable sobre los $k$ considerados con suma $o(1)$. Añadimos una sola vez la probabilidad $o(1)$ de fallo de las estimaciones simultáneas. Esto prueba la propiedad 2, por ejemplo con $c=10^{-5}$.

El término $v$ en el coste de enumeración es importante. Si se usa un error $O(k\log L)$ incluso al llenar casi por completo dos vecindades, el término garantizado por (7) puede ser solo del orden de $\eta^2 k L$. Esa comparación por sí sola no alcanza la escala elegida de $\eta$.

## 7. Grados y cortes de la reserva

Escribimos $D=\gamma d$. Probaremos con alta probabilidad, uniformemente en los vértices,

$$
 d_F(v)=(1-\gamma/2)d+o(D),\qquad d_J(v)=D+o(D). \tag{9}
$$

Antes de los borrados y contando las copias con multiplicidad, en cada color los grados sin marca tienen media condicional a $\pi$ igual a $q(n-O(s))$ y los marcados a $p\gamma(n-O(s))$ para fibras acotadas. Las desviaciones son $o(D)$ simultáneamente por Chernoff con pesos a lo sumo $2s$, por ejemplo usando desviación $d/L^9$. Sumando colores se obtienen las expresiones de (9) con error $o(D)$.

Controlamos las pérdidas por vértice.

* Para un índice rojo $x$, dado solo su vecindario en el grafo proyectado rojo, si su grado es a lo sumo $2pm$ el número de aristas entre esos vecinos es binomial de media $O(p^3m^2)=O(pm L^{-31})$. Por Chernoff con alta probabilidad para todos los índices ese número es a lo sumo $pm/L^{10}$. Una arista roja incidente en $x$ que participa en un triángulo rojo debe ir a un extremo de alguna de esas aristas. Al levantar, se pierden por vértice a lo sumo $4spm/L^{10}=o(D)$ copias rojas por este motivo.
* Fijados $\pi$ y el grafo azul, para un vértice $v$ incluimos en $S_v$ todos los vecinos azules y todos los vértices alcanzables desde $v$ por dos pasos azules en el grafo inicial. Con grados proyectados azules y fibras acotados, $|S_v|\le 2s(2pm+(2pm)^2)=O(n/L^{31})$. El número de vecinos rojos de $v$ en $S_v$ es una suma de indicadores independientes de parámetro $p$ con pesos a lo sumo $2s$ y media $O(pn/L^{31})$. La probabilidad de superar $d/L^{10}$ es $\exp(-\Omega(d/(sL^{10})))$ o menor. Esto cubre tanto las copias rojas borradas en triángulos mixtos como todos los pares dobles incidentes en $v$.
* El intercambio de colores da las cotas restantes. Se aplica la unión después de cada condicionamiento. La simplificación de los pares dobles, incluida la prioridad de las copias sin marca para $F$, afecta a lo sumo a las copias ya acotadas.

Para conjuntos disjuntos $S,T$ tenemos simultáneamente, escribiendo $e_J(S,T)$ para las aristas entre ellos y $e_J(S)$ para las internas,

$$
 e_J(S,T)\le D|S||T|/n+o(D)(|S|+|T|),\qquad
 2 e_J(S)\le D|S|^2/n+o(D)|S|. \tag{10}
$$

En efecto basta acotar las copias marcadas iniciales. Para cada color, condicionando solo a la inyección con fibras acotadas, los dos conteos son sumas de indicadores independientes de parámetro $p\gamma$ con pesos a lo sumo $8s^2$. Sus medias son a lo sumo $p\gamma |S||T|$ y $p\gamma|S|^2$. Con $x=|S|+|T|$ o $x=|S|$, ambas son $O(Dx)$. Bernstein para una desviación $Dx/L$ da probabilidad a lo sumo $\exp(-\Omega(Dx/(s^2 L^2)))$ para $x>0$. Puesto que $D/(s^2L^2)\gg L$ con cociente tendiendo a infinito, domina las $(2n)^x$ elecciones. Se suman los dos colores, usando $2p\gamma=(1+o(1))D/n$. La reserva solo ha podido perder aristas respecto al multigrafo marcado.

## 8. Completar los grados

Elegimos una realización con todas las propiedades precedentes. Para la lista del teorema pedimos en la reserva el grado $f(v)=b_v-d_F(v)$. Por (9) está entre $(3/8-o(1))D$ y $(5/8+o(1))D$, y su suma es par.

Usamos el [teorema de factores de Tutte, en la forma del teorema 4.1 de las notas de Hamel](https://personal.math.ubc.ca/~anstee/2016ZoeHamel.pdf#page=14). Para conjuntos disjuntos $S,T$ basta probar

$$
 f(S)+\sum_{v\in T} d_{J-S}(v)-f(T)\ \ge\ q(S,T),
$$

donde $f(S)=\sum_{v\in S}f(v)$ y $q(S,T)$ cuenta las componentes $C$ de $J-S-T$ con $f(C)+e_J(C,T)$ impar. Para $x=|S|+|T|>0$, por (9) y (10) el lado izquierdo es al menos

$$
 (3/8-o(1))Dx-e_J(S,T)\ge(1/8-o(1))Dx,
$$

usando $|S||T|/n\le x/4$. Toda parte $C$ de tamaño a lo sumo $n/2$ tiene al menos $(1/2-o(1))D|C|$ aristas salientes por (9) y (10). Esto implica conexión de $J$. Sumando sobre las componentes de $J-S-T$ de tamaño a lo sumo $n/2$, todas sus aristas salientes llegan a $S\cup T$, que tiene suma de grados a lo sumo $(1+o(1))Dx$. En total hay a lo sumo $3x$ vértices en estas componentes, luego $q(S,T)\le 3x+1$, suficiente porque $D$ tiende a infinito. Para $x=0$ la conexión y la paridad dan $q=0$. El factor así obtenido, unido a $F$, da el grafo pedido. La realización inicial no depende de la lista.
