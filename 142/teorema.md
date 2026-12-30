# Duplicación de intervalos sin progresiones de tres términos

Valentín Ayesa · 30 de diciembre de 2026 · [Alcance, referencias y uso de IA](RESEARCH.md)

Sea $r(n)=r_3(n)$ el máximo tamaño de un subconjunto de los enteros de $[0,n)$ sin progresiones aritméticas de tres términos distintos. Tomamos $r(0)=0$.

**Teorema.** Para todo entero $d\ge 1$ se cumple

$$
104\,r(2d)\ \ge\ 123\,r(d).
$$

La idea consiste en extraer tres partes de **un mismo conjunto extremal**. Las partes pueden solaparse en el origen. Las trasladamos en progresión aritmética para que una progresión que visite las tres partes se proyecte de vuelta al conjunto inicial. Usaremos seis elecciones de las partes y cancelaremos los tamaños de las intersecciones desconocidas.

## 1. Dos reglas de intervalos

Si dos intervalos de enteros de longitudes $X,Y$ están separados por $g\ge 0$ posiciones vacías, con $g+1\ge\max(X,Y)$, ninguna progresión de tres términos puede visitar ambos y estar contenida en su unión. Un paso cruzaría el hueco y el otro estaría dentro de un solo intervalo. El primero mide al menos $g+1$ y el otro a lo sumo $\max(X,Y)-1$.

En particular, si $a\ge b\ge0$, $a\ge1$ y $c\ge2a+b-1$, podemos colocar dos conjuntos óptimos de tamaños $r(a),r(b)$ a partir de las posiciones $0,2a-1$. Así $r(c)\ge r(a)+r(b)$. Si $a=b=0$ la desigualdad vale para todo $c\ge0$.

Por otro lado, si $a+b\ge d$, se cubre el intervalo inicial por un prefijo de longitud a lo sumo $a$ y un sufijo de longitud a lo sumo $b$. Por tanto $r(d)\le r(a)+r(b)$.

## 2. Tres ventanas

Fijemos $S\subset [0,d)$ sin progresiones, de tamaño $A=r(d)$. Denotemos $R=r(2d)$. Sea $p(l)$ la media del número de puntos en $[0,l)$ para $S$ y para su reflejo $d-1-S$. Por simetría da también la media en $[d-l,d)$. Es creciente en sentido amplio, $p(l)\le r(l)$, y $p(l)+p(l')\ge A$ si $l+l'\ge d$ con ambas longitudes entre $0$ y $d$.

Sean $0\le X,Z\le d$ y $0\le W\le U\le d$ enteros. Escribamos $Y=U-W$ y $k=\lfloor d/2\rfloor$. Cortamos $S$ según la siguiente tabla y trasladamos cada corte.

| Ventana inicial | Traslación | Longitud |
|---|---:|---:|
| $[0,X)$ | $0$ | $X$ |
| $[d-U,d-W)$ | $k$ | $Y$ |
| $[d-Z,d)$ | $2k$ | $Z$ |

Los huecos consecutivos de llegada miden $g=d-U+k-X$ y $h=k+W-Z$. Supongamos que

$$
X+Z\le d,\qquad g,h\ge0,\qquad
g+1\ge\max(X,Y),\qquad h+1\ge\max(Y,Z).
$$

**Lema.** Con estas hipótesis,

$$
R\ \ge\ p(X)+p(U)-p(W)+p(Z).
$$

En efecto, los intervalos finales son disjuntos y están en $[0,2d)$ porque $2k\le d$. La regla de la sección 1 se aplica a cada pareja, incluida la exterior cuyo hueco es $g+Y+h$. No puede haber una progresión dentro de una sola parte por traslación. Si una progresión creciente visita las tres, al restar $0,k,2k$ se obtiene una progresión en $S$. Los extremos originales $a,c$ cumplen $a<X\le d-Z\le c$, así que el paso original es estrictamente positivo. La argumentación permite partes vacías. La unión final tiene a lo sumo $R$ puntos. El corte central es la diferencia entre los sufijos de longitudes $U$ y $W$. Al repetir con el reflejo y promediar, su contribución es $p(U)-p(W)$, como se quería.

## 3. Longitudes enteras

Para $0\le i\le256$ empezamos con

$$
m_i=\left\lfloor\frac{id+64}{128}\right\rfloor.
$$

Solo si $d\equiv31\pmod {64}$ disminuimos $m_{36}$ en uno y aumentamos $m_{92}$ en uno. Escribimos $F_i=r(m_i)$ y, para $i\le128$, $P_i=p(m_i)$. Así $F_{128}=A$, $F_{256}=R$ y $F_0=P_0=0$.

Aplicamos el lema con $(X,U,W,Z)=(m_x,m_u,m_w,m_z)$. La última columna indica por cuánto multiplicar $R-P_x-P_u+P_w-P_z\ge0$.

| $x$ | $u$ | $w$ | $z$ | Peso |
|---:|---:|---:|---:|---:|
| 76 | 39 | 0 | 25 | 1 |
| 77 | 38 | 0 | 26 | 1 |
| 78 | 36 | 0 | 28 | 4 |
| 80 | 32 | 0 | 32 | 20 |
| 72 | 48 | 10 | 36 | 4 |
| 51 | 89 | 38 | 51 | 1 |

Por ejemplo, para $d=128$ la cuarta fila da $R\ge P_{80}+2P_{32}$. Sus ventanas de llegada son $[0,80)$, $[160,192)$ y $[224,256)$. Los mismos puntos del sufijo pueden contarse dos veces.

## 4. Cancelación

En las tablas siguientes cada par o terna termina en su peso. Primero sumamos a las seis filas anteriores las expresiones de esta tabla.

| Expresión no negativa | Pares $(i,\text{peso})$ |
|---|---|
| $P_i+P_{128-i}-A$ | (25,1), (26,1), (28,4), (32,40), (36,8), (39,1), (48,20), (50,4), (51,1), (52,1), (56,4) |
| $F_i-P_i$ | (10,4), (48,16), (50,3), (52,1), (56,4), (92,8), (96,40), (100,4), (102,1), (103,1) |

Añadimos una vez $P_{51}-P_{50}$. Todos los términos en $P$ desaparecen salvo un múltiplo de $P_0=0$. La suma hasta aquí es

$$
31R-85A + 4F_{10}+16F_{48}+3F_{50}+F_{52}+4F_{56}
+8F_{92}+40F_{96}+4F_{100}+F_{102}+F_{103}.
$$

Finalmente usamos estas desigualdades de la sección 1.

| Expresión no negativa | Ternas $(a,b,\text{peso})$ |
|---|---|
| $F_{2a+b}-F_a-F_b$ | (10,10,2), (24,24,8), (30,25,2), (85,85,1), (92,72,8), (96,64,40), (100,56,4), (102,52,1), (103,50,3), (104,48,16) |
| $F_a+F_b-A$ | (64,64,20), (103,25,2), (104,24,16) |

Añadiendo también $F_{256}-F_{255}$ una vez, la nueva contribución es $73R-38A$ menos los diez términos intermedios en $F$ de la fórmula anterior. En total queda $104R-123A\ge0$.

## 5. Comprobación finita de todas las hipótesis

Para detallar el redondeo, escribimos $d=s+128q$, con $1\le s\le128$ y $q\ge0$. Entonces $m_i(d)=m_i(s)+iq$ y $k(d)=k(s)+64q$. El ajuste se repite en la misma clase. Cada cantidad $L$ de la lista siguiente es afín en $q$. Para cada una se verifica $L(s+128)\ge L(s)\ge0$. Esto prueba la condición para todo $d$, incluso cuando los intervalos se reducen a un punto o desaparecen.

* En general tomamos $k,d-2k$, los pares $m_i,d-m_i$ para $0\le i\le128$ y las diferencias $m_{51}-m_{50},m_{256}-m_{255}$.
* Para cada cobertura de la primera tabla de la sección 4 tomamos $m_i+m_{128-i}-d$.
* Para cada fila de la sección 3 tomamos $X,Y,Z,d-X-Z,g,h,g+1-X,g+1-Y,h+1-Y,h+1-Z$.
* Para cada separación de la sección 4 tomamos $m_b,m_a-m_b,m_{2a+b}-m_a,m_{2a+b}+1-2m_a-m_b$.
* Para cada partición tomamos $m_a,m_b,m_a+m_b-d$.

Son 382 márgenes por clase. El [verificador](verificar.py) implementa literalmente la lista en la función "margenes", el doble bucle en "geometria" y la suma formal en "identidad". Solo se usan enteros. El ajuste de dos nudos importa, pues sin él el margen $h+1-Y$ de la quinta fila de ventanas vale $-1$ en los representantes 31 y 95. La programación lineal empleada para encontrar los pesos no interviene en la demostración.



## 6. Óptimo de un sistema finito de ventanas

Este apartado es independiente de la demostración para $r_3$. Consideremos el siguiente sistema homogéneo finito con variables reales crecientes en sentido amplio $f_0,\ldots,f_{256}$ y $p_0,\ldots,p_{128}$. Fijamos $f_0=p_0=0$ y $f_{128}>0$. Las restricciones, para índices enteros no negativos dentro de los rangos, son

* $f_{a+b}\le f_a+f_b$ para todos los pares con $a+b\le256$. Además, $f_{2a+b}\ge f_a+f_b$ cuando $a\ge b$ y $2a+b\le256$.
* $p_i+p_{128-i}=f_{128}$ y $p_i-p_j\le f_{i-j}$ para $0\le j\le i\le128$.
* Para $0\le k\le64$, $0\le w<u\le128$, $y=u-w$ y $x+z\le128$, si $128+k-u-x\ge\max(x,y)$ y $k+w-z\ge\max(y,z)$, imponemos
  $f_{128+2k}\ge p_x+p_u-p_w+p_z$.

Aquí se miden las longitudes directamente en la malla y los huecos no tienen el ahorro de una posición disponible para enteros. El sistema incluye las seis ventanas con $k=64$. El mínimo de $f_{256}/f_{128}$ en este sistema es **exactamente** $123/104$. La suma de la sección 4 da la cota inferior, ya que las seis filas satisfacen incluso las condiciones indicadas aquí, como se ve sustituyendo sus índices.

Para la cota superior, la función "perfiles" de [limite.py](limite.py) especifica dos listas enteras por sus incrementos y unas correcciones. Se tiene $f_{128}=7488$ y $f_{256}=8856$. El mismo archivo comprueba las dos primeras familias por sustitución directa. Para la tercera basta, dados $k,u,w$, tomar

$$
x=\min(\lfloor(128+k-u)/2\rfloor,128+k-u-y),\qquad
z=\min(\lfloor(k+w)/2\rfloor,k+w-y).
$$

Si alguno es negativo no hay pareja admisible. En otro caso son los mayores valores permitidos por cada hueco y son compatibles porque $x+z\le64+k-y/2\le128$. Por monotonía de $p$ basta comprobar esa pareja. Las 325166 sustituciones pasan con aritmética entera.

El testigo es abstracto. No se afirma que proceda de conjuntos sin progresiones ni que persista en otras mallas. En particular, el mínimo de este sistema no es una cota superior para la mejor constante que cumple $r_3$.
