import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# 1. Generate input signal
# -----------------------------
np.random.seed(0)
N = 100
x = np.random.choice([-1, 1], N)  # simple digital signal
t = np.arange(N)

# -----------------------------
# 2. AWGN Channel
# -----------------------------
noise_power = 0.5
noise = np.sqrt(noise_power) * np.random.randn(N)
y_awgn = x + noise

# -----------------------------
# 3. LTI Channel (Fixed impulse response)
# -----------------------------
h_lti = np.array([1, 0.5, 0.2])
y_lti = np.convolve(x, h_lti)

# -----------------------------
# 4. LTV Channel (Time-varying impulse response)
# -----------------------------
h_ltv = [
    np.array([1.0, 0.5]),
    np.array([0.8, 0.3]),
    np.array([1.2, 0.1])
]

y_ltv = []

for i in range(len(h_ltv)):
    y_temp = np.convolve(x, h_ltv[i])
    y_ltv.append(y_temp)

# -----------------------------
# 5. PLOTS
# -----------------------------

# Plot 1: Original vs AWGN
plt.figure()
plt.plot(x, label="Original Signal")
plt.plot(y_awgn, label="After AWGN")
plt.title("AWGN Channel Effect")
plt.xlabel("Sample Index")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.show()

# Plot 2: LTI impulse response
plt.figure()
plt.stem(h_lti)
plt.title("LTI Channel Impulse Response")
plt.xlabel("Tap Index")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()

# Plot 3: Output after LTI Channel
plt.figure()
plt.plot(y_lti)
plt.title("Signal After LTI Channel (Multipath + ISI)")
plt.xlabel("Sample Index")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()

# Plot 4: LTV Channel outputs
plt.figure()
for i in range(len(y_ltv)):
    plt.plot(y_ltv[i], label=f"LTV Output {i+1}")
plt.title("Signal After LTV Channel (Time-Varying Multipath)")
plt.xlabel("Sample Index")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.show()