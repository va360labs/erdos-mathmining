# Distancias acumuladas y el error en la cota superior para conjuntos de Sidon

## Resultado

Sea $\mathcal A$ un conjunto aleatorio finito de puntos distintos de $[0,H]$, con $k=\mathbb E|\mathcal A|$. Denotemos por $P(x)$ el número esperado de pares no ordenados a distancia a lo sumo $x$. Suponemos únicamente

$$
P(x)\le x\qquad (x\ge0).
\tag{1}
$$

No se exige cardinal fijo. Definimos

$$
c=\frac{2\sqrt2}3,\qquad
Y=(32\pi^2/81)^{1/3},\qquad
C=\frac8{81Y}+\frac{Y^2}{12}=0.2691910867\ldots .
$$

**Teorema.** Bajo (1), cuando $k$ crece,

$$
H\ge k^2-2c k^{3/2}+\frac{16}{9}k
-C(2k)^{5/6}-O(k^{3/4}).
\tag{2}
$$

La constante implícita es absoluta. En particular, para la máxima cardinalidad $h(N)$ de un conjunto de Sidon en $N$ enteros consecutivos,

$$
h(N)\le\sqrt N+cN^{1/4}+C(4N)^{-1/12}+O(N^{-1/8}).
\tag{3}
$$

Este es un resultado parcial sobre el [problema 30 de Erdős](https://erdosproblemaday.com/problem/30). El coeficiente $c$ y el término lineal $16/9$ son anteriores. Queda abierta la estimación bilateral del problema para cada exponente positivo.

**Comparación.** [Majchrzak, teorema 1](https://doi.org/10.5281/zenodo.25703283) obtiene el término lineal bajo (1) con cardinal fijo y error $O(k^{11/12})$. [Garcia-Milà, teorema 1(b) y corolario 2](https://doi.org/10.5281/zenodo.25773358) obtiene el exponente $5/6$ y coeficiente $8/27=0.296296\ldots$ con constantes explícitas bajo una hipótesis por distancia. En la página 2 plantea la extensión al control acumulado. Garcia-Milà ya desplaza la referencia en la parte (a) y usa un test desplazado en $4/9$ en la parte (b). En esta prueba aplicamos ese último desplazamiento a la propia referencia de renovación, combinamos los déficits de las dos escalas antes de estimarlos y usamos un núcleo trigonométrico. Esto permite (1) y reduce el coeficiente a $C$. Nuestra mejora es asintótica, sin umbral explícito de cruce.

## 1. Escala y referencia

Pongamos

$$
s=\sqrt{2k},\quad T=s/2-2/3,\quad
\omega=H-s^2T^2,\quad a=s^{1/3},\quad \mu=4/9 .
$$

Así $s^2T^2=k^2-2ck^{3/2}+c^2k$. Basta considerar $\omega\le\mu s^2$, pues en otro caso (2) es inmediata. Por Jensen y (1), $H\ge k(k-1)/2$, luego $H$ es de orden $s^4$. Reescalamos los puntos a $[0,T]$ multiplicando por $T/H$. Sea $\xi$ la medida de conteo resultante, $\nu$ la medida esperada de distancias positivas con cada par contado una sola vez, y

$$
d\Delta(t)=(H/T)\,dt-d\nu(t)\qquad(t>0).
$$

La medida puede tener partes de ambos signos. Su función acumulada $\Delta((0,t])$ es no negativa por (1). Por integración por partes,

$$
\int_0^\infty B\,d\Delta\ge0
\tag{4}
$$

para toda función $B$ absolutamente continua, decreciente en sentido amplio y de soporte compacto en el semieje. Todos los segundos momentos de cardinal que usamos son finitos por (1) en $H$.

La medida media de los dos extremos a escala fina será

$$
\kappa=\frac1s\mathbb E\sum_{x\in\operatorname{supp}\xi}
(\delta_{sx}+\delta_{s(T-x)}).
$$

Para cada $R$ fijo, $\kappa([0,R])=O_R(1)$. Si un extremo contiene $m$ puntos en longitud $R/s$, $\mathbb E\binom m2\le HR/(sT)=O_R(s^2)$, lo cual basta por Jensen.

Usamos la ventana $w(x)=2(1-x)\mathbf 1_{[0,1]}(x)$ y su autocorrelación

$$
K(x)=(4/3-2|x|+2|x|^3/3)\mathbf 1_{\{|x|\le1\}}.
$$

Para medidas reales escribimos $\langle \alpha,\beta\rangle_B=\iint B(x-y)\,d\alpha(x)d\beta(y)$ con $B$ par. En particular $\langle\alpha,\alpha\rangle_K=\|w*\alpha\|_2^2$. Sean $U=\mathbf 1_{[0,1]}$ y

$$
\sigma_0=\tfrac12\sum_{j\ge0} U^{*j}
=\tfrac12\delta_0+(1+h(x))\mathbf 1_{\{x>0\}}\,dx ,
$$

con la convención $U^{*0}=\delta_0$. La función $h$ de renovación se usa solo en esta construcción. De [Cintioli, lemas 3.1, 4.1 y 5.1](https://arxiv.org/abs/2612.00687v3) y [Garcia-Milà, lema 5](https://doi.org/10.5281/zenodo.25773358) tomamos las siguientes identidades y cotas.

* $h$ es acotada, de variación total finita y de decrecimiento exponencial en valor absoluto. En el semieje positivo, $\int h=-1/6$ y $\int h^2=1/12$.
* El potencial $K*\sigma_0$ vale uno para $x\ge0$ y $(1+x)_+^2$ para $x<0$. En efecto $w*\sigma_0$ es la indicadora del semieje positivo casi en todas partes.

Tomamos $l=\mu/s$ y $r=T-l$. Sea $\sigma$ la medida con átomos de masa $1/2$ en $l,r$ y densidad

$$
g(x)=\mathbf 1_{\{l<x<r\}}\bigl(1+h(x-l)+h(r-x)\bigr).
$$

Con $\eta=\exp(-c_0s)$ para algún $c_0>0$ suficientemente pequeño, las identidades anteriores dan

$$
\begin{aligned}
\sigma(\mathbb R)&=s/2-2\mu/s+O(\eta),\\
\|g\|_2^2&=T-2\mu/s-1/2+O(\eta),\\
(K*\sigma)(x)&=1-2e(x)+e(x)^2+O(\eta)
\qquad (0\le x\le T),\\
e(x)&=(l-x)_++(x-r)_+ .
\end{aligned}
\tag{5}
$$

En la segunda línea se usa $2\int(2h+h^2)=-1/2$ y el solapamiento exponencialmente pequeño de los dos perfiles. En la tercera se compara con el extremo más próximo usando el soporte de $K$. También $\|g\|_\infty+\operatorname{Var}_{\rm total}(g)+\|g-\mathbf 1_{[0,T]}\|_2=O(1)$.

## 2. Identidad de energía

Escribimos $\alpha=\xi-s\sigma$, $z=w*\alpha$, $Z=\mathbb E\|z\|_2^2$ y $\Lambda=\int_0^\infty K\,d\Delta$. Por (4), $\Lambda\ge0$. Se tiene

$$
Z+2\Lambda=\frac{\omega}{T}-2\mu s
 +4s\int(\mu-y)_+\,d\kappa(y)+O(1).
\tag{6}
$$

En efecto, $\mathbb E\langle \xi,\xi\rangle_K=4k/3+H/T-2\Lambda$, pues $K$ tiene integral uno. Por (5) y la cota local de $\kappa$,

$$
\mathbb E\langle \xi,\sigma\rangle_K
=k-2\int(\mu-y)_+\,d\kappa(y)+O(1/s),
\qquad
\langle\sigma,\sigma\rangle_K=s/2-2\mu/s+O(s\eta).
$$

Sustituyendo se obtiene (6). Con nuestra hipótesis superior para $\omega$, esto implica $Z=O(s)$ y $|\omega|/T=O(s)$.

## 3. Incrementos y déficit de distancias

Para $0\le q\le Ya$ sean $d=q/s$, $\ell_d(t)=(d-|t|)_+$ y

$$
\mathcal J(q)=\tfrac14\mathbb E\|z(\cdot+d)-z\|_2^2 .
$$

Afirmamos que, uniformemente en ese intervalo,

$$
\mathcal J(q)=s\left(q-\int(q-|y-\mu|)_+\,d\kappa(y)\right)
+\frac{q^2}{2}-2\int_0^\infty\ell_d\,d\Delta+O(a^{3/2}).
\tag{7}
$$

El paso importante para (1) es conservar la integral contra $d\Delta$ con su signo.

Para demostrarlo, la derivada en el sentido de distribuciones es $z'=2\alpha-2(U*\alpha)\,dx$. Además $\|U*\alpha\|_2\le\|z\|_2$, pues $U$ es par respecto de $1/2$ y $w-U$ es impar respecto del mismo centro. El producto cruzado tras convolucionar con la misma medida real se anula por antisimetría. Esto es la identidad (23) de Garcia-Milà y funciona para cualquier medida finita real.

Por integración, la diferencia entre $(z(v+d)-z(v))/2$ y $\alpha((v,v+d])$ tiene norma cuadrática conjunta en la muestra y $v$ a lo sumo $d\sqrt Z$. La primera función tiene norma a lo sumo $\sqrt Z$. Por tanto

$$
\mathcal J(q)=\mathbb E\langle\alpha,\alpha\rangle_{\ell_d}+O(dZ).
$$

Para desarrollar esta última expresión, ponemos $\tau=(\delta_l+\delta_r)/2$ y $\bar\alpha=\mathbb E\alpha$. Las contribuciones de $\xi$ y los átomos son

$$
\begin{aligned}
\mathbb E\langle \xi,\xi\rangle_{\ell_d}
&=kd+(H/T)d^2-2\int_0^\infty\ell_d\,d\Delta,\\
s^2\langle\tau,\tau\rangle_{\ell_d}&=s^2 d/2,\\
2s\mathbb E\langle\xi,\tau\rangle_{\ell_d}
&=s\int(q-|y-\mu|)_+\,d\kappa(y).
\end{aligned}
$$

Los demás términos son $-s^2\langle g,g\rangle_{\ell_d}-2s\langle\bar\alpha,g\rangle_{\ell_d}$, identificando $g$ con su medida. Por la variación total y la cota uniforme de $g$, $\|g(\cdot+x)-g\|_2^2=O(|x|)$. Al integrar contra el núcleo triangular, $\langle g,g\rangle_{\ell_d}=d^2\|g\|_2^2+O(d^3)$. Así (5) da

$$
(H/T)d^2-s^2\langle g,g\rangle_{\ell_d}
=q^2/2+O(q^2/s+q^3/s).
$$

Para el término mixto escribimos $\varphi=\ell_d*g$. La derivada es la convolución de $\ell_d$ con una medida de variación acotada, luego $\|\varphi'\|_2=O(d^{3/2})$. También $\|\varphi-d^2\|_{L^2[0,T+1]}=O(d^2)$, sustituyendo $g$ por la indicadora de $[0,T]$ y usando (5) y que la discrepancia restante se limita a los bordes. Por $\bar\alpha=(\mathbb Ez)'/2+(U*\bar\alpha)\,dx$ y una integración por partes,

$$
|\langle\bar\alpha,g\rangle_{\ell_d}|
\ll \sqrt Z(d^{3/2}+d^2)+d^2 .
$$

Aquí se restó $d^2$ en el término con $U*\bar\alpha$, cuyo soporte está en $[0,T+1]$ e integral es $k-s\sigma(\mathbb R)=O(1)$. Tras multiplicar por $2s$ el error es $O(q^{3/2}+q^2/\sqrt s+q^2/s)$. Junto con $dZ=O(q)$ y $a^3=s$ esto demuestra (7).

## 4. Promedio con signo y control acumulado

Usamos $V_a$ y $P_a$ del [lema de promedios](promedio.md). Allí se demuestra que $V_a$ es combinación convexa de autocorrelaciones, de integral uno, par, con soporte $[-Y,Y]$, y que $\int_0^x V_a\ge c_1 x$ para $0\le x\le Y$ y una constante $c_1>0$. Su norma $L^1$ es acotada. Al promediar (7) tomando $q=a|x|$ y peso $V_a(x)$, se tiene

$$
\frac Z2\ge\int V_a(x)\mathcal J(a|x|)\,dx
$$

por positividad de la autocorrelación, aunque haya pesos negativos. Usamos ahora (6) para $Z/2$. Para $t\ge0$ se cumple $\int V_a(x)\ell_{a|x|/s}(t)\,dx=(a/s)P_a(st/a)$. Al llevar a la derecha los términos del déficit aparece exactamente

$$
\int_0^\infty B_s(t)\,d\Delta(t),\qquad
B_s(t)=K(t)-\frac{2a}{s}P_a(st/a).
$$

Este término es no negativo. En efecto $B_s$ es decreciente en sentido amplio. Para $0<t<Ya/s$ se tiene

$$
B_s'(t)=2t^2-4\int_0^{st/a}V_a(x)\,dx\le 0
$$

para $s$ grande, y después $B_s=K$ en el semieje. Se aplica (4). De esta forma se evita imponer una cota por separado a cada distancia.

Usando $aP_a(0)=u$, $P_a(-v)=2v+P_a(v)$ y $M_2(V_a)=m_2+O(1/a)$, queda

$$
\frac{\omega}{2T}\ge
s\left(A-\int aP_a((y-\mu)/a)\,d\kappa(y)\right)
+\frac{m_2}{2}a^2-O(a^{3/2}),\qquad A=4/3.
\tag{8}
$$

En este paso $2(\mu-y)_+$ de (6) convierte $aP_a(|y-\mu|/a)$ en el potencial con argumento firmado. La elección del desplazamiento $\mu$ centrará la corrección cuadrática del potencial en el baricentro del perfil triangular.

## 5. Los dos extremos y la cota final

Por el lema de promedios, $\Phi_a(y)=[aP_a((y-\mu)/a)]_+$ se anula para $y>2A$ y es de Lipschitz uniforme. Vamos a probar

$$
\int\Phi_a\,d\kappa\le\|\Phi_a\|_{L^2(0,\infty)}+O(s^{-1/2}).
\tag{9}
$$

Para cada muestra tomamos dos medidas $\xi_1,\xi_2$ con masa $1/s$ por punto a distancia reescalada $y=sx$ o $s(T-x)$, respectivamente, conservando solo $y\le 2A$. Las dos regiones son disjuntas para $s$ grande. Convolucionamos cada medida con la uniforme en $[0,\epsilon]$, $\epsilon=s^{-1/2}$, obteniendo densidades $f_1,f_2$ en el semieje. Las contribuciones diagonales a la esperanza de la suma de las normas al cuadrado son $O(1/(s\epsilon))$ por la cota de masa local. Cada par usado en términos no diagonales pertenece a un solo extremo. Su distancia en la nueva escala es $st$ si antes era $t$. Por (4) aplicada al núcleo triangular decreciente,

$$
\mathbb E\sum_{i=1}^2\|f_i\|_2^2
\le O(1/(s\epsilon))+\frac2{s^2}\frac HT
\int_0^\infty\frac{(\epsilon-st)_+}{\epsilon^2}\,dt
=\frac12+O(s^{-1/2}).
$$

Se usó $H/T=s^2T+O(s)$ y $T=s/2-2/3$. La norma de $\mathbb E(f_1+f_2)$ resulta a lo sumo $1+O(s^{-1/2})$. El alisado cuesta $O(\epsilon)$ en la integral de $\Phi_a$ por la cota local de masa y la de Lipschitz. Cauchy da (9).

Por (4) de [promedio.md](promedio.md), $\|\Phi_a\|_2=8/9+8J/(81a)+O(a^{-2})$. Sustituimos en (8) y obtenemos

$$
\frac{\omega}{2T}\ge
\frac49 s-\left(\frac{8J}{81}-\frac{m_2}{2}\right)s^{2/3}
-O(s^{1/2}).
$$

El coeficiente entre paréntesis es $C$ por (5) del lema de promedios. Multiplicando por $2T=s-4/3$ se concluye (2).

## 6. Cardinal y aplicaciones

Para $H=N$ la inversión de (2) da (3) también para la cardinalidad media de un conjunto aleatorio bajo (1). En efecto la función

$$
x^2-2cx^{3/2}+2c^2x-C(2x)^{5/6}-C_0 x^{3/4}
$$

es creciente para $x$ grande, con $C_0$ una constante absoluta suficiente. Al sustituir $x=\sqrt N+cN^{1/4}+C(4N)^{-1/12}+B N^{-1/8}$ resulta

$$
N+(2B-C_0)N^{3/8}+O_B(N^{1/3}).
$$

Se cancelan los términos de orden $N^{5/12}$ porque $2\cdot4^{-1/12}=2^{5/6}$. Basta tomar $2B>C_0$. El caso de $k$ acotado es inmediato para $N$ grande.

Una regla de Sidon entera en $[1,N]$ cumple (1), pues hay a lo sumo $\lfloor x\rfloor$ diferencias positivas a distancia a lo sumo $x$. Más generalmente, si en una regla de marcas enteras cada diferencia positiva se repite a lo sumo $\gamma$ veces, al multiplicar todas las marcas por $\gamma$ obtenemos (1). Así (2) se aplica a $\gamma$ veces el diámetro, con las mismas constantes, incluso si $\gamma$ cambia con $k$.


## 7. Consecuencia para una relajación semidefinida

Como en la sección 2 de Garcia-Milà, se puede trabajar también con momentos que no se sabe si proceden de conjuntos. Sean $x_i$ sitios distintos de $[0,H]$, en número finito, $u_i\in[0,1]$ y $\Gamma$ simétrica con entradas no negativas, diagonal $u$ y $\Gamma-uu^\top$ semidefinida positiva. Basta imponer

$$
\sum_{i<j:\ |x_i-x_j|\le t}\Gamma_{ij}\le t \qquad(t\ge0).
$$

Entonces vale (2) para $k=\sum_i u_i$. Para verlo, tomamos pesos aleatorios $b_i$ reales de media $u_i$ y matriz de covarianza $\Gamma-uu^\top$, por ejemplo aplicando una raíz cuadrada de la matriz a signos justos independientes y sumando $u$. Usamos en $\xi$ los pesos $b_i$ en lugar de las masas unitarias. Las medidas $\kappa$ y $\nu$ se definen ahora ponderando respectivamente cada sitio por $u_i$ y cada pareja por $\Gamma_{ij}$.

En todas las identidades cuadráticas, las contribuciones diagonales usan $\mathbb E b_i^2=u_i$ y las de parejas usan $\mathbb E b_i b_j=\Gamma_{ij}$. Para todo grupo de sitios $I$, el cuadrado de $\sum_{i\in I}u_i$ es a lo sumo la suma de $\sum_{i\in I}u_i$ y $2\sum_{i<j,\ i,j\in I}\Gamma_{ij}$ por la covarianza. Esto reemplaza los dos usos de Jensen para el cardinal y el control local. En (9) se alisan las medidas de pesos aleatorios de los extremos. Para la cota superior no diagonal basta la no negatividad de las entradas de $\Gamma$ y la condición acumulada. El coste de alisar en la integral lineal se calcula después de tomar la media y usa $u_i\ge0$. Las demás estimaciones de normas y medias son válidas con pesos reales. Así la prueba solo usa la restricción acumulada, también en esta relajación.
