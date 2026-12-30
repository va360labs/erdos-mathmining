# Investigación del problema 41 de Erdős

**30 de diciembre de 2026 · Resultado parcial para revisión externa**

## Pregunta y estado

El [catálogo de Erdős Problem a Day](https://erdosproblemaday.com/problem/41) y la [base de teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L775-L790) lo registran abierto, con premio de 500 dólares. La [formalización de referencia](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/41.lean) permite sumandos repetidos.

Sea $A$ un conjunto infinito de naturales en el que cada suma de tres elementos determina el multiconjunto de los tres sumandos. Se pregunta si necesariamente

$$
 \liminf_{N\to\infty}\frac{\#(A\cap[1,N])}{N^{1/3}}=0.
$$

Un límite inferior positivo obliga a que $\#(A\cap[0,2^j))\ge\lambda 2^{j/3}$ para algún $\lambda>0$ en todos los índices grandes. Cambiar la inclusión de los extremos altera el recuento en a lo sumo dos. En sentido contrario basta comparar un entero con la potencia de dos inmediatamente inferior.

## Aportación propuesta

En [VENTANAS.md](VENTANAS.md) se prueba una alternativa cuantitativa entre escasez en el prefijo y concentración en todas las ventanas de la misma longitud. En cada escala buena se pueden elegir las ventanas después de conocer la escala y arbitrariamente lejos del origen. En la versión para órdenes impares se permiten intervalos independientes para cada sumando, signos arbitrarios y unicidad solo en subconjuntos de tamaño fijo. Se controlan también las tuplas con repeticiones en la medida que se cubre.

La sección 8 obtiene una sola cubierta en toda la recta con error local uniforme bajo la hipótesis de densidad crítica positiva. La sección 9 impone una serie convergente a los números de intervalos de cualquier procedimiento que capture una masa positiva a frecuencia positiva. La conclusión no decide la pregunta ni mejora la constante superior conocida para el límite inferior.

## Trabajos cotejados

- [Erdős, 1980, pp. 98 y 99](https://users.renyi.hu/~p_erdos/1980-03.pdf#page=10) da contexto histórico para sumas de términos distintos. [Timmons, p. 4](https://arxiv.org/pdf/1306.4941#page=4) recoge la terminología semi-$B_h$. La hipótesis de la nota exige unicidad entre todos los subconjuntos de tamaño $h$, incluso si los dos subconjuntos comparados se solapan.
- [Helm, 1996](https://doi.org/10.1006/jnth.1996.0069) excluye el equivalente asintótico positivo. Se consultaron el resumen y la [reseña bibliográfica](https://zbmath.org/883840), sin acceso al texto íntegro. [Wang y Yang](https://arxiv.org/abs/2611.01871) muestran por qué conviene separar límite superior e inferior.
- [Concentración de prefijos, SCALES](https://github.com/1337isnot1337/solved-conjectures/blob/c401fe810d2f880a04e305ad0f67737e0eebfa0d/research/erdos-41-infinite-b3/SCALES.md) obtiene cubiertas cualitativas uniformes en el inicio del bloque para prefijos y sumas con signos de orden impar. Es un antecedente directo. Trasladar el conjunto antes de aplicar ese teorema puede cambiar los índices excepcionales con la traslación. Véanse sus [fuentes y alcance](https://github.com/1337isnot1337/solved-conjectures/blob/c401fe810d2f880a04e305ad0f67737e0eebfa0d/research/erdos-41-infinite-b3/SOURCES.md).
- [Leyes estacionarias](https://github.com/dhhjejjd/erdos-b3-density/blob/27912604fa33eab4ee4e467433023fc16425e346/stationary.md) y [energía crítica](https://github.com/dhhjejjd/erdos-b3-density/blob/27912604fa33eab4ee4e467433023fc16425e346/energy.md) tratan perfiles típicos. La estimación global de pares de distancia pequeña tiene un antecedente allí. La utilizamos para la cubierta global y para la serie de la sección 9.
- Fabio Italiano emplea [energía diádica, bandas y una cota recursiva](https://github.com/tanoy2k/erdos-41-partial-bounds/blob/v1.1.0/proofs/template_exclusion.md) bajo densidad inferior positiva. Véanse también la [concentración de huecos](https://github.com/tanoy2k/erdos-41-partial-bounds/blob/v1.0.0/proofs/gap_condensation.md) y la [revisión de su cota 1,1345](https://erdosproblemaday.com/submission/28xhjc). No atribuimos a este trabajo la introducción de la descomposición por energía ni de las torres.
- [Iban Ameztoy](https://erdosproblemaday.com/submission/bu0cwq) usa un presupuesto común para varias escalas y ventanas vacías. [Ignacio Rosales](https://erdosproblemaday.com/submission/8a6fz6) excluye la variación regular y controla ventanas con inicio en sumas de dos elementos. Su [resultado sobre pesos fraccionarios](https://erdosproblemaday.com/submission/5xut0c) muestra un límite de las relajaciones ponderadas.
- [Modelo continuo](https://github.com/1337isnot1337/solved-conjectures/blob/c401fe810d2f880a04e305ad0f67737e0eebfa0d/research/erdos-41-infinite-b3/CONTINUUM.md) da una obstrucción para deducir toda la conjetura de ciertas restricciones de convolución. Se contrastó además el [trabajo sobre dígitos](https://github.com/palmentropyc/erdos-41/blob/3bce4a9e3d2c5a6a27517ae79ea8e5ea9103bc51/PROOF.md).

No encontramos en estas fuentes la estimación con un mismo conjunto de índices buenos para todos los traslados, la extensión a unicidad solo para términos distintos o la serie de captura móvil. La comprobación de prioridad es limitada y queda abierta a correcciones.

## Desarrollo y obstáculos

1. Un primer argumento seleccionaba un punto por celda ocupada en una sola corona. Este recuento no controla las multiplicidades internas y pierde información de las zonas más pobladas.
2. Al trasladar las ventanas independientemente, el punto de mayor tamaño ya no identifica la escala. Recortar una parte de los desplazamientos pequeños permite reconstruir un intervalo acotado de índices posibles a partir de la primera entrada. La masa truncada por celda permite pasar del empaquetamiento a la cobertura.
3. La inyectividad literal de una suma con signos falla cuando solo se exige unicidad con términos distintos. Una coloración aleatoria acota las multiplicidades después de descartar las coincidencias entre posiciones. El programa encuentra ejemplos con multiplicidad mayor que uno.
4. Una cubierta diminuta puede seguir teniendo demasiados componentes. La condición necesaria de la sección 9 no contradice el número que produce la sección 2. Tampoco se puede tratar la energía de pares como una cota del número total de puntos en las celdas ocupadas.

## Comprobaciones reproducibles

Desde esta carpeta, ejecutar `python -B -X utf8 verificar.py` con Python 3.10 o posterior. Solo usa la biblioteca estándar. También se ejecutó con `-O`.

| Orden | Universo | Conjuntos admisibles | Pares de representaciones distintas con igual salida | Máxima multiplicidad sin ordenar dentro de los signos |
|---|---|---:|---:|---:|
| 3 | $[0,15)$ | 3159 | 13955 | 4 |
| 5 | $[0,13)$ | 4096 | 81229 | 8 |
| 7 | $[0,11)$ | 1981 | 204045 | 20 |

El programa comprueba además 66 configuraciones de tuplas con 36 posiciones extremas, 594 comparaciones de correlación con la cuenta de pares, 83 944 casos de autocorrelación y 2500 pares de parámetros. Usa aritmética exacta. Son controles de los lemas y de los ejemplos finitos. La demostración del enunciado cuantificado está en la nota.

Dos agentes independientes de GPT-6 revisaron adversarialmente las nueve secciones. Se aclaró la selección de los índices originales, la absorción de los índices iniciales y la constante en el agrupamiento final. El trabajo no tiene verificación humana ni formalización en Lean.

## Siguiente paso

Para una hipotética densidad inferior positiva, estudiar cuántos pares normalizados de diferencia pequeña quedan dentro de las piezas de la cubierta global después de exigir también las restricciones para traslaciones de patrones de tres puntos. La meta concreta es forzar capturas en una fracción fija de índices con $M_n=O(2^{2n}n^3)$, o demostrar por qué la información de pares y ternas no puede alcanzarlo. La sección 9 excluiría esas capturas. Actualmente falta ese paso.
