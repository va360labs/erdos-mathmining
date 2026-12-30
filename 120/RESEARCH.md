# Investigación del problema 120 de Erdős

**30 de diciembre de 2026 · Resultado parcial para revisión externa**

## Enunciado

El [catálogo de Erdős Problem a Day](https://erdosproblemaday.com/problem/120), la [base de teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L2284-L2301) y la [formalización de referencia](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/120.lean) recogen la pregunta de semejanza. Se mantiene abierta en los dos catálogos, con premio de 100 dólares. Para cada conjunto infinito $A\subseteq\mathbb R$, ¿existe un conjunto medible $E\subseteq\mathbb R$ de medida positiva sin ninguna copia $x+tA$ con $t\ne0$?

Si $A$ no está acotado basta un intervalo. Si está acotado se puede pasar a una subsucesión unilateral convergente, restar el límite y cambiar el signo si hace falta. Por ello bastaría una construcción válida para todas las sucesiones positivas estrictamente decrecientes que tienden a cero.

## Qué se propone

Sea $D_E(A)$ el conjunto de dilataciones no nulas para las que **algún** centro da una copia en $E$. En [ESCALAS.md](ESCALAS.md) se acota su medida de Hausdorff con calibres mayores que el lineal. Es un resultado sobre la proyección completa de los parámetros. Cada familia numerable de calibres admitidos tiene un testigo compacto común de medida arbitrariamente próxima a uno en el intervalo unidad.

Para $S=\ln(1/u)$ y el sobrecoste $\Psi_h$ definido en la nota, la comparación de hipótesis suficientes es la siguiente.

| Patrón | Rango que da el criterio (1.5) de Kulkarni y Mora Cuéllar | Rango propuesto |
|---|---|---|
| $1/n!$ | $\Psi_h(S)=o(S/\ln S)$ | $\Psi_h(S)=o(S\ln\ln S/\ln S)$ |
| $\exp(-n\ln\ln n)$ | $\Psi_h(S)=o(S/\ln\ln S)$ | $\Psi_h(S)=o(S)$ |

El [apéndice sobre prefijos](PREFIJOS.md) da una limitación complementaria para $1/n!$. Con los vetos de cifras allí especificados, incluso si dependen de todo el prefijo, se obtiene medida infinita del conjunto de dilataciones para $h(u)=u\exp(aS/\ln S)$ y cada $a>0$. Para esos mismos calibres la construcción principal permite obtener medida cero. Por tanto no se puede sustituir la construcción por una que contenga una de esas familias admisibles de cifras.

**Queda abierto si se pueden eliminar todas las dilataciones**, incluso para $1/n!$. La nulidad con los calibres indicados no equivale a vaciedad ni demuestra una dimensión de Hausdorff estrictamente menor que uno.

## Antecedentes y comparación

- [OpenAI, caso geométrico](https://github.com/openai/math), [exposición de Iosevich y Yavicoli](https://arxiv.org/abs/2611.02454) y [Jiang y Xi, §§3 a 5](https://arxiv.org/abs/2610.11449). De aquí proceden el árbol de selectores, las ventanas en preorden y la parada por defecto. El control local del número de dilataciones usa el subárbol correspondiente a la arista.
- [Zhang](https://zenodo.org/records/23305280), [Kovač, teorema 1](https://hexagonmath.org/pdf/2610.00176v1) y [Kawane, versión 3](https://zenodo.org/records/24993951) estudian regímenes de huecos crecientes. La [revisión de Kawane](https://erdosproblemaday.com/submission/farazx) distingue las cotas demostradas del límite de un método particular. Kovač incluye, bajo su condición de separación, $\ln(1/a_n)=o(n\ln\ln n)$. Nuestros dos ejemplos quedan fuera de ese crecimiento.
- [Kulkarni y Mora Cuéllar, teorema 1.3 y corolarios 3.1 y 3.3](https://arxiv.org/pdf/2611.15734) ya tratan la proyección global y las familias numerables. Su corolario 3.1 contiene el primer rango factorial. Para la segunda fila se aplica su condición (1.5) a una cola con cocientes suficientemente pequeños para cada $\rho$ fijo y extensión logarítmica $(1+o(1))n\ln\ln n$.
- [Nota sobre intersecciones de copias reescaladas](https://github.com/1337isnot1337/solved-conjectures/blob/1f2c09f7/research/erdos-similarity/README.md). Explica un obstáculo para deducir evitación completa de ciertas propiedades de delgadez de las escalas excepcionales.
- También se contrastaron resultados recientes para [máscaras finitas](https://erdosproblemaday.com/submission/di002s), [conjuntos con escalas de huecos comunes](https://erdosproblemaday.com/submission/wbsvsh), [sumas de conjuntos](https://arxiv.org/abs/2612.43845) y [conjuntos perfectos](https://arxiv.org/abs/2612.43180). No encontramos en estas fuentes los dos rangos propuestos o la obstrucción factorial de prefijos. La búsqueda bibliográfica no certifica por sí sola la prioridad.

### Por qué variar el bloque del criterio anterior no da inmediatamente estos ejemplos

En los dos patrones, los huecos logarítmicos son crecientes a partir de cierto índice y los cocientes están acotados superiormente por algún $q<1$. Sean $n$ puntos elegidos, con índices $k_1<\cdots<k_n$. Su diámetro es al menos $(1-q)a_{k_1}$ y su mínima separación es a lo sumo $a_{k_{n-1}}$. La razón diámetro sobre separación no cambia al trasladar, reescalar ni reflejar.

Si se representan estos puntos mediante $b_1>\cdots>b_n>0$ con $b_{i+1}\le\rho b_i$, el diámetro es a lo sumo $b_1$ y la separación es al menos $(1-\rho)b_n/\rho$. Por tanto $\ln(b_1/b_n)$ es al menos $\ln(a_{k_1}/a_{k_{n-1}})+O_\rho(1)$ en el sentido de una cota inferior con constante aditiva. Sumando huecos consecutivos desde el principio de la cola creciente, esto es al menos $(1-o(1))n\ln n$ o $(1-o(1))n\ln\ln n$, respectivamente. Los finitos huecos iniciales no cambian el equivalente inferior.

Tomemos como sobrecostes de ejemplo $S/\ln S$ y $S/\ln\ln S$ para $S$ grande, con calibres $u$ por la exponencial correspondiente. En (1.5) de Kulkarni y Mora Cuéllar el sobrecoste evaluado en $\rho^{-1}\ln(b_1/b_n)$ sería al menos $(1-o(1))n/\rho$. Esto impide la cota $\rho n$ ya para $\rho=1/2$. Ambos ejemplos sí caben en la nueva estimación.

## Intentos y cambios de estrategia

1. Un árbol con mallas espaciales completas permite fijar un centro y recorrer las dilataciones. Al intentar proyectar sobre todas las dilataciones a la vez, contar también cada posible centro en la malla más fina pierde el ahorro probabilístico. La elección adaptativa de intervalos de dilatación plantea además una dependencia con las tablas pendientes.
2. Una sola fase periódica puede identificar dos puntos de la ventana. En el nuevo argumento se sortea una frecuencia por arista y se estima directamente la probabilidad de muchas coincidencias mediante índices separados. Las consultas terminales retienen las direcciones del camino recorrido. La partición determinista de las dilataciones se fija antes de los sorteos.
3. En sentido contrario se intentó elegir la base cifra a cifra con una sola dilatación. Los vetos que leen prefijos completos dan demasiados desplazamientos. El apéndice intercala las cifras de la base con las decisiones diádicas sobre la dilatación y conserva masa aun después de añadir una cubierta arbitraria.
4. Si se quisiera eliminar cada intervalo malo de la prueba principal, aparecería el factor $\exp(3Wr)$ del recuento en vez del sobrecoste del calibre. Para el factorial $W$ crece como $\ln N$ y la ramificación usada solo como $\ln\ln N$. La suma de probabilidades ya no cierra. La prueba inversa tampoco se extiende directamente a un conjunto medible arbitrario, pues no controla el peor veto entre todos los prefijos.

## Reproducción y revisión

Con Python 3.10 o posterior, sin paquetes adicionales, desde esta carpeta se ejecutan los dos programas siguientes.

```text
python -B -X utf8 verificar.py
python -B -X utf8 verificar_prefijos.py
```

- [verificar.py](verificar.py) calcula 2592 cotas de intersecciones de fases y coteja 15 129 consultas con la partición por rectas, incluidos bordes y vértices. En un árbol de prueba con semilla fija comprueba 16 000 desplazamientos, 2176 sin marca, 1086 entradas aceptadas y 990 llegadas a hoja. Comprueba 33 promedios exhaustivos de los bits de entrada.
- [verificar_prefijos.py](verificar_prefijos.py) recorre 89 270 configuraciones con acarreo, con un máximo de seis descartes por veto unitario en la prueba local. Verifica los niveles de 126 857 pares pendientes y 144 pasos de poda proporcional en un modelo finito.

Las pruebas finitas verifican identidades y casos de los lemas. Los enunciados asintóticos se justifican en las demostraciones. Dos agentes independientes de GPT-6 revisaron adversarialmente la prueba principal y otros dos el apéndice. Se precisaron el carácter fijo de las constantes, los vértices internos y el paso de cubiertas arbitrarias a intervalos. No hay revisión matemática humana ni formalización en Lean.

## Siguiente paso

Estudiar si la selección de ramas del apéndice tolera un presupuesto que dependa de la masa del prefijo en vez del peor descarte de cada nivel. Una ruta concreta es construir o excluir una poda de un árbol de densidad positiva con el control local de la fórmula (4) del apéndice. El contraste con la prueba principal obliga a distinguir un criterio necesario para sobrevivir de una condición suficiente demasiado fuerte.
