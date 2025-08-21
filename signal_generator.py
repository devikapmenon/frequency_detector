import numpy as np
import matplotlib.pyplot as plt

fs = 8000
f0 = 440
duration = 1.0

t = np.arange(0, duration, 1/fs)
x = np.sin(2 * np.pi * f0 * t)

plt.plot(t[:200], x[:200])
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("Generated 440 Hz sine wave")
plt.show()
