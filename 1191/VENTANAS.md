# Cota conjunta para sucesiones de Sidon en conjuntos cribados

La [primera pregunta de Erdős 1191](https://erdosproblemaday.com/problem/1191) pide si para toda sucesión de Sidon se anula el límite inferior del recuento hasta $x$ dividido por $\sqrt{x/\log x}$. Esta nota da una respuesta afirmativa para las sucesiones de primos, con un factor adicional y una restricción simultánea sobre los intervalos más poblados, estén donde estén. Las [estimaciones de transferencia a primos](TRANSFERENCIA.md) pierden una potencia de logaritmo mayor que ese factor.

## 1. Enunciado

Usamos logaritmos naturales. Para una sucesión de Sidon $A$ de enteros positivos, es decir, con diferencias positivas distintas, escribamos

$$
 A(x)=|A\cap[1,x]|,\qquad
 M(N)=\max_{u\in\mathbb Z}|A\cap(u,u+N]|.
$$

Sean $\kappa\ge0$, $C>0$. Supongamos que para todo $z$ suficientemente grande, salvo a lo sumo $O(z^D)$ elementos de $A$ para algún $D$ fijo, la sucesión ocupa a lo sumo

$$
 (C+o(1))Q/(\log z)^\kappa
 \quad\text{clases módulo}\quad Q=\prod_{p\le z} p.
 \tag{1}
$$

Las excepciones y las clases permitidas pueden depender de $z$. Sean

$$
 L=\limsup_{N\to\infty} M(N)\sqrt{\frac{(\log\log N)^\kappa}{N}},
 \qquad
 c=\liminf_{x\to\infty} A(x)\sqrt{\frac{\log x\,(\log\log x)^\kappa}{x}} .
$$

**Teorema.** Se cumple

$$
 L^2+\frac{\log 2}{4}\,c^2\ \le\ C.
 \tag{2}
$$

Si $A$ está formado por primos, se excluyen a lo sumo los primos hasta $z$ y el resto ocupa a lo sumo $\varphi(Q)$ clases. El teorema de Mertens permite tomar $\kappa=1$, $C=e^{-\gamma}$, con $\gamma$ la constante de Euler. En particular

$$
 \liminf_{x\to\infty} A(x)\sqrt{\frac{\log x\log\log x}{x}}
 \le \frac{2e^{-\gamma/2}}{\sqrt{\log 2}} .
$$

Esto implica la anulación pedida para este caso. También se puede tratar cualquier subconjunto de Sidon de los primos $p$ tales que $p+2$ sea primo. El resultado para subconjuntos finitos es trivial. Tras descartar $p\le z$, las clases permitidas tienen proporción $(1/2)\prod_{2<q\le z,\ q\ {\rm primo}}(1-2/q)$. En (1) corresponden $\kappa=2$ y $C=2 e^{-2\gamma}\prod_{q>2,\ q\ {\rm primo}}(1-1/(q-1)^2)$.

## 2. Prueba

Basta el caso infinito, pues para un conjunto finito $L=c=0$. Sea $N$ un entero grande y fijemos

$$
 H=\lfloor N/\log N\rfloor,\quad
 z=\frac{\log N}{\log\log N},\quad
 T=\left\lfloor \frac{H^2}{Q^4(\log N)^4}\right\rfloor,\quad
 V=(\log\log N)^\kappa .
$$

Por el teorema de los números primos $\log Q\sim z$, luego $Q=N^{o(1)}$, $\log T\sim2\log N$ y $\log z\sim\log\log N$. Quitamos las excepciones de (1) y denotamos por $R$ el número de clases permitidas, que podemos tomar al menos uno para una sucesión infinita. Sea $B$ el conjunto de marcas no descartadas en un intervalo de longitud $N$ donde se alcanza $M(N)$. Sea $F$ el conjunto de marcas no descartadas en $(N,T]$ que **no** pertenecen a $B$. Esta exclusión permite que el intervalo más poblado se encuentre incluso dentro de la banda larga.

Para $E=B,F$, un residuo permitido $r$ y $j\in\mathbb Z$ ponemos

$$
 f_{E,r}(j)=\#\{a\in E:j<a\le j+H,\ a\equiv r\bmod Q\}.
$$

Al sumar los cuadrados, cada diferencia positiva divisible por $Q$ contribuye en un solo grupo y una sola clase como máximo. Por tanto

$$
 \frac R{H^2}\sum_{E,r,j} f_{E,r}(j)^2
 \le \frac{R(|B|+|F|)}H+
 \frac{2R}{H^2}\sum_{d\ge1}(H-dQ)_+
 \le \frac{C+o(1)}V .
 \tag{3}
$$

En efecto, el segundo término está acotado por $R/Q$ por integración. La distinción de diferencias da $M(u)\ll\sqrt u$ para $u\ge1$. Así el primer término es $O(Q(\sqrt N+\sqrt T)/H)=o(1/V)$.

Por Cauchy, el aporte de $B$ al lado izquierdo de (3) es al menos

$$
 \frac{|B|^2}{N+H}
 = \frac{M(N)^2}N+o(1/V),
$$

ya que hay a lo sumo $N+H$ posiciones de ventana por clase y se pierden $O(z^D)$ marcas.

Para $F$ usamos Cauchy con el peso $w(j)=1/\sqrt{j\log j}$ repetido en cada clase, en el rango $N-H\le j\le T$. Cada marca de $F$ pertenece a $H$ ventanas, todas con peso al menos $w(a)$. Su grupo aporta como mínimo

$$
 \frac{\left(\sum_{a\in F} w(a)\right)^2}
      {\sum_{j=N-H}^T w(j)^2},
 \qquad
 \sum_{j=N-H}^T w(j)^2=\log 2+o(1).
$$

Si $c>0$, fijemos $0<b<c$ finito. Al reemplazar $F$ por todas las marcas de $(N,T]$, la suma de pesos varía a lo sumo en $(M(N)+O(z^D))w(N)=o(V^{-1/2})$. Por sumación parcial, usando que $-w'(t)\ge w(t)/(2t)$ y que $(\log\log t)^\kappa\sim V$ uniformemente en $[N,T]$,

$$
 \begin{aligned}
 \sum_{N<a\le T,\ a\in A} w(a)
 &\ge -A(N)w(N)+\int_N^T A(t)\frac{w(t)}{2t}\,dt\\
 &\ge \frac{b}{2\sqrt V}\big(\log 2-o(1)\big)-O((\log N)^{-1/2}).
 \end{aligned}
$$

Así la contribución de $F$ es al menos $(b^2\log 2/4-o(1))/V$. Multiplicando (3) por $V$ y tomando el límite superior se obtiene (2) al aumentar $b$ hasta $c$. También queda excluido $c=\infty$. Si $c=0$ basta el primer grupo.

## 3. Dependencias y alcance

El segundo momento por clases procede del [lema 2.2 de Bailleul y Riblet, fórmulas (2.3) a (2.5)](https://arxiv.org/pdf/2612.29225#page=5). El peso para la escala larga se relaciona con la cota de [O'Bryant](https://arxiv.org/abs/2606.28651) y las [ventanas de noviembre](https://isitsolved.com/journal/2611.00077/erdos-problem-1191-reciprocal-sum-averages-lower-logarithmic). En el caso no cribado hay que comparar también con [Voskresenskii, sección 4](https://zenodo.org/records/25465347), que cuantifica la energía disponible después de descontar la contribución crítica, y con el [análisis a dos escalas de Bakeas](https://github.com/Bakeas/erdos-1191-two-scales/blob/main/paper/main.tex#L393-L440), que ya combina varias piezas con clases de residuos. La aportación de esta nota es combinar el coste del intervalo de posición arbitraria y el del crecimiento uniforme en la escala cribada. Para $\kappa=0$ y $C=1$, (2) permite todavía $c>0$ si $L<1$.
