# Erdős 241 · Unicidad de las sumas de tres términos

## Enunciado a 30 de diciembre de 2026

El [tablero](https://erdosproblemaday.com/problem/241), [teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L4666-L4682) y la [formulación](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/241.lean) indican abierto, con premio registrado de 100 dólares. Para $A\subseteq\{1,\ldots,N\}$ se exige que toda suma de tres elementos determine el multiconjunto, incluidos los sumandos repetidos. Si $f(N)$ es el máximo de $|A|$, ¿se cumple $f(N)\sim N^{1/3}$?

La construcción de Bose y Chowla da la parte inferior asintótica. Según [White](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/an-optimal-l2-autoconvolution-inequality/8D109D51F271CC78EBDA2C99FB35612D), el método de Green acota superiormente el límite superior de $f(N)^3/N$ por $2/\mu_2^2$, donde $\mu_2^2$ es el ínfimo de la energía de autoconvolución de una densidad de probabilidad sobre un intervalo unitario. En estas notas escribimos $\beta=\mu_2^2$. Las referencias sobre el perfil y las cifras están en [continuo.md](continuo.md).

**Resultado parcial para revisión.** La cota de Green y White es exactamente el máximo que permiten dos condiciones sobre la distribución de las marcas y una familia de condiciones de momentos de grado seis. También estudiamos qué distribución exigiría acercarse a esa cota y qué modificaciones de la construcción inferior no pueden superarla en densidad asintótica respecto de la constante uno. La pregunta de Erdős sigue abierta.

## Guía de lectura

1. **[La barrera continua](continuo.md).** La relajación de [Iro007](https://github.com/Iro007/erdos-241-b3-relaxation/tree/2064492d41066275fe68172230874c54f72b6594) tiene máximo $(2/\beta)^{1/3}=1.51546116978632\ldots$ y un único extremal. El paso nuevo que se propone es el descenso estricto de la convolución triple fuera de la meseta. Se obtiene con dos integrales de contorno a partir de [Ortega-Cerdà, Radchenko y Seip](https://arxiv.org/abs/2612.21879). No se presupone que una sucesión discreta sature la cota.
2. **[Estabilidad cuantitativa](estabilidad.md).** Si $k=|A|\ge(2N/\beta)^{1/3}-C\log N$, el número de marcas en cada subintervalo difiere del predicho por el perfil en $O_C(\sqrt k\log k)$. La nota da la tasa para déficits generales. El orden de la estimación continua en función del exceso de energía es óptimo. No se afirma eso para el problema discreto.
3. **[Momentos y sumas de cuadrados](momentos.md).** Las dos condiciones de la relajación equivalen a la positividad de las formas (2) de esa nota para toda colección finita de filtros, con constante óptima $2+\sqrt 2$. Se identifica el núcleo en la completación. Esto acota el alcance de una estrategia sugerida por [la ley de igualdad de CobybAI](https://github.com/cobybAI/erdos-241-autoconvolution/tree/70bdabadae4f68a93487c831921d021bf4167cd9). Sigue sin demostrarse la existencia de una ley que represente los momentos.
4. **[Rigidez y compresión de Bose y Chowla](construccion.md).** Para toda potencia de primo $q$ suficientemente grande, un conjunto $B_3$ entero dentro de un período que conserva al menos $23q/25$ de las marcas de una copia afín no puede añadir ninguna otra. Además, al aplicar $a\mapsto\lfloor\rho a+\gamma\rfloor$ con $0.995\le\rho<1$ y $(1-\rho)(q^3-1)$ tendiendo a infinito, toda parte $B_3$ pierde al menos $(11/4320-o(1))q$ marcas. Se usa una cota de caracteres uniforme sobre curvas de género a lo sumo uno. El §4 adapta la prueba a característica dos.
5. **[Apéndice de diferencias](diferencias.md).** Con $L=\lceil N/m\rceil$ tendiendo a infinito, las clases módulo $m$ con ocupación $r_i\ge3$ cumplen $\sum_{r_i\ge3}r_i^2=o(L)$ de manera uniforme. Se obtiene así un régimen de ocupación suficiente para la constante uno. En grupos cíclicos de orden $v$ se propone $k^3-2v=O(k)$ como cota superior, frente a la cota $12k^{3/2}$ descrita en el [dictamen sobre Ameztoy](https://erdosproblemaday.com/submission/iol4ls). La nota da las constantes y las hipótesis precisas. La reducción directa de un intervalo a un grupo necesita un módulo demasiado grande para resolver el enunciado.

Las entregas recientes incluyen [equivalencia afín de construcciones de Singer](https://erdosproblemaday.com/submission/v13rwr), [restricciones en grupos finitos](https://erdosproblemaday.com/submission/iol4ls) y [diámetros concretos](https://erdosproblemaday.com/submission/5jbdd0). Se busca la respuesta del intervalo. No prolongar tablas finitas.

## Identidad de partida

Escribimos $k=|A|$, $F(\theta)=\sum_{a\in A} e^{2\pi i a\theta}$. El coeficiente $R(n)$ de frecuencia $n$ en $F(|F|^2-(2k-1))$ cuenta las ternas $a+b-c=n$ con $c$ diferente de $a$ y $b$. Si $n\in A$, no hay tales ternas por unicidad de las sumas de dos elementos. Para dos ternas que den el mismo $n$, $a+b+c'=a'+b'+c$ obliga a $c=c'$ y a la misma pareja sin ordenar. Por tanto $R$ toma los valores $0,1,2$ y

$$
 \sum_n R(n)=k(k-1)^2,\qquad
 \sum_n R(n)^2=k(k-1)(2k-3).
$$

Hay exactamente $k(k-1)$ valores simples, los de $2a-c$. De ahí sale la segunda fórmula. Las fórmulas se comprueban directamente en [control.py](control.py).

Si a lo largo de una subsucesión $k^3/N$ converge a $\lambda>0$ y la medida empírica de $A/N$ converge débilmente a $\mu$, los coeficientes $R$ sin normalizar, extendidos a celdas de anchura $1/N$, convergen débilmente como medidas a $\lambda(\mu*\mu*\widetilde\mu)$, donde la tilde denota reflexión. El límite tiene densidad acotada por dos. Si esa densidad vale dos en todo el intervalo central $[0,1]$ salvo un conjunto nulo, la suma de $(R(n)-2)^2$ en $[1,N]$ es $o(N)$ por $(2-R)^2\le2(2-R)$ y convergencia de la masa del intervalo.

## Comprobaciones reproducibles

Desde esta carpeta con Python 3.11 o posterior, sin desactivar las aserciones, los tres primeros programas solo necesitan la biblioteca estándar. El último usa NumPy y SciPy.

```text
python -B control.py
python -B control_grupos.py
python -B control_construccion.py
python -B perfil.py
```

* [Multiplicidades](control.py). En el intervalo de 1 a 21 hay 21, 210, 1104, 1318 y 0 conjuntos válidos de tamaños 1 a 5. Se comprobaron también cuatro ejemplos basados en potencias de cuatro.
* [Grupos y cocientes](control_grupos.py). Pasaron 2525 conjuntos de tamaño al menos dos en los 27 grupos abelianos de órdenes de 2 a 18, con 17817 pares de conjunto y subgrupo. Se comprueban además cinco ejemplos cíclicos y 12512 pares de conjunto y módulo en el intervalo de 1 a 16.
* [Curvas y redondeos](control_construccion.py). Las dos comprobaciones del recuento coinciden en 1896 curvas de género cero y 27648 de género uno. Se verifican 7860 colisiones ordenadas en 42 redondeos. El ensayo cubre característica impar. La extensión a característica dos y la cancelación uniforme se justifican en la prueba, no mediante este ensayo.
* [Aproximación del perfil](perfil.py). Se minimiza en mallas de 100 a 8000 celdas la suma de cuadrados de la convolución discreta multiplicada por el número de celdas. En la última malla obtuvimos 0.57467552 y un desvío central menor que $3\cdot10^{-8}$. También se exploran las correcciones de sexto orden de los productos de tres filtros con cero, una, dos o tres copias de la coordenada normalizada por su desviación típica y el resto constantes. La salida varía con la precisión del optimizador. Nada de ello certifica la constante continua ni la monotonía.

## Vías que no resuelven la pregunta y siguiente paso

No bastó examinar la cobertura interior de $2A-A$. El perfil continuo satura el tope en todo el centro y satisface el tope exterior. Los momentos de grado seis de la ley de igualdad tampoco dan una contradicción mediante las sumas de cuadrados del apartado 3 de esta guía. Se examinó la pérdida de masa de sexto orden al pasar al límite. El [argumento de truncación de CobybAI](https://github.com/cobybAI/erdos-241-autoconvolution/blob/70bdabadae4f68a93487c831921d021bf4167cd9/erdos_241_revised_paper.tex#L387-L417) ya estudia esa pérdida, por lo que la nota de momentos separa la cuestión algebraica de la existencia del proceso. Por el lado constructivo, las dos modificaciones estudiadas de las marcas modulares tampoco producen una familia de densidad superior a uno.

El siguiente ensayo concreto sería comprobar si es admisible una extensión positiva a grado ocho de la ley de igualdad, imponiendo que los cúbicos nulos del apartado 4 de la nota de momentos sigan siendo nulos al multiplicarlos por una variable de tiempo acotada. Ese paso exige compatibilidades adicionales entre factorizaciones de un mismo monomio. Aun una contradicción en ese nivel solo descartaría la saturación de la cota actual.

## Autoría y control

Valentín Ayesa encargó esta investigación asistida por OpenAI Codex (GPT-6). La investigación, las demostraciones, el código y su ejecución se realizaron con IA. Otras instancias de GPT-6 revisaron adversarialmente las notas. Se aclararon las hipótesis de las cubiertas, el caso de característica dos, las normalizaciones de Fourier, las atribuciones y el alcance de las cotas. No se declara revisión matemática humana, formalización en Lean ni prioridad garantizada.
