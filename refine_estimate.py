import numpy as np

fs = 8000
f0 = 437.3
t = np.arange(0, 1.0, 1/fs)
x = np.sin(2*np.pi*f0*t)

x = x * np.hanning(len(x))

Nfft = 32768
X = np.fft.rfft(x, n=Nfft)
freqs = np.fft.rfftfreq(Nfft, d=1/fs)
magnitude = np.abs(X)

k = np.argmax(magnitude)
f_est = freqs[k]

print("True:", f0, "Estimated:", f_est)
