# MEAN, SD, HISTO

import numpy as np
import matplotlib.pyplot as plt
samples = np.random.normal(loc=0, scale=1, size=1000)
sample_mean = np.mean(samples)
sample_std  = np.std(samples)
print("Sample Mean =", sample_mean)
print("Sample Standard Deviation =", sample_std)
plt.hist(samples, bins=30, color='orange', edgecolor='black')
plt.title('Histogram of 1000 Normal Samples (mean=0, std=1)')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.axvline(sample_mean, color='red', linestyle='--',
            label=f'Mean = {sample_mean:.2f}')
plt.legend()
plt.show()