# Copyright (c) 2026 Abhishek Singh (ORCID: 0009-0004-6913-096X)
# Stages 3 & 4: Voltage-Limited Bearing Bleed-Off & Non-Interfering 2-SoC Isolation
import numpy as np

def main():
    V_bus = 800.0
    C_winding_rotor = 4.0e-12      # 4 pF winding-to-rotor coupling
    C_rotor_frame = 120.0e-12      # 120 pF rotor-to-frame bearing capacitance
    V_shaft_open = V_bus * (C_winding_rotor / (C_winding_rotor + C_rotor_frame))

    t_edge = 8.0e-9                # 8 ns switching transition
    f_sw = 50e3                    # 50 kHz PWM
    duty_edge = 2.0 * t_edge * f_sw

    R_cases = [
        ("Insulating Grease (100 kOhm)", 100e3),
        ("Semi-Conductive Film (100 Ohm)", 100.0),
        ("Conductive Nano-Lube (2.0 Ohm)", 2.0),
        ("Low-Z Grounded Interface (0.2 Ohm)", 0.2),
    ]

    print(f"=== STAGE 3 (VOLTAGE-LIMITED) | Open-Circuit Shaft Peak = {V_shaft_open:.2f} V ===")
    i_disp_max = C_winding_rotor * (V_bus / t_edge)
    for label, r_c in R_cases:
        tau = r_c * C_rotor_frame
        v_peak = min(V_shaft_open, i_disp_max * r_c)
        p_avg_w = ((v_peak ** 2) / r_c) * duty_edge
        print(f"{label:35s} | tau={tau*1e9:7.2f} ns | V_bearing_pk={v_peak:6.2f} V | P_avg={p_avg_w*1e3:6.3f} mW")

    L_gnd_shared = 50e-9
    L_gnd_2soc = 3e-9
    di_dt = i_disp_max / t_edge
    CMRR_iso_db = 80.0

    v_noise_unisolated = L_gnd_shared * di_dt
    v_noise_2soc = (L_gnd_2soc * di_dt) * (10.0 ** (-CMRR_iso_db / 20.0))

    print("\n=== STAGE 4 (2-SOC SENSING ISOLATION) ===")
    print(f"Single-Ground Encoder Noise : {v_noise_unisolated:.2f} V (Corrupts 1 Vpp encoder)")
    print(f"2-SoC Isolated Encoder Noise: {v_noise_2soc*1e6:.2f} uV (Clean feedback)")

if __name__ == "__main__":
    main()
