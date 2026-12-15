# Copyright (c) 2026 Abhishek Singh (ORCID: 0009-0004-6913-096X)
# Stage 1: Broadband 80 V/ns & 100 V/ns SiC/GaN PWM Edge & Parasitic CM Coupling
import numpy as np
import matplotlib.pyplot as plt

V_step = 800.0                 # DC bus / switching step amplitude (V)
C_cm_coupling = 1.5e-9         # Effective CM parasitic coupling capacitance (F)
slew_targets_v_per_ns = [80.0, 100.0]

dt = 25e-12
t = np.arange(0.0, 100e-9, dt)

def exact_slew_pulse(t_vec, t_start, v_amp, slew_v_per_ns, pulse_hold_ns=15.0):
    slew_v_per_s = slew_v_per_ns * 1e9
    t_rise = v_amp / slew_v_per_s
    t_fall_start = t_start + t_rise + pulse_hold_ns * 1e-9
    t_fall_end = t_fall_start + t_rise

    v = np.zeros_like(t_vec)
    rise_mask = (t_vec >= t_start) & (t_vec < t_start + t_rise)
    v[rise_mask] = slew_v_per_s * (t_vec[rise_mask] - t_start)
    high_mask = (t_vec >= t_start + t_rise) & (t_vec < t_fall_start)
    v[high_mask] = v_amp
    fall_mask = (t_vec >= t_fall_start) & (t_vec < t_fall_end)
    v[fall_mask] = np.maximum(0.0, v_amp - slew_v_per_s * (t_vec[fall_mask] - t_fall_start))
    return v, t_rise

def main():
    freqs = np.logspace(5, np.log10(300e6), 2000)
    print("=== STAGE 1 SUMMARY (DIRECT SLEW RATES) ===")
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))

    for slew_val in slew_targets_v_per_ns:
        v_wave, t_rise = exact_slew_pulse(t, 15e-9, V_step, slew_val, pulse_hold_ns=15.0)
        dv_dt = np.gradient(v_wave, dt)
        i_cm = C_cm_coupling * dv_dt

        f_knee_035 = 0.35 / t_rise
        f_pole = 1.0 / (np.pi * t_rise)
        mag_env_db = 20.0 * np.log10(np.maximum(1.0 / (1.0 + (freqs / f_pole) ** 2), 1e-12))

        measured_slew = np.max(dv_dt) / 1e9
        peak_i_cm = np.max(i_cm)

        print(f"Target={slew_val:5.1f} V/ns | Measured dV/dt={measured_slew:5.1f} V/ns | "
              f"t_rise={t_rise*1e9:4.1f} ns | f_knee(0.35/tr)={f_knee_035/1e6:5.1f} MHz | "
              f"Peak I_cm={peak_i_cm:6.1f} A")

        axes[0].plot(t * 1e9, i_cm, label=f"I_cm ({slew_val:.0f} V/ns, pk={peak_i_cm:.1f} A)")
        axes[1].semilogx(freqs / 1e6, mag_env_db, label=f"Edge env ({slew_val:.0f} V/ns, tr={t_rise*1e9:.0f} ns)")

    axes[0].set_title("Stage 1a: CM Current Pulse at 80 & 100 V/ns")
    axes[0].set_xlabel("Time (ns)")
    axes[0].set_ylabel("Current (A)")
    axes[0].grid(True, which="both", alpha=0.3)
    axes[0].legend()

    axes[1].set_title("Stage 1b: Broadband Spectral Envelope")
    axes[1].set_xlabel("Frequency (MHz)")
    axes[1].set_ylabel("Relative Magnitude (dB)")
    axes[1].grid(True, which="both", alpha=0.3)
    axes[1].legend()

    plt.tight_layout()
    plt.savefig("stage1_output.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    main()
