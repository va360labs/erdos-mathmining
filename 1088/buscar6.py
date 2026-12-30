"""Reconstrucción opcional del certificado del problema 1088 para seis puntos.

Se necesita NumPy. Ejecutar python buscar6.py > candidato.json y después
python verificar6.py candidato.json. Los cálculos de coma flotante guían
la búsqueda. Solo el verificador con enteros decide si el resultado sirve.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
import json
from math import gcd, lcm
import sys
import numpy as np


def informar(*args):
    print(*args, file=sys.stderr)


@lru_cache(None)
def resultant(p):
    terms = Counter()
    z=(0,)*p
    def add(a,i):
        return tuple(v + (j==i) for j,v in enumerate(a,1))
    def visit(i,cols,sign,x,y):
        if i==2*p:
            terms[x,y]+=sign
            return
        for j in range(p+1):
            k=j+i%p
            if (cols >> k) & 1: continue
            s=sign*(-1)**((cols>>(k+1)).bit_count()+j)
            visit(i+1,cols | (1<<k),s,add(x,j) if i<p else x,y if i<p else add(y,j))
    visit(0,0,1,z,z)
    return {k:v for k,v in terms.items() if v}

def deg(x):
    return sum(i*a for i,a in enumerate(x,1))

@lru_cache(None)
def basis(d,p):
    if d<0: return []
    if not p: return [()] if d==0 else []
    return [t+(k,) for k in range(d//p+1) for t in basis(d-k*p,p-1)]

def joint(x,y):
    return tuple(a+b for a,b in zip(x,y))

def columns(p,d):
    B=basis(d,p)
    bi={x:i for i,x in enumerate(B)}
    n=len(B)
    for k in range(p*p-d,p*p//2+1):
        m=[(x,y,t) for (x,y),t in resultant(p).items() if deg(x)==k]
        for x0 in basis(d-k,p):
            for y0 in basis(d+k-p*p,p):
                col=Counter()
                for x,y,t in m:
                    i,j=sorted([bi[joint(x,x0)],bi[joint(y,y0)]])
                    col[(j,i)]+=t
                yield (k,x0,y0),{k:v for k,v in col.items() if v}

def combinations(P,x):
    return {i: w*x for i,w in P.items()}
def add(P,Q,x):
    for i,w in Q.items():
        P[i]=P.get(i,0)+w*x
        if not P[i]:del P[i]
def clear(C,zero):
    reduced={}
    for col,cof in C:
        col=col.copy();cof=cof.copy()
        while col:
            key=min((ij for ij in col if ij[0] in zero or ij[1] in zero),default=None,key=lambda ij:(ij[1],ij[0]))
            if key is None:
                yield col,cof
                break
            x=F(col[key])
            if key not in reduced:
                reduced[key]=combinations(col,1/x),combinations(cof,1/x)
                break
            A,B=reduced[key]
            add(col,A,-x);add(cof,B,-x)
def convert(p,d,first):
    n=len(basis(d,p))
    C=[(c,{i:F(1)}) for i,(ident,c) in enumerate(columns(p,d))]
    zero=set(range(first))
    for j in range(20):
        C=list(clear(C,zero))
        new=set(range(n)).difference(i for c,_ in C for i,l in c if i==l)
        informar("Iteración",j,len(C),len(new))
        if new==zero:break
        zero=new
    inds=sorted(set(range(n)).difference(zero))
    informar("Soporte",inds)
    m=len(inds)
    H=np.zeros((m,m,len(C)))
    for k,(A,g) in enumerate(C):
        for (i,j),v in A.items():
            r,s=inds.index(i),inds.index(j)
            H[r,s,k]+=v/2;H[s,r,k]+=v/2
    return C,H,inds

def prune(C):
    E={}
    for col,cof in sorted(C,key=lambda z:(len(z[0]),len(z[1]))):
        col=col.copy();cof=cof.copy()
        while col:
            key=min(col,key=lambda ij:(ij[1],ij[0]))
            x=F(col[key])
            if key not in E:
                E[key]=combinations(col,1/x),combinations(cof,1/x)
                break
            A,B=E[key]
            add(col,A,-x);add(cof,B,-x)
    D={}
    for key in reversed(sorted(E,key=lambda ij:(ij[1],ij[0]))):
        A,B=E[key]
        for k in list(A):
            if k in D:
                x=A[k]
                add(A,D[k][0],-x);add(B,D[k][1],-x)
        D[key]=(A,B)
    return list(D.values())
def build(C,inds):
    m=len(inds)
    H=np.zeros((m,m,len(C)))
    for k,(A,g) in enumerate(C):
        for (i,j),v in A.items():
            r,s=inds.index(i),inds.index(j)
            H[r,s,k]+=v/2;H[s,r,k]+=v/2
    return H

def maxdet(H):
    n=len(H)
    U,s,V=np.linalg.svd(H.reshape(n*n,-1),full_matrices=False)
    A=U.reshape(n,n,-1).transpose(2,0,1)
    x=np.zeros(len(A))
    I=np.eye(n)
    for k in range(90):
        T=np.einsum("i,ijk->jk",x,A)
        b=np.linalg.eigvalsh(T)
        if b[0]>0: return V.T@(x/s)
        S=I+T
        W=np.linalg.inv(np.linalg.cholesky(S))
        X=(W@A@W.T).reshape(len(A),-1)
        g=X@I.ravel()
        if k%10==0:informar(k,g@g,b[[0,-1]])
        if np.linalg.norm(g)<1e-8: return
        step=np.linalg.lstsq(X.T,I.ravel(),rcond=None)[0]
        M=(step@X).reshape(n,n)
        lam=np.linalg.eigvalsh(M)
        r=1
        while r>1e-10 and (lam[0]*r<=-1 or sum(np.log(1+r*lam))<0.25*r*(g@step)):r/=2
        x+=r*step
    return None

def face(C,v):
    E={}
    for col,cof in sorted(C,key=lambda z:(len(z[0]),len(z[1]))):
        col=col.copy();cof=cof.copy()
        vec={}
        for (i,j),q in col.items():
            if j in v:add(vec,{i:v[j]},q)
            if i in v:add(vec,{j:v[i]},q)
        assert not sum(v.get(i,0)*x for i,x in vec.items())
        while vec:
            key=min(vec)
            x=F(vec[key])
            if key not in E:
                E[key]=[combinations(z,1/x) for z in [vec,col,cof]]
                break
            for z,p in zip([vec,col,cof],E[key]):add(z,p,-x)
        else:
            if col:yield col,cof
def certificate(C,inds):
    H=build(C,inds)
    x=maxdet(H)
    if x is None:return
    informar("Autovalores",np.linalg.eigvalsh(H@x))
    norm=max(abs(x))
    for k in range(4,17):
        X=[round(float(t)/norm*10**k) for t in x]
        M=H@X
        if np.linalg.eigvalsh(M)[0]>0.5:
            informar("Cifras",k)
            break
    else: raise ValueError()
    beta={}
    for z,(_,coef) in zip(X,C):
        if z:add(beta,coef,z)
    den=lcm(*(a.denominator for a in beta.values()))
    beta={k:int(v*den) for k,v in beta.items()}
    g=gcd(*beta.values())
    beta={k:v//g for k,v in beta.items()}
    informar("Tamaño",len(beta),len(str(max(abs(v) for v in beta.values()))))
    return beta


if __name__ == "__main__":
    # El orden de basis(15,4) fija los índices del vector nulo.
    C, _, inds = convert(4, 15, 27)
    labels = basis(15, 4)
    v = {labels.index(k): a for k, a in
         [((5, 0, 2, 1), 2), ((5, 1, 0, 2), 1), ((4, 0, 1, 2), 1)]}
    C = prune(list(face(C, v)))
    pivot = labels.index((5, 0, 2, 1))
    inds.remove(pivot)
    small = [({(i, j): w for (i, j), w in c.items() if pivot not in (i, j)}, g)
             for c, g in C]
    beta = certificate(small, inds)
    if beta is None:
        raise ArithmeticError("No se encontró una matriz definida positiva")
    cols = list(columns(4, 15))
    json.dump([list(cols[i][0]) + [q] for i, q in sorted(beta.items())], sys.stdout)
    print()
