import numpy as np
import matplotlib.pyplot as plt

n = 500
E_L_m = []
running_sum = 0

for m in range(1, n + 1):
    k = m
    running_sum += 1 / (2 * (n - k) + 1)
    E_L_m.append(running_sum)

plt.plot(range(1, n + 1), E_L_m)
plt.xlabel('m (step number)')
plt.ylabel('E[L(m)]')
plt.title(f'Expected Number of Loops After m Steps (n = {n})')
plt.show()