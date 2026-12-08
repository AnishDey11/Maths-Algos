# Real root

import numpy as np
import matplotlib.pyplot as plt
def f(x):
    return x**3 - 6*x**2 + 11*x - 6
x = np.linspace(-1, 5, 400)
y = f(x)
roots = [1, 2, 3]
plt.plot(x, y, 'b-', label='y = x³ - 6x² + 11x - 6')
plt.axhline(0, color='black', linewidth=0.8)     
plt.axvline(0, color='black', linewidth=0.8)     
markers = ['o', 's', '^']
colors  = ['red', 'green', 'purple']
for r, m, c in zip(roots, markers, colors):
    plt.plot(r, 0, marker=m, color=c, markersize=10, label=f'Root x={r}')
plt.title('Cubic Function and its Real Roots')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()
plt.show()