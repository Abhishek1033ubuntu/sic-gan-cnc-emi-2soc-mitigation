# Copyright (c) 2026 Abhishek Singh (ORCID: 0009-0004-6913-096X)
# Co-Development Support: Google Gemini AI
# Stage 4: Shared Ground Bounce vs. Non-Interfering 2-SoC Galvanic Isolation

from config_parameters import NOMINAL_DRIVE_PARAMS


def main():
    p = NOMINAL_DRIVE_PARAMS
    t_edge = p["v_bus"] / (p["slew_v_ns"] * 1e9)
    i_disp_rotor = p["c_wr"] * (p["v_bus"] / t_edge)
    di_dt = i_disp_rotor / t_edge

    l_gnd_shared = 50e-9
    l_gnd_2soc = p["l_gnd_local"]
    cmrr_db = p["cmrr_db"]

    v_noise_shared_v = l_gnd_shared * di_dt
    v_noise_2soc_uv = (l_gnd_2soc * di_dt) * (10.0 ** (-cmrr_db / 20.0)) * 1e6

    print("=== STAGE 4 SUMMARY: NON-INTERFERING 2-SOC ISOLATION ===")
    print(f"Edge di/dt (rotor coupling) : {di_dt / 1e6:.2f} MA/s")
    print(f"Shared Ground (50 nH) Noise : {v_noise_shared_v:.2f} V")
    print(f"2-SoC Isolated ({l_gnd_2soc*1e9:.1f} nH, {cmrr_db:.0f} dB CMRR) : {v_noise_2soc_uv:.2f} uV")


if __name__ == "__main__":
    main()
