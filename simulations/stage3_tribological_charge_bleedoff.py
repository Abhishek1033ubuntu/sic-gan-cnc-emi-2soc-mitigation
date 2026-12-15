# Copyright (c) 2026 Abhishek Singh (ORCID: 0009-0004-6913-096X)
# Co-Development Support: Google Gemini AI
# Stage 3: Voltage-Limited Capacitive Shaft Divider & Conductive Nano-Lubricant Bleed-Off

import numpy as np
import matplotlib.pyplot as plt
from config_parameters import NOMINAL_DRIVE_PARAMS


def main():
    p = NOMINAL_DRIVE_PARAMS
    v_bus = p["v_bus"]
    c_wr = p["c_wr"]
    c_rf = p["c_rf"]
    t_edge = v_bus / (p["slew_v_ns"] * 1e9)
    duty_edge = 2.0 * t_edge * p["f_sw"]

    v_shaft_open = v_bus * (c_wr / (c_wr + c_rf))
    i_disp_rotor = c_wr * (v_bus / t_edge)

    cases = [
        ("Insulating Grease (100 kOhm)", 100e3),
        ("Semi-Conductive Film (100 Ohm)", 100.0),
        ("Conductive Nano-Lube (2.0 Ohm)", 2.0),
        ("Low-Z Grounded Interface (0.2 Ohm)", 0.2),
    ]

    print(f"=== STAGE 3 SUMMARY | Open-Circuit Shaft Peak = {v_shaft_open:.2f} V | Edge i_disp = {i_disp_rotor:.3f} A ===")
    labels, v_peaks, p_mw = [], [], []
    for label, r_c in cases:
        tau_ns = r_c * c_rf * 1e9
        v_pk = min(v_shaft_open, i_disp_rotor * r_c)
        p_avg_mw = ((v_pk ** 2) / max(r_c, 1e-9)) * duty_edge * 1e3
        labels.append(label)
        v_peaks.append(v_pk)
        p_mw.append(p_avg_mw)
        print(f"{label:35s} | tau={tau_ns:8.2f} ns | V_bearing_pk={v_pk:6.2f} V | P_avg={p_avg_mw:6.3f} mW")

    t_ns = np.linspace(0.0, 20.0, 1000)
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))
    for label, r_c in cases:
        v_pk = min(v_shaft_open, i_disp_rotor * r_c)
        tau_s = max(r_c * c_rf, 1e-15)
        v_decay = v_pk * np.exp(-(t_ns * 1e-9) / tau_s)
        axes[0].plot(t_ns, v_decay, label=f"{label} (pk={v_pk:.2f} V)")

    axes[0].set_title("Stage 3a: Voltage-Limited Bearing Charge Decay")
    axes[0].set_xlabel("Time After Switching Edge (ns)")
    axes[0].set_ylabel("Bearing Voltage (V)")
    axes[0].grid(True, alpha=0.3)
    axes[0].legend(fontsize=8)

    axes[1].bar(range(len(labels)), v_peaks)
    axes[1].set_xticks(range(len(labels)))
    axes[1].set_xticklabels(["Insulating\n100 kOhm", "Semi-Cond.\n100 Ohm", "Nano-Lube\n2.0 Ohm", "Low-Z\n0.2 Ohm"])
    axes[1].set_ylabel("Peak Bearing Voltage (V)")
    axes[1].set_title("Stage 3b: Peak Bearing Voltage by Interface")
    axes[1].grid(True, axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig("stage3_tribology_output.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
