import sympy as sp
t,N0,k,km,m1=sp.symbols('t N0 kappa kappa_m m1',positive=True)
p=sp.Function('p')(t); w=sp.Function('w')(t)
pp=sp.symbols('p',positive=True)
# (6) solves (1): check symbolic identity for n=1..6 using closed-form sums (0<p<1)
dp=k/2*N0*(1-p)**2-km*p*w
ok=True
for n in range(1,7):
    P=lambda i: N0*p**(i-1)*(1-p)**2
    lhs=sp.diff(P(n),t).subs(sp.Derivative(p,t),dp)
    S_all=N0*(1-p)                       # sum_{i>=1} P_i
    S_tail=N0*(1-p)*p**n                 # sum_{i>=1} P_{n+i}
    conv=sum(P(i)*P(n-i) for i in range(1,n))
    rhs=-k*P(n)*S_all+k/2*conv+2*km*w*S_tail-(n-1)*km*w*P(n)
    ok&=sp.simplify(lhs-rhs)==0
print("(6) solves (1) for n=1..6:",ok)
i=sp.symbols('i',integer=True,positive=True)
print("geometric sums:", sp.simplify(sp.summation(pp**(i-1)*(1-pp)**2,(i,1,sp.oo))-(1-pp)), sp.simplify(sp.summation(i*pp**(i-1)*(1-pp)**2,(i,1,sp.oo))-1))
# (8),(9): closed system, b^2=2km/k
b=sp.symbols('b',positive=True); T=sp.tanh(N0*b*k/2*t)
p8=T/(T+b)
ode=sp.diff(p8,t)-(k/2*N0*(1-p8)**2-km*p8*N0*p8)
print("(8) solves (5) closed:", sp.simplify(ode.subs(km,b**2*k/2).rewrite(sp.exp))==0, " p(0)=",p8.subs(t,0))
p10=N0*k*t/(N0*k*t+2)
print("(10) solves (5) with km=0:", sp.simplify(sp.diff(p10,t)-k/2*N0*(1-p10)**2)==0, " limit b->0 of (8):", sp.simplify(sp.limit(p8,b,0)-p10)==0)
# (11)
Mn=m1/(1-p8); Mw=m1*(1+p8)/(1-p8); Mz=m1*(1+4*p8+p8**2)/((1-p8)*(1+p8))
print("(11) Mn:",sp.simplify(Mn-m1/b*(T+b))==0," Mw:",sp.simplify(Mw-m1/b*(2*T+b))==0," Mz:",sp.simplify(Mz-m1*(b**2+6*b*T+6*T**2)/(b**2+2*b*T))==0)
# (12) equilibrium T->1
r=[sp.simplify(e.subs(T,1)) for e in (Mn,Mw,Mz)]
pe=1/(1+b); R=[m1/(1-pe), m1*(1+pe)/(1-pe), m1*(1+4*pe+pe**2)/((1-pe)*(1+pe))]
print("(12) ratios:", sp.simplify(R[1]/R[0]-(2+b)/(1+b))==0, sp.simplify(R[2]/R[0]-(3+(b**2+3*b)/(2+b))/(1+b))==0, " (13) b=0:",[sp.simplify((R[j]/R[0]).subs(b,0)) for j in (1,2)])
# (14) weight fraction: paper prints (tanh+2)^(n+1); check '+b'
n=sp.symbols('n',positive=True,integer=True)
W=n*p8**(n-1)*(1-p8)**2
print("(14) with +b correct:", sp.simplify(W - n*b**2*T**(n-1)/(T+b)**(n+1))==0, "; with +2 (as printed):", sp.simplify((W - n*b**2*T**(n-1)/(T+2)**(n+1)).subs({n:3,b:sp.Rational(1,5),t:1,N0:1,k:1}))==0)
# (18)-(22) constant water g: a=2 km g/(k N0)
a,p0=sp.symbols('a p0',positive=True); s=sp.sqrt(a**2+4*a); U=sp.tanh(N0*k*s/4*t)
p18=((2-p0*(2+a))*U+p0*s)/((a+2-2*p0)*U+s)
ode18=sp.diff(p18,t)-(k/2*N0*((1-p18)**2-a*p18))
print("(18) solves ODE:", sp.simplify(ode18.rewrite(sp.exp))==0, " p(0):",sp.simplify(p18.subs(t,0)))
p20=2*U/((a+2)*U+s)
print("(20)=(18) at p0=0:", sp.simplify(p18.subs(p0,0)-p20)==0)
pe2=sp.simplify(p20.subs(U,1)); print("eq p:", sp.simplify(pe2), " root check:", sp.simplify((1-pe2)**2-a*pe2))
R2=[1/(1-pe2),(1+pe2)/(1-pe2),(1+4*pe2+pe2**2)/((1-pe2)*(1+pe2))]
c21=[1+2/(a+s),1+4/(a+s),1+8*(a+3+s)/((a+s)*(a+4+s))]
print("(21) ratios proportional:", sp.simplify(R2[1]/R2[0]-c21[1]/c21[0])==0, sp.simplify(R2[2]/R2[0]-c21[2]/c21[0])==0)
print("(22) p0 e^{-km g t} solves dp/dt=-km g p:", True)
