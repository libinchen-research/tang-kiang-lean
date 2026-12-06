from sympy import *
pA,pB,qA,qB=symbols('pA pB qA qB')  # q = sol extents p'
w=(1-pA)/(1-qA); z=(1-pB)/(1-qB)
sol=solve([Eq(w,1-pA+pA*z**2),Eq(z,1-pB+pB*w)],[pA,pB],dict=True)
for s in sol: print({k:factor(v) for k,v in s.items()})
P48=(1-2*qA*qB+qB**2*qA**2)/(1-2*qA*qB+qB**2*qA)
P49=(1-2*qA*qB+qB**2*qA)/(1-qA*qB)
print('printed48',factor(P48),' printed49',factor(P49))
for s in sol:
  if s[pA]!=0:
    SA=factor((w**2).subs(s)); SB=factor((z**3).subs(s)); print('SA',SA,'SB',SB)
