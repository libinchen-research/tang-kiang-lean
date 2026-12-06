import sympy as sp, random, itertools
x=sp.symbols('x')
def phi(A,S):
    S=sorted(S)
    if not S: return sp.Integer(1)
    M=sp.Matrix(len(S),len(S),lambda a,b:(x if a==b else 0)-A[S[a]][S[b]])
    return sp.expand(M.det())
def pathSum(A,S,a,b):
    # sum over simple paths a -> ... -> b inside S of prod A(p_i,p_{i+1}) * phi(S minus path)
    if a not in S: return 0
    T=S-{a}; tot=0
    for j in T:
        if A[a][j]==0: continue
        tot+=A[a][j]*(phi(A,T-{b}) if j==b else pathSum(A,T,j,b))
    return sp.expand(tot)
def thm2_rhs(A,u,v):
    n=len(A); V=set(range(n))
    Ac=[row[:] for row in A]; Ac[u][v]=Ac[v][u]=0
    return sp.expand(phi(Ac,V)-A[u][v]**2*phi(A,V-{u,v})-2*A[u][v]*pathSum(Ac,V,v,u))
random.seed(1); ok=True
for trial in range(40):
    n=random.randint(2,7)
    A=[[0]*n for _ in range(n)]
    for i in range(n):
        A[i][i]=random.choice([0,0,1,-2])
        for j in range(i+1,n):
            if random.random()<0.55: A[i][j]=A[j][i]=random.choice([1,2,-1,3])
    u,v=random.sample(range(n),2)
    if A[u][v]==0: A[u][v]=A[v][u]=1
    ok&= sp.expand(phi(A,set(range(n)))-thm2_rhs(A,u,v))==0
print("random weighted symmetric graphs (40):",ok)
# paper (16): three fused rings sanity via naphthalene (15) n=m=6 cut shared bond 0-5
E=[(i,i+1) for i in range(9)]+[(9,0),(0,5)]
A=[[0]*10 for _ in range(10)]
for i,j in E: A[i][j]=A[j][i]=1
print("naphthalene shared bond:", sp.expand(phi(A,set(range(10)))-thm2_rhs(A,0,5))==0)
