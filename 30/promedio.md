# Un núcleo para promediar traslaciones

Esta parte del [argumento sobre el problema 30](teorema.md) se ocupa de la elección de las traslaciones. Sea

$$
Y=(32\pi^2/81)^{1/3},\qquad \mu=4/9,\qquad A=4/3,\qquad u=A-\mu=8/9.
$$

Para un núcleo continuo par $V$ de soporte compacto e integral uno escribimos $M_j(V)=\int |x|^j V(x)\,dx$, sin valor absoluto en $V$, y

$$
P_V(y)=2\int_{\mathbb R}(x-y)_+ V(x)\,dx .
$$

Así $P_V(-y)=2y+P_V(y)$, $P_V(0)=M_1(V)$ y $P_V'(0)=-1$ cuando $V$ es continuo.

## Un promedio de primer momento nulo

Tomemos $\beta=\sqrt{4\pi^2/9-5/3}$ y, sobre $[-1/2,1/2]$, la función

$$
f(x)=1+\cos(2\pi x)+\beta\sin(2\pi x)
$$

prolongada por cero. Sean $W=f*\widetilde f$, con $\widetilde f(x)=f(-x)$, y $V(x)=W(x/Y)/Y$. Es una autocorrelación, de modo que

$$
\int V(t)\langle z,z(\cdot+ct)\rangle\,dt\ge0
$$

para todo $z$ real de $L^2$ y todo $c$ real, por expansión de una norma al cuadrado. Además,

$$
\int V=1,\quad M_1(V)=0,\quad
J=V(0)=\frac{2(\pi^2+3)}{9Y},\qquad
m_2=M_2(V)=-\frac{\pi^2+3}{18\pi^2}Y^2 .
\tag{1}
$$

Para ver el primer momento, sea $F$ la primitiva de $f$ que se anula a la izquierda. Descomponer $|x-y|$ integrando los cortes que separan $x,y$ da $M_1(W)=2\int F(1-F)$. En el intervalo de definición,

$$
F(x)-1/2=x+\frac{\sin(2\pi x)-\beta(1+\cos(2\pi x))}{2\pi}.
$$

Su integral cuadrática en ese intervalo es $1/12+(5+3\beta^2)/(8\pi^2)=1/4$. Luego $M_1(W)=0$. Los otros dos valores salen de $\|f\|_2^2=1+(1+\beta^2)/2$ y $M_2(W)=2\int x^2f-2(\int xf)^2$, con $\int xf=\beta/(2\pi)$ y $\int x^2f=1/12-1/(2\pi^2)$.

Necesitamos el signo del potencial. Escribamos $B=(1+\beta^2)/2>1$. Integrando los productos trigonométricos, para $0\le x\le1$,

$$
W(x)=(1-x)(1+B\cos(2\pi x))+
\frac{1+B}{2\pi}\sin(2\pi x).
\tag{2}
$$

En $(0,1/2)$ la derivada es $-1+\cos(2\pi x)-2\pi B(1-x)\sin(2\pi x)<0$. El valor en $1/2$ es negativo. Para $1/2\le x<1$ ponemos $v=2\pi(1-x)$. Entonces

$$
2\pi W(x)=v-\sin v-B(\sin v-v\cos v)<0,
$$

pues $\sin v-v\cos v\ge v-\sin v>0$ en $0<v\le\pi$, usando $2\tan(v/2)\ge v$ antes de $\pi$. Hay un solo cambio de signo. En particular existe $c_0>0$ tal que

$$
\int_0^x V(t)\,dt\ge c_0 x \quad (0\le x\le Y).
\tag{3}
$$

En el extremo cero se usa $V(0)>0$, y después del cambio de signo la integral decrece hasta $1/2$. También $P_V(y)<0$ para $0<y<Y$. Después del cambio de signo se ve en la integral que lo define. Antes, se usa convexidad y $P_V(0)=0$.

## Ajuste del primer momento

Sea $V_0$ el núcleo obtenido del mismo modo poniendo $\beta=0$. Es no negativo y $M_1(V_0)>0$. Para $a$ suficientemente grande sea

$$
V_a=(1-\theta)V+\theta V_0,\qquad
\theta=\frac{u}{a M_1(V_0)},\qquad
P_a=P_{V_a}.
$$

Valen la desigualdad de autocorrelación y (3), esta última con $c_0/2$. Tenemos $aP_a(0)=u$, $M_2(V_a)=m_2+O(a^{-1})$ y $V_a(0)=J+O(a^{-1})$.

Definimos sobre el semieje positivo cerrado

$$
\Phi_a(y)=\big[aP_a((y-\mu)/a)\big]_+ .
$$

Para $a$ grande, $\Phi_a$ está soportada en $[0,2A]$, es de Lipschitz acotada uniformemente y

$$
\|\Phi_a\|_2 = \frac89+\frac{8J}{81a}+O(a^{-2}).
\tag{4}
$$

Como (2) es afín en $B$, el núcleo $V_a$ tiene la misma forma con $B_a=(1-\theta)B+\theta/2>1$ para $a$ grande. Por tanto tiene un único cambio de signo, separado de cero uniformemente. Después de ese cambio $P_a$ es negativo hasta $Y$ y después se anula. Antes del cambio es convexo.

Las normas $L^1$ de los núcleos son acotadas, lo que da la afirmación de Lipschitz. En $0\le y\le 2A$, por Taylor y la cota uniforme para la constante de Lipschitz de $V_a$,

$$
aP_a((y-\mu)/a)= A-y+\frac J a(y-\mu)^2+O(a^{-2}).
$$

En particular para $y=2A$ resulta $-A+O(1/a)<0$. Por la convexidad hasta el cambio de signo y la negatividad posterior hasta $Y$, la parte positiva queda confinada a $[0,2A]$. Al integrar el cuadrado de la parte positiva, el término lineal en $J/a$ es $2(J/a)\int_0^A(A-y)(y-\mu)^2\,dy$, con error $O(a^{-2})$ porque la derivada de $[x]_+^2$ es de Lipschitz dos. Ahora $\|(A-y)_+\|_2=8/9$ y

$$
\frac{\int_0^A(A-y)(y-\mu)^2\,dy}{8/9}=\frac8{81}.
$$

Esto demuestra (4).

## Una optimización exacta para este soporte

El coeficiente del error del diámetro en el [teorema](teorema.md) será

$$
C=\frac8{81}V(0)-\frac12 M_2(V)
=\frac{8}{81Y}+\frac{Y^2}{12}
=0.2691910867\ldots .
\tag{5}
$$

Esta expresión es mínima entre todos los núcleos continuos, reales, pares, definidos positivos, de integral uno, soportados en $[-Y,Y]$ y con $M_1=0$. Se trata de la optimización de este funcional con ese soporte, sin afirmar optimalidad para el problema de Sidon.

Para probarlo, tomemos cualquier núcleo $V_*$ de esa clase. Sus coeficientes $v_j=\int V_*(x)\cos(2\pi jx/Y)\,dx$ son no negativos por positividad definida. Esto también se ve integrando contra exponenciales restringidas a intervalos crecientes en la forma cuadrática y dividiendo por la longitud. Al periodizar con período $Y$, las sumas de Fejér en cero y la no negatividad dan

$$
Y V_*(0)=1+2\sum_{j\ge1}v_j .
$$

No hay contribución de los extremos, por continuidad. En $[-Y,Y]$, la serie de Fourier de la extensión periódica de $x^2-Yx$ desde $[0,Y]$ es

$$
x^2-Y|x|=-Y^2/6+(Y^2/\pi^2)\sum_{j\ge1}\cos(2\pi jx/Y)/j^2.
$$

Al integrar contra $V_*$ el primer momento se anula, y el funcional supera o iguala (5) porque la diferencia es

$$
\sum_{j\ge1}\left(\frac{16}{81Y}-\frac{Y^2}{2\pi^2 j^2}\right)v_j\ge0 .
$$

La elección de $Y$ anula el término con $j=1$. Nuestro núcleo alcanza la igualdad, pues para $j\ge2$ los coeficientes de $f$ en las frecuencias enteras son nulos y $v_j$ es el cuadrado del módulo del coeficiente correspondiente de $f$.
