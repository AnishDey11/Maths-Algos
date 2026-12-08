# Factorial comparison

import matplotlib.pyplot as plt
import math
n = list(range(1, 11))
fact = [math.factorial(i) for i in n]
plt.bar(n, fact, color='skyblue', edgecolor='black')
plt.title('Factorial of n (n = 1 to 10)')
plt.xlabel('n')
plt.ylabel('n!')
plt.xticks(n)
for i, v in zip(n, fact):
    plt.text(i, v, str(v), ha='center', va='bottom', fontsize=8)
plt.show()