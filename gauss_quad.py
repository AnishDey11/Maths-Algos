# GAUSS-QUAD

import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
n=int(input("Enter number of points: "))
expr=input("Enter f(x): ")
a=float(input("Enter lower limit a: "))
b=float(input("Enter upper limit b: "))
x=sp.symbols('x')
f=sp.lambdify(x,sp.sympify(expr),'numpy')
nodes,weights=leggauss(n)
I1=0
for i in range(n):
    t=((b-a)*nodes[i]+(b+a))/2
    I1+=weights[i]*f(t)
I1=I1*(b-a)/2
I2=sp.integrate(sp.sympify(expr),(x,a,b))
print("Numerical Integration (Gauss Quadrature):",I1)
print("Integration using SymPy:",I2)
print("Exact Value:",float(I2))
