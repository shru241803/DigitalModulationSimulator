import numpy as np
import matplotlib.pyplot as plt

# Take binary input from user
data = input("Enter binary data : ")
bits = np.array([int(b) for b in data])

# Time axis for one bit
samples_per_bit = 100
t = np.linspace(0, 1, samples_per_bit)

# ------------------ BPSK ------------------
# BPSK: 1 = positive cosine, 0 = negative cosine
bpsk_signal = []
for bit in bits:
	if bit == 1:
		signal = np.cos(2 * np.pi * t)  # positive cosine
	else:
		signal = -np.cos(2 * np.pi * t)  # negative cosine
	bpsk_signal.extend(signal)

# ------------------ QPSK ------------------
# QPSK: Pair bits and assign phases
qpsk_signal = []
pairs = []
for i in range(0, len(bits), 2):
	pair = bits[i:i+2]
	if len(pair) == 1:  # If odd, pad with 0
		pair = np.append(pair, 0)
	pairs.append(pair)

# Map bit pairs to phases
for pair in pairs:
	if (pair == [0, 0]).all():
		phase = 0
	elif (pair == [0, 1]).all():
		phase = np.pi / 2
	elif (pair == [1, 0]).all():
		phase = np.pi
	else:
		phase = 3 * np.pi / 2
	signal = np.cos(2 * np.pi * t + phase)
	qpsk_signal.extend(signal)

# ------------------ Plotting ------------------
plt.figure(figsize=(12, 6))

# BPSK plot
plt.subplot(2, 1, 1)
plt.plot(bpsk_signal)
plt.title("BPSK Signal")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.grid(True)

# QPSK plot
plt.subplot(2, 1, 2)
plt.plot(qpsk_signal)
plt.title("QPSK Signal")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.grid(True)

plt.tight_layout()
plt.show()
