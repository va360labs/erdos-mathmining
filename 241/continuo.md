# El máximo exacto de la relajación continua para conjuntos $B_3$

Nota del 30 de diciembre de 2026. Se emplean resultados de Ortega-Cerdà, Radchenko y Seip sobre funciones extremales en espacios de Paley–Wiener. La deducción para la convolución triple y la relajación se da a continuación.

## 1. Qué se optimiza

Sea $I=[-1/2,1/2]$. Escribimos $\widetilde\nu(E)=\nu(-E)$, y $\nu^{*j}$ para la convolución de $j$ copias de una medida. Identificamos una densidad con la medida correspondiente. Sean

$$
\begin{aligned}
 \beta&=\inf\left\{\|g*g\|_2^2:
 g\ge0,\quad\operatorname{supp}g\subseteq I,\quad\int g=1\right\},\\
 \mathcal R_3&=\sup\left\{\nu(I):
 \nu\ge0,\quad\operatorname{supp}\nu\subseteq I,\quad
 \nu^{*3}\le6\,dx,\quad
 \nu*\nu*\widetilde\nu\le2\,dx\right\}.
\end{aligned}
$$

En la primera línea se toman densidades integrables y en la segunda medidas de Borel finitas. Las desigualdades entre medidas valen en toda la recta. Trasladar el intervalo no altera los problemas.

**Teorema.** Se tiene

$$
\boxed{\mathcal R_3=(2/\beta)^{1/3}.} \tag{1}
$$

El máximo se alcanza únicamente en $(2/\beta)^{1/3}g\,dx$, donde $g$ es la única densidad que minimiza la primera línea. Más precisamente, $g$ es par y $r=g^{*3}$ tiene un representante continuo que vale $\beta$ en $I$, decrece estrictamente entre $1/2$ y $3/2$ y se anula para $|x|\ge3/2$.

Para ver la relación con el [problema 241 de Erdős](https://www.erdosproblems.com/241), sea $A\subseteq\{1,\ldots,N\}$ un conjunto en el que cada suma de tres elementos determina el multiconjunto, incluidas las repeticiones. Escribamos $k=|A|$. Las $\binom{k+2}3$ sumas sin ordenar están en $[3,3N]$, luego $k=O(N^{1/3})$. Consideremos

$$
\nu_N=N^{-1/3}\sum_{a\in A}\delta_{a/N-1/2}.
$$

Una suma ordenada $a+b+c$ tiene como máximo seis representaciones. Una expresión $a+b-c$ con $c\notin\{a,b\}$ tiene como máximo dos representaciones de ese tipo. En efecto, de $a+b+c'=a'+b'+c$ se deduce $c'=c$ y entonces coinciden los pares sin ordenar. Hay a lo sumo $2k^2$ ternas descartadas. Por consiguiente, en todo intervalo abierto acotado $U$ las dos convoluciones de $\nu_N$ tienen masas a lo sumo $6(|U|+1/N)$ y $2(|U|+1/N)+2k^2/N$, respectivamente. Las convoluciones convergen débilmente al pasar a una subsucesión débilmente convergente, por compacidad del soporte. La desigualdad para abiertos y la regularidad de las medidas dan las dos restricciones en el límite. Por tanto

$$
\limsup_{N\to\infty}\frac{f(N)}{N^{1/3}}\le\mathcal R_3
$$

para el cardinal máximo $f(N)$. Esta reducción aparece de forma explícita en [Iro007, proposiciones 1 y 2 y teorema 3](https://github.com/Iro007/erdos-241-b3-relaxation/blob/2064492d41066275fe68172230874c54f72b6594/README.md), con un certificado de $\mathcal R_3\ge1.515208$. La cuestión aquí es si el minimizador de energía cumple el tope de la convolución triple también **fuera** de $I$.

## 2. El extremal de Paley–Wiener

Usamos la convención de Ortega-Cerdà, Radchenko y Seip, en adelante ORS,

$$
\widehat u(\xi)=\int_{\mathbb R}u(t)e^{-it\xi}\,dt.
$$

Para una medida $\sigma$ en $I$ usaremos en cambio la notación explícita

$$
\Phi_\sigma(z)=\int_I e^{2\pi i xz}\,d\sigma(x).
$$

El espacio $PW^4$ consta de las funciones enteras de tipo exponencial a lo sumo $\pi$ cuya restricción a la recta real pertenece a $L^4$. Denotamos por $\phi=\varphi_4$ el minimizador de $\int_{\mathbb R}|F|^4$ sobre $F\in PW^4$ con $F(0)=1$. Según [ORS, (1.1), teoremas 1.1 y 1.3, (1.7) y §8](https://arxiv.org/pdf/2612.21879v1#page=3), es único, par y real sobre la recta. Su transformada es una función integrable, soportada en $[-\pi,\pi]$ y positiva en el interior. En particular, el teorema de inversión en esa normalización da

$$
g(x)=\mathbf1_I(x)\widehat\phi(2\pi x),\qquad
\Phi_g=\phi,\qquad \int_I g=1.
\tag{2}
$$

Los valores en los extremos carecen de importancia. La identidad de las funciones enteras se obtiene primero sobre la recta y luego por continuación. En especial,

$$
|\phi(z)|\le e^{\pi|\operatorname{Im}z|},\qquad \phi(iy)>0\quad(y\in\mathbb R).
\tag{3}
$$

Para cualquier probabilidad $\sigma$ en $I$, $\Phi_\sigma$ es entera de tipo a lo sumo $\pi$. Si su energía $\int|\Phi_\sigma|^4$ es finita, $\Phi_\sigma$ es admisible en el problema de ORS. Para las densidades, Plancherel da la misma energía que $\|g*g\|_2^2$, también en el sentido de que ambas expresiones son finitas a la vez. Por (2) se deduce

$$
\beta=\int_{\mathbb R}|\phi(t)|^4\,dt>0.
\tag{4}
$$

Esta es también la energía mínima entre probabilidades, con igualdad solamente para $g\,dx$ por la unicidad en $PW^4$ y la inyectividad de la transformada. Así se incluye el caso de posibles límites singulares de las medidas discretas. El mismo argumento con $\Phi_\sigma\in PW^4$ para energía finita admite densidades integrables de masa uno sin restricción de signo. El minimizador positivo muestra que el ínfimo sigue siendo el mismo, lo que permite usar la normalización de Rechnitzer.

## 3. Datos analíticos empleados

Recogemos las fórmulas de ORS que se necesitan para el contorno. El parámetro de ese artículo es $p=4$, pues en (4) aparece la cuarta potencia. Escribimos $Q=\{z:\operatorname{Re}z>0,\ \operatorname{Im}z>0\}$.

* En la notación de [ORS, §6.2 y §8](https://arxiv.org/pdf/2612.21879v1#page=17), $\rho=\varrho_4=\Upsilon_4^{-1}\circ\Psi_4$ está definida en $Q$. Para $y>0$ se cumple

$$
\operatorname{Im}\Psi_4(iy)=\pi/2,\qquad
0<\operatorname{Re}\rho(iy)<1/2,\qquad \operatorname{Im}\rho(iy)>0.
\tag{5}
$$

La primera identidad es [ORS, (4.4)](https://arxiv.org/pdf/2612.21879v1#page=12) y las desigualdades se dan al final de [ORS, §8, después de (8.4)](https://arxiv.org/pdf/2612.21879v1#page=22). En particular, se aplica la rama que toma valores en el semiplano superior.

* La fórmula periódica de [ORS, lema 6.1 y (6.2)](https://arxiv.org/pdf/2612.21879v1#page=16) da, para $\operatorname{Im}w>0$,

$$
H_4(w)=\pi\int_0^1\sin^4(\pi t)\cot(\pi(t-w))\,dt,\qquad
e^{\Upsilon_4(w)}=\frac{\pi\sin^4(\pi w)}{H_4(w)}.
\tag{6}
$$

* Por [ORS, §8, pp. 21–22, (8.2) y (8.3)](https://arxiv.org/pdf/2612.21879v1#page=21), la función

$$
J(z)=\frac{\phi(z)e^{i\pi\rho(z)}}{\sin(\pi\rho(z))}
$$

es holomorfa en el primer cuadrante y se prolonga a su frontera salvo el origen. Los cocientes en los ceros reales positivos se entienden por prolongación. Allí y en el resto del semieje real positivo vale $\operatorname{Im}J(x)=\phi(x)$. En el cuadrante cerrado se tienen las cotas uniformes

$$
J(z)=O(|z|^{-1/3})\quad(z\to0),\qquad
|J(z)|\ll |z|^{-1/2}e^{-\pi\operatorname{Im}z}\quad(|z|\ge1).
\tag{7}
$$

En particular $|\phi(x)|\le |J(x)|$ para $x>0$. Por paridad y (7), $\phi^3\in L^1(\mathbb R)$. Luego

$$
r(x)=\int_{\mathbb R}\phi(t)^3 e^{-2\pi i xt}\,dt
=2\int_0^\infty\phi(t)^3\cos(2\pi xt)\,dt
\tag{8}
$$

es el representante continuo y par de $g^{*3}$. Su soporte está contenido en $[-3/2,3/2]$, de modo que se anula también en los dos extremos.

Para comprobar la meseta central sin ambigüedad de normalización, sea $u$ una función real, suave, de soporte compacto en el interior de $I$ y de integral cero. Para todo $\varepsilon$ real, $\phi+\varepsilon\Phi_u$ es admisible en $PW^4$. Al derivar la energía en cero, usando Hölder para los términos del polinomio, obtenemos

$$
0=4\operatorname{Re}\int_{\mathbb R}\phi(t)^3\Phi_u(t)\,dt
=4\int_I r(x)u(x)\,dx .
$$

Por tanto $r$ es constante en el interior de $I$ y por continuidad también en la frontera. Integrar contra $g$ y usar (2), (4) y (8) da $r=\beta$ en $I$. Esta propiedad es conocida, véanse [White, lema 6 del preprint](https://arxiv.org/pdf/2210.16437v1#page=5) y [Bondarenko, Ortega-Cerdà y Seip, corolario 1.3](https://arxiv.org/pdf/2610.19132v1#page=2).

## 4. Dos signos en el eje imaginario

Definimos una segunda función holomorfa en el mismo dominio,

$$
L(z)=\phi(z)J(z)\big(J(z)-2i\phi(z)\big).
$$

Para $x>0$ real, $J(x)-2i\phi(x)=\overline{J(x)}$. Así $L(x)=\phi(x)|J(x)|^2$ es real y

$$
4\phi(x)^3=3L(x)-\operatorname{Im}(J(x)^3).
\tag{9}
$$

Esta identidad se verifica escribiendo $J(x)=u+i\phi(x)$ con $u$ real. La elección de $L$ permite controlar por separado un término con la exponencial y otro con el coseno.

Fijemos $y>0$ y pongamos

$$
w=\rho(iy),\qquad \zeta=e^{2\pi i w},\qquad W=\frac{\zeta}{1-\zeta}=a+ib,\qquad P=\phi(iy).
$$

Por (3) y (5), $P>0$, $|\zeta|<1$ e $\operatorname{Im}\zeta>0$. De aquí $b>0$ y $1+2a=(1-|\zeta|^2)/|1-\zeta|^2>0$. En (6) se puede integrar término a término

$$
\cot(\pi(t-w))=i\left(1+2\sum_{m\ge1}\zeta^m e^{-2\pi i mt}\right),
$$

pues la serie converge absolutamente y uniformemente para $w$ fijo. Usando $8\sin^4(\pi t)=3-4\cos(2\pi t)+\cos(4\pi t)$ se obtiene

$$
H_4(w)=\frac{i\pi}{8}(3-4\zeta+\zeta^2).
$$

Como $\sin^4(\pi w)=(1-\zeta)^4/(16\zeta^2)$, las identidades (5) y (6) dan

$$
e^{\Psi_4(iy)}=e^{\Upsilon_4(w)}
=\frac{-i(1-\zeta)^3}{2\zeta^2(3-\zeta)}
=\frac{-i}{2W^2(3+2W)}\in i(0,\infty).
$$

En particular $W^2(3+2W)$ es real. Su parte imaginaria es $2b(3a+3a^2-b^2)$. Por tanto $b^2=3a(a+1)$ y, dado que $a>-1/2$ y $b>0$, necesariamente $a>0$. La definición de $J$ da $J(iy)=-2iPW$ y $L(iy)=-4P^3 W(1+W)$. En conclusión,

$$
\begin{aligned}
\operatorname{Re}(J(iy)^3)&=8P^3b(b^2-3a^2)=24P^3ab>0,\\
\operatorname{Im}L(iy)&=-4P^3b(1+2a)<0.
\end{aligned}
\tag{10}
$$

El primer signo necesita la relación cúbica obtenida a partir de $H_4$. Conocer solo el signo de $\operatorname{Re}J$ no bastaría.

## 5. Monotonía exterior

Sean $\pi<\xi_1<\xi_2<3\pi$. Escribamos

$$
D(z)=\cos(\xi_2 z)-\cos(\xi_1 z),\qquad
E(z)=e^{i\xi_2 z}-e^{i\xi_1 z}.
$$

En (8) y (9) resulta

$$
2\big[r(\xi_2/(2\pi))-r(\xi_1/(2\pi))\big]
=3\operatorname{Re}\int_0^\infty L(x)E(x)\,dx
-\operatorname{Im}\int_0^\infty J(x)^3 D(x)\,dx.
\tag{11}
$$

Giramos ambos caminos hasta el semieje imaginario positivo. Estos son los detalles de convergencia.

1. Cerca del origen, $L=O(|z|^{-2/3})$, $E=O(|z|)$, $J^3=O(|z|^{-1})$ y $D=O(|z|^2)$. Ambos productos son integrables en cada semieje y sus integrales sobre el cuarto de círculo de radio $\delta$ tienden a cero con $\delta$. La resta evita el polo potencial de $J^3$.
2. En la semirrecta real, (7) y $|\phi(x)|\le|J(x)|$ dan $|L(x)|+|J(x)|^3=O(x^{-3/2})$ para $x\ge1$. En el cuadrante cerrado, si $R=|z|\ge1$ y $v=\operatorname{Im}z$, (3) y (7) implican

$$
\begin{aligned}
 |J(z)^3D(z)|&\ll R^{-3/2}e^{-(3\pi-\xi_2)v},\\
 |L(z)E(z)|&\ll R^{-1}e^{-(\pi+\xi_1)v}
             +R^{-1/2}e^{-(\xi_1-\pi)v}.
\end{aligned}
$$

En el eje imaginario estos mayorantes son integrables en el infinito. En el arco exterior se usa, para cada $\alpha>0$,

$$
R\int_0^{\pi/2}e^{-\alpha R\sin\theta}\,d\theta
\le \frac{\pi}{2\alpha},
$$

por $\sin\theta\ge2\theta/\pi$. Luego las integrales de arco tienden a cero.

Por Cauchy en el sector anular $\delta<|z|<R$ y paso al límite, cada integral sobre el semieje real es $i$ veces la integral del mismo integrando en $iy$ respecto a $dy$. Dado que $E(iy)=e^{-\xi_2y}-e^{-\xi_1y}<0$ y $D(iy)=\cosh(\xi_2y)-\cosh(\xi_1y)>0$, por (10) se tiene

$$
\begin{aligned}
\operatorname{Re}\int_0^\infty L(x)E(x)\,dx
 &=-\int_0^\infty\operatorname{Im}L(iy)\,E(iy)\,dy<0,\\
\operatorname{Im}\int_0^\infty J(x)^3D(x)\,dx
 &=\int_0^\infty\operatorname{Re}(J(iy)^3)\,D(iy)\,dy>0.
\end{aligned}
$$

Ambos signos son estrictos para cada par de frecuencias distintas del intervalo indicado. La ecuación (11) prueba el descenso de $r$ en $(1/2,3/2)$. La continuidad da los valores límite en ambos extremos, ya identificados en el apartado 3. La paridad trata el otro lado. En particular

$$
0\le r(x)\le\beta\quad(x\in\mathbb R),\qquad
r(x)=\beta\ \Longleftrightarrow\ x\in I.
\tag{12}
$$

El argumento usa solo el extremal continuo, sin suponer la existencia de una sucesión de conjuntos discretos que alcance la cota.

## 6. Valor y unicidad en la relajación

Para cualquier medida admisible de masa $m=\nu(I)$, la segunda desigualdad implica

$$
\nu*\nu*\widetilde\nu*\widetilde\nu\le 2m\,dx .
$$

Para evaluar en cero sin presuponer continuidad, integramos contra la gaussiana $\varepsilon^{-1}e^{-\pi(x/\varepsilon)^2}$ de integral uno. Por inversión de Fourier y Fubini, válido por finitud de la medida e integrabilidad de la transformada de la gaussiana, obtenemos

$$
\int_{\mathbb R}|\Phi_\nu(t)|^4 e^{-\pi\varepsilon^2t^2}\,dt\le2m.
$$

Al hacer $\varepsilon\downarrow0$, la convergencia monótona da $\int|\Phi_\nu|^4\le2m$. Si $m=0$ la cota es inmediata. En otro caso el apartado 2 aplicado a $\nu/m$ da $\beta m^4\le2m$, con igualdad solo si $\nu/m=g\,dx$. Por otro lado, con $m=(2/\beta)^{1/3}$ y $\nu=mg\,dx$, la simetría y (12) dan

$$
\nu^{*3}=\nu*\nu*\widetilde\nu=m^3r\,dx\le2\,dx .
$$

Se satisfacen ambas restricciones, lo que prueba (1) y la unicidad.

## 7. Alcance y antecedentes

La barrera exacta se refiere a las **dos desigualdades entre medidas del apartado 1**. Todo límite superior deducido exclusivamente de ellas, del soporte y de la positividad de la medida debe admitir el extremal anterior. Pueden seguir siendo útiles restricciones adicionales sobre congruencias, errores de discretización, correlaciones entre escalas o momentos de procesos límite. Esta nota no construye conjuntos $B_3$ con ese perfil ni implica que existan. Tampoco mejora la constante principal conocida para $f(N)$.

* [Green, 2001](https://doi.org/10.4064/aa100-4-6) y [White, corolario 2 del preprint](https://arxiv.org/pdf/2210.16437v1#page=3) conectan el problema con la energía mínima. [Rechnitzer, teorema 1](https://arxiv.org/pdf/2602.07292v1#page=15) obtiene $\beta=0.57463960715151959272\ldots$ con un intervalo de anchura a lo sumo $1.2\cdot10^{-129}$. Así, $\mathcal R_3=1.51546116978632\ldots$. La demostración no utiliza ese cálculo.
* [Vergara, proposición 2.5 y corolario 5.7](https://arxiv.org/abs/2612.09897) trata la minimización entre medidas positivas y su regularidad. Los [resultados de ORS, 14 de diciembre](https://arxiv.org/abs/2612.21879v1) proporcionan los datos conformes utilizados arriba. La propiedad central de la convolución triple y la identificación de la densidad óptima son anteriores a este argumento.
* [CobybAI, lema 3.1, 13 de diciembre](https://github.com/cobybAI/erdos-241-autoconvolution/blob/70bdabadae4f68a93487c831921d021bf4167cd9/erdos_241_revised_paper.tex#L426-L447) deduce $r\le\beta$ bajo la hipótesis de que existe un proceso estacionario con una ley de momentos prescrita. La [nota 3311434 de Left to Solve, 28 de diciembre](https://lefttosolve.com/api/desk/board?problem=Erdos241.erdos_241&since=0) menciona como observación numérica valores menores fuera de la meseta. [Iro007, 30 de diciembre](https://github.com/Iro007/erdos-241-b3-relaxation/tree/2064492d41066275fe68172230874c54f72b6594) propone explícitamente la relajación y da la cota inferior mediante mil celdas. La aportación que se somete a revisión es la prueba incondicional del descenso estricto y, por ella, del valor exacto alcanzado en esa relajación.
