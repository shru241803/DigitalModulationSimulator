# Digital Modulation Simulator

A Python project to simulate and visualize BPSK and QPSK digital modulation schemes.

## Features
- Takes binary input from user (e.g., 10101)
- Generates and plots BPSK and QPSK waveforms
- Beginner-friendly, clean code with comments

## Requirements
- Python 3.x
- numpy
- matplotlib

## How to Run
1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the program:
   ```bash
   python modulation_simulator.py
   ```
3. Enter your binary data when prompted (e.g., 10101)
4. Two plots will appear:
   - Top: BPSK waveform
   - Bottom: QPSK waveform

## Output Explanation
- The first graph shows the BPSK signal (1 = positive cosine, 0 = negative cosine)
- The second graph shows the QPSK signal (bit pairs mapped to 0, π/2, π, 3π/2 phase shifts)
- Both signals are plotted as waveforms for easy visualization.

**Note:** The shapes of the BPSK and QPSK waveforms will change depending on the binary input you enter. Each run with a different input will generate a new set of graphs.

---