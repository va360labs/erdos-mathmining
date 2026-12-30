"""Recuento exacto para Erdős 614. Solo biblioteca estándar de Python >= 3.10."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, factorial, perm
import argparse

def elegir(a, b):
    return comb(a, b) if 0 <= b <= a else 0

def repartir(suma, clases):
    """Número de ternas ordenadas de defectos y suma de sus primeras coordenadas."""
    libres = clases.count(3)
    resto = suma - sum(clases)
    if resto < 0:
        return 0, 0
    if not libres:
        return (1, clases[0]) if resto == 0 else (0, 0)
    veces = comb(resto + libres - 1, libres - 1)
    extra = veces * resto // libres if clases[0] == 3 else 0
    return veces, veces * clases[0] + extra

def particiones(d):
    if d == 0:
        yield ()
    else:
        for a in particiones(d - 1):
            for i in range(max(a, default=-1) + 2):
                yield a + (i,)

@lru_cache(None)
def etiquetas(p, mu, reglas):
    """En orden (0,1) si hay dos incidencias o (1,2),(2,0),(0,1) si hay tres."""
    d = {0:0, 1:2, 3:3}[len(reglas)]
    pares = {0:(), 2:((0,1),), 3:((1,2),(2,0),(0,1))}[d]
    m = comb(p, 2)
    total = 0
    for part in particiones(d):
        ausencias = set()
        for (i,j), x in zip(pares, reglas):
            a,b = part[i],part[j]
            if x == 0 or (x in (2,4) and a == b):
                break
            if x in (1,4) and a != b:
                ausencias.add(tuple(sorted((a,b))))
        else:
            h = len(ausencias)
            total += perm(p, len(set(part))) * elegir(m-h, mu-h)
    return total

def plantillas(k,q):
    """Produce rango, vértices ordinarios usados, contiene raíz, restricciones, multiplicidad por 12."""
    yield 0,0,False,(),12
    for t in range(k,q+2):
        if t <= q and t != k+2:
            yield 1,t,False,(),6*factorial(t-1)
        if t >= k+1:
            yield 1,t-1,True,(min(3,t-k),),6*factorial(t-1)
    # Para los ciclos simples la multiplicidad anterior aún requiere elegir los vértices.
    # Para theta se requieren inyecciones, ya que las posiciones están ordenadas.
    for l in range((3*k+1)//2, q+3):
        t = l-1
        for clases in product(range(4),repeat=3):
            veces, suma_x = repartir(2*l-3*k, clases)
            if not veces:
                continue
            if t <= q and 2 not in clases:
                yield 2,t,False,(),veces
            if 0 not in clases:
                yield 2,t-1,True,clases,2*veces
            x,y,z = clases
            # Raíz interior del primer camino. Los otros dos lugares dan la misma suma.
            peso = (l-k-1)*veces-suma_x
            if x != 2 and min(y,z)>0 and peso:
                regla = 1 if 1 in (y,z) else min(y,z)
                # En un ciclo de longitud k+1 se permite la coincidencia o la no adyacencia.
                # Si el otro mide k+2, simultáneamente se exige que difieran.
                if sorted((y,z)) == [1,2]:
                    regla = 4
                yield 2,t-1,True,(regla,),3*peso

def filas(n,q,limite):
    """Genera en orden a=0,...,q las filas de coeficientes sin y con el factor (1-t)."""
    cero,uno=[1]+[0]*limite,[1]+[0]*limite
    yield cero,uno
    for a in range(1,q+1):
        anterior=cero
        cero=[n*anterior[0]]+[n*anterior[j]+uno[j-1] for j in range(1,limite+1)]
        uno=[z-a*v for z,v in zip(cero,anterior)]
        yield cero,uno

def contar(k,q,s,*,fijo=False):
    """Número de complementos con B+s aristas. Con fijo=True se prefija W."""
    if not (1<=q<=2*k-3):
        raise ValueError("Se requiere 1 <= q <= 2k-3")
    p=k+1
    n=p+q
    grupos=[Counter() for _ in range(q+1)]
    for r,u,dentro,reglas,peso in plantillas(k,q):
        grupos[u][r,dentro,reglas]+=peso
    total=0
    for a,(cero,uno) in enumerate(filas(n,q,max(0,2-s))):
        u=q-a
        for (r,dentro,reglas),peso in grupos[u].items():
            factor=comb(q,u) if r<2 else perm(q,u)
            doble=bool(u and not dentro)
            for c in range(1,min(r+1-s,a+1+int(doble))+1):
                mu=r+1-s-c
                bosques=uno[c-1]
                if doble:
                    bosques=p*u*cero[c-1]+(uno[c-2] if c>=2 else 0)
                total+=peso*factor*etiquetas(p,mu,reglas)*bosques
    z,resto=divmod(total,12)
    if resto:
        raise ArithmeticError("Sobran presentaciones")
    return z if fijo else comb(n,p)*z

def bonificacion(k,q):
    return int(q>=k)+int(q>=(3*k+1)//2-1)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("k",type=int)
    parser.add_argument("n",type=int)
    parser.add_argument("j",type=int,nargs="?",default=0,help="Aristas por encima del mínimo")
    args=parser.parse_args()
    k,n,j=args.k,args.n,args.j
    q=n-k-1
    b=bonificacion(k,q)
    if k<500 or not 1<=q<=2*k-3 or not 0<=j<=k//2+b:
        parser.error("Se requiere k >= 500, k+2 <= n <= 3k-2 y 0 <= j <= floor(k/2)+b")
    f=comb(n,2)-comb(k+1,2)-q-b
    print("Mínimo de aristas",f)
    print("Aristas consideradas",f+j)
    import sys
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    print("Grafos etiquetados",contar(k,q,b-j))
