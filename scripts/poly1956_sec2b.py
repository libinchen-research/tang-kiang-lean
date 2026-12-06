import sympy as sp
r,b,t,k,N0,c,a=sp.symbols('r b t kappa N0 c a',positive=True)
f=sp.sqrt((1-r)**2+4*r*b**2); pe=2/((r+1)+f)
ratio=2*r*pe*(1-pe)/(1-r*pe)            # [P_2n]/[P''_2n-1] from (27)
paper=2*r*(r-1+f)/((1+f)**2-r**2)
for vals in ({r:sp.Rational(1,2),b:sp.Rational(1,5)},{r:sp.Rational(3,4),b:sp.Rational(1,3)}):
    print("from (27):",sp.N(ratio.subs(vals)),"  paper:",sp.N(paper.subs(vals)), "  candidate 2(r-1+f)/((1+f)^2-r^2):", sp.N((2*(r-1+f)/((1+f)**2-r**2)).subs(vals)))
print("simplified:", sp.simplify(sp.radsimp(ratio - 2*(r-1+f)/((1+f)**2-r**2))))
# (38)->(20) with c=a
fp=sp.sqrt((r+1+c)**2-4*r); N=sp.symbols('N',positive=True)
p38=2*sp.tanh(k*N*fp/(2*r)*t)/((r+1+c)*sp.tanh(k*N*fp/(2*r)*t)+fp)
s=sp.sqrt(a**2+4*a); p20=2*sp.tanh(N0*k*s/4*t)/((a+2)*sp.tanh(N0*k*s/4*t)+s)
print("(38)->(20) with c=a:", sp.simplify(p38.subs(r,1).subs(N,N0/2).subs(c,a)-p20)==0)
