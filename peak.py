import numpy as np

fs = 8000
f0 = 440
t = np.arange(0, 1.0, 1/fs)
x = np.sin(2*np.pi*f0*t)

N = len(x)
X = np.fft.rfft(x)
freqs = np.fft.rfftfreq(N, d=1/fs)
magnitude = np.abs(X)

k = np.argmax(magnitude)
f_est = freqs[k]

print("True Frequency:", f0, "Hz")
print("Estimated Frequency:", f_est, "Hz")
