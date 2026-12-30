# Erdős 159 · Ciclos de cuatro y conjuntos independientes

## Enunciado a 30 de diciembre de 2026

El [tablero](https://erdosproblemaday.com/problem/159) y [teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L3056-L3070) registran abierto el problema con 100 dólares. Se pregunta si existe una constante $c>0$ con $R(C_4,K_t)=O(t^{2-c})$. Equivalentemente, ¿existe $\epsilon>0$ tal que todo grafo simple de $n$ vértices sin ciclos de longitud cuatro, inducidos o no, tiene $\alpha(G)\ge n^{1/2+\epsilon}$ para $n$ suficientemente grande? Un color define el grafo y una camarilla del otro color es un conjunto independiente del primero. Los exponentes recíprocos dan la equivalencia absorbiendo los factores constantes mediante una pequeña pérdida en el exponente.

**Resultado parcial para revisión.** Proponemos una reducción que exige abundancia de pentágonos en cada arista y obtenemos una cota para una clase en la que varía, de una arista a otra, la configuración inducida que falta. Las otras dos notas exploran hasta dónde pueden llegar métodos basados en las ramas de una raíz o en familias de construcciones de geometría finita. La respuesta para todos los grafos sin $C_4$ sigue abierta.

## Contexto

La cota superior general de referencia es $O(t^2/\log^2 t)$, véanse [Caro, Li, Rousseau y Zhang](https://doi.org/10.1016/S0012-365X(99)00399-4). El [preprint de Mubayi y Verstraëte, teorema 1.1, 29 de diciembre](https://hexagonmath.org/pdf/2612.11300v1) anuncia $t^{5/3-o(1)}$ como cota inferior. En su §12 se precisa el estado de elaboración de la prueba. No certificamos aquí esa cota. Para nuestra estimación sobre la construcción solo usamos propiedades deterministas que se detallan en [polaridad.md](polaridad.md).

La [solución reciente para ciclos largos](https://arxiv.org/abs/2612.30807) exige longitud del ciclo al menos el orden del clique, de modo que no decide el caso de longitud cuatro fija con $t$ arbitrariamente grande. Los [dictámenes del 28](https://erdosproblemaday.com/submission/zpd70n) y [30 de diciembre](https://erdosproblemaday.com/submission/mvm8jf) sobre 159 se centran en testigos finitos. La [reducción de noviembre](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8462) y la [entrega H347EE](https://erdosproblemaday.com/submission/h347ee) tratan el paso a cintura cinco. El [manuscrito de esta última, §4](https://github.com/Ivaj1/erdos-159-girth-five/blob/main/PROOF.md) analiza el total de pentágonos y su abundancia en vértices típicos.

## Guía de las pruebas

1. **[Pentágonos por arista](pentagonos.md).** Si la respuesta a Erdős fuera negativa, existirían grafos de cintura al menos cinco con $N$ vértices, grados e independencia $N^{1/2+o(1)}$ y al menos $N^{1-o(1)}$ pentágonos por arista. Las copias sobreviven en el grafo final. El coste en independencia se controla simultáneamente en todos los subconjuntos, incluso para pesos arbitrarios. Para revisar el paso central véanse (3) y (6). Dos extremos de una arista borrada que sobreviven tienen pocas coincidencias entre sus segundas vecindades finales. Una intersección aleatoria permite colorear el grafo de las aristas descartadas en la segunda etapa.
2. **[Configuraciones inducidas](arboles.md).** Dado un árbol $F$ con $k$ vértices se añade una arista $xy$ y se une cada vértice del árbol con cada extremo mediante caminos de dos aristas, todos con intermediarios nuevos y distintos. Si para cada arista falta como subgrafo inducido al menos una de esas configuraciones, la independencia es $\gg(n^3\log^4 n\,\log(2+k)/k)^{1/5}$. En particular sirve cuando a cada arista le falta alguna longitud de ciclo inducido entre $5$ y $k+4$, aunque la longitud varíe. Para $k$ fijo esto da orden superior $O_k(t^{5/3}/\log^{4/3}t)$ en el problema restringido. En los hipotéticos grafos de la primera nota, por el contrario, cada arista admite todas esas configuraciones para $k=N^{1/2-o(1)}$.
3. **[Recubrimientos y ramas](independencia.md).** En los recubrimientos uniformes de $K_r$ con $q$ etiquetas por fibra condicionados a cintura al menos cinco, para $q\ge10^4r^2$ y $r$ creciente la independencia es a lo sumo $(9/4)q\log r$ con probabilidad tendiente a uno. Se obtiene el coeficiente $2+\epsilon$ para $q/r^2$ tendiendo a infinito. Esto impide inferir una ganancia polinómica solo de $\sqrt q/100$ ramas de tamaño $q$ con emparejamientos completos y las restricciones locales indicadas. Los ejemplos no tienen los grados de los hipotéticos contraejemplos.
4. **[Celdas, rectas y polaridad](polaridad.md).** Para toda muestra de $n\ge5\sqrt{N}$ vértices de la construcción de Mubayi y Verstraëte de orden $N=r^5/25$, se obtiene $\alpha\gg n^{3/5}/\log^2 n$. La cota es uniforme en las elecciones permitidas y en muestras adversarias. Con los desplazamientos concretos de su lema 3.2 y $r^3\le n\le N$ se fuerza incluso un factor $\exp(\Omega((\log n)^{4/5}\log\log n))$ multiplicando a $n^{3/5}$. Esto es compatible con el término $o(1)$ del preprint. Véase el §6 para la variante que prescinde del supuesto espectral y para perturbaciones.

## Vías exploradas y límites

* Al borrar todas las aristas con pocos pentágonos **iniciales** se perdía el control de los pentágonos que quedaban. Borrarlas iterativamente resolvía esa parte, pero podía aumentar la independencia. Un control del segundo momento del grado perdido tampoco excluía su concentración en el hipotético conjunto independiente. Elegir únicamente vértices poco afectados podía destruir de nuevo los testigos. La solución para la reducción fue contar en las segundas vecindades del resultado de la poda y cargar cada pentágono al primer borrado que lo destruye.
* Para las configuraciones inducidas no basta el total de pentágonos. Se cuentan localmente las aristas entre los vértices opuestos y se evitan las cuerdas usando que dos vértices tienen a lo sumo un vecino común. No se consiguió excluir que esas configuraciones estén presentes en todas las aristas a la vez.
* El primer momento sin condicionar es insuficiente en el régimen $q\asymp r^2$ al dividir por una cota elemental de la probabilidad de cintura cinco. Se sustituyó por intercambios de tres aristas y control uniforme de las caminatas cortas dentro de la ley condicionada.
* Las estimaciones de celdas y rectas dependen de la estructura de la familia. En particular, el número de direcciones es subpolinómico en el preprint. No se tiene una descomposición de un grafo arbitrario sin $C_4$ con los parámetros requeridos.

## Comprobaciones reproducibles

Los tres programas usan la biblioteca estándar de Python. Los comprobamos con Python 3.14.6 y aserciones habilitadas.

```text
python -B control_pentagonos.py
python -B control_arboles.py
python -B control_intercambios.py
```

* [Poda](control_pentagonos.py). Se hicieron 98306 podas en subgrafos generadores del Petersen y dos ejemplos adicionales, usando un orden determinista. Hubo 8790 resultados no vacíos. En los 32 casos con aristas borradas entre supervivientes se recorrieron 1079264 subconjuntos no vacíos. En 35416 de esas comparaciones la independencia aumentó estrictamente y se verificó la cota.
* [Árboles](control_arboles.py). Se ensayaron grafos de polaridad sobre los primos 61, 89 y 127. Se buscó en un subgrafo y se verificó la ausencia de aristas sobrantes en el grafo original, que contiene triángulos. Pasaron 5166 copias con árboles de 4, 6 y 8 vértices, contando elecciones de padres y sin identificar isomorfismos. En un ensayo inicial sobre 43 elementos no sobrevivió el umbral suficiente de grado 32 para la arista elegida. No se infiere imposibilidad de incrustación de ese fallo del criterio suficiente.
* [Intercambios](control_intercambios.py). Para cuatro fibras se comprueba por dos vías cuándo es válido el último emparejamiento. Con tamaños 3, 4 y 5 se agotan las opciones normalizadas y se obtienen 0, 6 y 216 recubrimientos, respectivamente, sin intercambios triples válidos en el par final. Con tamaño 7 y dos emparejamientos restringidos a traslaciones se obtienen 1608 recubrimientos y 26712 intercambios. También se verifican 46325 entradas de la identidad matricial en cuerpos primos. Estos tamaños solo ensayan las identidades combinatorias y algebraicas.

Los ensayos no prueban las estimaciones asintóticas. Los argumentos matemáticos están en los documentos enlazados.

## Siguiente paso

Para una arista $xy$ del grafo final se tiene una familia de $N^{1-o(1)}$ vértices opuestos indexada por pares de vecinos de $x$ e $y$. Cada fila y cada columna es independiente y las conexiones entre dos filas y entre dos columnas son emparejamientos parciales. Se propone estudiar el efecto simultáneo de las dos particiones y de su compatibilidad al variar $xy$, buscando una ganancia polinómica que una sola colección pequeña de ramas no fuerza.

## Autoría y control

Valentín Ayesa encargó esta investigación asistida por OpenAI Codex (GPT-6). La investigación, las pruebas, el código y la ejecución se realizaron con IA. Otras instancias de GPT-6 revisaron adversarialmente las notas. Se precisaron las atribuciones, la diferencia entre el problema general y el restringido, las condiciones sobre el número de direcciones y los efectos del condicionamiento. No se declara verificación matemática personal, revisión por un matemático humano, formalización en Lean ni prioridad garantizada.
