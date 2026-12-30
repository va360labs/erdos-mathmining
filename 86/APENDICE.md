# Extensión a indicadores de grado cuatro

Este apéndice usa las secciones 1 a 4 de [la nota sobre indicadores cúbicos](PRUEBA.md). Los espacios, las formas y las sumas dentro de los argumentos de las funciones son sobre $\mathbb F_2$. Las medias se toman en los reales. Una lista puede tener longitud cero, en cuyo caso su espacio de valores tiene un solo elemento. Escribimos $D_i P(x)=P(x+e_i)+P(x)$.

**Teorema 3.** Dados $m\ge1$ y $\eta>0$, existe un límite independiente de $n$ para la cantidad de direcciones de densidad al menos $1/2+\eta$ de un subgrafo sin cuadrados de $Q_n$ cuyos indicadores sean funciones arbitrarias de a lo sumo $m$ polinomios de grado a lo sumo tres.

**Corolario.** Se cumple el mismo resultado con la única restricción de que cada indicador contado tenga grado a lo sumo cuatro, con una constante que solo depende de $\eta$. Por tanto la densidad extremal tiende a $1/2$ si todos los indicadores tienen grado a lo sumo cuatro. También vale la cota superior asintótica si la fracción de cambios necesaria para obtener indicadores de ese grado tiende a cero.

En efecto, una cuártica con media al menos $1/2+\eta$ tiene sesgo absoluto al menos $2\eta$. Por el [teorema 3 de Haramaty y Shpilka, página 5](https://arxiv.org/pdf/0908.2853#page=5), es función de una lista de polinomios de grado a lo sumo tres de longitud acotada en función de $\eta$. Las conclusiones sobre densidad y aproximación se siguen como en las secciones 4 y 5 de la nota, usando ahora $d=4$. El resto del apéndice demuestra el teorema 3.

## 1. Preparación de tres niveles de variables

Basta el caso $0<\eta<1/2$. Llamaremos rango cúbico de un polinomio de grado a lo sumo tres al menor número de polinomios de grado a lo sumo dos de los que sea función. Este rango es subaditivo. Para cada $\delta>0$ existe $K(\delta)$ tal que sesgo absoluto al menos $\delta$ implica rango cúbico a lo sumo $K(\delta)$, por la sección 4 de la nota.

Usamos la extracción de las secciones 2 y 3 de la nota primero para el rango cúbico, luego para el rango bilineal de las cuadráticas y finalmente para las formas lineales. Explicamos el orden de las elecciones y las propiedades obtenidas. Para el nivel superior se parte de las listas de $m$ cúbicas, rellenando con ceros. En todo intervalo de rangos de extremos $R_3,T_3$ que se use, con $T_3>2R_3$, la extracción por pares y ternas proporciona una lista común $T$ y listas privadas $Y_i$. En cada pareja, toda combinación de coeficientes no nulos en conjunto de $(T,Y_i,Y_j)$ tiene rango cúbico al menos $T_3-R_3$. Las coordenadas restantes de las listas originales se recuperan a partir de estas y de a lo sumo $mR_3$ cuadráticas por dirección. Esto usa las combinaciones pequeñas de la base y las diferencias respecto del índice de referencia, exactamente como en la sección 2.

A esa lista de cuadráticas añadimos las coordenadas de $D_i T$, y completamos con ceros hasta
$m_2=mR_3+m$. Aplicamos la extracción de rango bilineal con extremos $R_2,T_2$, obteniendo $C,Q_i$ comunes y privadas. El rango de toda combinación no trivial de $(C,Q_i,Q_j)$ es al menos $T_2-R_2$. La lista original de cuadráticas de cada dirección se escribe como combinación lineal vectorial de $C,Q_i$ más una función de a lo sumo $m_2(R_2+1)$ formas lineales. Este detalle se debe a que la recuperación de la base del espacio de coeficientes es lineal, y solo las coordenadas pequeñas y las diferencias se sustituyen por funciones de formas lineales.

Añadimos las partes lineales de $D_i C$ y tomamos listas de longitud $L=m_2(R_2+1)+m_2$. La extracción exacta lineal proporciona formas comunes $U$ y privadas $X_i$, de modo que $(U,X_i,X_j)$ es linealmente independiente para cada par distinto. Después de homogeneizar los datos finitos de cada dirección obtenemos funciones y matrices idénticas para todas ellas,

$$
\begin{aligned}
 f_i(x)&=F(U,X_i,C,Q_i,T,Y_i),\qquad U(e_i)=v,\\
 D_i C(x)&=g(U,X_i),\\
 D_i T(x)&=H(U,X_i,C,Q_i)=M C+N Q_i+h(U,X_i).
\end{aligned}
$$

Aquí $g$ es afín. La función $h$ puede ser no lineal.

Precisamos por qué la distribución de los niveles altos puede tratarse como uniforme para las operaciones que siguen. Sean

$$
 d_2=2L+m+2m_2,\qquad d_3=d_2+2m_2+2m.
$$

Fijamos $\delta>0$ suficientemente pequeño y elegimos umbrales de forma que

$$
 2^{d_2+2m_2-(T_2-R_2)/2}<\eta/4,\qquad
 2^{2d_3+2m}\delta<\eta/4,\qquad
 T_3-R_3>K(\delta)+1.
$$

No hay circularidad. Para cada posible extremo inferior $R_3$ se fija $m_2$ y se construye la sucesión finita de intervalos de nivel dos de la sección 2, con $T_2>2R_2$ y la primera desigualdad. Se toman máximos de los tamaños $d_2,d_3$ para esas posibilidades, luego se fija $\delta$ y al final $T_3$. Así se construye cada intervalo sucesivo de nivel tres. Todos los conjuntos de colores, incluidas las homogeneizaciones posteriores, quedan acotados solo en función de $m,\eta$.

En cualquier fibra afín no vacía de hasta $d_2$ condiciones lineales, la lista $(C,Q_i,Q_j)$ toma todos sus valores y el error en medias de funciones acotadas entre cero y uno frente a datos uniformes es inferior a $\eta/4$, por la sección 1. Lo mismo vale para $(T,Y_i,Y_j)$ en toda fibra no vacía de hasta $d_3$ condiciones de grado a lo sumo dos. En efecto, el indicador de la fibra es un producto de hasta $d_3$ factores de grado a lo sumo dos, así que su densidad es al menos $2^{-2d_3}$ por el argumento del monomio máximo de la sección 5. Para una fibra con $k$ ecuaciones $G(x)=z$ se usa $1_{G(x)=z}=2^{-k}\sum_{a\in\mathbb F_2^k}(-1)^{a\cdot(G(x)+z)}$. Los valores absolutos de los coeficientes de esta expansión suman uno. Cada carácter no trivial de $(T,Y_i,Y_j)$ multiplicado por un carácter de las condiciones sigue teniendo sesgo inferior a $\delta$, pues añadir una cuadrática reduce el rango cúbico a lo sumo en uno. Tras dividir por la densidad de la fibra, las probabilidades de los valores difieren de las uniformes en menos de $2^{2d_3}\delta$. Esto prueba ambas afirmaciones, ya que las longitudes conjuntas son a lo sumo $2m$ en el nivel cúbico y $2m_2$ en el cuadrático.

En particular, si $u,a,c,q,t,y$ son uniformes independientes en los espacios respectivos de $U,X_i,C,Q_i,T,Y_i$, entonces

$$
 \mathbb E F(u,a,c,q,t,y)>1/2.
$$

Para verlo se reemplazan primero las variables de grado tres por uniformes condicionando las lineales y cuadráticas, luego las de grado dos condicionando las lineales. La pérdida total es menor que $\eta/2$ y las lineales ya son uniformes.

## 2. La segunda diferencia de las cúbicas comunes

Para $i<j$ la lista $P_{ij}=D_iD_j T$ es afín. Sea $E_{ij}$ la imagen de su parte lineal sobre el núcleo de $(U,X_i,X_j)$. Mediante Ramsey podemos homogeneizar $E_{ij}=E$ y, escribiendo $\pi$ para la proyección al cociente por $E$, también los coeficientes de

$$
 \pi P_{ij}=D(U)+A X_i+B X_j.
$$

Aquí $D$ es afín y $A,B$ lineales. La expresión existe porque la parte lineal en el cociente se anula en el núcleo indicado. Para cualesquiera $u,a,b$, sobre $U=u,X_i=a,X_j=b$ se realizan exactamente los valores de $P_{ij}$ cuyo cociente es $D(u)+Aa+Bb$. Homogeneizamos asimismo $X_i(e_j)=\alpha$ y $X_j(e_i)=\beta$ para $i<j$. Retenemos al menos tres direcciones.

Para $i<j<l$ las diferencias $D_lP_{ij},D_jP_{il},D_iP_{jl}$ son idénticas. Tras proyectar y cancelar la diferencia de $D(U)$, igual en los tres casos, resulta

$$
 A\alpha+B\alpha=A\alpha+B\beta=A\beta+B\beta.
$$

Por tanto $Z(a)=(Aa,Ba)$ satisface $Z(\alpha)=Z(\beta)$. Como en la sección 3 de la nota, de $D_iD_j C$ obtenemos un vector constante $w$ con

$$
 g(u+v,a+\alpha)=g(u+v,a+\beta)=g(u,a)+w.
$$

## 3. Fibras compatibles

Llamaremos estado a la lista
$$
 \sigma=(u,c,t,r,z,b),\qquad
 r=g(u,a),\quad z=Z(a),\quad b=H(u,a,c,q).
$$

Usamos la distribución de estados inducida por los datos uniformes independientes de la sección 1. Para un estado posible sea $S_\sigma$ el conjunto de $a$ que cumplen las dos condiciones sobre $r,z$ y admiten al menos un $q$ con $H(u,a,c,q)=b$. Para cada uno de esos $a$ los $q$ posibles forman una clase del núcleo de $N$, todas de igual tamaño. Así, condicionado al estado, $a$ es uniforme en $S_\sigma$.

Si $z=(z_1,z_2)$ elijamos un representante $\lambda$ del valor $D(u)+z_1+z_2$ en el cociente por $E$. Hacemos la elección en función únicamente de $u,z$. Definamos

$$
 \sigma'=(u+v,c+r,t+b,r+w,z+Z(\alpha),b+\lambda).
$$

Afirmamos que ambas traslaciones $a\mapsto a+\alpha$ y $a\mapsto a+\beta$ envían $S_\sigma$ biyectivamente a $S_{\sigma'}$. Las condiciones de $r,z$ se transforman en ambas direcciones por la sección 2. Para todo $a$ con esos dos datos, incluso si todavía no se ha impuesto la condición sobre $b$, se puede realizar $U=u,X_i=X_j=a,P_{ij}=\lambda$. Evaluando en ese punto la igualdad $D_j D_i T=P_{ij}$ y usando la expresión de $H$ se obtiene

$$
 M r + h(u+v,a+\alpha)+h(u,a)\equiv\lambda\pmod{\operatorname{im} N}.
$$

La misma identidad con $\beta$ se obtiene intercambiando $i,j$. Por tanto $b-Mc-h(u,a)$ está en la imagen de $N$ si y solo si $b+\lambda-M(c+r)-h(u+v,a+\alpha)$ lo está, y análogamente para $\beta$. Esto prueba la afirmación.

La aplicación $\sigma\mapsto\sigma'$ preserva la distribución. Es inyectiva porque se recuperan sucesivamente $u,r,z,b,c,t$ de su imagen, y la masa de cada estado es proporcional a $|S_\sigma|\,|\ker N|$, invariante por lo anterior.

Definamos $J(\sigma,a)$ como la media de $F(u,a,c,q,t,y)$ para $q$ uniforme en la fibra correspondiente de $H$ y $y$ uniforme libre. Sea $J(\sigma)$ su media en $a\in S_\sigma$. La desigualdad de la sección 1 implica que para algún estado $J(\sigma)+J(\sigma')>1$. Las dos biyecciones permiten escoger $a,a'\in S_\sigma$ con

$$
 J(\sigma,a)+J(\sigma',a+\alpha)>1,\qquad
 J(\sigma,a')+J(\sigma',a'+\beta)>1.
$$

## 4. Realización simultánea

Fijamos $U=u,X_i=a,X_j=a',P_{ij}=\lambda$, lo cual es posible porque $Z(a)=Z(a')=z$. Usando un punto de ese subespacio fijamos también $s=D_jQ_i$ y $s'=D_iQ_j$, listas afines. Llevamos a lo sumo $d_2$ condiciones afines. Ahora las traslaciones $q\mapsto q+s$ y $q'\mapsto q'+s'$ identifican las fibras de $H$ en cada desigualdad anterior. En efecto, la primera identidad de desplazamiento es

$$
 M r + N s + h(u+v,a+\alpha)+h(u,a)=\lambda,
$$

por $D_j D_iT=P_{ij}$ y $g(u,a')=r$. La segunda se obtiene intercambiando las direcciones.

Promediando dentro de cada fibra podemos pues elegir $q,q'$ de las fibras iniciales para que las dos desigualdades estrictas sigan valiendo al promediar únicamente en $y$, usando $q+s,q'+s'$ en los términos finales. Imponemos $C=c,Q_i=q,Q_j=q'$ simultáneamente, lo cual es posible por la sección 1. Sobre un punto de este conjunto fijamos además las dos listas cuadráticas $d=D_jY_i$, $d'=D_iY_j$. Se han impuesto como mucho $d_3$ condiciones de grado a lo sumo dos.

Como las dos medias en $y$ de la primera desigualdad suman más que uno, existe $y$ con

$$
 F(u,a,c,q,t,y)=F(u+v,a+\alpha,c+r,q+s,t+b,y+d)=1.
$$

Análogamente hay $y'$ que realiza las dos igualdades para la otra dirección. Por la propiedad del nivel cúbico se pueden imponer $T=t,Y_i=y,Y_j=y'$ simultáneamente conservando todos los datos anteriores. En el punto obtenido, $D_iT=D_jT=b$ y $D_iC=D_jC=r$. Las cuatro aristas del cuadrado están presentes. Esta contradicción concluye la prueba.
