# Reglas con ambos signos y muestreo sin reemplazo

Usamos la notación de [teorema.md](teorema.md). La primera parte trata (B), y la segunda adapta los dos argumentos del teorema a una tabla finita. Consideramos una subsucesión con $D_k$ acotado y con límite.

## Sesgos de ambos signos

Definimos $v_+=\max(\beta,0)$ y $v_-=\max(-\beta,0)$ en cada pareja. Pasando a una subsucesión, podemos suponer que $m\mathbb E v_+$ y $m\mathbb E v_-$ tienden a $x,y$ respectivamente, ambos finitos por (B). Escribimos $X=\sum_e v_+(e)$ e $Y=\sum_e v_-(e)$, con las sumas sobre las $m$ parejas de la muestra. Tenemos en probabilidad

$$
X\longrightarrow x,\qquad Y\longrightarrow y,\qquad
\max_e |\beta(e)|\longrightarrow0 .
\tag{1}
$$

En efecto, al retener solo las parejas con $m|\beta|\le A$, la varianza de cada suma es $O(A^2/k)$ por independencia de parejas disjuntas y recuento de las que comparten algún vértice. La esperanza de la parte descartada se hace arbitrariamente pequeña por (B). También el máximo está acotado por $A/m$ más esa parte descartada. Por tanto $\prod_e(1-v_+(e))$ y $\prod_e(1-v_-(e))$ convergen en probabilidad a $e^{-x}$ y $e^{-y}$, usando que la suma de cuadrados está acotada por el máximo por la suma.

Condicionamos en los tipos y el patrón auxiliar $H$, dejando aleatorias las marcas. El doble de $D_k$ es la esperanza de

$$
\prod_e(1-v_-(e))\sum_J W(H\triangle J)\prod_{e\in J} v_+(e)
+
\prod_e(1-v_+(e))\sum_J W(\bar H\triangle J)\prod_{e\in J} v_-(e).
\tag{2}
$$

Los productos sin índice de subconjunto son sobre todas las parejas. Las sumas son sobre todos los subconjuntos de parejas, pues una pareja con $v_+>0$ tiene $v_-=0$ y recíprocamente. Para rojo debe evitarse toda marca azul y deben marcarse en rojo las parejas cuyo color previo era azul. Para azul se razona a la inversa.

Llamemos $u=a(H)-d$ y $\bar u=a(\bar H)-d$. El lema 2 de [rangos.md](rangos.md) implica

$$
\Pr(\max(u,\bar u)\le C)=o(1)
\tag{3}
$$

para todo $C$ fijo. En efecto la probabilidad condicional de no tener ninguna marca es el producto de los dos prefactores de (2), y converge en probabilidad a $e^{-x-y}>0$. Además las colas negativas de $u,\bar u$ son ajustadas. Para cualquier $\eta>0$ se puede tomar $C$ tal que

$$
\limsup_k \Pr(\min(u,\bar u)<-C)<\eta .
\tag{4}
$$

Esto se sigue igualmente de la cota (3) de [rangos.md](rangos.md) y de ese límite positivo.

### Cambio de rango en un emparejamiento

Para $j$ fijo, la masa total de los emparejamientos $J$ de tamaño $j$ con pesos $\prod_{e\in J} v_+(e)$ converge en probabilidad a $x^j/j!$. Se expande $X^j$ con las tasas truncadas por $A/m$ como en (1). Las tuplas ordenadas con colisiones de vértices aportan $O_j(A^j/k)$ y cada emparejamiento aparece $j!$ veces. Al retirar el truncamiento el error de las potencias tiende a cero en probabilidad en el límite sucesivo, pues $X$ es acotada en probabilidad y la masa descartada es pequeña por (B). Para los pesos de signo contrario el resultado es $y^j/j!$.

Para un entero fijo $u_0$ y en el suceso $u=u_0$, salvo una masa de emparejamientos que tiende a cero en probabilidad,

$$
a(H\triangle J)=a(H)+j.
\tag{5}
$$

Precisamente, el indicador del suceso multiplicado por la masa de los emparejamientos que fallan converge a cero en probabilidad. Para los extremos de un emparejamiento prescrito, el lema 1 de [rangos.md](rangos.md), con umbral $d+u_0$ en lugar de $d$, da probabilidad $o(1)$ de que $u=u_0$ y el semirrango disminuya al eliminar esos $2j$ vértices. Este cambio de umbral corresponde a sustituir $r$ por $r-u_0$, sin afectar a (A). Si no disminuye, separamos en $M(H)$ un bloque principal invertible de rango máximo contenido en las coordenadas conservadas. El complemento de Schur es cero. Al cambiar las aristas de $J$ el bloque y sus enlaces no cambian, y en el complemento aparecen $j$ planos independientes. Esto da (5). Con pesos truncados, la masa esperada de los fallos es $O_j(A^j)o(1)$ por el número de emparejamientos. La cota de la masa descartada de la sección anterior permite quitar el truncamiento. Lo mismo vale para el complemento y el otro signo.

### Comparación escalar

Sea $g(v)=\min(1,Z(v))$ para enteros $v$ y $g(+\infty)=1$. Para cada $v\in\mathbb Z\cup\{+\infty\}$ consideremos

$$
G_v(x,y)= e^{-y}\sum_{j\ge0}g(v+j)\frac{x^j}{j!}+e^{y-x}.
$$

Entonces $G_v(x,y)\ge 2\gamma$. Si $y\ge x$, se usa $g\ge z$ y $ze^{x-y}+e^{y-x}\ge z+1>2\gamma$. Si $x>y$, ponemos $w=x-y$. Por la fórmula del binomio, $G_v(x,y)$ es la esperanza de $G_{v+I}(w,0)$ con $I$ de Poisson de media $y$. Cuando $v+I=0$ obtenemos $2F(w)$. Para cualquier otro valor el término de nivel cero permite la cota

$$
G_{v+I}(w,0)\ge ze^w+e^{-w}+\delta\ge2\sqrt z+\delta>2\gamma ,
$$

por las estimaciones de [canal.md](canal.md).

Para aplicar esta comparación a (2), fijamos el nivel de truncamiento $J_0$ y omitimos los sumandos que no sean emparejamientos de tamaño a lo sumo $J_0$. Salvo eventos de probabilidad límite superior menor que $\eta$ y errores $o(1)$ en probabilidad, por (3) y (4) uno de los dos parámetros es mayor que $C$ y el otro es al menos $-C$. Podemos tomar $C>J_0$ tan grande como queramos. Para un parámetro mayor que $C$ todos los pesos a estos niveles son al menos $Z(C-J_0)-o(1)$, tomando $C$ entero, pues una arista cambia el semirrango a lo sumo en uno. Para un parámetro $v$ entre $-C$ y $C$ se usan (5) y (D), incluida la cota para parámetros negativos fijos. Solo se toman un número finito de parámetros y niveles.

Por tanto, si el parámetro pequeño es el de $H$, obtenemos la cota de $G_v(x,y)$ truncada en **ambas** series exponenciales en $x,y$ (escribiendo $e^{y-x}=e^{-x}\sum_j y^j/j!$), con pérdida adicional a lo sumo $(1-Z(C-J_0))e^{x+y}$ por el parámetro grande. Si el pequeño corresponde al complemento se intercambian $x,y$. Si ambos son grandes usamos $v=+\infty$, con pérdida a lo sumo $2(1-Z(C-J_0))e^{x+y}$. Las colas se acotan uniformemente en $v$ por las de las series exponenciales positivas. Se pasa a la esperanza usando la no negatividad de (2) y las cotas inferiores en probabilidad, primero con $J_0,C$ fijos, después haciendo crecer $C$, luego $J_0$ y finalmente disminuyendo $\eta$ a cero. Esto da $\liminf 2D_k\ge2\gamma$.

## Tablas sobre una población finita

Ahora la población tiene tamaño $L$ con $k^2/L=o(1)$. Todas las probabilidades del teorema y las condiciones sobre los sesgos se calculan sobre índices distintos. Las siguientes justificaciones permiten usar las dos pruebas anteriores. No se aproxima la esperanza de un peso $W$ no acotado mediante un error aditivo en la ley de los índices.

**Rangos.** Para el lema 1 y las partes de submuestreo del lema 2 basta la intercambiabilidad de las posiciones en la muestra de $N=k+\ell$ vértices distintos. La hipótesis de cola para cada ampliación de la base se obtuvo directamente con (E) en la ley sin reemplazo. Para (6) de [rangos.md](rangos.md), fijada la base ampliada con sus índices y sus datos internos, los demás índices tienen la ley de muestras i.i.d. uniformes del conjunto residual condicionadas a ser distintos. La probabilidad de esa condición es al menos $1-O(k^2/(L-N))=1-o(1)$ uniformemente. Se pueden usar monedas frescas por posición hacia la base en el experimento i.i.d. Por tanto la cota exponencial para cada $P$ se multiplica a lo sumo por $1+o(1)$, antes de la unión. Esto conserva los dos lemas.

**Ambos signos bajo (B).** Para (1) con truncamiento fijo se puede muestrear con reemplazo, poniendo los dos sesgos parciales a cero en parejas con índices iguales. La media de cada suma cambia por un factor $1-1/L$ y se conserva la cota de varianza del experimento i.i.d. Condicionar a índices distintos en toda la muestra preserva la convergencia en probabilidad. El descarte de la cola se hace en la ley sin reemplazo mediante (B). El resto de la prueba usa solo los dos lemas, la intercambiabilidad y el recuento de los emparejamientos.

**Un solo signo.** En [canal.md](canal.md) la cota para la probabilidad de que $T$ esté vacío se obtiene en el experimento con reemplazo usando probabilidad de marca cero en parejas con índices iguales. Su media total es $(1-1/L)x_k$. El error al condicionar a índices distintos es $o(1)$ para este suceso. En las cotas superiores de copias en soportes disjuntos y en (11) de ese texto se puede usar el producto de probabilidades multiplicado por $1+o(1)$, uniformemente incluso para sucesos raros. En efecto, se toman inyecciones independientes para cada soporte y se condiciona a que no haya ninguna colisión entre ellas. Esta condición tiene probabilidad al menos $1-O(k^2/L)$. Las monedas internas de los soportes son independientes antes de dicho condicionamiento.

Falta justificar la igualdad asintótica en (6) de [canal.md](canal.md), donde hace falta también una **cota inferior relativa** si $x>0$. Escribimos $p_{ab}$ para la probabilidad de marca en los índices distintos $a,b$ y $p_{aa}=0$. Sean $\mu=x_k/m$ y

$$
\lambda_a=\frac{1}{L-1}\sum_{b\ne a}p_{ab}.
$$

La media de $\lambda_a$ es $\mu$. La probabilidad de dos marcas con un extremo común en tres posiciones distintas es $w_k/(k\binom{k-1}2)=O(k^{-3})$ por la acotación de $\mathbb E2^{|T|}$. Al expandir el cuadrado separando los dos vecinos iguales y usar $p_{ab}^2\le p_{ab}$, se obtiene

$$
\frac1L\sum_a\lambda_a^2\le O(k^{-3})+\frac{\mu}{L-1}.
$$

Sortéense $j$ parejas ordenadas de índices distintos, independientes entre parejas. Si $x>0$, condicionadas a tener todas marca, siguen siendo independientes y cada extremo tiene distribución $\lambda_a/(L\mu)$. La probabilidad de cualquier colisión entre parejas es a lo sumo

$$
O_j(1)\,\frac{\sum_a\lambda_a^2}{L^2\mu^2}
=O_j(k/L+k^2/L^2)=o(1).
$$

Antes de condicionar a las marcas la probabilidad de colisión también es $o(1)$. Se concluye que en la muestra sin reemplazo la probabilidad de las $j$ marcas prescritas es $(1+o(1))\mu^j$. Si $x=0$, basta la cota superior para $j>0$, pues su contribución límite es cero. El caso $j=0$ es inmediato. Con esto queda justificada toda la prueba para tablas finitas.
