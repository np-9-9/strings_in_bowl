import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

n = 5000

# calculating mean: E[L(n)] = sum_{t=1}^{n} 1/(2t - 1)
mean = 0
for t in range(1, n + 1):
    mean += 1 / (2 * t - 1)

# calculating variance: Var(L(n)) = sum_{k=1}^{n} 2(n-k) / (2(n-k) + 1)^2
var = 0
for k in range(1, n + 1):
    var += 2 * (n - k) / ((2 * (n - k) + 1) ** 2)

# simulation: run the string-tying process 10000 times
num_sims = 10000
loop_counts = []

for _ in range(num_sims):
    loops = 0
    for k in range(1, n + 1):
        r = n - k + 1
        if np.random.random() < 1 / (2 * r - 1):
            loops += 1
    loop_counts.append(loops)

# plotting
bins = np.arange(min(loop_counts) - 0.5, max(loop_counts) + 1.5, 1)  # centres bins on integers
x = np.linspace(min(loop_counts) - 1, max(loop_counts) + 1, 1000)
normal_curve = norm.pdf(x, mean, np.sqrt(var))

plt.hist(loop_counts, bins=bins, density=True, alpha=0.7, label='Simulation')
plt.plot(x, normal_curve, 'r-', linewidth=2, label=f'Normal($\mu$={mean:.2f}, $\sigma^2$={var:.2f})')
plt.xlabel('L(n)')
plt.ylabel('Density')
plt.title(f'Distribution of L(n) for n = {n}')
plt.legend()
plt.show()

