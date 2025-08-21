Frequency Detector using FFT + Quadratic Interpolation

This project demonstrates how to estimate the frequency of a sinusoidal signal using FFT (Fast Fourier Transform) and quadratic interpolation for sub-bin accuracy.
It simulates an embedded DSP application where precise frequency estimation is critical in audio, vibration sensing, and signal processing systems.

Features

Signal generation of test tones (e.g., 440 Hz, 1000 Hz).
FFT-based spectral analysis with windowing (Hanning).
Peak bin detection for frequency estimation.
Quadratic interpolation for sub-bin precision.
Visualization of the FFT spectrum with the detected frequency peak.

Concepts Used

Discrete Fourier Transform (DFT) – implemented via FFT.
Spectral Leakage Reduction – applying a Hanning window.
Zero Padding – improving FFT resolution.
Quadratic Interpolation – refining the peak bin for accuracy beyond FFT resolution.
Signal Processing for Embedded Systems – simulating how ADI processors (e.g., SHARC, SigmaDSP) estimate tone frequencies.

How to Run

Clone this repo:
git clone https://github.com/<your-username>/frequency-detector.git
cd frequency-detector
Install requirements:
pip install -r requirements.txt
Run the detector:
python frequency_detector.py

Example Output
Console:
True frequency: 437.30 Hz
Estimated frequency: 437.20 Hz


FFT Spectrum Plot:
(A red dashed line shows the detected frequency peak)

Repository Structure
frequency-detector/
│
├── frequency_detector.py   # Main project code
├── examples/
│   ├── spectrum_example.png # Example output plot
│   └── test_signals.wav     # Optional sample signals
├── README.md                # Project documentation
└── requirements.txt         # Dependencies

Applications

Audio Processing – pitch detection, music signal analysis.
Condition Monitoring – vibration frequency tracking in motors.
Telecommunications – tone detection in modems, DTMF signals.
Biomedical Devices – heart sound or EEG frequency analysis.

Skills Demonstrated
DSP fundamentals (FFT, interpolation, windowing).
Python for rapid prototyping of embedded signal processing algorithms.
Clear project structuring and documentation.
