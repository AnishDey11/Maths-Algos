# Runge Kutta

import sympy as sp
x,y=sp.symbols('x y')
expr=input("Enter f(x,y): ")
f=sp.lambdify((x,y),sp.sympify(expr),'numpy')
x0=float(input("Enter initial value x0: "))
y0=float(input("Enter initial value y0: "))
h=float(input("Enter step size h: "))
xn=float(input("Enter final value xn: "))
print("\n x\t\t y")
while x0<=xn:
    print(f"{x0:.4f}\t\t{y0:.6f}")
    k1=h*f(x0,y0)
    k2=h*f(x0+h/2,y0+k1/2)
    y0=y0+k2
    x0=x0+h
