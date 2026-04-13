import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
n_values = [10, 50, 200, 500]

for ax, n in zip(axes.flatten(), n_values):
    # calculate mean and variance
    mean = sum(1 / (2 * t - 1) for t in range(1, n + 1))
    var = sum(2 * (n - k) / ((2 * (n - k) + 1) ** 2) for k in range(1, n + 1))

    # simulate
    num_sims = 10000
    loop_counts = []
    for _ in range(num_sims):
        loops = 0
        for k in range(1, n + 1):
            r = n - k + 1
            if np.random.random() < 1 / (2 * r - 1):
                loops += 1
        loop_counts.append(loops)

    # plot
    bins = np.arange(min(loop_counts) - 0.5, max(loop_counts) + 1.5, 1)
    x = np.linspace(min(loop_counts) - 1, max(loop_counts) + 1, 1000)
    normal_curve = norm.pdf(x, mean, np.sqrt(var))

    ax.hist(loop_counts, bins=bins, density=True, alpha=0.7, label='Simulation')
    ax.plot(x, normal_curve, 'r-', linewidth=2, label=f'Normal($\mu$={mean:.2f}, $\sigma^2$={var:.2f})')
    ax.set_xlabel('L(n)')
    ax.set_ylabel('Density')
    ax.set_title(f'n = {n}')
    ax.legend(fontsize=8)

plt.suptitle('Distribution of L(n) for Different n', fontsize=14)
plt.tight_layout()
plt.show()