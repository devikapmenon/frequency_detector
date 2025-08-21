"""
Frequency Detector using FFT + Quadratic Interpolation
Author: Devika Padmakumar Menon
Date: 2025-08-21

This project estimates the frequency of a sinusoidal signal
using FFT, peak detection, and quadratic interpolation.
"""

import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Step 1 – Generate Test Signal
# -----------------------------
def generate_signal(f0=440.0, fs=8000, duration=1.0):
    """Generate a sine wave with frequency f0 Hz."""
    t = np.arange(0, duration, 1/fs)
    x = np.sin(2 * np.pi * f0 * t)
    return t, x

# -----------------------------
# Step 2 – Frequency Estimation
# -----------------------------
def quadratic_interpolation(mag, k):
    """Quadratic interpolation around peak bin for better accuracy."""
    alpha = mag[k-1]
    beta  = mag[k]
    gamma = mag[k+1]
    p = 0.5 * (alpha - gamma) / (alpha - 2*beta + gamma)
    return p

def estimate_frequency(x, fs):
    """Estimate frequency of signal x using FFT + interpolation."""
    N = len(x)
    # Zero-padding for resolution
    N_fft = 4*N
    X = np.fft.fft(x * np.hanning(N), N_fft)
    mag = np.abs(X[:N_fft//2])

    # Find peak
    k = np.argmax(mag)

    # Refine peak using interpolation
    if k > 0 and k < len(mag)-1:
        p = quadratic_interpolation(mag, k)
    else:
        p = 0

    freq_est = (k + p) * fs / N_fft
    return freq_est, mag

# -----------------------------
# Step 3 – Demo
# -----------------------------
if __name__ == "__main__":
    fs = 8000
    f0 = 437.3
    duration = 1.0

    # Generate signal
    t, x = generate_signal(f0, fs, duration)

    # Estimate frequency
    freq_est, mag = estimate_frequency(x, fs)

    # Print results
    print(f"True frequency: {f0:.2f} Hz")
    print(f"Estimated frequency: {freq_est:.2f} Hz")

    # Plot spectrum
    freqs = np.linspace(0, fs/2, len(mag))
    plt.plot(freqs, mag)
    plt.title("FFT Spectrum with Estimated Peak")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.axvline(freq_est, color='r', linestyle='--', label=f"Estimate: {freq_est:.2f} Hz")
    plt.legend()
    plt.show()
