# Bisection Method
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import time
x=sp.symbols('x')
expr=sp.sympify(input("Enter f(x): "))
f=sp.lambdify(x,expr,'numpy')
a=float(input("Enter lower limit a: "))
b=float(input("Enter upper limit b: "))
tol=float(input("Enter tolerance: "))
N=int(input("Enter maximum iterations: "))
if tol<=0 or N<=0 or a>=b or f(a)*f(b)>0:
    print("Invalid input or root not bracketed")
    exit()
def bisection(a,b):
    table=[]
    errors=[]
    prev=None
    start=time.perf_counter()
    for i in range(1,N+1):
        c=(a+b)/2
        error=abs(c-prev) if prev is not None else abs(b-a)
        errors.append(error)
        table.append([i,a,b,c,error])
        if abs(f(c))<tol or error<tol:
            break
        if f(a)*f(c)<0:
            b=c
        else:
            a=c
        prev=c
    elapsed=time.perf_counter()-start
    return c,table,errors,elapsed
def regula_falsi(a,b):
    table=[]
    errors=[]
    prev=None
    start=time.perf_counter()
    for i in range(1,N+1):
        c=(a*f(b)-b*f(a))/(f(b)-f(a))
        error=abs(c-prev) if prev is not None else abs(b-a)
        errors.append(error)
        table.append([i,a,b,c,error])
        if abs(f(c))<tol or error<tol:
            break
        if f(a)*f(c)<0:
            b=c
        else:
            a=c
        prev=c
    elapsed=time.perf_counter()-start
    return c,table,errors,elapsed
r1,t1,e1,time1=bisection(a,b)
r2,t2,e2,time2=regula_falsi(a,b)
print("\nBISECTION METHOD")
print("Iteration\t a\t\t b\t\t Root\t\t Error")
for row in t1:
    print(f"{row[0]}\t\t{row[1]:.6f}\t{row[2]:.6f}\t{row[3]:.6f}\t{row[4]:.6e}")
print("\nREGULA FALSI METHOD")
print("Iteration\t a\t\t b\t\t Root\t\t Error")
for row in t2:
    print(f"{row[0]}\t\t{row[1]:.6f}\t{row[2]:.6f}\t{row[3]:.6f}\t{row[4]:.6e}")
print("\nCOMPARISON")
print("Bisection Root:",r1)
print("Regula Falsi Root:",r2)
print("Bisection Iterations:",len(t1))
print("Regula Falsi Iterations:",len(t2))
print("Bisection Time:",time1,"seconds")
print("Regula Falsi Time:",time2,"seconds")
plt.figure()
X=np.linspace(a,b,500)
plt.plot(X,f(X),label='f(x)')
plt.axhline(0,color='black')
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Nonlinear Function")
plt.grid()
plt.legend()
plt.show()
plt.figure()
plt.semilogy(range(1,len(e1)+1),e1,marker='o',label='Bisection')
plt.semilogy(range(1,len(e2)+1),e2,marker='s',label='Regula Falsi')
plt.xlabel("Iteration")
plt.ylabel("Error")
plt.title("Error Convergence Comparison")
plt.grid()
plt.legend()
plt.show()
