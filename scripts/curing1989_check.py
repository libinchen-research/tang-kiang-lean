from sympy import *
Paa,Pab,Pbb,Pba,X,Y,u,v,a,b,yp=symbols('Paa Pab Pbb Pba X Y u v a b yp')
# Part I (21): eliminate u=X^{a-1}Y^b, v=X^aY^{b-1} using uX=vY
sol=solve([Eq(X,1-Paa-Pab+Paa*u+Pab*v),Eq(Y,1-Pbb-Pba+Pbb*v+Pba*u)],[u,v])
cond=numer(together(sol[u]*X-sol[v]*Y))
eq21=Y**2*Paa+((1-Paa-Pab-X)*Pba-Paa*(1-Pbb-Pba)+Pab*X)*Y+Pbb*X*(1-Paa-Pab-X)-Pab*(1-Pbb-Pba)*X
print('21 ratio:',factor(cond/eq21))
print('21 at 1,1:',simplify(eq21.subs({X:1,Y:1})))
G=eq21
d22=solve(diff(G,X)+diff(G,Y)*yp,yp)[0].subs({X:1,Y:1})
print('22 diff:',simplify(d22-(Pbb+Pba+Paa*Pbb-Pab*Pba)/(Paa+Pab+Paa*Pbb-Pab*Pba)))
# (20) -> (23)
e20=Eq(1-yp,(a-1)*(Paa-Pba)+a*(Pab-Pbb)+(b*(Paa-Pba)+(b-1)*(Pab-Pbb))*yp)
y22=(Pbb+Pba+Paa*Pbb-Pab*Pba)/(Paa+Pab+Paa*Pbb-Pab*Pba)
lhs=numer(together((e20.lhs-e20.rhs).subs(yp,y22)))
D23=2*a*Pab+(a-1)*Paa+(b-1)*Pbb+(a+b-1)*Paa*Pbb-(a+b-1)*Pab*Pba
r=lhs.subs(Pab,b*Pba/a)
print('23:',factor(r), '|| target', factor((1-D23).subs(Pab,b*Pba/a)))
# Part II: M1=1 pre-gel
rr=b/a
D=D23.subs(Pab,rr*Pba)
E=(1+Paa+Pbb+Paa*Pbb-Pab*Pba).subs(Pab,rr*Pba)
F=(Paa*((1-Paa)*(1+Pbb)-Pab*(1-Pba)-Pab)).subs(Pab,rr*Pba)
I=(Pbb*((1-Pbb)*(1+Paa)-Pba*(1-Pab)-Pba)).subs(Pab,rr*Pba)
J=(Pba*((1-Pab)*(1-Pba)-Paa*Pbb)).subs(Pab,rr*Pba)
M0=(1-a*(Paa+Pab)/2-b*(Pbb+Pba)/2).subs(Pab,rr*Pba)
M1=(E*M0+F*diff(M0,Paa)+I*diff(M0,Pbb)+J*diff(M0,Pba))/(1-D)
print('M1:',simplify(M1))
H=(F*(a-1+(a+b-1)*Pbb)+I*(b-1+(a+b-1)*Paa)+2*J*(b-(a+b-1)*Pab)).subs(Pab,rr*Pba)
print('H identity:',simplify(H-(F*diff(D,Paa)+I*diff(D,Pbb)+J*diff(D,Pba))))
