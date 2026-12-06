import sympy as sp, itertools
x,d,h=sp.symbols('x delta eta')
def charpoly(n, edges, diag=None):
    A=sp.zeros(n)
    for (i,j,w) in edges: A[i,j]=A[j,i]=w
    if diag:
        for i,v in diag.items(): A[i,i]=v
    return sp.expand((x*sp.eye(n)-A).det())
def path(n): return charpoly(n,[(i,i+1,1) for i in range(n-1)]) if n>0 else sp.Integer(1)
g={-1:sp.Integer(0),0:sp.Integer(1)}
for k in range(1,15): g[k]=sp.expand(x*g[k-1]-g[k-2])
ok=lambda a,b: sp.expand(a-b)==0
print("g_n == det(xI-A(P_n)), n=1..8:", all(ok(g[n],path(n)) for n in range(1,9)))
# (5) closed form
cf=lambda n: sum((-1)**r*sp.factorial(n-r)/(sp.factorial(r)*sp.factorial(n-2*r))*x**(n-2*r) for r in range(n//2+1))
print("(5) closed form n=1..12:", all(ok(g[n],cf(n)) for n in range(1,13)))
# (6) l=2,m=3
print("(6)/Thm1 path l=2,m=3:", ok(g[5], g[2]*g[3]-g[1]*g[2]))
cyc=lambda n: charpoly(n,[(i,(i+1)%n,1) for i in range(n)])
print("(10) cycle n=3..8:", all(ok(cyc(n), g[n]-g[n-2]-2) for n in range(3,9)))
# (12) styrene-like: ring n=6 plus chain l=2 attached
n,l=6,2
E=[(i,(i+1)%n,1) for i in range(n)]+[(0,6,1),(6,7,1)]
print("(12) ring6+chain2:", ok(charpoly(8,E), (g[n]-g[n-2]-2)*g[l]-g[n-1]*g[l-1]))
# (15) naphthalene n=m=6 (shared bond 0-5)
E=[(i,i+1,1) for i in range(9)]+[(9,0,1),(0,5,1)]  # 10-cycle 0..9 plus chord 0-5 -> two hexagons
nn,m=6,6
rhs=(g[nn+m-2]-g[nn+m-4]-2)-g[nn-2]*g[m-2]-2*g[m-2]-2*g[nn-2]
print("(15) naphthalene:", ok(charpoly(10,E), rhs))
# (24) heteroatom at chain end
n=5; E=[(i,i+1,1) for i in range(n-2)]+[(n-2,n-1,h)]
print("(24) hetero end n=5:", ok(charpoly(n,E,{n-1:d}), (x-d)*g[n-1]-h**2*g[n-2]))
# (26) hetero ring: heteroatom with two eta bonds in ring of n=6
n=6; E=[(i,i+1,1) for i in range(n-2)]+[(n-2,n-1,h),(n-1,0,h)]
print("(26) hetero ring n=6:", ok(charpoly(n,E,{n-1:d}), (x-d)*g[n-1]-2*h**2*g[n-2]-2*h**2))
