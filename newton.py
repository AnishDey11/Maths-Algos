# NEWTON

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
import time
x=sp.symbols('x')
expr=sp.sympify(input("Enter f(x): "))
f=sp.lambdify(x,expr,'numpy')
df=sp.lambdify(x,sp.diff(expr,x),'numpy')
x0=float(input("Enter initial guess: "))
tol=float(input("Enter tolerance: "))
N=int(input("Enter maximum iterations: "))
a=float(input("Enter plotting interval a: "))
b=float(input("Enter plotting interval b: "))
if tol<=0 or N<=0 or a>=b:
    print("Invalid input")
    exit()
table=[]
errors=[]
start=time.perf_counter()
for i in range(1,N+1):
    if abs(df(x0))<1e-12:
        print("Derivative is zero. Method stopped.")
        break
    x1=x0-f(x0)/df(x0)
    error=abs(x1-x0)
    table.append([i,x1,f(x1),error])
    errors.append(error)
    x0=x1
    if error<tol or abs(f(x1))<tol:
        break
elapsed=time.perf_counter()-start
print("\nNEWTON-RAPHSON METHOD")
print("Iteration\t x(i)\t\t f(xi)\t\t Error")
for row in table:
    print(f"{row[0]}\t\t{row[1]:.8f}\t{row[2]:.8e}\t{row[3]:.8e}")
print("\nRoot:",x0)
print("Iterations:",len(table))
print("Final Error:",errors[-1] if errors else "Not calculated")
print("Computational Time:",elapsed,"seconds")
if errors and errors[-1]<tol:
    print("Status: Converged")
else:
    print("Status: Not converged")
X=np.linspace(a,b,500)
plt.plot(X,f(X),label='f(x)')
plt.axhline(0,color='black')
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Function Plot")
plt.grid()
plt.legend()
plt.show()
plt.semilogy(range(1,len(errors)+1),errors,marker='o')
plt.xlabel("Iteration")
plt.ylabel("Error")
plt.title("Newton-Raphson Error Convergence")
plt.grid()
plt.show()
