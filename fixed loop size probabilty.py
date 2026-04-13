import numpy as np 
import matplotlib.pyplot as plt
from math import factorial

def p_fixed_loop_size(n,s) : 
    p = 4**(s-1)*((factorial(n - 1))**2)*(factorial(2*n - 2*s)) / (((factorial(n - s))**2)*(factorial(2*n -1)))

    return p 

# print(p_fixed_loop_size(2, 2))
# print(p_fixed_loop_size(3, 1))
# print(p_fixed_loop_size(3, 2))
# print(p_fixed_loop_size(3, 3))

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
n_values = [10, 50, 200, 500]

for ax, n in zip(axes.flatten(), n_values):
    s_values = range(1, n + 1)
    probs = [p_fixed_loop_size(n, s) for s in s_values]
    
    ax.plot(s_values, probs)
    ax.set_xlabel('s')
    ax.set_ylabel('P(size = s)')
    ax.set_title(f'n = {n}')

plt.suptitle('Loop Size Distribution for Different n', fontsize=14)
plt.tight_layout()
plt.show()