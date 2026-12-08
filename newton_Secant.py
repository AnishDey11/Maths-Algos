# NEWTON+SECANT

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
import time
x=sp.symbols('x')
expr=sp.sympify(input("Enter f(x): "))
f=sp.lambdify(x,expr,'numpy')
df=sp.lambdify(x,sp.diff(expr,x),'numpy')
x0=float(input("Enter first initial guess: "))
x1=float(input("Enter second initial guess: "))
tol=float(input("Enter tolerance: "))
N=int(input("Enter maximum iterations: "))
if tol<=0 or N<=0:
    print("Invalid input")
    exit()
def newton(x0):
    table=[]
    errors=[]
    start=time.perf_counter()
    for i in range(1,N+1):
        if abs(df(x0))<1e-12:
            break
        x2=x0-f(x0)/df(x0)
        error=abs(x2-x0)
        table.append([i,x2,f(x2),error])
        errors.append(error)
        x0=x2
        if error<tol or abs(f(x2))<tol:
            break
    return x0,table,errors,time.perf_counter()-start
def secant(x0,x1):
    table=[]
    errors=[]
    start=time.perf_counter()
    for i in range(1,N+1):
        if abs(f(x1)-f(x0))<1e-12:
            break
        x2=x1-f(x1)*(x1-x0)/(f(x1)-f(x0))
        error=abs(x2-x1)
        table.append([i,x2,f(x2),error])
        errors.append(error)
        x0,x1=x1,x2
        if error<tol or abs(f(x2))<tol:
            break
    return x1,table,errors,time.perf_counter()-start
r1,t1,e1,time1=newton(x0)
r2,t2,e2,time2=secant(x0,x1)
print("\nNEWTON-RAPHSON METHOD")
print("Iteration\t x(i)\t\t f(xi)\t\t Error")
for row in t1:
    print(f"{row[0]}\t\t{row[1]:.8f}\t{row[2]:.8e}\t{row[3]:.8e}")
print("\nSECANT METHOD")
print("Iteration\t x(i)\t\t f(xi)\t\t Error")
for row in t2:
    print(f"{row[0]}\t\t{row[1]:.8f}\t{row[2]:.8e}\t{row[3]:.8e}")
print("\nCOMPARISON")
print("Newton-Raphson Root:",r1)
print("Secant Root:",r2)
print("Newton Iterations:",len(t1))
print("Secant Iterations:",len(t2))
print("Newton Time:",time1,"seconds")
print("Secant Time:",time2,"seconds")
X=np.linspace(min(x0,x1)-1,max(x0,x1)+1,500)
plt.plot(X,f(X),label='f(x)')
plt.axhline(0,color='black')
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Function Plot")
plt.grid()
plt.legend()
plt.show()
plt.semilogy(range(1,len(e1)+1),e1,marker='o',label='Newton-Raphson')
plt.semilogy(range(1,len(e2)+1),e2,marker='s',label='Secant')
plt.xlabel("Iteration")
plt.ylabel("Error")
plt.title("Error Convergence Comparison")
plt.grid()
plt.legend()
plt.show()
