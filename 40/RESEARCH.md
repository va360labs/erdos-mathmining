# Erdős 40 · Densidad en escalas prescritas y multiplicidad de las sumas

## Pregunta y elección

30 de diciembre de 2026. El [tablero](https://erdosproblemaday.com/problem/40) y [teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L759-L773) lo registran abierto con 500 dólares. ¿Para qué funciones $g(N)\to\infty$ se cumple que, para todo $A\subseteq\mathbb N$, si $A(N)=|A\cap[1,N]|\gg\sqrt N/g(N)$ para todo $N$ suficientemente grande, entonces $\limsup_{n\to\infty}(1_A*1_A)(n)=\infty$?

La convolución cuenta pares ordenados y una vez la diagonal. Escribimos $B_2[h]$ para el tope de $h$ representaciones sin ordenar, con diagonal incluida. Un solo conjunto $B_2[h]$ que satisfaga la cota de recuento en todas las escalas refuta la implicación para esa función. No suponemos monotonía de $g$. [La ficha matemática](https://erdosproblems.ai/wiki/problems/additive_bases/E0040) y la [formalización](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/40.lean) sirven de contraste. Se descartó [18](https://erdosproblemaday.com/problem/18) al constar soluciones recientes.

## Resultado parcial para revisión externa

Fijemos un entero positivo $r$ y enteros $Q_j$ suficientemente grandes con $Q_{j+1}\ge Q_j^4$. Para $N\ge Q_1$ sea $T(N)$ el mayor producto de entre uno y $r$ términos de índices distintos de la sucesión que no exceda $N$. El problema tiene respuesta negativa para cada función divergente que, para algún $0<\epsilon<1/2$, cumpla

$$
 g(N)\gg\min\left(N^\epsilon,\sqrt{N/T(N)}\right).
$$

Por ejemplo, tomemos el máximo del miembro derecho y $\log\log(10+N)$. En todos los productos indicados la pérdida acaba por debajo de cada potencia positiva fija. La ampliación propuesta se refiere a funciones oscilantes. La estimación no decide el caso $g(N)=\log N$ en **todos** los enteros, ni clasifica todas las funciones del enunciado.

- [Escalas prescritas](escalas.md). Para cualquier tope $h\ge1$ y cualquier sucesión de enteros $T_i\to\infty$ con $T_{i+1}\ge T_i^{1+1/h}$ construimos un mismo $B_2[h]$ con $A(T_i)\gg\sqrt{T_i}$ y $A(x)\gg x^{h/(2h+2)}$ en todo entero grande, con una mejora entre cortes y libertad para elegir los términos dentro de cualquier conjunto de densidad inferior positiva. La prueba combina una gráfica polinómica aleatoria con el borrado de grupos de sumas mixtas.
- [Escalas agrupadas](grupos.md). Prueba del resultado de los productos. Los cortes de densidad crítica se consiguen con tope $2^{r-1}$. Para obtener también $A(x)\gg x^{1/2-\epsilon}$ en todo entero suficientemente grande se aumenta el tope a otra constante fija. Para $Q_j=b^{4^j}$ se obtienen del orden de $(\log\log X)^r$ cortes hasta $X$, incluidos grupos de tamaño no acotado que escapan a las garantías de la primera nota cuando $r\ge2$.
- [Conservar un conjunto de partida infinito](prefijos.md). Para cortes enteros $T_i\to\infty$ con $T_{i+1}\ge T_i^\lambda$ con $\lambda>1$ hay un umbral exacto en una variante de extensión. Si se exige conservar cualquier $B_2[2]$ de recuento local $O(t^\gamma)$, $0<\gamma<1/2$, y con un máximo de $W(t)$ pares a distancia en $(0,t]$, la garantía simultánea de densidad crítica en los cortes y crecimiento $x^{1/2-\epsilon}$ equivale a que la envolvente no decreciente $W$ esté acotada por una potencia salvo constante. Sin esa condición hay un obstáculo con recuento local solo logarítmico.

## Antecedentes

- [Informe del sitio](https://erdosproblemaday.com/report/40) y [Pliego, versión del 14 de diciembre](https://arxiv.org/abs/2405.04154v2). El exponente uniforme $h/(2h+1)$ para $h$ arbitrariamente grande da contraejemplos para todas las pérdidas con cota inferior polinómica. En [el trabajo sobre 158](https://erdosproblems.ai/wiki/problems/additive_bases/E0158/claims/2026_10_19_plasma_ai) se da para $h=2$ un exponente uniforme mayor con una pérdida subpolinómica. No reivindicamos un récord del exponente uniforme. Para pérdidas que caen por debajo de toda potencia en una subsucesión, cambiar la constante de multiplicidad con la escala no sirve.
- Para $h=1$ la idea de separar tres tipos de sumas y borrar las diferencias del prefijo es clásica. Véase [Ruzsa, §4](https://doi.org/10.1112/jlms.70702). De hecho sobre un bloque de Sidon de orden $\sqrt X$ se prohíben a lo sumo $|F|^2$ pares, uno por diferencia positiva del prefijo. La cota de independencia de Turán ya da el orden de nuestra extensión en ese caso. Para $h\ge2$ controlamos las evaluaciones simultáneas sin perder el mismo tope en las sumas internas.
- [Cilleruelo y Trujillo](https://matematicas.uam.es/~franciscojavier.cilleruelo/Papers/infinit2%20B2%5Bg%5D%20sequences.pdf) y la tradición de construcciones por bloques para el límite superior. Aquí interesan la prescripción de todas las escalas y la compatibilidad con una cota en todo entero. El [problema 158](https://erdosproblemaday.com/problem/158) pide otra cosa, referida al límite inferior normalizado para $h=2$.
- En el tablero, [PK6E3G](https://erdosproblemaday.com/submission/pk6e3g) y [B74BKK](https://erdosproblemaday.com/submission/b74bkk) tratan el modelo finito. [2PNKH3](https://erdosproblemaday.com/submission/2pnkh3) y [KU7XUJ](https://erdosproblemaday.com/submission/ku7xuj) estudian independencia aleatoria y reparaciones. La independencia de los valores de nuestros polinomios es de orden limitado y las sumas internas se controlan por álgebra.
- [Cilleruelo, construcciones probabilísticas](https://doi.org/10.1007/s10114-010-8272-7) para el método de selección aleatoria y eliminación. [La prescripción de diferencias](https://arxiv.org/abs/2610.27786) controla otra función de representación. En nuestro teorema sobre conjuntos infinitos se conserva literalmente el conjunto de partida y se acotan las sumas.

## Intentos y obstáculos

1. Imponer solo un tope de sumas no impone un tope de diferencias. Las conclusiones para reglas de Golomb generalizadas no se trasladan sin hipótesis nuevas. La media de colisiones para las diferencias tampoco acota su máximo.
2. Una gráfica nueva de tamaño $p$ admite un control de las sumas mixtas con un prefijo de tamaño $M$ por un coste esperado acotado salvo constante por $p^2(M/p)^{h+1}$. Para aplicarlo a tamaño $p$ se necesita $M=O(p^{h/(h+1)})$ con constante adecuada. En escalas consecutivas cuyo cociente de logaritmos tiende a uno se sale de ese régimen si se busca densidad crítica. Esto es un límite del argumento.
3. Los productos de cifras evitan un prefijo denso dentro de un grupo. Cada nivel extra permite permutar las dos cifras de los sumandos. La cota de cajas completas al final de [grupos.md](grupos.md) impide suprimir ese coste con etiquetas subpolinómicas si hay suficientes grupos grandes. No permite descartar otras codificaciones.
4. En las primeras pruebas finitas los prefijos cortos elegidos no produjeron ningún grupo de sumas que exigiera una eliminación. El ensayo no ejercitaba la poda. La versión conservada usa prefijos reflejados para forzar colisiones y exige al menos una eliminación en el total de cada combinación $(h,p)$.

## Controles reproducibles

Ejecutar `python -B comprobar.py` en esta carpeta con Python 3.11 o posterior, sin dependencias externas. El [programa](comprobar.py) verifica de forma exhaustiva las evaluaciones de los polinomios mónicos en los casos indicados y calcula las sumas sin ordenar incluyendo la diagonal. Se probó también con `python -B -O comprobar.py`.

| $h$ | $p$ | Gráficas | Grupos conflictivos | Eliminaciones |
|---|---|---|---|---|
| 1 | 7 | 49 | 677 | 337 |
| 2 | 5 | 625 | 195 | 175 |
| 2 | 7 | 2401 | 4004 | 3045 |
| 3 | 7 | 2401 | 333 | 330 |

Las dos últimas columnas agregan la gráfica completa y una restricción determinista por gráfica. Los ensayos de cifras reducidas alcanzan exactamente 1, 2, 4 y 8 representaciones para profundidades de uno a cuatro. En la obstrucción reducida, con dos etiquetas por intervalo y cinco tandas, hay 640 elementos y 205120 pares. Se cuentan 13065 sumas dobles, ninguna triple, y cada suma identifica los centros. Estos controles comprueban casos finitos. Las demostraciones asintóticas están en las tres notas.

## Siguiente paso y procedencia

Para cubrir pérdidas uniformemente subpolinómicas habría que controlar el efecto de muchas escalas próximas sobre una misma suma. Un siguiente paso es estudiar bloques en los que las cifras bajas se elijan en función de las altas, sin que una fibra grande conserve necesariamente la estructura aditiva que usa el argumento de las cajas.

Valentín Ayesa encargó la investigación. OpenAI Codex (GPT-6) investigó los antecedentes, desarrolló los argumentos, escribió las notas y ejecutó las comprobaciones. Otras instancias de GPT-6 revisaron adversarialmente las pruebas. Se precisaron el alcance para funciones no monótonas, la cota mejorada entre cortes, las diferencias pequeñas y la distinción entre el tope inicial y el posterior. No se afirma verificación matemática personal, revisión por matemáticos humanos, formalización en Lean ni prioridad garantizada.
