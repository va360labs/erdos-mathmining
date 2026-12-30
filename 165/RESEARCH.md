# Erdős 165 · Cota inferior cuantitativa con grados prescritos

30 de diciembre de 2026. **Resultado parcial.** El [catálogo de Erdős Problem a Day](https://erdosproblemaday.com/problem/165) y [teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L3176-L3193) registran abierto el problema con 250 dólares. Se pide una fórmula asintótica para $R(3,t)$, el mínimo orden que garantiza un triángulo o un conjunto independiente de tamaño $t$ en cualquier grafo simple. Todos los logaritmos son naturales.

## Aportación

En [la demostración](ramsey.md) proponemos, para alguna constante absoluta $C>0$ y $t$ suficientemente grande,

$$R(3,t)>M_{\rm reg}(t)\ge\left\lfloor\frac{t^2}{2\log t+C\log\log t}\right\rfloor,$$

donde $M_{\rm reg}$ es el máximo orden de un grafo regular sin triángulos con independencia menor que $t$. El coeficiente inferior ordinario $1/2$ es de Hefty, Horn, King y Pfender. Aquí se cuantifica el error y se conserva esa escala incluso imponiendo la regularidad exacta. La cota superior general con coeficiente $1/2$ sigue pendiente.

Más precisamente, para $n$ suficientemente grande, $d=\sqrt{n\log n}$ y $\gamma=\log\log n/\log n$, una misma construcción permite realizar **toda lista de grados de suma par** a distancia a lo sumo $\gamma d/8$ de $d$ en cada vértice. Todos esos grafos comparten un subgrafo que limita la independencia a $(1+O(\gamma))d$. Para $k/d-1=\eta$ entre $10^5\gamma$ y $1/200$, todo conjunto de $k$ vértices contiene al menos $10^{-5}\eta^2 k\log n/\log(1/\eta)$ aristas de dicho subgrafo. Si $\eta$ está acotado inferiormente por una constante positiva, el orden del presupuesto de borrados por vértice para destruir esta prohibición de conjuntos independientes es $\log n$.

El recuento en (2) y (3) registra la fracción $v$ que queda por cubrir tras designar una vecindad máxima por color. En (6) un producto de esperanza uno controla las aristas que podrían perderse por triángulos con dos colores. La estimación $|\Phi|\le v$ mantiene pequeño el coste de marcar la reserva en (8). Los cortes de esa reserva permiten aplicar el criterio de Tutte sin duplicar los vértices. Todas las afirmaciones forman una única construcción asintótica.

## Referencias y delimitación de la novedad

- [Hefty, Horn, King y Pfender, teoremas 1.2 y 1.3 y secciones 2–4](https://arxiv.org/pdf/2510.19718v3) aportan la construcción con dos proyecciones y la regla de supresión. Su teorema fija el error positivo antes de elegir el orden. La dependencia cuantitativa en el error se justifica aquí de nuevo. El [balance del ICM](https://epubs.siam.org/doi/10.1137/25M1833369) y [la ficha de Tao sobre la constante](https://teorth.github.io/optimizationproblems/constants/17b.html) sitúan las cotas ordinarias entre $1/2$ y $1$.
- [Alon, Ben-Shimon y Krivelevich, teorema 1.1 y proposición 2.4](https://arxiv.org/pdf/0812.2386) obtienen el orden correcto para grafos regulares. Su paso de duplicación reemplaza $n$ por $2n$ y permite hasta el doble de la independencia de partida. Esa garantía por sí sola pierde un factor $\sqrt 2$ en la escala de independencia.
- [Andrades, Campos y Morris](https://arxiv.org/abs/2609.28455) reutilizan la construcción para Ramsey multicolor. [Harris y colaboradores](https://arxiv.org/abs/2609.01782) dan una prueba corta del orden en dos colores con coeficiente inferior $1/200$. Aplicamos la versión del [teorema de factores de Tutte recogida por Hamel, teorema 4.1](https://personal.math.ubc.ca/~anstee/2016ZoeHamel.pdf#page=14).
- Se contrastaron el [informe del sitio](https://erdosproblemaday.com/report/165) y las aportaciones [BNZ5S8](https://erdosproblemaday.com/submission/bnz5s8), [9CGHRY](https://erdosproblemaday.com/submission/9cghry) y [DA6GWV](https://erdosproblemaday.com/submission/da6gwv). No localizamos en las fuentes consultadas esta estimación cuantitativa con regularidad y grados prescritos. La búsqueda en Hexagon se limitó a páginas indexadas. La prioridad queda sujeta a contraste externo.

## Caminos descartados y obstáculo restante

Se exploró primero la vía superior de [Davies, Jenssen, Perkins y Roberts](https://arxiv.org/pdf/1606.01043). Sea $\mu_\lambda(G)$ la media del tamaño de un independiente $I$ de peso proporcional a $\lambda^{|I|}$. Su conjetura 2 sobre el cociente $\alpha/\mu_1$ con grado mínimo divergente tiene ya el contraejemplo regular $C_5\square K_{m,m}$ en [ProbXiv](https://probxiv.com/problems/on-the-average-size-of-independent-sets-in-triangle-free-graphs-2) y [Zheng y colaboradores, apéndice C.3](https://arxiv.org/pdf/2608.16977). Se reprodujo el límite $24/13$ en [ocupacion.py](ocupacion.py). Añadir una componente así de orden comparable a $d$ altera el cociente incluso en un ejemplo de orden $n$ con independencia $O(d)$, pero esa componente se puede quitar perdiendo solo $o(n)$ vértices. La comparación no da la cota superior buscada.

Para la cota inferior, usar un coste uniforme $O(k\log\log n)$ al enumerar los candidatos pierde demasiado cuando dos vecindades los cubren casi por completo. La ganancia en el exponente puede ser entonces de orden $\eta^2 k\log n$. Se corrigió el recuento cobrando la elección de las omisiones en las dos vecindades y la parte exterior por separado. Marcar solo una fracción $(\log n)^{-6}$ daría una ventana de grados menor. El control de $\Phi$ de la sección 6 permite ampliarla a la escala $\gamma$.

**Siguiente paso para la pregunta completa.** En esta construcción un vecindario ya da un independiente de tamaño $(1-o(1))d$. Afinar el recuento manteniendo estos grados no puede mejorar la constante principal inferior. Para la dirección superior falta pasar a grafos arbitrarios sin triángulos. Investigar si, en un supuesto contraejemplo con $\alpha(G)\le(1-\delta)d$ para $\delta>0$ fijo, existe un inducido $H$ de orden $n-o(n)$ con $\alpha(G)\ge(2-o(1))\mu_\lambda(H)$ para alguna actividad fija positiva. La cota de ocupación de Davies y colaboradores para grado máximo a lo sumo $\alpha(G)$ daría entonces una contradicción. La prueba presente usa la independencia de las parejas proyectadas y carece de ese paso universal.

## Reproducción y revisión

Ejecutar desde el directorio de esta nota con Python 3.10 o posterior, sin dependencias externas.

```text
python -B -I -X utf8 comprobar.py
python -B -I -O -X utf8 comprobar.py
python -B -I -X utf8 ocupacion.py
```

[comprobar.py](comprobar.py) agota los $3^6$ estados de dos capas de tres índices en cuatro configuraciones de puntos y candidatos. Para cuatro listas de centros y los dos órdenes se contrastan los borrados por triángulos con los ensayos. Con estados equiprobables y $t=\log 2$ para la inclinación exponencial, las 23 328 exposiciones dan media normalizada exactamente uno en los 800 grupos condicionados. La malla de paso $1/16$ para las fracciones, con $\eta$ igual a $1/200,1/1000,1/100000$, verifica (7) y $|\Phi|\le v$ en 370 791 casos, incluidos 157 248 con $u<0$. Las dos ejecuciones dieron las mismas cifras. Se trata de controles finitos de mecanismos de la prueba. Las estimaciones uniformes y los límites se demuestran en la nota.

El otro programa reproduce exclusivamente el ejemplo anterior de ProbXiv mediante inversión sobre subconjuntos, con base dominante 24 y media $13/6$ por par de fibras. Para $m=64$ el cociente vale aproximadamente 1,846153846155.

OpenAI Codex (GPT-6) investigó, desarrolló la demostración, redactó y ejecutó los controles por encargo de Valentín Ayesa. Agentes GPT-6 separados revisaron adversarialmente el recuento, el producto condicionado, los cortes, los factores y el cambio de tamaño de la reserva. Se aclaró que las parejas excluidas de los ensayos igualmente se revelan, se precisó el rango de $\eta$ y se incluyó un candidato con coordenadas externas en el control. Sin revisión humana ni formalización en Lean declaradas.
