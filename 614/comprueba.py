"""Verificación combinatoria independiente, ajena a la demostración general.
uv run --no-project --python 3.12 --with igraph==1.0.0 --with networkx==3.7 python comprueba.py
"""
from itertools import combinations, product
from math import comb, factorial
from functools import lru_cache
import igraph as ig
import networkx as nx
from cuenta import contar

def canonico(h):
    orden=h.canonical_permutation()
    a=h.get_adjacency()
    return tuple((i,j) for i in range(len(orden)) for j in range(i)
                 if a[orden[i],orden[j]])

@lru_cache(None)
def conectado(k,q,r):
    """Desde los árboles libres, añadir r aristas sin ciclos de longitud inferior a k."""
    if r==0:
        return [tuple(t.edges) for t in nx.nonisomorphic_trees(q+1)]
    familias=set()
    for edges in conectado(k,q,r-1):
        h=ig.Graph(q+1,list(edges))
        d=h.distances()
        for u,v in combinations(range(q+1),2):
            if d[u][v]>=k-1:
                familias.add(canonico(ig.Graph(q+1,list(edges)+[(u,v)])))
    return sorted(familias)

def candidatos(k,q,r,c):
    if c==1:
        return conectado(k,q,r)
    familias=set()
    for edges in candidatos(k,q,r,c-1):
        h=ig.Graph(q+1,list(edges))
        for i in h.bridges():
            g=h.copy()
            g.delete_edges(i)
            familias.add(canonico(g))
    return sorted(familias)

def cuenta_levantamientos(k,h,z,mu):
    """Expandir z en un conjunto de k+1 vértices al que se han quitado cero o una aristas.
    Probar directamente todas las selecciones de k+2 vértices que podrían ser buenas.
    """
    assert mu in (0,1)
    p=k+1
    q=h.vcount()-1
    vecinos=h.neighbors(z)
    nro={u:i for i,u in enumerate(vecinos)}
    fuera=[u for u in range(q+1) if u!=z]
    # Una elección exterior solo puede funcionar si a cada vértice le falta
    # a lo sumo un vecino, y ese vecino potencial se encuentra en el núcleo.
    filas=[]
    for tam in range(1,min(q,p+1)+1):
        for exterior in combinations(fuera,tam):
            bolsillos=[]
            for u in exterior:
                d=sum(v in exterior for v in h.neighbors(u))
                if d>=2:
                    continue
                if d==0 or u not in nro:
                    break
                bolsillos.append(nro[u])
            else:
                necesarios=p+1-tam
                if necesarios==0:
                    if not bolsillos:
                        return 0
                    continue
                tocados=[nro[u] for u in exterior if u in nro]
                filas.append((necesarios,bolsillos,tocados))
    def sirve(et):
        for tam,obligados,tocados in filas:
            fijos={et[i] for i in obligados}
            if len(fijos)>tam:
                continue
            if tam>=3+mu:
                return False
            enlaces=[et[i] for i in tocados]
            if tam==1 and len(enlaces)<2:
                continue
            if tam==2 and len(set(enlaces))<2:
                continue
            for extra in combinations(set(range(p))-fijos,tam-len(fijos)):
                w=fijos.union(extra)
                if all(tam-1+enlaces.count(u)-int(mu==1 and u<2 and 1-u in w)>=2 for u in w):
                    return False
        return True
    return comb(comb(p,2),mu)*sum(map(sirve,product(range(p),repeat=len(vecinos))))

def recuento(k,q,s):
    acumulado=0
    for r in range(3):
        for mu in range(r-s+1):
            c=r+1-s-mu
            for edges in candidatos(k,q,r,c):
                g=ig.Graph(q+1,list(edges))
                peso=sum(cuenta_levantamientos(k,g,z,mu) for z in range(q+1))
                # Primero fijamos la imagen de z, luego se etiquetan los q vértices restantes.
                cociente,resto=divmod(peso*factorial(q),g.count_automorphisms())
                assert resto==0
                acumulado+=cociente
    return acumulado

if __name__=="__main__":
    for k,q,s,esperado in [(5,5,1,720),(5,6,1,62640),(6,6,1,5040),(6,7,1,599760)]:
        assert contar(k,q,s,fijo=True)==esperado
    for k,q,s in [(7,10,2),(7,10,1),(7,11,2),(7,11,1),(8,11,2)]:
        directo=recuento(k,q,s)
        formula=contar(k,q,s,fijo=True)
        print(k,q,s,directo,formula,flush=True)
        assert directo==formula
    print("Las verificaciones coinciden.")
