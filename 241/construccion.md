# Rigidez y compresión de las marcas de Bose y Chowla en un intervalo

Este argumento se refiere al [problema 241 de Erdős](https://erdosproblemaday.com/problem/241). Da una barrera a dos modificaciones de la construcción clásica. La pregunta sobre conjuntos arbitrarios sigue abierta en esta nota.

Sea $q$ una potencia de primo impar, $F=\mathbb F_q$, $E=\mathbb F_{q^3}$, $M=q^3-1$, $G=\mathbb Z/M\mathbb Z$ e $I=\{0,\ldots,M-1\}$. Tomemos cualquier isomorfismo de grupos $\ell:E^\times\to G$, un $\theta\in E\setminus F$ y una traslación $\tau\in G$. Llamaremos $A$ al conjunto de los representantes en $I$ de

$$
\{\tau+\ell(\theta+x):x\in F\}.
$$

Es la [construcción de Bose y Chowla](https://www.theoryofnumbers.com/melnathanson/pdfs/nath2022-198.pdf#page=4). Es $B_3$ en $G$, pues dos polinomios mónicos cúbicos que coinciden en $\theta$ tienen diferencia de grado a lo sumo dos y han de ser iguales. La factorización determina los tres sumandos con multiplicidades. En particular las sumas de dos marcas determinan su pareja sin ordenar.

**Resultados.** Las dos conclusiones se extienden a las potencias de dos por el §4. Las constantes implícitas son uniformes en $\theta,\ell,\tau$.

1. Para $q$ suficientemente grande, si $B\subset I$ es $B_3$ en los enteros y $|B\cap A|\ge 23q/25$, entonces $B\subset A$. En particular, para añadir una sola marca ajena hay que suprimir más del $8\%$ de las originales.
2. Sean $0.995\le \rho<1$, $\gamma\in\mathbb R$ variables con $q$ y $(1-\rho)M\to\infty$. Toda parte $B_3$ entera de $\{\lfloor\rho a+\gamma\rfloor:a\in A\}$ tiene a lo sumo $(1-11/4320+o(1))q$ marcas. Si su tamaño es $\gg q$, su cubo dividido por uno más su propio diámetro queda por debajo de uno en el límite superior. Si $\rho\to1$ puede sustituirse $11/4320$ por $143/43200$.

La primera afirmación distingue entre igualdad de sumas en los enteros e igualdad en $G$. La segunda trata una compresión por redondeo seguida de borrados arbitrarios. Ambas se deducen de un recuento uniforme de diferencias de dos sumas de parejas.

Un precedente metodológico es el [argumento de borrados para conjuntos de Sidon en intervalos](https://itsdavis.com/solved-conjectures/docs/erdos-kruckeberg-research/#a-deletion-bound-for-all-three-cyclic-constructions), sobre $B_2$. Para $B_3$ necesitamos aquí la distribución conjunta de tres coordenadas de una fibra de cuatro marcas y su aplicación a sumas de tres términos tras redondeo. La [nota 2916060 de Left to Solve](https://lefttosolve.com/api/desk/board?problem=Erdos241.erdos_241&since=0) aborda uniones de trasladados con signo. Aquí se permite que las marcas ajenas sean arbitrarias, pero en la primera afirmación se exige conservar la fracción indicada de una sola copia.

## 1. Diferencias de dos sumas

Escribimos $D=(A-A)\setminus\{0\}$ en $G$, y $H=\ell(F^\times)$. La proyección de $A$ en $G/H$ es inyectiva, y también lo es la de $D$, que evita la clase cero. En efecto, una igualdad entre cocientes $(\theta+x)/(\theta+y)$ y $(\theta+x')/(\theta+y')$ salvo un factor de $F^\times$ obliga a que el factor sea uno, comparando los coeficientes principales al multiplicar en cruz. El resto se sigue de la factorización de cuadráticos, excluyendo cocientes de valor uno.

Para $h\in G\setminus(D\cup H)$ sean $\mathcal Q_h$ las cuádruplas ordenadas de marcas distintas con $a+b-c-d=h$ en $G$. Escribimos $\mathrm e(t)=\exp(2\pi i t)$. Probaremos

$$
\sum_{(a,b,c,d)\in\mathcal Q_h}\mathrm e((r_1a+r_2b+r_3c)/M)
= q\,\mathbf 1_{r=0}+O(\sqrt q),\qquad r\in G^3. \tag{1}
$$

Para una marca fijada en una posición hay a lo sumo dos cuádruplas. También usaremos

$$
\sum_{a\in A}\mathrm e(ra/M)=q\,\mathbf 1_{r=0}+O(\sqrt q),\qquad r\in G. \tag{2}
$$

### La curva de cuádruplas

Pongamos $\lambda=\ell^{-1}(h)$ y sea $L$ la forma $F$-lineal sobre $E$ que da el coeficiente de $\theta^2$ en la base $1,\theta,\theta^2$. Queremos

$$
Z=(\theta+x)(\theta+y),\quad W=(\theta+u)(\theta+v)=\lambda Z,
$$

donde $u,v,x,y$ corresponden respectivamente a $a,b,c,d$. Las condiciones $L(Z)=L(\lambda Z)=1$ son independientes. De lo contrario algún $\lambda-c_0$, con $c_0\in F$, anularía la forma $L$ por multiplicación, imposible por $\lambda\notin F$. Así $Z,W$ recorren rectas afines parametrizadas inyectivamente por $z\in F$. Usaremos también sus representantes mónicos

$$
Z_z(T)=T^2+s(z)T+t(z),\qquad W_z(T)=T^2+S(z)T+R(z)
$$

con coeficientes afines en $z$.

Si se fija $x\in F$, la ecuación $L(\lambda(\theta+x)(\theta+y))=1$ es lineal en $y$. No puede ser una identidad, ya que exigiría $L(\lambda(\theta+x))=0$ y $L(\theta\lambda(\theta+x))=1$, luego $\lambda(\theta+x)=\theta+u_0$ con $u_0\in F$, excluido. Por ello el compañero es único si existe y quedan a lo sumo dos órdenes para el otro par. Lo mismo vale en el otro lado intercambiando $\lambda$ y $\lambda^{-1}$. De hecho la ecuación tampoco puede ser una identidad en $y$ para un $x$ geométrico. El coeficiente $L(\lambda\theta)+xL(\lambda)$ es afín sobre $F$ y no es idénticamente cero, pues eso daría $\lambda\in F$. Su eventual raíz es racional.

Los discriminantes $\Delta=s^2-4t$ y $\Gamma=S^2-4R$ son de grado uno o dos. Ambos son libres de cuadrados. Por ejemplo una raíz doble $z_0$ de $\Delta$ daría la identidad

$$
Z_z(T)=(T+s(z_0)/2)(T+s(z)-s(z_0)/2),
$$

pues $\Delta(z)=(s(z)-s(z_0))^2$. Esto contradice la unicidad del compañero. Ambos discriminantes no pueden ser lineales, pues las direcciones de las dos rectas serían escalares y $\lambda\in F$.

Si ambos son cuadráticos con las mismas dos raíces $z_1,z_2$, en ellas $Z_{z_i}=(T+x_i)^2$, $W_{z_i}=(T+u_i)^2$ con $x_i,u_i\in\mathbb F_{q^2}$. Los dos cocientes $(\theta+u_i)/(\theta+x_i)$ tendrían el mismo cuadrado $\lambda$. Como $\theta$ conserva grado tres sobre $\mathbb F_{q^2}$, los cocientes no pueden ser opuestos, por el coeficiente principal $2$ al multiplicar en cruz. Si coinciden, la igualdad de polinomios cuadráticos implica $x_1=x_2$ o $\lambda=1$, ambos imposibles.

Así las clases de $\Delta,\Gamma$ son independientes módulo cuadrados incluso sobre $\overline F(z)$. Sea $C$ el modelo proyectivo liso de

$$
w^2=\Delta(z),\qquad w'^2=\Gamma(z).
$$

Es geométricamente conexo y tiene grado cuatro sobre la recta proyectiva. Cada raíz cuadrada ramifica en dos puntos, incluyendo el infinito para el grado uno. La unión tiene cardinal a lo sumo cuatro. Como la ramificación es mansa y la inercia no trivial tiene orden dos, Riemann y Hurwitz dan $2g(C)-2\le-8+4\cdot2=0$. En $C$ tenemos las funciones

$$
x,y=(s\pm w)/2,\qquad u,v=(S\pm w')/2.
$$

Sus grados son a lo sumo dos. En efecto, dado $x$ genérico se recupera racionalmente $y$ por la ecuación lineal anterior, luego $z$ por los coeficientes y solo queda adjuntar $w'$. Lo mismo vale para las otras funciones. Fuera de las fibras del infinito y los ceros de los discriminantes, los puntos racionales corresponden exactamente a $\mathcal Q_h$. Una coincidencia entre lados daría un cociente excluido. Se han quitado $O(1)$ puntos geométricos. Hasse y Weil dan $|\mathcal Q_h|=q+O(\sqrt q)$.

### Los caracteres en la curva

Explicamos la cancelación en (1) porque el carácter multiplicativo es de $E^\times$ y se suma en puntos racionales sobre $F$. Usaremos la [cota de Weil para caracteres de Artin, lema 1](https://www.normalesup.org/~tibouchi/papers/welldistributed.pdf#page=8). Para una cubierta abeliana geométricamente conexa, un carácter no trivial de ramificación mansa sobre una curva de género $g$ tiene suma de Frobenius acotada en módulo por $(2g-2+b)\sqrt q$ si su conductor tiene grado a lo sumo $b$. En el caso manso basta contar los puntos geométricos de posible ramificación. Quitar otros $O(1)$ puntos altera la suma en $O(1)$.

Sea $\chi(\xi)=\mathrm e(\ell(\xi)/M)$. Para $r\ne0$ tomemos representantes enteros, $g_0=\gcd(r_1,r_2,r_3,M)$, $m=M/g_0>1$ y $a_i=r_i/g_0$. Salvo la fase de traslación queremos sumar $\chi^{g_0}(f)$ donde

$$
f=(\theta+u)^{a_1}(\theta+v)^{a_2}(\theta+x)^{a_3}.
$$

Consideramos el toro $\mathrm{Res}_{E/F}\mathbb G_m$ de puntos racionales $E^\times$. La [aplicación de Lang](https://people.math.ethz.ch/~kowalski/convolution-equidistribution.pdf#page=32) $t\mapsto \mathrm{Fr}_q(t)t^{-1}$ tiene núcleo constante $E^\times$. Tomamos su imagen inversa por $f$ sobre el abierto donde todos los factores y sus conjugados son invertibles y regulares. En una fibra sobre un punto racional $P$ el Frobenius actúa por multiplicación por $f(P)$, lo cual da el carácter deseado, o su conjugado según la convención. Tomamos el cociente de esta cubierta por el núcleo de $\chi^{g_0}$ y la normalización proyectiva correspondiente para aplicar la cota de caracteres.

Para ver explícitamente la cubierta, escindimos el toro sobre $\overline F$ con tres coordenadas indexadas por $\theta,\theta^q,\theta^{q^2}$. Escribamos $f_i$ para la expresión de $f$ con $\theta$ sustituido por $\theta^{q^i}$. Las ecuaciones de Lang son $t_2^q=f_0t_0,\ t_0^q=f_1t_1,\ t_1^q=f_2t_2$, de donde $t_0^M=f_0f_1^{q^2}f_2^q$. El cociente anterior tiene por tanto ecuación

$$
T^m=f_0 f_1^{q^2} f_2^q,\qquad T=t_0^{g_0}. \tag{3}
$$

Es mansa porque $m\mid M$. Los ceros y polos de los nueve factores de la derecha tienen soporte de cardinal acotado absolutamente por los grados de las funciones, con independencia de los exponentes.

Comprobemos la conexión geométrica. En la componente correspondiente a $\theta$, $Z_z(\theta)$ es afín no constante en $z$ porque su dirección es un elemento no nulo de $E$. En su único cero $z_*$ también se anula $W_z(\theta)$. El punto $z_*$ pertenece a $E\setminus F$, pues un cuadrático mónico sobre $F$ no se anula en $\theta$. Su grado sobre $F$ es tres, de modo que no se anulan allí los discriminantes $\Delta,\Gamma$ de grados a lo sumo dos. Las raíces son simples. Además los ceros de $Z_z(\theta^{q^i})$ y $W_z(\theta^{q^i})$ son $z_*^{q^i}$, distintos de $z_*$ para $i=1,2$.

La proyección a $z$ es por tanto no ramificada en $z_*$. En los cuatro puntos geométricos sobre $z_*$ se puede elegir independientemente cuál de $x,y$ y cuál de $u,v$ vale $-\theta$. Los dos factores correspondientes tienen ceros simples porque los productos $Z_z(\theta)$ y $W_z(\theta)$ tienen ceros simples. Todos los otros factores y los conjugados son unidades allí. Las elecciones $(u,y),(v,y),(u,x)$ dan valoraciones $a_1,a_2,a_1+a_3$ de la derecha de (3). Su máximo común divisor junto con $m$ es uno. Si una raíz $T$ de (3) generara sobre $\overline F(C)$ una extensión de grado $d<m$, su grupo sería un subgrupo de orden $d$ de las raíces de la unidad de orden divisor de $m$, y $T^d$ pertenecería a $\overline F(C)$. Entonces $m/d$ dividiría las tres valoraciones, imposible. Por tanto la cubierta es geométricamente conexa por [Kummer](https://stacks.math.columbia.edu/tag/09I6). Su carácter manso tiene conductor de grado a lo sumo $36$, pues cada uno de los nueve factores tiene a lo sumo dos ceros y dos polos. La cota de Weil prueba (1). Sobre la recta proyectiva, el mismo argumento para la única función $\theta+X$ prueba (2), pues el cero en $X=-\theta$ es simple y ajeno a sus conjugados.

## 2. Del grupo al intervalo

Si $J$ es un intervalo de enteros en $I$, el indicador de $J$ tiene suma de módulos de coeficientes de Fourier normalizados en $G$ de orden $O(\log M)$, por la serie geométrica. Lo mismo vale para $n\mapsto\mathrm e(\alpha n)$ en $I$, para cualquier real $\alpha$, usando la cota $\min(1,(2M\|\alpha-r/M\|)^{-1})$ para el coeficiente $r$, con $\|\cdot\|$ la distancia al entero más próximo. Por (2),

$$
|A\cap J|=q|J|/M+O(\sqrt q\log M).
$$

Por (1) las tres primeras coordenadas de $\mathcal Q_h$, divididas por $M$, tienen medida de recuento normalizada por $q$ que converge a la medida uniforme en $[0,1]^3$, uniformemente en $h$ permitido. En cajas el error es $O(q^{-1/2}\log^3 M+1/M)$.

Si $h$ ahora es entero y su clase está permitida, la igualdad entera $a+b-c-d=h$ se da exactamente cuando $0\le a+b-c-h<M$. Las dos caras de esta franja cortan solo $O(K^2)$ cubos de una rejilla de lado $1/K$, uniformemente en $h$. Tomando primero $q\to\infty$ y luego $K\to\infty$, el número de soluciones ordenadas distintas en $A$ es

$$
q f_4(h/M)+o(q),\qquad
f_4(s)=\int_{[0,1]^3}\mathbf1_{0\le x+y-z-s<1}\,dx\,dy\,dz. \tag{4}
$$

Esta función es la densidad de la suma de dos uniformes independientes menos otras dos. Por inclusión y exclusión es par y para $0\le s\le1$ vale $(4-6s^2+3s^3)/6$.

Sea $X=B\cap A$ como en el primer resultado y supongamos que existe $y\in B\setminus A$. Hay a lo sumo un $x\in A$ con $y-x\in H$ por la proyección inyectiva. Hay a lo sumo dos con $y-x\in D$, pues una representación modular $y=x+a-b$ tiene $b\notin\{x,a\}$ y determina $b$ y la pareja $\{x,a\}$ por la propiedad $B_3$ de $A$ en $G$. En detalle, si $y=x'+a'-b'$, entonces $x+a+b'=x'+a'+b$ obliga a $b'=b$.

La vecindad $|x-y|\le M/10$ en $I$ contiene por lo menos $q/10+o(q)$ marcas de $A$. Tras los borrados y las tres excepciones queda un $x\in X$ con $h=y-x$ permitido. Por (4) tenemos al menos $(3943/6000+o(1))q$ cuádruplas, ya que $f_4(1/10)=3943/6000$. Cada marca borrada destruye a lo sumo ocho cuádruplas por la cota de dos por posición. Como $8\cdot 2/25<3943/6000$, sobrevive alguna cuádrupla en $X$. La igualdad entera $y+c+d=x+a+b$ contradice la propiedad $B_3$ de $B$. Queda probado el primer resultado.

## 3. Pérdida al comprimir por redondeo

Escribamos $T(n)=\lfloor \rho n+\gamma\rfloor$ y $\phi_n=\{\rho n+\gamma\}$, con $\rho,\gamma$ como en el segundo resultado. Contaremos colisiones entre ternas cuyas sumas enteras antes del redondeo distan exactamente uno. Las otras colisiones solo podrían reforzar la obstrucción.

Tomemos $e,f\in A$ y pongamos $h=1-e+f$ en $G$. Hay $O(q)$ parejas con $h$ excluido. Para $h\in H$ basta la inyectividad de la proyección de $A$. Para $h\in D$ habría una igualdad $e-f+c-d=1$ con $c,d\in A$. Si $1\notin D$, como $1\notin H$, el argumento de las rectas afines del §1 da a lo sumo $4q$ cuádruplas incluso admitiendo repeticiones. Si $1=g-k$ con $g,k\in A$, la igualdad $e+c+k=f+d+g$ obliga a que $g$ sea uno de $e,c$, que $k$ sea uno de $f,d$ y que las marcas restantes coincidan. De nuevo hay a lo sumo $4q$.

Para cada pareja permitida tomemos $(a,b,c,d)\in\mathcal Q_h$. Así

$$
a+b+e-c-d-f\equiv1\pmod M.
$$

Las cinco coordenadas $a,b,c,e,f$ determinan $d$. La igualdad entera con diferencia uno se cumple si y solo si

$$
0\le (a+b+e-c-f)/M-1/M<1. \tag{5}
$$

Cumplida (5), las dos sumas de imágenes por $T$ coinciden si y solo si

$$
0\le\phi_a+\phi_b+\phi_e-\phi_c-\phi_f-\rho<1. \tag{6}
$$

En efecto, la expresión central de (6) es $\phi_d$ menos la diferencia entera de las sumas redondeadas.

### Distribución simultánea de coordenadas y fases

Sea $\nu_M$ la ley de $(n/M,\phi_n)$ para un entero $n$ uniforme en $I$, vista en el toro $(\mathbb R/\mathbb Z)^2$. Para las quíntuplas anteriores tomemos la medida de recuento dividida por $q^3$ de los cinco pares de coordenada y fase. Su diferencia con $\nu_M^{\otimes5}$ tiende débilmente a cero.

Para comprobarlo basta ensayar productos de caracteres del toro. En cada posición esto da una función $\mathrm e(\alpha n+\beta)$ con frecuencia real. Por la cota de Fourier del §2 y (1), fijados $e,f$ permitidos, la suma sobre $\mathcal Q_h$ de los tres primeros factores es $q$ veces el producto de sus medias en $I$, con error $O(\sqrt q\log^3 M)$. En el término principal se pueden restituir las $O(q)$ parejas descartadas con error $O(q^2)$, y sumar los dos últimos factores por (2). El error total tras normalizar es $O(q^{-1/2}\log^3 M)$. La aproximación por polinomios trigonométricos concluye la comprobación.

Pasamos a una subsucesión con $\rho\to\rho_0$ y $\{\gamma\}\to\gamma_0$. Los posibles límites de $\nu_M$ se describen como sigue, tomando otra subsucesión si hace falta.

* Si $\rho_0$ es irracional, el límite es el producto de dos uniformes independientes. Lo mismo ocurre para $\rho_0$ racional con $M|\rho-\rho_0|\to\infty$, en particular cuando $\rho_0=1$ por la hipótesis del resultado. En efecto, para una frecuencia de fase entera $l\ne0$ y de coordenada entera $k$, la suma geométrica normalizada tiene módulo a lo sumo $1/(2M\|l\rho+k/M\|)$, que tiende a cero en estos casos. Para $l=0$ la primera coordenada es asintóticamente uniforme.
* Si $\rho_0=p/r<1$ en forma reducida y $M(\rho-\rho_0)\to w$ finito, el límite tiene primera coordenada uniforme $x$, y fase condicional uniforme en

$$
\left\{\left\{\gamma_0+wx+j/r\right\}:0\le j<r\right\}.
$$

Esto se obtiene separando $n$ módulo $r$ y tomando sumas de Riemann. Como $0.995\le p/r<1$, se cumple $r\ge200$.

### Recuento y borrados

Sea $f_6$ la densidad de la suma de tres uniformes independientes en $[0,1]$ menos otras tres independientes. Es también la probabilidad de que la suma de tres menos dos de esas uniformes esté en $[s,s+1]$ al evaluarla en $s$. Por inclusión y exclusión

$$
f_6(s)=\frac{1}{120}\sum_{j=0}^6(-1)^j\binom6j(3+s-j)_+^5,\quad
f_6(0)=\frac{11}{20},\quad f_6(1)=\frac{13}{60}.
$$

La función es par y no creciente en $[0,\infty)$, pues es convolución repetida de indicadores de intervalos centrados. Integrar una función par decreciente en la semirrecta positiva sobre una ventana centrada en $s$ preserva esa propiedad.

En la ley límite de las cinco parejas, la franja abierta correspondiente a (5) tiene medida $f_6(0)$. Dadas las coordenadas, la franja abierta de fases correspondiente a (6) tiene probabilidad $f_6(\rho_0)\ge13/60$ si las fases son uniformes continuas. En el caso de la rejilla, acoplamos cada fase con una uniforme continua en $[0,1)$, redondeando a la única marca de su rejilla trasladada en la misma celda $[j/r,(j+1)/r)$. Las cinco fases siguen siendo independientes condicionalmente a las coordenadas. Si la primera marca de una rejilla es $\delta_i\in[0,1/r)$, el error de redondeo en esa coordenada está en $[\delta_i-1/r,\delta_i]$. Por tanto el error de la suma con signos está en un intervalo fijo $[-b,c]$ condicionado a las coordenadas, con $b,c\ge0$ y $b+c=5/r$. Se pierden a lo sumo las bandas de anchura $b$ y $c$ junto a los respectivos extremos de la franja. Esto cuesta a lo sumo $5/r$ de probabilidad, pues la densidad de la suma con signos de cinco uniformes continuas está acotada por uno, por convolución. Excluimos también la posibilidad de alguna fase de valor cero, de probabilidad a lo sumo $5/r$, para trabajar en el interior del cubo.

Estas estimaciones con franjas abiertas dan cotas inferiores para el límite inferior de las masas de (5) y (6) simultáneas. En efecto, se pueden exigir coordenadas y fases en $(0,1)$ y márgenes estrictos fijos en las franjas límite antes de dejar tender los márgenes a cero. La convergencia débil en el toro se aplica a estos abiertos, contenidos para $q$ grande en las franjas reales de interés. Por tanto el número de séxtuplas ordenadas que cumplen (5) y (6) es al menos

$$
\left(\frac{11}{20}\left(\frac{13}{60}-\frac{10}{200}\right)-o(1)\right)q^3.
$$

Si $\rho\to1$ el coeficiente se mejora a $(11/20)(13/60)=143/1200$. El razonamiento por subsucesiones cubre todas las sucesiones de parámetros permitidas.

Finalmente, de cada marca de una parte $B_3$ de $T(A)$ elegimos una sola preimagen en $A$. Ninguna séxtupla contada puede sobrevivir entera entre las preimágenes elegidas. La inyectividad en ellas y la propiedad $B_3$ forzarían idénticos multiconjuntos de preimágenes, en contradicción con (5). Cada borrado destruye a lo sumo $36q^2$ séxtuplas. Se fija una de seis posiciones, se eligen las otras dos marcas de su lado y la congruencia determina el multiconjunto del lado opuesto por la propiedad $B_3$ modular, con a lo sumo seis órdenes. Así la proporción borrada tiene límite inferior al menos

$$
\frac{11}{20\cdot36}\left(\frac{13}{60}-\frac{10}{200}\right)
=\frac{11}{4320}.
$$

Si $\rho\to1$ se obtiene $143/43200$. Finalmente, sean $k$ el tamaño de la parte elegida y $N$ uno más su diámetro. Sus preimágenes están en un intervalo de longitud a lo sumo $N/\rho+O(1)$. Por la distribución de $A$ en el §2,

$$
\frac{k}{q}\le\frac{N}{\rho M}+o(1).
$$

Si $k\gg q$, entonces $N\gg M$ y por tanto

$$
\limsup\frac{k^3}{N}\le \frac{(1-11/4320)^2}{0.995}<1.
$$

Esto termina la segunda afirmación. El error explícito del §2 incluso da $k^3/N\to0$ para $\sqrt q\log M=o(k)$ y $k=o(q)$. No se controla por esta vía todo el rango $k=o(q)$ si se vuelve a recortar el intervalo.

## 4. Extensión a característica dos

Los dos resultados también valen para $q$ potencia de dos. Hay que ampliar el conjunto de diferencias excluidas en (1). Describimos los cambios completos.

Escribamos $\theta^3=c_2\theta^2+c_1\theta+c_0$, con $c_i\in F$. Definamos

$$
P=\{1+t(\theta+c_2):t\in F\},\qquad
\mathcal E=H\cup D\cup 2\!\cdot D\cup\ell(P)\cup(-\ell(P)),
$$

donde $2\!\cdot D=\{2d:d\in D\}$ denota dilatación. Para $h\notin\mathcal E$ la parametrización por rectas y la unicidad del compañero del §1 se aplican sin cambios.

### Las dos cubiertas de grado dos

Ahora $s$ no es idénticamente cero. Si lo fuera, la recta $Z$ constaría de todos los $\theta^2+t$ y las condiciones serían $L(\lambda)=0$, $L(\lambda\theta^2)=1$. Equivalen a $\lambda\in P$. Por simetría $S$ tampoco se anula idénticamente.

Dado $s=s_0+s_1z$, $t=t_0+t_1z$, la primera cuadrática induce la aplicación de rectas proyectivas

$$
x\longmapsto z=\frac{x^2+s_0x+t_0}{s_1x+t_1}.
$$

Si numerador y denominador tuvieran una raíz común, esa raíz sería una marca de la cuadrática para todo $z$, contra la unicidad del compañero. Así la aplicación tiene grado dos y es separable porque $s$ no es idénticamente cero. Si $s_1\ne0$, tiene un solo valor de ramificación, el cero de $s$. En efecto, cada otra fibra finita tiene dos puntos y la fibra del infinito tiene los dos polos simples. Si $s_1=0$, el único valor de ramificación es el infinito. Lo mismo vale para la aplicación desde la recta de $u$ definida por la segunda cuadrática.

Los dos valores de ramificación son distintos. Ambos en el infinito implicaría que las dos direcciones son escalares. Si fueran el mismo valor finito, este pertenecería a $F$ y en él las cuadráticas serían cuadrados de lineales sobre $F$, porque $F$ es perfecto. Tendríamos $\lambda=((\theta+u_0)/(\theta+x_0))^2$ para $u_0,x_0\in F$, excluido por $2\!\cdot D$ y $H$.

Las dos extensiones cuadráticas siguen siendo diferentes sobre $\overline F(z)$ por ramificar en valores distintos. Su producto fibrado es por tanto geométricamente irreducible y es liso, ya que sobre cada valor al menos una aplicación es étale. Tiene género uno. En efecto, por [Riemann y Hurwitz](https://stacks.math.columbia.edu/tag/0C1D) cada aplicación de grado dos entre rectas proyectivas tiene diferente de grado dos, contando la ramificación salvaje. Al pasar al producto, cada contribución se duplica porque la otra aplicación es étale sobre ese valor. El grado total de la diferente es ocho para la aplicación de grado cuatro, lo que da $2g-2=0$.

Esta curva reemplaza a $C$. Las funciones $x,u$ tienen grado dos y sus compañeras $y,v$ también, intercambiando las dos raíces. Quitamos las fibras del infinito y los valores de ramificación. El recuento de puntos racionales funciona igual. También sirve la prueba de caracteres del §1. En efecto, el cero $z_*$ de $Z_z(\theta)$ pertenece a $E\setminus F$, pues $\theta$ tiene grado tres. Allí $s,S$ no se anulan, y las dos cuadráticas tienen raíces simples. El argumento de los tres conjugados excluye otras raíces conjugadas de $\theta$. Por tanto las mismas tres valoraciones prueban la conexión de (3), que sigue siendo mansa por $m\mid q^3-1$.

### Cuántas diferencias se excluyen

Fijemos $y\in G\setminus A$ y $\eta=\ell^{-1}(y-\tau)$. Mostraremos que solo $O(1)$ marcas $a=\tau+\ell(\theta+x)$ cumplen $y-a\in\mathcal E$. Para $H$ y $D$ la prueba del §2 vale literalmente. Para $\ell(P)$ la condición es $\eta=(\theta+x)(1+t(\theta+c_2))$. El coeficiente de $\theta^2$ fija $t$ y luego se determina $x$. Para $-\ell(P)$ la condición es $\theta+x=\eta(1+t(\theta+c_2))$. Si hubiera dos soluciones distintas, al restar tendríamos $\eta(\theta+c_2)\in F^\times$. La misma igualdad daría entonces $\eta\in\theta+F$, imposible para $y\notin A$.

Para $2\!\cdot D$ tendría que darse

$$
\eta(\theta^2+V)=(\theta+x)(\theta^2+U),\qquad U,V\in F,
$$

pues el cuadrado es biyectivo sobre $F$. Escribamos $\eta=\sum_{i=0}^2\eta_i\theta^i$ y $\eta\theta^2=\sum_{i=0}^2b_i\theta^i$. Comparando coeficientes,

$$
x=b_2+c_2+\eta_2 V,\qquad
U=b_1+c_1+\eta_1 V,\qquad
xU=b_0+c_0+\eta_0 V.
$$

Si $\eta_2\eta_1\ne0$ esto da una cuadrática no nula en $V$, con a lo sumo dos soluciones. Si $\eta_2=0$, el propio $x$ es fijo. Si $\eta_1=0$, $U$ es fijo, luego es fija la marca $g=\tau+\ell(\theta+\sqrt U)$. Las representaciones $y=a+2g-2k$ con $k\in A$ determinan $a$, pues dos de ellas dan $a+2k'=a'+2k$ y la propiedad $B_3$ modular implica $k=k'$ y $a=a'$.

Esto basta para el §2, ya que la vecindad de $y$ admite descartar $O(1)$ excepciones. En el §3 la condición $1-e+f\in\mathcal E$ equivale a $(e-1)-f\in\mathcal E$ por simetría. Salvo a lo sumo una marca $e$ con $e-1\in A$, hay solo $O(1)$ excepciones $f$ por cada $e$. La unicidad de la posible marca excepcional se sigue de la propiedad de Sidon. Así vuelven a perderse solo $O(q)$ parejas y todas las constantes finales permanecen iguales.
