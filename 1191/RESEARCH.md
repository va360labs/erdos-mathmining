# Erdős 1191 · Sucesiones de Sidon en los enteros y en los primos

## Preguntas y alcance

En una sucesión de Sidon cada diferencia positiva tiene una única representación si aparece. Para $A\subseteq\mathbb N$ infinito de Sidon ponemos $A(x)=|A\cap[1,x]|$. Las [dos preguntas de Erdős](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1191.lean#L33-L60) se pueden formular así.

1. ¿Es siempre cero el límite inferior de $A(x)\sqrt{\log x/x}$?
2. ¿Existe algún ejemplo con $A(x)\gg\sqrt{x}/(\log x)^\beta$ para algún $\beta>0$ fijo?

El [catálogo de Erdős Problem a Day](https://erdosproblemaday.com/problem/1191) y [teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L23254-L23267) registran el problema abierto. La consulta se hizo el 30 de diciembre de 2026. **Resultado parcial. Las dos preguntas generales quedan abiertas.**

## Resultados propuestos

* La [transferencia a primos](TRANSFERENCIA.md) es el resultado principal. De una cota hipotética de la segunda pregunta con exponente $\beta$ en los enteros se deduce una cota con $\beta+1/2+\varepsilon$ entre los primos para todo $\varepsilon>0$. Se construye una sola sucesión de llegada y se prueba una desigualdad entre las funciones de recuento en todas las escalas suficientemente grandes. La mejora es cuantitativa. La equivalencia de existencia para algún exponente ya se sigue del trabajo de AxelHu.
* La [cota conjunta de ventanas](VENTANAS.md) prueba la primera afirmación para toda sucesión de Sidon formada por primos. En la escala más exigente $\sqrt{x/(\log x\log\log x)}$ se acota su límite inferior y se descuenta la contribución de sus intervalos más poblados, por lejos que estén del origen. Se trata también una hipótesis general de ocupación de clases de residuos.
* La [nota sobre intersecciones de traslaciones](INTERSECCIONES.md) obtiene una condición necesaria en los enteros y en los primos. Si existe un ejemplo para la segunda pregunta, en él se pueden imponer bandas separadas para las parejas que representan todas las diferencias de una configuración simultánea de $k$ puntos, con $k$ del orden de $(\log H/\log\log H)^{1/3}$ y diámetro inferior a $H$. Se dan cotas de recuento y una condición adicional si se alcanza la constante de O'Bryant.

Por ejemplo, un contraejemplo a la primera pregunta daría por transferencia una sucesión de Sidon de primos con recuento al menos del orden de $\sqrt{x}/(\log x)^{1+\varepsilon}$ para todo $\varepsilon>0$. En ella se tendría la conclusión de la sección 4.4 de la nota de intersecciones para cada $\lambda=1+\varepsilon$. La cota de ventanas por sí sola permite este crecimiento.

## Recorrido y antecedentes

1. El [informe de julio](https://erdosproblemaday.com/report/1191) recoge el enunciado histórico y los perfiles finitos. Se revisaron las entregas recientes de [cotas finitas](https://erdosproblemaday.com/submission/85sdqn), [valores exactos](https://erdosproblemaday.com/submission/z2kwn4) y [formalización de la cota de O'Bryant](https://erdosproblemaday.com/submission/z3fb9c). Los perfiles finitos no deciden la cuestión sin un argumento uniforme.
2. El primer intento separó en un segundo momento el prefijo y una banda de alturas mucho mayores. La reserva de energía resultante en el caso sin criba está estrechamente relacionada con [Voskresenskii, sección 4](https://zenodo.org/records/25465347). Trabajos relacionados incluyen [O'Bryant](https://arxiv.org/abs/2606.28651), la [nota de noviembre](https://isitsolved.com/journal/2611.00077/erdos-problem-1191-reciprocal-sum-averages-lower-logarithmic) y [Bakeas](https://github.com/Bakeas/erdos-1191-two-scales/blob/main/paper/main.tex). La aportación buscada en las ventanas es la restricción simultánea con criba y posición libre.
3. En el sentido constructivo, intercalar bloques finitos completos no proporciona la densidad inferior requerida. Las diferencias internas de un bloque sobreviven a cualquier traslación. Se estudió entonces cuánto se conserva al transferir una sucesión ya dada a los primos. Se partió del [teorema 4.4 de Bailleul y Riblet](https://arxiv.org/pdf/2612.29225#page=16) y se contrastó con [AxelHu](https://github.com/AxelHu/math-research/blob/17a1817b594501c8f1ac447c3abd8bc405cebfe2/papers/sidon-transfer/paper.tex). Los huecos binarios tienen un antecedente en [Cilleruelo y Nathanson](https://arxiv.org/pdf/0708.2853#page=4).
4. Asignar una traslación diferente a cada bloque diádico consumía demasiados bits de identificación. Una dilatación aislada conducía al problema de controlar correlaciones de primos a lo largo de una recta. Agrupar bloques y usar dos parámetros permite promediar en dos dimensiones con el [corolario 1.3 de Guth y Maynard](https://arxiv.org/pdf/2405.20552#page=2). La prueba final no requiere la hipótesis de Riemann.
5. Para investigar las diferencias relacionadas se pasó de triángulos aditivos a grafos completos. El término diagonal de cada banda puede ser muy grande si se introduce directamente en el producto de todas las aristas. La truncación de Fourier y una estimación unilateral de momentos permiten trabajar con un número creciente de vértices.

La búsqueda no identificó un precedente con las estimaciones exactas de estas notas. La prioridad y las pruebas quedan sujetas a revisión externa.

## Comprobaciones

Ejecutar [verificar.py](verificar.py) con Python 3 y su biblioteca estándar.

~~~text
python -I -B verificar.py
~~~

El programa comprueba 1600 sumas codificadas, incluidas longitudes en las que se abre un campo. Prueba la separación por traslaciones en un ejemplo reducido de tres bloques con seis imágenes primas, comprueba los segundos momentos de ventanas por residuos y reconstruye dos configuraciones de tres vértices. La media triangular exacta en ese ejemplo es $391/721793592$. Se contrasta con una suma de Fourier en coma flotante. Las pruebas asintóticas son los argumentos escritos. El ejemplo de tres bloques tiene una sola opción de etiqueta por entrada y comprueba directamente que sus seis primos son de Sidon. No reproduce la separación asintótica de los grupos ni verifica la criba de orden creciente o la cobertura por cuadrados del paralelogramo. Agentes de IA separados revisaron de forma adversarial las cuentas, los cuantificadores y las aplicaciones de resultados externos. No hubo formalización en Lean ni arbitraje matemático humano.

## Obstáculo y próximo paso

La transferencia necesita una sucesión de partida. Para la primera pregunta la pérdida del orden de medio exponente logarítmico supera la ganancia en logaritmo iterado de las ventanas cribadas. Las configuraciones simultáneas fuerzan muchas igualdades de sumas de tres términos, que son compatibles con la propiedad de Sidon.

Queda por acotar por arriba esas configuraciones cuando se obliga a las parejas que realizan las diferencias a compartir entradas entre distintas configuraciones. Una comparación útil tendría que controlar reutilizaciones a varias escalas, pues dentro de una configuración las bandas disjuntas fuerzan entradas distintas.
