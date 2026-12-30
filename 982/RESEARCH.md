# Registro de investigación del problema 982

## Situación al 30 de diciembre de 2026

Para todo polígono estrictamente convexo de $n\ge3$ vértices se pregunta si alguno de ellos determina al menos $\lfloor n/2\rfloor$ distancias distintas a los demás. La formulación en [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/982.lean) se refiere a un único vértice. La [base de teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L19131-L19145) y [Erdős Problem a Day](https://erdosproblemaday.com/problem/982) la mantienen abierta y falsable. Para $n=3$ basta una distancia. La formulación original se atribuye a Erdős en 1946, según la [ficha bibliográfica](https://erdosproblems.ai/wiki/problems/distance_problems/E0982).

[La nota](PRUEBA.md) demuestra restricciones para cualquier eventual contraejemplo, incluso si se sustituye convexidad por la sola ausencia de tres puntos alineados. La prueba es escrita. Las pruebas informáticas de abajo ilustran y comprueban pasos concretos.

## Comparación con trabajos recientes

- [Doruk Yüksel, revisión de diciembre](https://erdosproblemaday.com/day/982-pinned-distances-convex-041508-lean-rebuilt) ofrece una cota lineal general verificada en Lean. Nuestra nota mantiene el objetivo exacto a cambio de una condición sobre coordenadas o sobre la dimensión del espacio de velocidades.
- [Pinned Distances Research Group, Hexagon 2612.03846v3](https://hexagonmath.org/pdf/2612.03846v3), teorema 1.1 y corolario 1.2, propone la desigualdad media de Fishburn y el resultado para un vértice en polígonos suficientemente grandes. Las páginas 42 y 53 dejan pendiente el conjunto de todos los tamaños. El [repositorio del 24 de diciembre](https://github.com/i89821493-sudo/erdos-982-fishburn-large-convex-polygons/tree/7f0a846dedb78cf94bdc80e7f613c814b8e4ba2a) describe como provisionales tanto $2\lceil(73/50)2^{365}\rceil$ para 982 como $2^{935}$ para la suma. No hemos verificado los argumentos de ese manuscrito. Las restricciones de esta nota son efectivas para cada tamaño y se aplican asimismo sin convexidad. La [nota de Puniru](https://github.com/Puniru01/erdos-982-note/tree/367255b5b1ded882e1b4fbfaae6600fba40fb9d3) también distingue casos finitos, familias y una propuesta asintótica.
- [Wu y Peng](https://hexagonmath.org/pdf/2612.00264v1) tratan el plano racional. [Sergeev](https://gist.github.com/NikitaSergeev07/a9e1123df1306b8d45f57ec7b140a816), archivo SubfieldMajority.lean, demuestra una transferencia desde una mayoría estricta de vértices en un subcuerpo, suponiendo una cota para su suma interna. La observación de que tres centros no alineados fijan un punto se utiliza también aquí. El cuerpo de nuestra reconstrucción va cambiando y no exige tal cota interna.
- [Jugosky](https://erdosproblemaday.com/submission/qg6qm3) cuenta radios nuevos mediante anclas genéricas y grafos en franjas. Nuestra hipótesis de independencia algebraica admite coordenadas sueltas, incluso una por vértice, sin fijar franjas. El recuento probabilístico también da una afirmación de generación por un subconjunto de vértices aunque todas las coordenadas sean algebraicas.
- [Dvir, Garg, Oliveira y Solymosi](https://arxiv.org/abs/1610.08923) desarrollaron el método de escalado de matrices por bloques y sus aplicaciones a la rigidez. En la nota se prueba directamente una versión para números de pares variables y se controla la suma de sus inversos contando los objetivos de reflexiones. [Mihai14feb, apartado 11.5](https://github.com/mihai14feb/Erdos1082/blob/54fca0c1fee95288c42fc66a633dc8d2f7ccb4db/docs/NOTES.md#L479-L489) ya describía reflexiones casi completas en un problema de distancias globales.

No se ha encontrado la misma combinación de resultados en los trabajos consultados. No se reivindica prioridad absoluta.

## Intentos y bloqueo

1. Para dos vértices contiguos se pueden formar dos listas de radios y representar cada otro vértice por una arista entre sus dos radios. Si el grafo fuese un bosque tendría al menos $n-1$ nodos entre ambas listas, suficiente para 982. El argumento de Jugosky requiere que los puntos se proyecten dentro del segmento de los dos centros. Fuera de la franja falla. Con centros $(0,0)$ y $(4,0)$, los puntos $(6,2\sqrt7)$, $(5,\sqrt{39})$, $(-1,\sqrt7)$ y $(-2,2)$ completan, en ese orden, un hexágono estrictamente convexo. Las parejas de cuadrados de radios recorren $\{8,64\}\times\{32,40\}$, un ciclo. El hexágono cumple la conjetura.
2. Intentamos ordenar las mediatrices de pares de objetivos en un arco convexo según sus intersecciones con otro arco. La desigualdad estricta de las diagonales frente a los lados opuestos controla la inversión de preferencias de cada par. De ahí no se deduce un único sentido de recorrido de los testigos de todos los pares con un objetivo en común. Se descartó este paso.
3. La transferencia literal del recuento global de radios falla porque el presupuesto de radios es ahora local a cada vértice y las listas pueden diferir. El cambio útil consistió en contar ecuaciones de empate, en lugar de exigir una lista global común.
4. El bloqueo actual es que un polígono rígido de coordenadas algebraicas puede tener grado de trascendencia cero y un generador pequeño. Las restricciones de la nota por sí solas no impiden sus empates. La ausencia de convexidad en la prueba importa porque hay conjuntos no convexos que incumplen el objetivo local.

**Siguiente paso.** Para un tamaño par, estudiar las configuraciones de rango completo salvo las cuatro velocidades de semejanza. En cada patrón de empates fijar dos puntos, imponer las orientaciones estrictas y comprobar si alguna solución real aislada puede cumplir esas desigualdades. Para atacar todos los tamaños se necesitaría una restricción geométrica adicional sobre los patrones rígidos.

## Comprobaciones reproducibles

En esta carpeta basta Python 3.10 o posterior, sin dependencias.

```sh
python -X utf8 verificar.py
```

- Contrasta la fórmula de emparejamiento con una búsqueda exacta sobre las 2713 particiones enteras de los tamaños 1 a 20. Comprueba los redondeos y el presupuesto de ejes para $64\le b\le100000$ y la cota $499<B(10000)<500$ con fracciones. Los argumentos generales son los de la nota.
- Certifica la convexidad del hexágono por las veinte orientaciones positivas, usando cotas racionales de raíces por abajo y por arriba. Comprueba el ciclo con cuadrados enteros.
- Construye dos ejemplos no convexos de la familia de [Guo](https://aixiv.online/pdf/2612.01659) con la parametrización de [Leyva](https://github.com/Mauricio-Leyva/erdos-1082-distinct-distances/blob/cd411615c7440f1d6b079a019bbb741bebc42110/SINGLE_POINT_1082.md). El caso de ocho puntos es de Harborth. Para $m=n/2$, los radios son $2$ y $2r$, con $r=\cos(\pi/m)+\sqrt{1+\cos^2(\pi/m)}$. Los dos polígonos regulares de $m$ vértices se desfasan en $\pi/m$. Poniendo $b=2r\cos(\pi/m)$ se tiene $b^2=4\cos^2(\pi/m)(b+1)$. Para $n=8$ resulta $b^2-2b-2=0$. Para $n=16$ se obtiene $b^4-4b^3-2b^2+4b+2=0$ y $\sqrt2=-b^3+5b^2-2b-4$. Ambos polinomios son irreducibles por Eisenstein en 2. El código calcula en esos anillos sin tolerancias.
- En los dos ejemplos verifica ausencia de tres alineados, 3 y 7 radios por centro, la multiplicidad de bloques comunes y la distribución de los $k_p$ en doce elecciones de caminos. La eliminación modular certifica rangos al menos 12 y 28. La evaluación en una raíz modular es un homomorfismo del anillo de coordenadas, por lo que un menor no nulo sigue siendo no nulo en característica cero. Dos traslaciones, una rotación y la dilatación proporcionan cuatro velocidades independientes en el núcleo, de modo que ambos rangos son exactos.
- Recorre todos los subconjuntos $A$ de ambos ejemplos con complemento no vacío y la condición necesaria de que ningún punto exterior vea tres objetivos de $A$ a la misma distancia. En los 63 y 6951 subconjuntos admisibles, respectivamente, verifica el recuento de aristas de la reconstrucción. No se afirma que cada subconjunto admisible provenga de un subcuerpo.

Al probar el presupuesto se detectó una desigualdad de redondeo incorrecta. Usar $\lceil b/4\rceil$ como cota inferior del número de ejes subsana el problema y la comprobación vuelve a pasar.

La revisión adversarial independiente por IA detectó también ese redondeo, pidió distinguir cada arista testigo del conjunto de todas las aristas de su mediatriz y precisó el alcance de los corolarios. Las correcciones se incorporaron y se volvió a examinar la demostración. La nota queda pendiente de revisión externa.
