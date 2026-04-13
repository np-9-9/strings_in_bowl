import numpy as np
import matplotlib.pyplot as plt
from math import factorial

n = 10

P_10 = (4**9)*(factorial(9)**2) / (factorial(19))

def sim_p(n, num_sims):
    count = 0
    for _ in range(num_sims): 
        loops = 0
        for k in range(1, n + 1):
            r = n - k + 1
            if np.random.random() < 1 / (2 * r - 1):
                loops += 1
        if loops == 1:
                count += 1
    return count / num_sims

print(P_10)

p_ten = sim_p(10, 10000)
print(p_ten)
