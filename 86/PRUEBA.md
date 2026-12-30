# Hipercubos sin cuadrados con indicadores de grado hasta cuatro

Valentín Ayesa · 30 de diciembre de 2026 · Investigación con OpenAI Codex (GPT-6).

**Resultado parcial para el [problema 86 de Erdős](https://erdosproblemaday.com/problem/86).** El texto principal cubre los indicadores cúbicos. El [apéndice](APENDICE.md) extiende el resultado hasta el grado cuatro. El problema sin hipótesis algebraicas queda abierto.

Sea $V=\mathbb F_2^n$. El indicador de la dirección $i$ de un subgrafo de $Q_n$ es $f_i(x)\in\{0,1\}$ según esté o no la arista entre $x$ y $x+e_i$. Por tanto $f_i(x)=f_i(x+e_i)$. Usamos polinomios multilineales sobre $\mathbb F_2$ y escribimos $p_i=\mathbb E_x f_i(x)$, donde la media es real. La densidad de aristas es la media de los $p_i$. La condición de no tener cuadrados es

$$
 f_i(x)f_i(x+e_j)f_j(x)f_j(x+e_i)=0 \quad (i\ne j,\ x\in V).
$$

**Teorema 1.** Dados $\eta>0$ y un entero $m\ge1$, existe una constante $N(m,\eta)$ independiente de $n$ tal que, en cualquier subgrafo de $Q_n$ sin cuadrados, hay a lo sumo $N(m,\eta)$ direcciones con las dos propiedades siguientes.

- $p_i\ge 1/2+\eta$.
- El indicador $f_i$ es una función arbitraria de a lo sumo $m$ polinomios de grado a lo sumo dos. Los polinomios y la función pueden variar según $i$.

**Teorema 2.** Para cada $\eta>0$ hay una constante $C(\eta)$ independiente de $n$ que acota el número de direcciones de grado a lo sumo tres y densidad al menos $1/2+\eta$ en un subgrafo sin cuadrados. En particular, si todos los indicadores tienen grado a lo sumo tres, el máximo de la densidad de aristas tiende a $1/2$.

Para el caso cuadrático, Liuning Peng obtuvo un [resultado previo más preciso](https://hexagonmath.org/2612.01960v1) que da una cota cuantitativa óptima en infinitas dimensiones mediante la correlación no positiva de dos direcciones densas. La proposición 1.5 de ese trabajo exhibe direcciones cúbicas densas con correlación positiva. Aquí se extrae de muchas direcciones una pareja con estructura común, sin suponer esa desigualdad de correlación.

## 1. Hechos preliminares

Para un polinomio cuadrático $P$ (permitimos grado menor), sea $B_P(x,y)=P(x+y)+P(x)+P(y)+P(0)$. Su rango es el de esta forma bilineal. Es subaditivo en sumas de polinomios.

- Si el rango es $r$, $P$ es función de a lo sumo $r+1$ formas lineales. En efecto, se eligen $r$ formas cuyo núcleo común es el radical. En el radical $P-P(0)$ es lineal. Se extiende esa forma a todo $V$ y se resta de $P$, quedando una función constante en cada clase del radical.
- El sesgo absoluto $|\mathbb E_x(-1)^{P(x)}|$ es a lo sumo $2^{-r/2}$. Al elevar al cuadrado y sustituir el segundo argumento por $x+h$, la media interior en $x$ es cero salvo si $h$ está en el radical.
- Si $Q$ es una lista de $b$ cuadráticas y toda combinación no nula de sus índices da rango al menos $T$, en cualquier subespacio afín no vacío de codimensión a lo sumo $a$ las probabilidades de los valores de $Q$ difieren de $2^{-b}$ en a lo sumo $2^{a-T/2}$. Basta desarrollar el indicador de la fibra por caracteres. Para los coeficientes no triviales la restricción pierde como mucho $2a$ de rango, ya que restringir filas y columnas a un subespacio de codimensión $a$ resta a lo sumo $a$ en cada operación. En particular, si $2^{a+b-T/2}<1$ todos los valores se realizan. Para cualquier función $[0,1]$-valuada de la lista, la diferencia de medias respecto de la uniforme es a lo sumo $2^{a+b-T/2}$.

Usaremos solo el teorema finito de Ramsey para pares. Extraer tantos índices como se desee significa que para cada tamaño final prescrito basta un tamaño inicial finito que depende de los parámetros indicados. Se puede aplicar repetidamente si todas las cantidades de colores y tamaños finales se fijan en orden inverso.

## 2. Separar las cuadráticas compartidas y privadas

Supongamos que disponemos de tantas direcciones del teorema 1 como se desee. Escribamos $P_i$ para la lista de $m$ cuadráticas de la dirección $i$, añadiendo ceros si es necesario. Basta tratar el caso $0<\eta<1/2$, pues disminuir el umbral solo amplía la clase de direcciones que se cuentan. Consideremos una sucesión finita de umbrales con $R_0=1$, y para cada $R=R_t$ pongamos

$$
 L=m(R+1)+m,\qquad A=2L+2m,\qquad
 T=R_{t+1}>2R,\qquad 2^{A+2m-(T-R)/2}<\eta/2.
$$

Basta elegir $2^{2m}+1$ intervalos abiertos consecutivos $(R_t,R_{t+1})$. Para cada pareja ordenada por $i<j$, las $2^{2m}$ combinaciones $a\cdot P_i+b\cdot P_j$ dejan al menos un intervalo vacío de rangos. Se colorea la pareja por el primer intervalo vacío y el conjunto de combinaciones de rango a lo sumo su extremo inferior. Ramsey permite suponer el mismo $R,T$ y el mismo conjunto $D\subseteq\mathbb F_2^m\oplus\mathbb F_2^m$ para todas las parejas. Hay solo un número finito de umbrales, así que los tamaños necesarios después se pueden tomar máximos sobre ellos.

$D$ es un subespacio por subaditividad y $2R<T$. Las combinaciones pequeñas de una sola lista forman el mismo subespacio $N$ en cada índice, pues en una terna $i<j<l$ el índice central ocupa los dos puestos. Si $(a,b)\in D$, sumando las combinaciones de $(i,j)$ e $(i,l)$ obtenemos rango a lo sumo $2R$ para $b\cdot P_j+b\cdot P_l$, luego $(b,b)\in D$. Análogamente $(a,a)\in D$, y por tanto $a+b\in N$.

Sea $S=\{a:(a,a)\in D\}$. Elegimos una base de $N$, la completamos a una de $S$ mediante vectores $c_1,\ldots,c_h$ y luego a una del espacio de coeficientes mediante $d_1,\ldots,d_b$. Apartemos un índice de referencia $i_0$. Ponemos

$$
 C=(c_t\cdot P_{i_0})_{t=1}^h,\qquad Q_i=(d_t\cdot P_i)_{t=1}^b.
$$

Para cualquier par restante, toda combinación no nula de $(C,Q_i,Q_j)$ tiene rango al menos $T-R$. En detalle, al usar $P_i$ en lugar de $P_{i_0}$ el rango es al menos $T$, pues la combinación no está en $D$. La diferencia es una sola combinación de la forma $c\cdot(P_i+P_{i_0})$ de rango a lo sumo $R$. Por ello el rango con la referencia es al menos $T-R$.

Las $\dim N$ combinaciones de la base de $N$ y las $h$ diferencias respecto a la referencia se expresan mediante a lo sumo $m(R+1)$ formas lineales. Añadimos también las partes lineales de $C(x+e_i)+C(x)$ a la lista de la dirección $i$. Así cada lista lineal tiene longitud a lo sumo $L$.

## 3. Segunda extracción y compatibilidad de las traslaciones

Completamos las listas lineales con ceros. Coloreamos las parejas por el conjunto de relaciones lineales exactas entre sus dos listas. El mismo razonamiento con ternas de la sección anterior, ahora con igualdad exacta en vez de rango pequeño, da tras otra aplicación de Ramsey una lista lineal común $U$ y listas lineales privadas $X_i$ tales que $(U,X_i,X_j)$ es linealmente independiente para cada par y cada lista original se expresa por $U,X_i$. En particular hay funciones booleanas $F_i$, funciones afines $g_i$ y vectores $v_i$ tales que

$$
 f_i(x)=F_i(U(x),X_i(x),C(x),Q_i(x)),\quad
 C(x+e_i)+C(x)=g_i(U(x),X_i(x)),\quad U(e_i)=v_i.
$$

Los dominios y codominios tienen tamaños acotados solo en función de $m,\eta$. Por el principio del palomar elegimos dos índices $i,j$ con los mismos $F,g,v$. Escribimos $\alpha=X_i(e_j)$ y $\beta=X_j(e_i)$. Por la conmutatividad de las traslaciones y la cuadraticidad de $C$ hay un vector constante $w$ con

$$
 g(u+v,a+\alpha)+g(u,a)
 =g(u+v,a+\beta)+g(u,a)=w
$$

para todos $u,a$. En efecto, ambas diferencias son la segunda diferencia mixta de $C$ y las dos listas lineales individuales son sobreyectivas.

Tomemos $u,a,c,y$ uniformes e independientes en los espacios de valores de $U,X_i,C,Q_i$. Definamos $H(u,a,c)=\mathbb E_y F(u,a,c,y)$. Por la estimación de la sección 1 condicionada a $U,X_i$, con rango mínimo $T-R$, se tiene

$$
 \mathbb E H(u,a,c) > 1/2.
$$

Escribimos $M(u,c,r)$ para la media de $H(u,a,c)$ sobre la fibra no vacía $g(u,a)=r$. Bajo la distribución de $(u,c,r)=(u,c,g(u,a))$ la transformación

$$
 (u,c,r)\mapsto(u+v,c+r,r+w)
$$

preserva la medida. Se induce por la biyección $(u,c,a)\mapsto(u+v,c+g(u,a),a+\alpha)$ de los datos uniformes. En consecuencia hay $u,c,r$ con

$$
 M(u,c,r)+M(u+v,c+r,r+w)>1.
$$

Tanto $a\mapsto a+\alpha$ como $a\mapsto a+\beta$ son biyecciones entre las fibras respectivas. Podemos pues elegir $a,a'$ en la primera fibra, independientemente, de modo que

$$
 H(u,a,c)+H(u+v,a+\alpha,c+r)>1,\\
 H(u,a',c)+H(u+v,a'+\beta,c+r)>1.
$$

Fijamos $U(x)=u$, $X_i(x)=a$, $X_j(x)=a'$. Por independencia lineal esto es posible. Fijamos además, usando cualquier punto de ese subespacio, los valores $s,t$ de las dos diferencias afines $Q_i(x+e_j)+Q_i(x)$ y $Q_j(x+e_i)+Q_j(x)$. Queda un subespacio afín no vacío de codimensión a lo sumo $A$. La primera desigualdad implica que existe $y$ con

$$
 F(u,a,c,y)=F(u+v,a+\alpha,c+r,y+s)=1,
$$

pues las dos proporciones suman más que uno y trasladar por $s$ es biyectivo. La segunda da otro $y'$ análogo con $a',\beta,t$. La lista conjunta $(C,Q_i,Q_j)$ tiene longitud a lo sumo $2m$ y rango mínimo $T-R$. Por la sección 1 existe en el último subespacio un $x$ que realiza $(c,y,y')$. En ese punto, $C(x+e_j)=c+g(u,a')=c+r$ y $C(x+e_i)=c+g(u,a)=c+r$. Por tanto se obtienen las cuatro aristas del cuadrado, contradicción. Esto demuestra el teorema 1.

## 4. Del sesgo cúbico a una lista cuadrática acotada

La reducción del sesgo cúbico a una lista de cuadráticas y lineales ya se sigue del [teorema 1 de Haramaty y Shpilka, página 4](https://arxiv.org/pdf/0908.2853#page=4), con una dependencia cuantitativa del sesgo mejor que la de esta sección. Incluimos una derivación elemental y autocontenida del caso que necesitamos. La aplicación al hipercubo usa el teorema 1 de la presente nota. Sea $P$ de grado a lo sumo tres con $|\mathbb E(-1)^P|\ge 2\eta$. Escribamos $D_h P(x)=P(x+h)+P(x)$. Entonces

$$
 \mathbb E_h\mathbb E_x(-1)^{D_hP(x)}\ge 4\eta^2.
$$

Elijamos un entero $r$ con $2^{-r/2}\le2\eta^2$. Las direcciones $h$ para las que $D_hP$ tiene rango a lo sumo $r$ forman un conjunto $A_0$ de densidad $\rho\ge2\eta^2$, por la cota de sesgo cuadrático.

La suma de cuatro copias de $A_0$ contiene un subespacio $V_0$ de codimensión a lo sumo $2/\rho^2$ por el argumento de Bogoliúbov. En detalle, escribiendo $b$ para su indicador y usando caracteres con transformada normalizada por la media, anulamos todas las frecuencias con $|\widehat b|\ge \rho^{3/2}/\sqrt{2}$. Hay a lo sumo $2/\rho^2$ por Parseval. En ese subespacio la convolución de cuatro copias de $b$ tiene una contribución al menos $\rho^4$ de las frecuencias grandes, incluida la frecuencia cero, y un error de valor absoluto a lo sumo $(\rho^3/2)\sum |\widehat b|^2=\rho^4/2$.

La tercera diferencia $T(a,b,c)=D_aD_bD_cP$ es una forma trilineal alternante y simétrica, como se ve sobre los monomios. Para todo $a\in V_0$ la forma $T(a,\cdot,\cdot)$ tiene rango a lo sumo $R=4r$, por subaditividad. Mientras la restricción de $T$ al subespacio actual no sea nula, escogemos en él una terna $a_i,b_i,c_i$ con $T(a_i,b_i,c_i)=1$ e intersectamos el subespacio con los radicales de las tres formas obtenidas al fijar cada uno de esos vectores en el primer puesto. Se pierden como mucho $3R$ dimensiones por paso. Una evaluación que mezcle vectores de dos o más ternas es cero, usando un vector de la terna más antigua y otro de una posterior. Por ello la matriz

$$
 \big(T(\sum_i a_i,b_j,c_l)\big)_{j,l}
$$

es la identidad. El número de pasos es a lo sumo $R$, puesto que $\sum_i a_i\in V_0$. Queda un subespacio $W$ de codimensión $d\le2/\rho^2+3R^2$ en el que $T$ se anula.

En cada clase de $W$ la restricción de $P$ es cuadrática, pues sus terceras diferencias se anulan. Elíjase un complemento lineal de $W$. Basta conocer las $d$ coordenadas del complemento y la lista de $2^d$ cuadráticas que se obtienen proyectando linealmente sobre $W$ y sumando a la proyección cada uno de los representantes antes de evaluar $P$. Se elige de la lista la entrada que indiquen las coordenadas del complemento. Es un número acotado solo en función de $\eta$, así que se aplica el teorema 1.

Finalmente, si todos los indicadores son cúbicos o de grado menor, su media es a lo sumo $1/2+\eta+C(\eta)/n$. Para la cota inferior, conservar solo las aristas cuyo extremo inferior en peso de Hamming tenga peso par da densidad $1/2$ para $n\ge2$, mediante indicadores afines. En cada cuadrado se omiten las dos aristas incidentes en el vértice de peso máximo o las dos incidentes en el de peso mínimo. Esto concluye la demostración del teorema 2.


## 5. Supersaturación y aproximaciones

El argumento anterior funciona sin cambios para cualquier selección de direcciones a las que se aplica la cota. Las restantes se pueden vaciar. Sea $C\ge1$ entero como en el teorema 2 y tomemos $M>C$ direcciones de indicadores cúbicos con $p_i\ge1/2+\eta$ en un grafo que ahora sí puede contener cuadrados. Hay al menos

$$
 \frac{M(M-1)}{C(C+1)}
$$

parejas de estas direcciones que producen un cuadrado. En efecto, cada subconjunto de $C+1$ direcciones contiene alguna de esas parejas, y cada pareja pertenece a $\binom{M-2}{C-1}$ subconjuntos.

Cada pareja así obtenida produce cuadrados en al menos una fracción $2^{-10}$ de sus caras. Para verlo, si $P=f_i$ escribimos $P=A+x_j B$, donde $A,B$ no dependen de $x_j$, con grados a lo sumo tres y dos respectivamente. Entonces $P(x)P(x+e_j)=A(1+B)$ sobre $\mathbb F_2$. El producto de los cuatro indicadores de la cara es un polinomio no nulo de grado a lo sumo diez en los $n-2$ bits restantes. Un polinomio multilineal no nulo de grado $d$ tiene soporte de densidad al menos $2^{-d}$, pues al fijar arbitrariamente las variables que no aparecen en un monomio de grado máximo, ese monomio conserva su coeficiente.

La misma prueba funciona para grado a lo sumo $d\ge1$ y da una fracción al menos $2^{2-4d}$ en cada pareja que produce un cuadrado. En el teorema 1 cada indicador tiene grado a lo sumo $2m$ al escribir la función de sus $m$ argumentos como polinomio multilineal. Por ello, para $M>N=N(m,\eta)\ge1$ direcciones que satisfacen ambas hipótesis de ese teorema en un grafo arbitrario, al menos $M(M-1)/(N(N+1))$ parejas contienen una fracción de caras completas de al menos $2^{2-8m}$.

En particular, sea $G$ un subgrafo sin cuadrados. Para toda $\eta>0$ hay a lo sumo $C(\eta)$ direcciones en las que existe un indicador cúbico $g_i$ invariante al cambiar el bit $i$, de media al menos $1/2+\eta$, que discrepa de $f_i$ en menos de $2^{-12}$ de las aristas de esa dirección. De haber más direcciones, la pareja anterior daría una fracción de cuadrados al menos $2^{-10}$ para los aproximantes, pero la unión de los cuatro posibles errores por cara tiene probabilidad estrictamente menor que $4\cdot2^{-12}$.

Por tanto, si un subgrafo sin cuadrados se obtiene cambiando una fracción $o(1)$ de todas las aristas de algún grafo de indicadores cúbicos, su densidad es a lo sumo $1/2+o(1)$. Para cada $\eta>0$ fijo solo $o(n)$ direcciones pueden tener error al menos $2^{-12}$. Salvo esas y las $C(\eta)$ anteriores, la media de cada aproximante es menor que $1/2+\eta$. Se promedia y se agrega el error total. Este corolario extiende al grado tres el [resultado de Blair sobre cambios pequeños en reglas cuadráticas](https://github.com/derekblair/math-proofs/blob/fb8d663c9a420f71e798f077cd1ef53a8cef9f4b/lean/MathProofs/Erdos86/Barriers/QuadraticApproximate.lean).
