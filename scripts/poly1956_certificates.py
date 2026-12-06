from sympy import *
S,C,k,N,r,c,p0,f,b,a,s,N0,km,g=symbols('S C kappa N r c p0 f b a s N0 km g')
def solve_e(theta,u,v,w,z,Num,rel,relvar):
    D=w*S+z*C; Nm=u*S+v*C
    lhs=theta*((u*z-v*w)*(C**2-S**2))
    diff=expand(together(lhs-Num(Nm,D)))
    num,den=fraction(together(diff))
    q,rem=div(Poly(expand(num),relvar),Poly(rel,relvar))
    print('rem',simplify(rem.as_expr()))
    print('e =',factor(q.as_expr()/den))
# (35)
solve_e(k*N*f/(2*r),2-(r+1+c)*p0,f*p0,(r+1+c)-2*r*p0,f,
  lambda Nm,D:(k*N/r)*((D-Nm)*(D-r*Nm)-c*Nm*D), f**2-((r+1+c)**2-4*r), f)
# (30)
solve_e(k*N*f/(2*r),2,0,r+1,f,
  lambda Nm,D:(k*N/r)*(D-Nm)*(D-r*Nm)-k*b**2*N*Nm**2, f**2-((1-r)**2+4*r*b**2), f)
# (8): p=S/(S+bC), theta=k N0 b/2 ; target (k/2)N0(1-p)^2 - km*p*(N0 p), km = k b^2/2
solve_e(k*N0*b/2,1,0,1,b,
  lambda Nm,D:(k/2)*N0*(D-Nm)**2-(k*b**2/2)*N0*Nm**2, b-b, b) if False else None
D=S+b*C;Nm=S
print(expand(k*N0*b/2*((b)*(C**2-S**2)) - ((k/2)*N0*(D-Nm)**2-(k*b**2/2)*N0*Nm**2)))
# (18): theta = k N0 s/4, u=2-(2+a)p0, v=s p0, w=2+a-2p0, z=s ; target (k/2)N0[(D-Nm)^2 - a Nm D]
solve_e(k*N0*s/4,2-(2+a)*p0,s*p0,2+a-2*p0,s,
  lambda Nm,D:(k/2)*N0*((D-Nm)**2-a*Nm*D), s**2-(a**2+4*a), s)
