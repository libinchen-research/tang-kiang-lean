import sympy as sp
x,c,z=sp.symbols('x c zeta')
g={-1:0,0:sp.Integer(1)}
for k in range(1,12): g[k]=sp.expand(x*g[k-1]-g[k-2])
ok=True
for n in range(4,10):
  for s in (1,-1):   # s=+1 对旋, s=-1 顺旋
    A=sp.zeros(n)
    for k in range(n-1): A[k,k+1]=A[k+1,k]=1
    A[0,1]=A[1,0]=c; A[n-2,n-1]=A[n-1,n-2]=c
    A[0,n-1]=A[n-1,0]=s*z*(1-c)
    P=sp.expand((x*sp.eye(n)-A).det())
    rhs=x**2*g[n-2]-z**2*(1-c)**2*g[n-2]-2*c**2*x*g[n-3]+c**4*g[n-4]-s*2*z*c**2*(1-c)
    ok&= sp.expand(P-rhs)==0
print("1975 eq.(5), n=4..9, both signs:",ok)
