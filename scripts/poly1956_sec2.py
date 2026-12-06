import sympy as sp, mpmath as mp
t=sp.symbols('t'); N,r,k,km=sp.symbols("N r kappa kappa_m",positive=True)
p=sp.Function('p')(t); w=sp.Function('w')(t)
# (27)
A =lambda n: 2*N*r**(n-1)*p**(2*n-1)*(1-p)*(1-r*p)      # [P_{2n}]
B1=lambda n: N*r**(n-1)*p**(2*n-2)*(1-p)**2             # [P'_{2n-1}]  (AA ends)
B2=lambda n: N*r**(n-2)*p**(2*n-2)*(1-r*p)**2           # [P''_{2n-1}] (BB ends)
x=r*p**2
# closed-form sums over n>=1 and tails n>=m+1 (geometric in x)
def S(f,start):  # sum_{n>=start} f(n), f(n)=C*x^(n-1)-type: use ratio
    return sp.simplify(f(start)/(1-x))
SA=S(A,1); SB1=S(B1,1); SB2=S(B2,1)
dp=k*N/r*(1-p)*(1-r*p)-km*w*p
def D(e): return sp.diff(e,t).subs(sp.Derivative(p,t),dp)
ok=True
for n in range(1,5):
    e1=D(A(n)) - ( -k*A(n)*(SA+SB1+SB2) + k/2*sum(A(i)*A(n-i) for i in range(1,n))
                  + 2*k*sum(B1(i)*B2(n-i+1) for i in range(1,n+1))
                  - (2*n-1)*km*w*A(n) + 2*km*w*(S(A,n+1)+S(B1,n+1)+S(B2,n+1)) )
    e2=D(B1(n)) - ( -k*B1(n)*(SA+2*SB2) + k*sum(A(i)*B1(n-i) for i in range(1,n))
                  - (2*n-2)*km*w*B1(n) + km*w*(S(A,n)+2*S(B1,n+1)) )
    e3=D(B2(n)) - ( -k*B2(n)*(SA+2*SB1) + k*sum(A(i)*B2(n-i) for i in range(1,n))
                  - (2*n-2)*km*w*B2(n) + km*w*(S(A,n)+2*S(B2,n+1)) )
    ok&= all(sp.simplify(e)==0 for e in (e1,e2,e3))
print("(27) solves (23) for n=1..4 [ranges: conv i=1..n-1, cross i=1..n, tails beyond]:",ok)
# consistency (24): p = (2N' - (sum P_2i + 2 sum P'_{2i-1}))/(2N')  ; N'' = N/r
print("(24) p consistency:", sp.simplify((2*N-(SA+2*SB1))/(2*N)-p)==0, " q=rp:", sp.simplify((2*N/r-(SA+2*SB2))/(2*N/r)-r*p)==0)
print("AA count N':", sp.simplify(sum(0 for _ in [0])) )
# (28) water = sum(2i-1)P2i + (2i-2)(P'+P'') = 2N p : numeric check
import random
vals={N:1.3,r:0.7}
pv=0.6
def num(f,n): return float(f(n).subs({**vals}).subs(p,pv))
W=sum((2*i-1)*num(A,i)+(2*i-2)*(num(B1,i)+num(B2,i)) for i in range(1,400))
print("(28) water = 2N'p:", abs(W-2*1.3*pv)<1e-9)
# (30),(31),(32): closed system dp/dt = kN/r (1-p)(1-rp) - 2 km N p^2, b^2=2km/k
b=sp.symbols('b',positive=True); f=sp.sqrt((1-r)**2+4*r*b**2); T=sp.tanh(k*N*f/(2*r)*t)
p30=2*T/((r+1)*T+f)
ode=sp.diff(p30,t)-(k*N/r*(1-p30)*(1-r*p30)-2*(b**2*k/2)*N*p30**2)
print("(30) solves (29):", sp.simplify(ode.rewrite(sp.exp))==0, " p(0)=",p30.subs(t,0))
pe=2/((r+1)+f); print("(32) equilibrium root:", sp.simplify(sp.expand((1-pe)*(1-r*pe)*k*N/r - b**2*k*N*pe**2))==0)
# r=1, 2N'=N0 reduces (30) to (8)
N0=sp.symbols('N0',positive=True)
p8=sp.tanh(N0*b*k/2*t)/(sp.tanh(N0*b*k/2*t)+b)
print("r=1 reduces (30)->(8):", sp.simplify((p30.subs(r,1).subs(N,N0/2))-p8)==0)
# end-group ratios at equilibrium
ratio1=sp.simplify((B1(1)/B2(1)).subs(p,pe)); ratio2=sp.simplify((A(1)/B2(1)).subs(p,pe))
print("P'/P'' eq:", sp.simplify(ratio1 - r*((r-1+f)/(1-r+f))**2)==0, "  P2n/P'' eq:", sp.simplify(ratio2-2*r*(r-1+f)/((1+f)**2-r**2))==0)
# (35)-(38) constant water g: c = km g r/(k N)
c,p0=sp.symbols('c p0',positive=True); fp=sp.sqrt((r+1+c)**2-4*r); U=sp.tanh(k*N*fp/(2*r)*t)
p35=((2-(r+1+c)*p0)*U+fp*p0)/(((r+1+c)-2*r*p0)*U+fp)
ode35=sp.diff(p35,t)-(k*N/r*(1-p35)*(1-r*p35)-(c*k*N/r)*p35)
print("(35) solves (26) with water g:", sp.simplify(ode35.rewrite(sp.exp))==0, " p(0):", sp.simplify(p35.subs(t,0)))
a=sp.symbols('a',positive=True); s=sp.sqrt(a**2+4*a)
p20=2*sp.tanh(N0*k*s/4*t)/((a+2)*sp.tanh(N0*k*s/4*t)+s)
print("r=1,2N'=N0: (38)->(20):", sp.simplify((p35.subs(p0,0).subs(r,1).subs(N,N0/2).subs(c,a/2))-p20)==0)
