# Descomposición de vectores enteros nulos en el complejo completo

Esta nota ofrece una alternativa autocontenida al uso del [lema 4.9 de Keevash, versión 1, p. 17](https://arxiv.org/pdf/1401.3665v1#page=17) en el complejo completo. La cota que probamos pierde una potencia del logaritmo. Solo necesitamos controlar cuántas veces aparece cada conjunto.

## Enunciado

Sean $r,n\ge1$ enteros, $M\ge1$ y $J$ un vector entero sobre los $r$-subconjuntos de $[n]$. Lo llamamos *nulo* si para toda cara $f$ de tamaño $r-1$ se cumple

$$
\sum_{x\notin f}J(f\cup\{x\})=0.
$$

Un octaedro firmado de orden $r$ consta de $r$ pares disjuntos de vértices. Como vector, vale cero fuera de las transversales que eligen un vértice de cada par. En esas transversales vale $1$ o $-1$ y cambiar una sola elección invierte el signo. Ambas orientaciones están permitidas. Todo octaedro es nulo porque las dos extensiones de una transversal parcial de tamaño $r-1$ se cancelan.

**Lema.** Existe $C_r\ge0$, dependiente solo de $r$, tal que si $J$ es nulo y $\|J\|_\infty\le M$, se puede escribir $J=\sum_j Q_j$ con octaedros firmados y

$$
\sum_j |Q_j(e)|\le M\bigl(\log(2n)\bigr)^{C_r}
\quad\text{para todo }e\in\binom{[n]}r.
$$

Llamamos *carga* a la suma de la izquierda. Incluye las repeticiones y cuenta ambos signos. Todos los logaritmos sin base indicada son naturales.

## 1. Casos iniciales y estimación probabilística

Con $t<2r$ vértices, todo vector nulo es cero. En efecto, sea $D_k$ el operador que suma las entradas del nivel $k$ por encima de cada cara del nivel $k-1$, y $U_{k-1}=D_k^{\mathsf T}$. En el nivel $r$,

$$
U_{r-1}D_r-D_{r+1}U_r=(2r-t)I.
$$

Las entradas diagonales de los dos productos son $r$ y $t-r$. Fuera de la diagonal cada producto tiene entrada uno cuando dos conjuntos difieren por un intercambio y cero en otro caso. Si $D_rJ=0$, el producto escalar de la identidad aplicada a $J$ con el propio $J$ da $-\|U_rJ\|_2^2=(2r-t)\|J\|_2^2$. Esto prueba la afirmación, también trivial si $t<r$.

Para $r=1$, emparejamos las unidades positivas con las negativas y tomamos $C_1=0$. En adelante suponemos $r\ge2$ y $n\ge2r$. Escribimos $L=\log(2n)\ge2$ y suponemos probado el lema en orden $r-1$ con exponente $c=C_{r-1}$.

Usaremos dos estimaciones elementales. Si $Y$ tiene media cero, $|Y|\le R$ y $|\lambda|R\le1$, entonces

$$
\mathbb E e^{\lambda Y}\le \exp\bigl(\lambda^2\mathbb E Y^2\bigr).
\tag{1}
$$

Basta usar $e^x\le1+x+x^2$ para $|x|\le1$, que se deduce de la serie exponencial. Además, si $Z$ es una suma de indicadores independientes de media total $\mu$, entonces

$$
\mathbb E e^Z\le \exp(2\mu).
\tag{2}
$$

En efecto, para un indicador de media $p$ el factor es $1+(\exp(1)-1)p\le e^{2p}$. Ambas estimaciones valen con probabilidades condicionadas si las hipótesis, incluida la independencia en (2), se cumplen bajo ese condicionamiento. Si en sucesivos pasos las esperanzas exponenciales condicionadas al pasado están acotadas por factores deterministas, la esperanza exponencial de la suma está acotada por el producto de los factores, por esperanza iterada.

## 2. Un paso de eliminación

Trabajamos en un conjunto $U$ de $t\ge2r$ vértices con vector residual nulo $J_t$, inicialmente $J_n=J$. Supongamos $\|J_t\|_\infty\le A$ con $A\ge1$. Elegimos un vértice $v\in U$. El enlace

$$
J_{t,v}(f)=J_t(f\cup\{v\}),\qquad f\in\binom{U\setminus\{v\}}{r-1},
$$

es nulo por la condición sobre las caras que contienen a $v$. Por inducción lo descomponemos en octaedros $Q$ de orden $r-1$ con carga a lo sumo $A L^c$ en cada $f$. Para cada posible $v$ fijamos una elección de la lista antes de sortear los vértices auxiliares.

Por cada copia de $Q$ elegimos independientemente un $w$ uniforme entre los $d_t=t-2r+1$ vértices de $U$ fuera de $v$ y de los $2r-2$ vértices de sus pares. Añadimos el par $(v,w)$ a $Q$, con signo $Q(f)$ en $f\cup\{v\}$ y $-Q(f)$ en $f\cup\{w\}$. Registramos estos octaedros de orden $r$ y los restamos de $J_t$. Todas las entradas que contienen a $v$ quedan a cero. Quitamos $v$ y obtenemos $J_{t-1}$, todavía nulo porque hemos restado vectores nulos y eliminado solo entradas cero.

Fijemos un $r$-conjunto $e$ aún presente. Si $v\in e$, el coste en $e$ durante este último paso es a lo sumo $A L^c$. Para estudiar las fluctuaciones de $J_t(e)$ congelamos su valor **antes** de ese paso. Su incremento en él y en todos los posteriores se define como cero. Esta convención solo afecta al cálculo de probabilidades.

Si $v\notin e$, sean $\Delta_t(e)=J_{t-1}(e)-J_t(e)$ y $Z_t(e)$ la carga del paso en $e$. Si $v\in e$ o $e$ ya desapareció, ponemos $\Delta_t(e)=Z_t(e)=0$ y contabilizamos aparte el coste final. En el caso $e\subseteq U$, $v\notin e$, escribamos $e-i+v=(e\setminus\{i\})\cup\{v\}$. Condicionados a la historia anterior $\mathcal F_t$ y a $v$,

$$
b_t(e,v)=\mathbb E\bigl[\Delta_t(e)\mid\mathcal F_t,v\bigr]
=\frac1{d_t}\sum_{i\in e}J_t(e-i+v).
\tag{3}
$$

Para justificar (3), consideremos una copia de $Q$. Si $e\setminus\{i\}$ es transversal y $i$ está fuera de los pares, es el único candidato para $w$ que hace aparecer $e$. Al restar el octaedro ampliado, el incremento tiene signo $Q(e\setminus\{i\})$. Si $e\setminus\{i\}$ es transversal e $i$ pertenece a los pares, $e$ contiene ambos extremos de un par y un extremo de cada par restante. En la suma de (3) surgen dos transversales con signos opuestos. Ninguna permite obtener $e$ al elegir $w$, y su aportación conjunta es cero. Esto cubre todos los casos.

Por tanto, $\Delta_t(e)$ es una suma de indicadores independientes con signos fijos, y $Z_t(e)$ es la suma de esos indicadores sin signo. Hay a lo sumo $r A L^c$ copias con algún candidato admisible, contando las cargas del enlace en los $r$ conjuntos $e\setminus\{i\}$. Resulta

$$
|b_t(e,v)|\le\frac{rA}{d_t},\qquad
\operatorname{Var}(\Delta_t(e)\mid\mathcal F_t,v)
\le\mathbb E[Z_t(e)\mid\mathcal F_t,v]\le\frac{r A L^c}{d_t}.
\tag{4}
$$

Cuando $v$ es uniforme en $U$, para $e\subseteq U$ la esperanza condicionada al pasado es

$$
m_t(e)=\mathbb E[\Delta_t(e)\mid\mathcal F_t]
=-\frac{r J_t(e)}{t d_t}.
\tag{5}
$$

En efecto, por cada $i\in e$, al sumar $J_t(e-i+v)$ sobre $v\in U\setminus e$ obtenemos $-J_t(e)$ por nulidad. Los $v\in e$ dan incremento cero por la congelación. En adelante omitimos $e$ en la notación cuando está fijo.

## 3. Mientras quedan muchos vértices

Tomamos

$$
T=\lceil 2^{18} r^3 L^2\rceil,\qquad
B=2^{22}r^3 M L^{c+6},\qquad s=\min(n,T).
$$

Para $t=n,n-1,\ldots,s+1$ elegimos $v$ uniformemente en cada paso. Si la norma máxima del residual supera $2B$, detenemos esta parte del proceso y ponemos a cero todos los incrementos y cargas posteriores. También ponemos $b_t=m_t=0$ para las entradas ya congeladas o tras la detención. Si $s=n$ esta parte está vacía.

Antes de detenernos podemos usar (4) con $A=2B$ y $d_t\ge t/2$. Entonces $|b_t-m_t|\le 8rB/t$. Los sumandos del ruido $\Delta_t-b_t$ son indicadores con signo y centrados, de valor absoluto a lo sumo uno. Aplicamos (1) primero a estos sumandos condicionando en $v$, y después a $b_t-m_t$ al promediar en $v$. Para $|\lambda|\le1$ y $|\lambda|8rB/t\le1$ obtenemos

$$
\mathbb E\bigl[e^{\lambda(\Delta_t-m_t)}\mid\mathcal F_t\bigr]
\le\exp\left(\lambda^2\left(\frac{64r^2B^2}{t^2}
+\frac{4r B L^c}{t}\right)\right).
$$

Si hay pasos, las sumas de $1/t^2$ y $1/t$ en esta parte son a lo sumo $1/T$ y $L$, respectivamente. Para $\lambda=\pm64rL/B$ se cumplen ambas restricciones y

$$
\lambda^2\left(\frac{64r^2B^2}{T}+4rB L^{c+1}\right)
\le r+\frac{1}{256 M L^3}\le2r .
$$

La esperanza iterada y la desigualdad de Markov dan para cada prefijo de pasos

$$
\Pr\left(\left|\sum_{\rm prefijo}(\Delta_t-m_t)\right|>B/2\right)
\le 2\exp(2r-32rL)\le2e^{-30rL}.
$$

Por (5), $\sum_t|m_t|\le4rB/T\le B/4$. Como $M\le B/4$, si ningún prefijo viola la cota, todo valor registrado de esta entrada tiene módulo a lo sumo $B$. En particular, si esto vale para todas las entradas, la detención nunca se activa, pues el cálculo incluye el incremento que la habría provocado.

Por (2) y (4), para cada $e$ la esperanza de $\exp(\sum_t Z_t)$ es a lo sumo $\exp(8rB L^{c+1})$. Así

$$
\Pr\left(\sum_t Z_t>16rB L^{c+1}\right)\le e^{-8rB L^{c+1}}.
$$

Hay a lo sumo $n^r$ entradas y $n$ prefijos no vacíos. La suma de las probabilidades de fallo es a lo sumo $2n^{r+1}e^{-30rL}+n^r e^{-8rB L^{c+1}}<1$. Fijamos una realización que cumple todas las cotas. Llegamos al nivel $s$ con norma máxima a lo sumo $2B$ y carga en cada $e$ a lo sumo $16rB L^{c+1}+2B L^c$, donde el último sumando cubre el paso en que desaparece $e$, si lo hay.

## 4. Los últimos vértices

Ponemos $A_s=2B$ y, para $t=s,s-1,\ldots,2r$, fijamos

$$
A_{t-1}=(1+6r^2/t)A_t.
$$

Suponemos $\|J_t\|_\infty\le A_t$ y elegimos $v$ arbitrariamente. Ahora $d_t\ge t/(2r)$, así que en (4) tenemos $|b_t|\le2r^2 A_t/t$ y la media de $Z_t$ está acotada por $2r^2 A_t L^c/t$. Aplicando (1) a los indicadores centrados con $\lambda=\pm 1/(4L^c)$, y (2) a la carga, obtenemos

$$
\begin{aligned}
\Pr\bigl(|\Delta_t-b_t|>4r^2 A_t/t\mid\mathcal F_t,v\bigr)
&\le 2\exp\left(-\frac{7r^2 A_t}{8t L^c}\right),\\
\Pr\bigl(Z_t>8r^2 A_t L^c/t\mid\mathcal F_t,v\bigr)
&\le \exp\left(-\frac{4r^2 A_t L^c}{t}\right).
\end{aligned}
$$

Como $t\le T\le2^{19}r^3 L^2$ y $A_t\ge2B$, se tiene $A_t/(t L^c)\ge16 L^4$. Las probabilidades sumadas sobre las entradas son a lo sumo $3n^r\exp(-14r^2 L^4)<1$. En cada paso podemos por tanto fijar elecciones de los $w$ que cumplen simultáneamente ambas cotas. Para cada entrada superviviente resulta $|\Delta_t|\le6r^2 A_t/t$, lo que garantiza $\|J_{t-1}\|_\infty\le A_{t-1}$.

Al llegar a $2r-1$ vértices el residual es cero por la sección 1. Así los octaedros registrados suman exactamente $J$. En esta última parte la carga en cada $e$, incluido el posible paso de desaparición, es a lo sumo

$$
8r^2 L^c\sum_{t=2r}^s A_t/t + A_{2r-1} L^c
\le \tfrac73 A_{2r-1} L^c ,
$$

por la recurrencia de $A_t$. Además,

$$
A_{2r-1}\le2B\exp\left(6r^2\sum_{t=2r}^s1/t\right)\le2B T^{6r^2}.
$$

Sumando las dos partes, la carga total es a lo sumo $(16r+8)B T^{6r^2} L^{c+1}$. Esta expresión está acotada por $K_r M L^{2c+7+12r^2}$ con

$$
K_r=(16r+8)\,2^{22}r^3(2^{19}r^3)^{6r^2}.
$$

Como $L\ge2$ en el paso inductivo, basta tomar $C_r=2C_{r-1}+7+12r^2+\lceil\log_2 K_r\rceil$. Esto completa la inducción.

## 5. Cota uniforme para órdenes crecientes

**Lema.** Sean $r,n\ge1$ enteros y $L\ge\max\{2,r,\log(2n)\}$. Para todo vector entero nulo $J$ sobre los $r$-conjuntos de $[n]$ existe una descomposición en octaedros firmados con carga en cada $r$-conjunto a lo sumo

$$
2^r\|J\|_\infty+L^{400r}.
\tag{6}
$$

### 5.1. Una descomposición fraccionaria

Suponemos $n\ge2r$. Para cada $r$-conjunto $e$, elegimos uniformemente una inyección de $e$ en su complemento. Emparejamos cada elemento con su imagen y orientamos el octaedro $Q_e$ resultante para que $Q_e(e)=1$. Para otro $r$-conjunto $f$, si $i=|e\setminus f|$, la transversal $f$ aparece exactamente cuando las imágenes de $e\setminus f$ forman $f\setminus e$. Por tanto

$$
\mathbb E Q_e(f)=\frac{(-1)^i}{\binom{n-r}{i}},
\qquad
\mathbb E |Q_e(f)|=\frac{1}{\binom{n-r}{i}}.
$$

La nulidad de $J$ implica que $\sum_{e\supseteq g}J(e)=0$ para toda cara $g$ de tamaño menor que $r$, sumando la condición original sobre las caras de tamaño $r-1$ que contienen a $g$ y dividiendo por $r-|g|$. Por ello, como identidad de polinomios,

$$
\sum_e J(e)x^{|e\cap f|}
=\sum_{g\subseteq f}(x-1)^{|g|}\sum_{e\supseteq g}J(e)
=J(f)(x-1)^r.
$$

El coeficiente de $x^{r-i}$ es $(-1)^i\binom ri J(f)$. En consecuencia

$$
\sum_e J(e)\mathbb E Q_e = \beta J,\qquad
\beta=\sum_{i=0}^r\frac{\binom ri}{\binom{n-r}i}\ge1 .
$$

En los controles finitos también usamos $\beta=(n-r+1)/(n-2r+1)$. En efecto, $\binom ri/\binom{n-r}i=\binom{n-r-i}{n-2r}/\binom{n-r}{n-2r}$ y la suma se obtiene con la identidad de Pascal.

Dividiendo los pesos por $\beta$ y absorbiendo los signos de $J(e)$ en las orientaciones, obtenemos una combinación finita de octaedros con pesos reales no negativos y suma $J$. En $f$ su carga es a lo sumo

$$
\frac{\|J\|_\infty}{\beta}
\sum_{i=0}^r\binom ri\binom{n-r}i\frac1{\binom{n-r}i}
\le 2^r\|J\|_\infty.
$$

### 5.2. Redondeo

Formamos una matriz con una columna por cada octaedro de la combinación, poniendo en la primera mitad de filas sus entradas firmadas y en la segunda sus valores absolutos. Cada columna contiene exactamente $m=2^{r+1}$ entradas no nulas, todas de módulo uno.

Redondeamos los pesos conservando sus partes enteras. Mientras haya $a>0$ partes fraccionarias estrictamente entre cero y uno, llamamos activas a esas $a$ columnas. Hay menos de $a$ filas con más de $m$ entradas no nulas en las columnas activas, pues en total hay $ma$ entradas no nulas en ellas. Existe entonces una dirección no nula en las variables activas que conserva exactamente las sumas de todas esas filas. Avanzamos en ella hasta que alguna variable llegue a cero o uno y fijamos todas las que alcancen un extremo. El número de columnas activas disminuye, así que el proceso termina.

Cada fila mantiene su suma original hasta que le quedan a lo sumo $m$ entradas activas no nulas. Desde ese instante el cambio neto de la fila tiene módulo a lo sumo $m$, ya que cada una de esas variables se mantiene en $[0,1]$. También vale si la fila tenía a lo sumo $m$ de tales entradas desde el principio. Por tanto los pesos enteros no negativos resultantes dan carga a lo sumo $2^r\|J\|_\infty+m$ por entrada. El residuo, obtenido restando del vector original la suma redondeada, es entero, nulo y tiene norma máxima a lo sumo $m$.

### 5.3. Corrección del residuo y demostración de (6)

**Demostración.** Inducimos en $r$ con el mismo $L$ en todos los enlaces. Los casos $r=1$ y $n<2r$ se resuelven como en la sección 1. Para $r\ge2$ y $n\ge2r$, el promedio de las inyecciones y el redondeo por filas activas producen una suma de octaedros de carga a lo sumo $2^r\|J\|_\infty+2^{r+1}$. Al restarla obtenemos un residuo entero nulo de norma máxima a lo sumo $2^{r+1}$.

Solo tenemos que descomponer este residuo. Lo tomamos como $J_n$ en la eliminación de la sección 2. Fijamos

$$
F=L^{400r-10},\qquad B=2^{22}r^3 L^6\sqrt F,\qquad
T=\lceil 2^{18}r^3 L^2\rceil,\qquad s=\min(n,T).
$$

La idea es permitir carga $2F$ en los enlaces, manteniendo los valores firmados del residual mucho menores mediante el control de su varianza.

#### Cotas para toda la eliminación

Usamos la cota de norma $A_t=2B$ para $t\ge s$. Para $t=s,s-1,\ldots,2r$ definimos, con $d_t=t-2r+1$,

$$
A_{t-1}=(1+5r/d_t)A_t.
$$

La suma armónica y $\log T\ge5$ dan

$$
A_t\le2B\exp\bigl(5r(1+\log T)\bigr)\le 2B T^{6r}.
$$

Como $T\le L^{24}$ y $B\le L^{31}\sqrt F$, se cumple

$$
2^{r-1}A_t\le 2^r B T^{6r}
\le L^{31+145r}\sqrt F\le F ,
$$

donde $31+145r\le200r-5$. Por la hipótesis inductiva, siempre que $\|J_t\|_\infty\le A_t$, el enlace del vértice elegido admite una lista de carga a lo sumo

$$
2^{r-1}A_t+L^{400(r-1)}\le 2F.
$$

Fijamos una lista así antes de elegir los auxiliares. En la notación de la sección 2 siguen valiendo las identidades (3) y (5) cuando se elige $v$ uniformemente. Para cada $v$, (4) se convierte en

$$
|b_t|\le r A_t/d_t,\qquad
\operatorname{Var}(\Delta_t\mid\mathcal F_t,v)
\le \mathbb E[Z_t\mid\mathcal F_t,v]\le 2r F/d_t.
\tag{7}
$$

En particular, en el paso de desaparición de una entrada la carga que se cuenta aparte es a lo sumo $2F$.

#### Pasos con $t>T$

Como en la sección 3, elegimos $v$ uniformemente, congelamos cada entrada justo antes de desaparecer y detenemos el proceso si la norma supera $2B$. Ponemos a cero los incrementos y cargas posteriores a la detención. Por (7), $|b_t-m_t|\le8rB/t$ y la varianza debida a los auxiliares es a lo sumo $4rF/t$. Con $\lambda=\pm64rL/B$ se tiene $|\lambda|\le1$ y $|\lambda|8rB/t\le1$. Al aplicar (1) a los indicadores centrados de los auxiliares y después a la elección de $v$, el exponente acumulado para cualquier prefijo está acotado por

$$
\lambda^2\left(\frac{64r^2 B^2}{T}+4r F L\right)
\le r+\frac{1}{2^{30}r^3 L^9}\le 2r .
$$

Así la probabilidad de que $|\sum(\Delta_t-m_t)|>B/2$ en un prefijo fijo para una entrada fija es a lo sumo $2e^{-30rL}$. La suma de los módulos de las derivas es a lo sumo $4rB/T\le B/4$ por (5) y la norma inicial es a lo sumo $2^{r+1}\le B/4$. Por (2) y (7), la probabilidad de que $\sum Z_t>16rF L$ para una entrada fija es a lo sumo $e^{-8rF L}$. Como

$$
2n^{r+1}e^{-30rL}+n^r e^{-8rF L}<1,
$$

podemos llegar a $s$ sin detención y con carga a lo sumo $16rF L$ por entrada, dejando el posible paso de desaparición para la cuenta final.

#### Pasos con $2r\le t\le s$

Ahora elegimos $v$ arbitrariamente. Usamos (1) con $\lambda=\pm A_t/(4F)$, de módulo a lo sumo uno, y (2) para la carga. Por (7),

$$
\begin{aligned}
\Pr\bigl(|\Delta_t-b_t|>4r A_t/d_t\mid\mathcal F_t,v\bigr)
&\le 2\exp\left(-\frac{7r A_t^2}{8d_t F}\right),\\
\Pr\bigl(Z_t>8r F/d_t\mid\mathcal F_t,v\bigr)
&\le \exp\left(-\frac{4r F}{d_t}\right).
\end{aligned}
$$

Aquí $F/d_t\ge A_t^2/(d_t F)\ge4B^2/(TF)\ge16L^4$. Las probabilidades sumadas sobre las entradas son a lo sumo $3n^r\exp(-14r L^4)<1$. Fijamos los auxiliares del paso de manera que ambas cotas se respeten. La estimación $|\Delta_t|\le5r A_t/d_t$ conserva la cota de norma en el paso siguiente. La carga acumulada en esta parte, salvo la desaparición, es a lo sumo

$$
8r F\sum_{t=2r}^s1/d_t\le 8r F(1+\log n)\le16rF L.
$$

Al llegar a $2r-1$ vértices el residual es cero. Cada entrada desaparece a lo sumo una vez. Por tanto el coste adicional sobre la carga fraccionaria, incluido el redondeo, es a lo sumo

$$
2^{r+1}+32rF L+2F\le36rF L\le L^{400r},
$$

ya que $r\le L$ y $L^8\ge36$. Esto completa la inducción.
