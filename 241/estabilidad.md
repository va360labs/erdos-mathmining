# Estabilidad en intervalos y una condición cuantitativa para saturar la cota

Sea $A\subseteq\{1,\ldots,N\}$ un conjunto $B_3$ con $k\ge2$ marcas. Usamos el intervalo $I=[-1/2,1/2]$, la probabilidad óptima $g\,dx$ y la energía $\beta$ de [continuo.md](continuo.md). Para medidas sobre la recta escribimos $d(\sigma,\tau)=\sup_J|\sigma(J)-\tau(J)|$, con $J$ intervalo de cualquier tipo. Todos los logaritmos son naturales.

**Teorema.** Sean

$$
\sigma_A=\frac1k\sum_{b\in A}\delta_{b/N-1/2},\qquad
\eta=\left(\frac{2N}{k^3}-\beta\right)_++\frac{\log(2k)}{k}.
$$

Entonces, para $\eta\le1$,

$$
d(\sigma_A,g\,dx)\ll\sqrt{\eta\log(2/\eta)}.                       \tag{1}
$$

Por ejemplo, si $k\ge(2N/\beta)^{1/3}-C\log N$ para una constante fija $C>0$, el error en el **número** de marcas es $O_C(\sqrt k\log k)$ simultáneamente en todos los intervalos. No se presupone que tales conjuntos existan.

## 1. Estabilidad continua

Para toda probabilidad $\sigma$ soportada en $I$, escribamos $F(t)=\int e^{2\pi i tx}\,d\sigma(x)$, $\phi=\Phi_g$ y $H=F-\phi$. Si $\varepsilon=\int |F|^4-\beta$ es finito, se tiene

$$
\int |H|^4+\int\frac{|H(t)|^2}{1+|t|}\,dt\ll\varepsilon .             \tag{2}
$$

Para empezar, $\int\phi^3\operatorname{Re}H=0$ porque $\phi^3$ es integrable y su transformada vale $\beta$ sobre $I$ por [continuo.md, §3](continuo.md). El resto tras restar el término lineal a $|z+w|^4-|z|^4$ es al menos $c(|z|^2|w|^2+|w|^4)$ para una constante absoluta positiva. En efecto, el hessiano real de $|z|^4$ domina $4|z|^2$ veces la identidad. El resto domina $4|w|^2\int_0^1(1-s)|z+sw|^2\,ds$, con integral cuadrática definida positiva en $(z,w)$. Así

$$
\int |H|^4+\int|\phi|^2|H|^2\ll\varepsilon .                        \tag{3}
$$

### Cómo tratar los ceros de la transformada

Por el [teorema 1.3 y el §8 de Ortega-Cerdà, Radchenko y Seip](https://arxiv.org/pdf/2612.21879v1#page=3), $g(x)\sqrt{1/4-x^2}$ se extiende analíticamente a un entorno de $I$. Es par, positiva en el interior y tiene el mismo valor $B$ en ambos extremos. El mismo teorema da $B>0$ en ambos extremos, con el cambio de variable $\xi=2\pi x$.

Se sigue, cuando $t\to+\infty$, que

$$
\phi(t)=\sqrt2 B t^{-1/2}\cos(\pi t-\pi/4)+O(t^{-1}).                 \tag{4}
$$

En efecto, junto a cada extremo, con $u$ la distancia al mismo, restamos $B u^{-1/2}$ multiplicado por una función suave que vale uno cerca de cero y se anula antes del centro del intervalo. El resto se anula en los extremos y su derivada es integrable. El término principal en el extremo derecho usa $\int_0^\infty u^{-1/2}e^{-2\pi itu}\,du=e^{-i\pi/4}/\sqrt{2t}$ por la integral gamma con amortiguación y paso al límite. El error al cortar suavemente es $O(t^{-1})$ por partes en la cola. Sumamos el término conjugado del otro extremo.

Pongamos $w(t)=(1+|t|)^{-1}$. Para todo $\delta>0$ existe $b_\delta>0$ tal que el conjunto malo $E=\{|\phi(t)|^2<b_\delta w(t)\}$ ocupa medida a lo sumo $\delta$ en cada $[n,n+1]$ con $n$ entero. Para los intervalos lejanos se sigue de (4) y la paridad, y en los restantes por los ceros aislados de la función entera no nula $\phi$.

La banda de $H$ permite absorber esa pérdida. Elijamos una función de Schwartz $K$ cuya transformada sea uno en $I$. Por Fubini $H=K*H$, y Cauchy da

$$
|H(t)|^2\le\|K\|_1\int |K(t-s)|\,|H(s)|^2\,ds.
$$

Como $w(t)\le (1+|t-s|)w(s)$, integrar en $E$ da $\int_E w|H|^2\le C_K\delta\int w|H|^2$. En efecto, la suma sobre $n$ de los supremos de $(1+|t-s|)|K(t-s)|$ en $[n,n+1]$ está acotada uniformemente en $s$. La última integral es finita por Hölder, pues $w\in L^2$ y $H\in L^4$. Tomando $C_K\delta<1/2$ basta controlar el complemento mediante (3), lo que prueba (2).

### De la energía a los intervalos

Como antecedente, [Shu y Wang, teorema 1.4 y (1.16)](https://arxiv.org/pdf/2110.03019#page=4) obtienen una tasa con esta pérdida logarítmica para la energía cuadrática con pesos $1/|n|$ respecto de la uniforme en el círculo. Aquí se pasa del exceso de energía de cuarto orden a (2) y se compara con una densidad singular en los bordes.

Para $0<h<1/2$ y $J\subseteq I$ intervalo, usamos mayorantes y minorantes de su indicadora. Se ensancha o recorta $J$ en $h$ por cada extremo y se convoluciona con una probabilidad suave de soporte $[-h/2,h/2]$ obtenida por dilatación de una fija. Para el minorante se admite cero cuando se agota el intervalo. Cualquiera de las dos funciones $p$ tiene

$$
|\widehat p(t)|\ll(1+|t|)^{-1}(1+h|t|)^{-2}
$$

en la convención con $2\pi$. Por inversión y (2), $|\int p\,d(\sigma-g\,dx)|\ll\sqrt{\varepsilon\log(2/h)}$, ya que $\int |\widehat p|^2/w\ll\log(2/h)$. Los ensanchamientos cuestan $O(\sqrt h)$ en masa de $g$ por la forma de los extremos. Para $0<\varepsilon<1/2$ tomamos $h=\varepsilon$ y obtenemos

$$
d(\sigma,g\,dx)\ll\sqrt{\varepsilon\log(2/\varepsilon)}.              \tag{5}
$$

Para energía mínima se usa unicidad. Para $1/2\le\varepsilon\le1$ la estimación es inmediata.

**El orden de (5) es óptimo si solo se presupone el exceso de energía.** Para $0<u<1/8$ considérese la densidad

$$
g(x)+c\,\frac{u}{x}\mathbf1_{u\le |x|\le1/4},
$$

con el sumando adicional definido como cero en $x=0$. Basta tomar $c>0$ fijo menor que el mínimo de $g$ en $[-1/4,1/4]$. La perturbación tiene integral cero y causa una discrepancia de al menos $cu\log(1/(4u))$. Su transformada $H$ satisface $|H(t)|\ll u\min(1,1/(u|t|))$ por acotación de la integral del seno dividido por su argumento y por integración por partes. Por (4), $\int|\phi|^2|H|^2\ll u^2\log(1/u)$ y $\int|H|^4\ll u^3$. El polinomio de cuarto grado tras quitar el término lineal está también acotado superiormente por una constante por $|\phi|^2|H|^2+|H|^4$. De ahí $\varepsilon\ll u^2\log(1/u)$, lo que prueba la optimalidad usando la monotonía de $s\log(2/s)$ cerca de cero. Este ejemplo no afirma optimalidad para conjuntos discretos ni para medidas sometidas al tope triple.

## 2. Transferencia desde el intervalo entero

Usamos un alisado sobre una escala $h=1/k$. Sea $U_h$ la densidad uniforme sobre $[-h/2,h/2]$ y sea $\sigma$ la ley de $(X+Y)/(1+h)$ para $X\sim\sigma_A$ e $Y\sim U_h$ independientes. Su soporte está en $I$. Sea $\varepsilon$ su exceso de energía. Para

$$
R(t)=\#\{a+b-c-d=t:a,b,c,d\in A\},\qquad
D(t)=\#\{a-b=t:a,b\in A\},
$$

se tiene $R(t)\le 2k+2kD(t)$. En efecto, para cada $d$ se cuentan las representaciones $a+b-c=d+t$. Hay a lo sumo dos sin cancelación y las demás requieren $d+t\in A$, con $2k-1$ elecciones cuando esto ocurre. El argumento de alisado está relacionado con el de [CobybAI, §2](https://github.com/cobybAI/erdos-241-autoconvolution/blob/70bdabadae4f68a93487c831921d021bf4167cd9/erdos_241_revised_paper.tex#L224-L342). Allí ya se obtienen un resto logarítmico con coeficiente explícito y la convergencia débil en el caso de igualdad asintótica. Aquí buscamos la tasa uniforme en intervalos y basta un resto logarítmico sin coeficiente explícito.

La densidad $V=U_h^{*4}$ tiene soporte en $[-2h,2h]$, máximo a lo sumo $1/h$ y variación total $O(1/h)$ por dilatación. Por sumas de Riemann $\sum_t V(t/N)=N+O(1/h)$. Por tanto, con $M=\sum_{|t|\le2Nh}D(t)$,

$$
\begin{aligned}
\beta+\varepsilon
 &=\frac{1+h}{k^4}\sum_{t\in\mathbb Z}R(t)V(t/N)\\
 &\le(1+h)\left(\frac{2N}{k^3}+O\left(\frac{1+M}{hk^3}\right)\right).
\end{aligned}                                                      \tag{6}
$$

Para estimar $M$ usamos $F=\Phi_\sigma$. La función $(\sin(\pi T x)/(\pi T x))^2$ con $T=1/(8h)$ está acotada inferiormente por una constante positiva en $|x|\le2h$. Su transformada es triangular, de soporte $[-T,T]$ y máximo $1/T$. Aplicándola a las diferencias escaladas por $N$,

$$
\frac M{k^2}\ll h\int_{-T}^T|\Phi_{\sigma_A}(t)|^2\,dt
\ll h\int_{-2T}^{2T}|F(t)|^2\,dt
\ll h\log(2/h)+\sqrt{h\varepsilon}.                               \tag{7}
$$

En la segunda desigualdad usamos $F((1+h)t)=\Phi_{\sigma_A}(t)\sin(\pi ht)/(\pi ht)$ en $|t|\le T$. La tercera sigue de (4) y de Cauchy aplicado a $|F-\phi|^2$ mediante (3). Como $\eta\le1$, $2N/k^3$ está acotado. Al sustituir $h=1/k$ en (6) y (7) sale $\varepsilon\le C(\eta+\sqrt{\varepsilon/k})$. Absorbiendo la raíz se obtiene $\varepsilon\ll\eta$.

Por acoplamiento, $|(X+Y)/(1+h)-X|\le h$. De nuevo ensanchando y recortando los intervalos, $d(\sigma_A,g\,dx)\le d(\sigma,g\,dx)+O(\sqrt h)$. Aplicamos (5) si $\eta$ es suficientemente pequeño y la cota trivial en el resto del rango. Esto da (1).

El resultado describe el perfil que tendría que seguir cualquier sucesión próxima a la constante de Green y White. No excluye que tal sucesión exista, y deja abierta la cota con constante uno del problema 241.
