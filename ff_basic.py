import numpy as np
import matplotlib.pyplot as plt

fs = 8000
f0 = 440
t = np.arange(0, 1.0, 1/fs)
x = np.sin(2*np.pi*f0*t)

# FFT
N = len(x)
X = np.fft.rfft(x)
freqs = np.fft.rfftfreq(N, d=1/fs)
magnitude = np.abs(X)

plt.plot(freqs, magnitude)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.title("FFT Spectrum")
plt.show()
