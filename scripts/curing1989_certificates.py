from sympy import *
Paa,Pab,Pbb,Pba,X,Y,u,v,a,b,yp=symbols('Paa Pab Pbb Pba X Y u v a b yp')
e1=X-(1-Paa-Pab+Paa*u+Pab*v); e2=Y-(1-Pbb-Pba+Pbb*v+Pba*u); e3=u*X-v*Y
eq21=Y**2*Paa+((1-Paa-Pab-X)*Pba-Paa*(1-Pbb-Pba)+Pab*X)*Y+Pbb*X*(1-Paa-Pab-X)-Pab*(1-Pbb-Pba)*X
cs=symbols('c0:30')
mons=[1,X,Y,u,v]
al=sum(cs[i]*m for i,m in enumerate(mons)); be=sum(cs[5+i]*m for i,m in enumerate(mons)); ga=cs[10]
expr=expand(eq21-(al*e1+be*e2+ga*e3))
sol=solve(Poly(expr,X,Y,u,v).coeffs(),cs[:11],dict=True)
print(sol)
# (23)
A=(a-1)*(Paa-Pba)+a*(Pab-Pbb); B=b*(Paa-Pba)+(b-1)*(Pab-Pbb)
num=Pbb+Pba+Paa*Pbb-Pab*Pba; den=Paa+Pab+Paa*Pbb-Pab*Pba
D=2*a*Pab+(a-1)*Paa+(b-1)*Pbb+(a+b-1)*Paa*Pbb-(a+b-1)*Pab*Pba
lhs=expand(den-num-A*den-B*num); tgt=expand((Paa+Pab-Pbb-Pba)*(1-D))
q,r=div(Poly(lhs-tgt,Pab),Poly(a*Pab-b*Pba,Pab))
print('rem',simplify(r.as_expr())); print('coef',factor(q.as_expr()))
