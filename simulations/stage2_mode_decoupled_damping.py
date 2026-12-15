# Copyright (c) 2026 Abhishek Singh (ORCID: 0009-0004-6913-096X)
# Stage 2: Mode-Decoupled Impedance Balancing & Passive Damping Evaluation
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

def main():
    L_bal = 0.8e-6      # 0.8 uH effective balancing/choke inductance
    C_par = 180e-12     # 180 pF effective node/parasitic capacitance

    cases = [
        ("Underdamped (R=1.5 Ohm)", 1.5),
        ("Balanced Optimum (R=65 Ohm)", 65.0),
        ("Critical Damping (R=133.3 Ohm)", 133.3),
    ]

    f0 = 1.0 / (2.0 * np.pi * np.sqrt(L_bal * C_par))
    Z_char = np.sqrt(L_bal / C_par)
    print(f"=== STAGE 2 SUMMARY ===\nNatural tank freq f0 = {f0/1e6:.2f} MHz | Characteristic Z0 = {Z_char:.1f} Ohm\n")

    w = 2.0 * np.pi * np.logspace(5, np.log10(250e6), 2000)
    t_step = np.linspace(0.0, 250e-9, 2500)

    fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))

    for label, r_val in cases:
        sys_tf = signal.TransferFunction([1.0], [L_bal * C_par, r_val * C_par, 1.0])
        _, h_resp = signal.freqresp(sys_tf, w=w)
        mag_db = 20.0 * np.log10(np.maximum(np.abs(h_resp), 1e-12))

        _, y_step = signal.step(sys_tf, T=t_step)
        peak_val = np.max(y_step)
        overshoot_pct = max(0.0, (peak_val - 1.0) * 100.0)
        zeta = (r_val / 2.0) * np.sqrt(C_par / L_bal)

        print(f"{label:30s} | zeta = {zeta:5.3f} | Peak Step = {peak_val:4.2f} pu | Overshoot = {overshoot_pct:5.1f}%")

        axes[0].semilogx(w / (2.0 * np.pi * 1e6), mag_db, label=label)
        axes[1].plot(t_step * 1e9, y_step, label=f"{label} (OS={overshoot_pct:.1f}%)")

    axes[0].set_title("Stage 2a: Frequency Response (Resonance & Damping)")
    axes[0].set_xlabel("Frequency (MHz)")
    axes[0].set_ylabel("Magnitude (dB)")
    axes[0].grid(True, which="both", alpha=0.3)
    axes[0].legend()

    axes[1].set_title("Stage 2b: Unit Step Transient Response")
    axes[1].set_xlabel("Time (ns)")
    axes[1].set_ylabel("Normalized Output (pu)")
    axes[1].grid(True, alpha=0.3)
    axes[1].legend()

    plt.tight_layout()
    plt.savefig("stage2_output.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    main()
